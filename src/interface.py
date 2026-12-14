import hashlib,json,sys
from pathlib import Path
import numpy as np
from network import P,calc,valid
from independent import replay
H=Path(__file__).resolve().parents[1]
def load_plants():
    """Build the fixed cohort from published Wave 8 records alone."""
    import csv
    plants = {}
    with (H/'data/wave8/FINALISTS.csv').open(newline='') as stream:
        for row in csv.DictReader(stream):
            cell = row['cell']
            if cell in P['cohort']:
                assert int(row['id']) == P['cohort'][cell] and row['firm'].lower() == 'true'
                assert cell not in plants
                plants[cell] = dict(id=int(row['id']), g=json.loads(row['g']),
                    fence={str(w): float(row[f'base|{w}|30']) for w in P['wacc_pct']})
    return {k: plants[k] for k in P['cohort']}

def root(net):
    """Bracket the low-current root on a monotone branch. Never clip a command to 50."""
    z=net['z']
    def received(v):return float(calc(net,v/z)[0])*z
    lo,hi=50.,60.
    assert received(lo)<50<received(hi)
    assert np.all(np.diff(calc(net,np.linspace(lo,hi,513)/z)[0])>0)
    for _ in range(60):
        mid=(lo+hi)/2
        if received(mid)<50:lo=mid
        else:hi=mid
    y,loss,d,a=replay(net,hi/z,P)
    res=max(abs(hi-loss*z-50),abs(y*z-50),abs(received(hi)-50))
    assert res<1e-10
    return dict(fence_MW=hi,loss_MW=loss*z,scale=hi/50,residual_MW=res)
def limits(net,p):
    z=net['z'];rows=[]
    for alt in ([False,True] if net['dual'] else [False]):
        y,l,d,a=calc(net,np.linspace(0,p,513)/z,alt)
        rows.append(dict(surviving_leg=alt,zone_net_MW=float(y[-1]),drop=float(max(abs(d))),
                         amp_pu=float(max(a)),ok=bool(np.all(valid(d,a)))))
    surviving=rows[-1]['zone_net_MW'] if net['dual'] and rows[-1]['ok'] else 0
    rest=rows[0]['zone_net_MW']*(z-1) if net['dual'] else 0
    return dict(paths=rows,electrical=all(r['ok'] for r in rows),
        N1_MW=rest+surviving,N1_first_MWh=rest+surviving*(55/60 if net['kind']=='D1' else 1))
def equipment(g,scale):
    # Capacity vector for the W8 cost function only. Fractional k represents
    # equivalent 10 MW nameplate, never passed into C or the fault sampler.
    x=list(g)
    for i in (0,1,2,3,4,5,7,19,21,24):x[i]*=scale
    return x
def build(plant,arm,scale):
    import cost_w8,engine
    g=plant['g'];x=equipment(g,scale)
    cash={}
    for w,price in plant['fence'].items():
        ann,cap,fixed,rep=cost_w8.bill(x,int(w)/100,mount=engine.ARMS[arm][0])
        cash[w]=dict(annual=ann,installed=cap,fixed=fixed,renewals=rep,usd_mwh=price)
    return dict(cash=cash,skids=g[7],MW_each=10*scale,engine_MW=x[7]*10,bus_MW_each=x[19],
        buses=int(g[14])+1,bays=cost_w8.bays(x),pv_MW=x[21]+x[0],wind_MW=x[1]+x[24],
        LFP_MW=x[3],LFP_usable_MWh=49*x[2],long_MW=x[5],long_usable_MWh=50*x[4])
def trace(g,x,m,lon,flux):
    """One W8 call for paired scenarios sharing dimensionless dispatch."""
    import engine
    t,z=engine.probe(g,x,m)
    live=(m[:,4]&3).astype(int)
    cap=((live&1)+(live>>1))*g[19]
    export=50-t[:,0];spare=cap-export-t[:,7]-t[:,8]
    assert min(spare)>-1e-8
    hr=(np.arange(len(t))+.5+lon/15)%24
    eligible=t[:,5]*((hr>=9)&(hr<15)&(flux>0))
    return dict(t=t,export=export,mid=eligible,spare=np.maximum(spare,0.),res=float(z[14]),var=4*z[5]+30*z[7])
def independent_balance(g,x,m,tr,s):
    """Reconstruct harvest, bus, both storage stocks and engine use from W8 trace."""
    import engine
    assert g[14] and g[17] and not g[8]
    t=tr['t']*s
    q=int(g[17]);mask=m[:,3]
    def fraction(offset):
        return sum(((mask>>(offset+j))&1).astype(float) for j in range(q))/q
    sat={1:3,1.3:4,1.5:5}[g[22]]
    on=((m[:,4]&3)>0)
    pv=s*on*engine.P[3]*fraction(0)*(x[:,0]*g[0]+x[:,sat]*g[21])
    wind=s*on*engine.P[4]*fraction(4)*(x[:,1]*g[1]+x[:,7]*g[24])
    balance=pv+wind+t[:,9]+t[:,10]+t[:,4]-(50*s-t[:,0])-t[:,7]-t[:,8]-t[:,5]-t[:,6]-t[:,11]
    errors=[tr['res']*s,max(abs(balance)),max(abs(t[:,4]-.45*(t[:,3]-t[:,13])))]
    for j,eff in enumerate((.85,g[6])):
        y=t[:,1+j];prev=np.r_[0.,y[:-1]]
        errors.append(max(abs(prev+eff*t[:,7+j]-t[:,9+j]-prev*(engine.P[5] if j==0 else 0)-y)))
    e=float(max(errors));assert e<1e-11,e
    return e
