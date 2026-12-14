"""Hourly paired route states. LV outages are sparse customer groups."""
import numpy as np
from network import P
def up(n,rng,f,mt):
    if not f:return np.ones(n,bool)
    p=f/((1-f)*mt)
    alive=np.ones(n,bool)
    i=0 if rng.random()<f else int(rng.geometric(p))
    while i<n:
        end=i+int(rng.geometric(1/mt));alive[i:end]=False
        i=end+int(rng.geometric(p))
    return alive
def lineprob(k,d):
    rate,mt=P['fault_per_km_year_mttr_h'][k]
    a=-np.expm1(-rate*d/8760)*mt
    return a/(1+a),mt
def dual(n,f,mt,beta,rng):
    assert 0<=beta<=1
    c=beta*f;individual=(f-c)/(1-c)
    shared=up(n,rng(2),c,mt)
    return up(n,rng(0),individual,mt)&shared,up(n,rng(1),individual,mt)&shared
def masks(net,seed,site,n,beta):
    k,r=net['kind'],net['r']
    assert not beta or k.startswith('D4')
    def stream(idx):return np.random.default_rng([seed,site,48100+idx])
    def line(i,t,d):return up(n,stream(i),*lineprob(t,d))
    if k=='D0':hv=line(1,'132',r*.75)
    zones=[]
    for j in range(net['z']):
        s=100+j*10
        if k=='D0':
            two=hv&line(s,'11',.25*r);one=np.zeros(n,bool)
            transfer=np.zeros(n,bool)
        else:
            f,mt=lineprob(k[3:] if k.startswith('D4') else '33',r)
            a,b=dual(n,f,mt,beta,lambda i:stream(s+i))
            two=a&b;one=a^b
            transfer=one&np.r_[False,(a[1:]!=a[:-1])|(b[1:]!=b[:-1])] if k=='D1' else np.zeros(n,bool)
        offline={}
        if not net['campus']:
            km=net['stages'][-1][2];f,mt=P['fault_per_km_year_mttr_h']['lv']
            rng=stream(s+3);clusters=P['clusters']//net['z']
            count=rng.poisson((f*km+.015)*clusters*(n+240)/8760)
            for a in rng.integers(-240,n,count):
                cluster=int(rng.integers(clusters));b=a+int(rng.geometric(1/mt))
                if b>0:offline.setdefault(cluster,[]).append((max(a,0),min(b,n)))
        zones.append((two,one,transfer,offline))
    return zones,line(5,'33',.5)
def customer(energized,transfer,offline,nc):
    """Each group has equal customers. Account for overlapping branch and local events.
    First slot offline counts once. A switching break is at the start of the hour."""
    n=len(energized)
    outage=~energized
    start=outage|transfer
    duration=np.where(outage,1.,transfer/12.)
    freq=(start&np.r_[True,energized[:-1]]).astype(float)
    rem=np.ones(n)
    for runs in offline.values():
        end=-1
        for a,b in sorted(runs):
            if b<=end:continue
            i=max(a,end)
            sl=slice(i,b)
            rem[sl]-=1/nc
            duration[sl]+=np.where(outage[sl],0.,1.-transfer[sl]/12.)/nc
            # Subtract all default starts for this cluster over [i,b], then
            # add one only at the true start if the previous end was live.
            x=slice(i,min(n,b+1))
            prev=np.r_[True if i==0 else energized[i-1],energized[i:min(b,n-1)]]
            correction=(start[x]&prev).astype(float)
            if i==end:correction[0]=0
            elif prev[0]:correction[0]-=1
            freq[x]-=correction/nc
            end=b
    assert duration.max()<=1+1e-10 and freq.min()>=-1e-10
    return rem,duration,freq
