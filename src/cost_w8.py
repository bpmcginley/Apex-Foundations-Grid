"""Wave 8 annual bill. Real 2022 USD. Reuses Wave 7 prices; adds DC panel price, bus switchgear and contingency.
With W7=dict(dc=0,bay=None,cont=0) it equals Wave 7 bill() for every genome without brick and EW PV."""
import math
MVA=6880.   # $/MVA step-up transformer (secondary source: MISO 2024 figure via irecruit.co)
TOPO=(1.,1.37)  # double-breaker over ring-bus cost, 69 kV, same source
CASES=dict(W7=dict(dc=0,bay=None,cont=0),        # parity and comparison with Wave 7 only
 base=dict(dc=350,bay=1.3e6,cont=0),
 dc600=dict(dc=600,bay=1.3e6,cont=0),
 high=dict(dc='allin',bay=1.3e6,cont=0),         # all-in $1,220/kWdc tracker, $1,120/kWdc fixed tilt
 bus_high=dict(dc=350,bay=2.3e6,cont=0),
 cont15=dict(dc=350,bay=1.3e6,cont=.15))
def solar(g,dc,mount):
    """g[21] MWac at ILR g[22]; mount 'sat' or 'fixed'. g[0] (horizontal, ILR 1) stays 0 in Wave 8 search."""
    ac,allin,om={'sat':(1085,1220,21),'fixed':(1000,1120,18)}[mount];k=g[22] or 1
    per=allin*k if dc=='allin' else ac+dc*(k-1)
    return 1e3*g[21]*per+1e6*g[0],1e3*(om*g[21]+18*g[0])
def bays(g):
    q=max(1,int(g[17]))
    tech=sum(q for on in (g[0]+g[21],g[1]+g[24],g[2]*g[3],g[4]*g[5]) if on>0)
    return tech+math.ceil(g[7]/3)+2       # one feeder per 3 engine skids, 2 load feeders
def electrical(g,bay):
    if bay is None:return 7.5e6
    t=int(g[14]);assert g[19]>0,'Wave 8 needs a rated bus'
    return max(7.5e6,bay*bays(g)*TOPO[t]+MVA*(g[19]/.95)*(1+t))
def bill(g,w=.08,dc=350,bay=1.3e6,cont=0.,mount='sat'):
    assert not g[8]
    crf=w/(1-(1+w)**-30)
    idc=sum(fr*(1+w)**(2*(1-(i+.5)/5)) for i,fr in enumerate((.1,.2,.3,.25,.15)))
    pv,pvom=solar(g,dc,mount);el=electrical(g,bay)
    cap=dict(solar=pv,wind=1e3*(1350*g[1]+1530*g[24]),grid=el,LFP=g[2]*50000*100/math.sqrt(.85),PCS=g[3]*280000,
     deep=g[4]*50000*35/math.sqrt(g[6]),port=g[5]*650000,skids=g[7]*11e6)
    d=cap['deep']+cap['port']
    fixed=pvom+1e3*(38*g[1]+42*g[24])+.015*el+.025*(cap['LFP']+cap['PCS']+cap['skids'])+.02*d
    rep=crf*(cap['LFP']*(.45/(1+w)**15+.02*sum((1+w)**-i for i in range(1,30) if i!=15))+d*.35/(1+w)**15)
    return sum(cap.values())*(1+cont)*crf*idc+fixed+rep,cap,fixed,rep
def annuity(x,w):
    """$/yr for $x of switchgear."""
    crf=w/(1-(1+w)**-30);idc=sum(fr*(1+w)**(2*(1-(i+.5)/5)) for i,fr in enumerate((.1,.2,.3,.25,.15)))
    return x*(crf*idc+.015)
