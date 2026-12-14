"""Two paired exports, one physical contract. Public route simulation and pricing functions."""
import time,json,itertools
import numpy as np
from network import design,calc,valid,anchor,P
from interface import H,root,limits,trace,build,independent_balance
from reliability import masks,customer
from finance import costs
def routes(campus):
    out=[]
    for r in P['campus_km' if campus else 'settlement_km']:
        for k in (['D0','D4-33','D4-69'] if campus else ['D0','D1']):
            net=design(k,r,campus)
            solution=root(net)
            for beta in (P['campus_beta'] if k.startswith('D4') else [0]):
                out.append(dict(net=net,beta=beta,solution=solution,
                  bounds=[limits(net,50.),limits(net,solution['fence_MW'])]))
    return out
def route_tag(row):
    q=row['net']
    return f"{q['kind']}:{q['r']}km:beta{row['beta']}"
def annual(v,ends):
    return np.add.reduceat(v,ends)
def simulate(net,tr,scenario,scale,lens):
    n=len(tr['export']);z=net['z'];q=50/z
    power=tr['export']*scale/z
    def outputs(alt):
        y,loss,d,a=calc(net,power,alt)
        assert np.max(abs(y+loss-power))*z<1e-11
        return np.where(valid(d,a),np.minimum(y,q),0.)
    y=outputs(False);b=outputs(True) if net['dual'] else y
    flows=np.zeros(n);downtime=np.zeros(n);freq=np.zeros(n)
    for both,one,transfer,offline in scenario[0]:
        supply=np.where(both,y,np.where(one,b,0.))
        rem,off,events=customer(supply>1e-10,transfer,offline,1 if net['campus'] else P['clusters']//z)
        flows+=supply*rem*(1-transfer/12)
        downtime+=off/z
        freq+=events/z
    assert np.all(flows<=50+1e-10) and np.all(flows<=power*z+1e-10)
    # Duties under 50 cannot count as fully served even when customers have voltage.
    idx=np.cumsum([0,*lens[:-1]])
    data=[annual(flows,idx)/(50*lens),annual((flows>=50-1e-9).astype(float),idx)/lens,
      annual((downtime<=1e-10).astype(float),idx)/lens,annual(downtime,idx)*60,annual(freq,idx),
      1-annual(downtime,idx)/lens,annual(flows,idx),annual(power*z,idx)]
    for share in P['anchor'][1:]:
        g=np.minimum(np.minimum(tr['mid']*scale*share,tr['spare']*scale),P['anchor_MW'])*scenario[1]
        a,l,d,i=calc(anchor(),g)
        assert np.max(np.abs(a+l-g))<1e-11 and np.all(valid(d,i))
        data.append(annual(a,idx))
    return np.stack(data)
def reliable(a,t):
    # Four groups x seeds x metric x years
    from gates_w8 import fault_gate
    e=a[:,:,0];h=a[:,:,1]
    good,stats=fault_gate(e,h,t)
    return dict(**{k:float(v) if k!='old_min_rule' else bool(v) for k,v in stats.items()},ok=bool(good),
      min_mean_E=float(e.mean((1,2)).min()),min_mean_H=float(h.mean((1,2)).min()),
      worst_E=float(e.min()),worst_H=float(h.min()))
def gates(up,limits_ok,pass_service,delta):
    if not up:return 'CONTROL',False
    return ('PASS_50MW' if limits_ok and pass_service else 'FAIL_50MW'),bool(delta>15)
def report(key,plant,case,raw,variable,preview):
    b=case['beta'];net=case['net'];s=case['solution']['scale'];arm=key.split('|')[1]
    result=dict(id=plant['id'],cell=key,route=route_tag(case),beta=b,solve=case['solution'],arms=[])
    ctrl={}
    for j,factor in enumerate((1.,s)):
        arr=raw[j]
        target=P['campus_target' if net['campus'] else 'dev_target']
        service=reliable(arr,target)
        installed=build(plant,arm,factor)
        money=[]
        a=arr.mean((1,3))
        bounds=case['bounds'][j]
        rates=variable.mean(1)*factor
        for w,band in itertools.product(P['wacc_pct'],P['cost_cases']):
            def calc_cost(idx):
                energy=a[:,6]+(a[:,idx+7] if idx else 0)
                return [costs(net,installed,P['anchor'][idx],band,w,v,d) for v,d in zip(rates,energy)]
            firm=calc_cost(0)
            blended=[calc_cost(i) for i in (1,2)]
            worst=max(x['plug_USD_MWh'] for x in firm)
            fence=max(x['plant_annual_USD']/m for x,m in zip(firm,a[:,7]))
            ref=plant['fence'][str(w)]
            penalty=worst-ref
            if not j:ctrl[w,band]=worst
            verdict,kill=gates(j,bounds['electrical'],service['ok'],penalty)
            money.append(dict(wacc=w,cost_case=band,reference_W8=ref,plant_fence=fence,
                  firm_only=firm,worst_firm_USD_MWh=worst,blended_25=blended[0],blended_50=blended[1],
                  total_delta_W8=penalty,plant_delta_W8=fence-ref,paired_delta_control=worst-ctrl[w,band],
                  plant_only_over_15=bool(fence-ref>15) if not preview else None,
                  service_gate=verdict if not preview else 'PREFLIGHT_ONLY',
                  KILL_UPRATE_PENALTY=kill if not preview else None))
        result['arms'].append(dict(uprated=bool(j),hardware=installed,envelope=bounds,
            reliability=service,by_group=a.tolist(),economics=money))
    return result
def pair_baselines(cases,reports):
    # Match same site, plant, distance, contract, arm, weather group, grid seed, price.
    refs={}
    for case,r in zip(cases,reports,strict=True):
        k=case['net']['kind'];km=case['net']['r']
        if k=='D0':refs[km]=r
        base=refs[km]
        assert base['id']==r['id']
        r['reference']=base['route']
        for arm,ctrl in zip(r['arms'],base['arms'],strict=True):
            assert arm['uprated']==ctrl['uprated']
            for row,ref in zip(arm['economics'],ctrl['economics'],strict=True):
                assert (row['wacc'],row['cost_case'])==(ref['wacc'],ref['cost_case'])
                row['D0_service_ok']=ctrl['reliability']['ok'] and ctrl['envelope']['electrical']
                row['D0_minus_route_by_group']={name:[a['plug_USD_MWh']-b['plug_USD_MWh']
                    if a['plug_USD_MWh'] is not None and b['plug_USD_MWh'] is not None else None
                    for a,b in zip(ref[name],row[name],strict=True)] for name in ('firm_only','blended_25','blended_50')}
    return reports
def guard_split(full,years,plantseed,gridseed):
    start=94001 if full else 91001
    grid=96001 if full else 97001
    n=204 if full else P['benchmark_seeds']
    if list(years)!=(P['years'] if full else P['preflight_years']) or not (grid<=gridseed<grid+n) or plantseed-start!=gridseed-grid:
        raise ValueError('partition mismatch')
