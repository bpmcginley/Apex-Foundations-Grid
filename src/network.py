"""Balanced radial equivalents. MW, kV line-line, kA, ohm. Two poles for DC."""
import json,math
from pathlib import Path
import numpy as np
P=json.loads(Path(__file__).with_name('protocol.json').read_text())
def design(kind,r,campus=False):
    if kind not in (['D0','D4-33','D4-69'] if campus else ['D0','D1','D2','D3']):raise ValueError(kind)
    z=1 if campus else 5
    n=50/z
    # stages per service zone. Shared HV trunk uses equivalent R = R_trunk * z.
    def line(k,d,count=1):return ('line',k,d,count)
    def tx(core,copper,rated):return ('tx',core,copper,rated)
    transformer=tx(.0015,.009,12.5)
    hv=tx(.0008,.006,1.2*n)
    lvkm={5:.06,25:.10,60:.12}.get(r,0)
    tail=[] if campus else [transformer,line('lv',lvkm,P['clusters']/z)]
    if kind=='D0':
        stages=[hv,line('132',.75*r,1/z),hv,line('11',.25*r,(16 if r==60 else 4) if not campus else 12)]+tail
    if kind=='D1':stages=[line('33',r,2)]+tail
    if kind=='D2':stages=[('conv',),line('40dc',r),('conv',),line('11',.05*r,2)]+tail
    if kind=='D3':stages=[line('33',.18*r)]+tail
    if kind.startswith('D4'):
        stages=[line(kind[3:],r,4 if kind=='D4-33' else 2),hv]
    return dict(kind=kind,r=r,campus=campus,z=z,stages=stages,dual=kind=='D1' or kind.startswith('D4'))
def calc(net,send,n1=False):
    """Parallel identical paths per zone. N-1 removes one ring leg or A/B bank."""
    p=np.asarray(send,dtype=float)
    if not np.all(np.isfinite(p)&(p>=0)):raise ValueError('power')
    u=np.ones_like(p);loss=np.zeros_like(p);amp=np.zeros_like(p)
    for item in net['stages']:
        if item[0]=='tx':
            _,core,cu,rated=item
            q=np.minimum(p,core*rated+cu*p*p/rated)
        elif item[0]=='conv':q=p*(1-P['D2_converter_eff'])
        else:
            _,k,km,m=item
            if n1 and net['dual'] and k!='lv':m/=2
            R,X,imax=P['line_params_ohm_km_kA'][k]
            V={'40dc':40,'lv':.4}.get(k) or float(k)
            f=2 if k=='40dc' else 1
            # unity sending PF. AC: I=P/(sqrt(3)*V), losses=3 I²R.
            j=p/(m*V*u)
            amp=np.maximum(amp,j/(imax*(1 if f==2 else math.sqrt(3))))
            q=m*j*j*km*R*f
            u=np.hypot(u-j*R*f*km/V,j*X*km/V)
        loss=loss+q;p=p-q
    return p,loss,1-u,amp
def valid(drop,amp):
    return (np.abs(drop)<=P['max_voltage_drop'])&(amp<=1)
def envelope(net):
    rating=50/net['z']
    a=[]
    for alt in ([False,True] if net['dual'] else [False]):
        x=np.linspace(0,rating,101)
        y,loss,drop,amp=calc(net,x,alt)
        assert np.max(abs(x-y-loss))<1e-10
        a.append(dict(mode='N-1' if alt else 'normal',MW=float(y[-1]*net['z']),loss_MW=float(loss[-1]*net['z']),
                      dV_pu=float(max(abs(drop))),max_current_pu=float(max(amp)),ok=bool(np.all(valid(drop,amp)))))
    z=net["z"]
    # One branch outage in a five-zone network. The affected ring section transfers.
    remaining=a[0]["MW"]*(z-1)/z
    rerouted=a[-1]["MW"]/z if net["dual"] and a[-1]["ok"] else 0.
    survived=0. if net["kind"]=="D0" else remaining+rerouted
    first=survived-rerouted*5/60 if net["kind"]=="D1" else survived
    return dict(paths=a,n1_MW=survived,n1_first_hour_MWh=first,n1_unserved_MW=50-survived,
        central_station_out_MW=0. if net["kind"]=="D2" else None,valid=all(i["ok"] for i in a))
def anchor(stations=1):
    return dict(dual=False,stages=[('line','33',.5,stations),('tx',.001,.008,P['anchor_MW'])])
def service(net,supply):
    # Equal connected demand and equal export shares. No cross-zone reassignment.
    q=np.asarray(supply)/net['z']
    base=calc(net,q)
    alt=calc(net,q,True) if net['dual'] else base
    return [np.where(valid(d,a),y,0.) for y,l,d,a in (base,alt)]
