import math
from network import P
def rate(w):
    return (w/(1-(1+w)**-P['years_finance']),sum(fr*(1+w)**(2*(1-(i+.5)/5)) for i,fr in enumerate([.1,.2,.3,.25,.15])))
def boq(net,load):
    z=net['z'];q={}
    def add(key,c):q[key]=q.get(key,0)+c
    def wire(k,km,n):
        add('line_'+k,km*n)
        add('pole_'+k,n*(1+math.ceil(1000*km/P['spacing_m'][k])))
    for st in net['stages']:
        if st[0]=='line':
            _,k,km,m=st
            wire(k,km,round(z*m))
    k=net['kind']
    if not net['campus']:
        q.update(transformer=P['clusters'],meter=P['meter_count'],drop=P['meter_count'])
    else:q['ups_interface']=2 if k!='D0' else 1
    if k=='D0':q.update(sub_132=2,bay=2+z)
    if k=='D1':q.update(recloser=3*z,bay=2*z)
    if k=='D2':q.update(converter_kW=100000,bay=2*z)
    if k=='D3':q.update(bay=3*z)
    if k.startswith('D4'):q.update(bay=4)
    if load:
        n=z if k=='D3' else 1
        wire('33',.5,n)
        add('anchor_sub',n);add('anchor_meter',n)
    return q
def costs(net,plant,share,scenario,wacc,annual_variable,annual_served):
    assert scenario in P['cost_cases'] and wacc in P['wacc_pct']
    bill=plant['cash'][str(wacc)]
    cap=sum(bill['installed'].values())
    items={k:P['installed_unit_USD'][k]*n for k,n in boq(net,share).items()}
    multiplier=(1 if scenario=='base' else P['high_multiplier'])*(1+P['contingency'])
    scale=cap*P['D3_premium'] if net['kind']=='D3' else 0.
    grid=(sum(items.values())+scale)*multiplier
    w=wacc/100
    crf,idc=rate(w)
    replace=items.get('converter_kW',0)*multiplier*P['D2_refresh_yr15']*crf/(1+w)**15
    upkeep=bill['fixed']+bill['renewals']+P['grid_fom']*grid+replace
    plant_annual=bill['annual']+annual_variable
    total=plant_annual+grid*(crf*idc+P['grid_fom'])+replace
    users=1 if net['campus'] else P['meter_count']
    return dict(plant_installed_USD=cap,grid_installed_USD=grid,project_upfront_USD_connection=(cap+grid)/users,
       grid_USD_connection=grid/users,upkeep_cents_kWh=.1*upkeep/annual_served if annual_served else None,
       annual_USD=total,plant_annual_USD=plant_annual,plug_USD_MWh=total/annual_served if annual_served else None,
       Wave8_fence_USD_MWh=bill['usd_mwh'])
