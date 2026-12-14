"""Scalar complex-voltage re-simulation without NumPy or the vector solver."""
import math,cmath
def replay(path,MW,p,single=False):
    vpu=1.;a=0;losses=[]
    for stage in path['stages']:
        if stage[0]=='tx':
            _,n,l,r=stage
            loss=min(MW,r*(n+l*(MW/r)**2))
        elif stage[0]=='conv':
            loss=MW-MW*p['D2_converter_eff']
        else:
            _,k,d,count=stage
            R,X,limit=p['line_params_ohm_km_kA'][k]
            ac=k!='40dc'
            phases=3 if ac else 1
            v=.4 if k=='lv' else (40 if not ac else float(k))
            v0=v*vpu/math.sqrt(phases)
            sections=count*(.5 if single and path['dual'] and k!='lv' else 1)
            amps=MW/(phases*sections*v0)
            v1=v0-complex(R,X)*d*amps*(1 if ac else 2)
            loss=MW-phases*sections*amps*v1.real
            a=max(a,amps/limit)
            vpu=abs(v1)*math.sqrt(phases)/v
        losses.append(loss)
        MW-=loss
    return MW,math.fsum(losses),1-vpu,a
def finance(rate):
    return (1/sum((1+rate)**(-k) for k in range(1,31)),
        sum(x*math.exp(math.log1p(rate)*(1.8-.4*i)) for i,x in enumerate((.1,.2,.3,.25,.15))))
def chronological(net,params,send,normal,one,duty):
    delivered=[]
    for source,on,alt in zip(send,normal,one):
        result=0.
        for weights,cont in ((on,False),(alt,True)):
            if not weights:continue
            y,_,dv,amp=replay(net,source/net['z'],params,cont)
            if amp<=1 and abs(dv)<=params['max_voltage_drop']:
                result+=weights*min(y,duty/net['z'])
        delivered.append(result)
    return math.fsum(delivered),sum(t>=duty-1e-9 for t in delivered)
