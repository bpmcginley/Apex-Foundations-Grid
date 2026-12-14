"""Wave 8 gates. Pure numpy; no dispatch inside except through the probe callable passed in."""
import numpy as np
def year_service(z,lens):
    """z[...,years,22] -> min(E,H) and E, H per year, for constant 50 MW load."""
    l=np.asarray(lens,float);return 1-z[...,0]/(50*l),1-z[...,1]/l
def fault_gate(E,H,tier,share=.9,boots=2000,seed=0):
    """E,H shape (groups,seeds,years). Every group must pass all three tests:
    mean E and mean H >= tier; one-sided 95% lower bound by seed >= tier; >=90% of seed-years >= tier."""
    r=np.random.default_rng(seed);out=[]
    for e,h in zip(E,H):
        pick=r.integers(len(e),size=(boots,len(e)))
        lo=[np.quantile(v.mean(1)[pick].mean(1),.05) for v in (e,h)]
        out.append((min(e.mean(),h.mean()),min(lo),(np.minimum(e,h)>=tier).mean()))
    m,lo,s=np.array(out).min(0)
    return bool(m>=tier and lo>=tier and s>=share),dict(mean=m,lower95=lo,share=s,old_min_rule=bool(min(E.min(),H.min())>=tier))
def contingency(probe,g,lens,tier,hours=24):
    """N-1 for every plant, also with no fuel. One element is out for 24 h at the lowest-charge hour of each 1/12 year.
    The 12 events run together, then each is scored alone: yearly loss = no-fault loss + the WORST single event's extra loss.
    probe(mask)->(trace,z). trace cols 0 miss, 1 LFP, 2 eLDES energy. Returns the worst yearly min(E,H) per element."""
    n=sum(lens);up=np.tile(np.array([4095,4095,15,65535,3],np.uint16),(n,1));t,_=probe(up);base=t[:,0].copy();soc=t[:,1]+t[:,2]
    if not soc.any():soc=-t[:,4].astype(float)      # no storage: hit the highest engine load
    ends=np.cumsum([0]+list(lens));hit=np.zeros(n,bool);years=[]
    for a,b in zip(ends[:-1],ends[1:]):
        starts=[]
        for c in np.array_split(np.arange(a,b),12):
            s=c[np.argmin(soc[c])];s=min(s,b-hours);starts.append(s);hit[s:s+hours]=True
        years.append((a,b,sorted(set(starts))))
    q=max(1,int(g[17]));el=dict(bus=[(4,1),(2,8)])
    for i,(nm,on) in enumerate((('PV',g[0]+g[21]),('wind',g[1]+g[24]),('LFP',g[2]*g[3]),('eLDES',g[4]*g[5]))):
        if on>0:el[nm]=[(3,1<<(4*i))]
    if g[7]:el['engine']=[(0,1),(1,1)]
    res={}
    for nm,bits in el.items():
        m=up.copy()
        for c,b in bits:m[hit,c]&=np.uint16(65535^b)
        t,_=probe(m);miss=t[:,0];w=[]
        for a,b,st in years:
            cut=st+[b];de=dh=0.
            for i,s in enumerate(st):
                r=slice(s,cut[i+1]);de=max(de,miss[r].sum()-base[r].sum());dh=max(dh,float((miss[r]>1e-6).sum()-(base[r]>1e-6).sum()))
            w.append(min(1-(base[a:b].sum()+de)/(50*(b-a)),1-((base[a:b]>1e-6).sum()+dh)/(b-a)))
        res[nm]=min(w)
    return min(res.values())>=tier,res
def decide(sites):
    """sites: list of dict(base_ok,cand_ok,saving,bound_hit). 'saving' is $/MWh at 8%, $30 fuel, base cost case."""
    v=[s['base_ok'] and s['cand_ok'] and not s['bound_hit'] for s in sites];win=sum(a and s['saving']>=8 for a,s in zip(v,sites))
    miss=sum(a and s['saving']<8 for a,s in zip(v,sites))+sum(s['base_ok'] and not s['cand_ok'] and not s['bound_hit'] for s in sites)
    return 'PASS' if win>=4 else 'KILL' if miss>=4 else 'INCONCLUSIVE',win,miss,len(sites)-win-miss
def dunkelflaute(x,lens,days=10,cut=.5):
    """Deepen the worst 10-day sun+wind window of each year. x (n,8); returns copy and window starts."""
    y=x.copy();st=[];a=0
    for l in lens:
        s=np.convolve(x[a:a+l,3]/max(x[a:a+l,3].mean(),1e-9)+x[a:a+l,7]/max(x[a:a+l,7].mean(),1e-9),np.ones(24*days),'valid')
        i=a+int(np.argmin(s));y[i:i+24*days,[0,1,3,4,5,7]]*=cut;st.append(i);a+=l
    return y,st
