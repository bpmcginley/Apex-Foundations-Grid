"""Recompute Phase 2B route and price results using only the released CSVs."""
import csv
from collections import defaultdict
from interface import H, build, load_plants, root, limits
from finance import costs
from network import design

def read(name):
    with (H / 'data' / (name+'.csv')).open(encoding='utf8', newline='') as fp:
        return list(csv.DictReader(fp))

def key(r):
    return tuple(r[k] for k in ('site','id','design','km','beta','arm'))

def check():
    assert __debug__
    errors=[]
    def match(x,y):
        d=abs(float(x)-float(y))
        assert d<1e-8,(x,y,d)
        errors.append(d)
    plants={str(v['id']):(k.split('|')[1],v) for k,v in load_plants().items()}
    # These are the same fixed plants, annual plant streams and stress groups.
    variable={}
    for r in read('phase2/GROUPS'):
        if r['design']=='D0' and r['plant'] in plants:
            ident=r['plant'],r['group'].replace('nominal','normal')
            v=float(r['variable_USD'])
            match(variable.setdefault(ident,v),v)
    assert len(variable)==16
    groups=defaultdict(list)
    for r in read('phase2b/GROUPS'):
        groups[key(r)].append(r)
    setups={}
    for r in read('phase2b/ROUTES'):
        k=key(r)
        assert k not in setups and len(groups[k])==4
        site,ident,kind,length,beta,arm=k
        net=design(kind,float(length),site=='pecos_texas')
        export=root(net)['fence_MW'] if arm=='uprated' else 50.
        envelope=limits(net,export)
        match(r['export_MW'],export)
        match(r['N1_MW'],envelope['N1_MW'])
        for name in ('H_full','H_energized','E','customer_availability','SAIDI_min','SAIFI','lower95','seed_year_share'):
            op=max if name in ('SAIDI_min','SAIFI') else min
            col='share' if name=='seed_year_share' else name
            match(r[name],op(float(g[col]) for g in groups[k]))
        good=(envelope['electrical'] and float(r['seed_year_share'])>=.90 and
              min(float(r[j]) for j in ('E','H_full','lower95'))>=float(r['target']))
        expected='CONTROL' if arm=='control' else ('PASS_50MW' if good else 'FAIL_50MW')
        assert r['decision']==expected
        mount,plant=plants[ident]
        setups[k]=(net,build(plant,mount,export/50),export/50,expected)
    assert len(groups)==len(setups)==66
    seen=set()
    for t in read('phase2b/COSTS'):
        k=key(t)
        net,hardware,factor,gate=setups[k]
        rate,band=int(t['wacc_pct']),t['grid_case']
        assert (k,rate,band) not in seen
        seen.add((k,rate,band))
        fence=plants[t['id']][1]['fence'][str(rate)]
        match(t['W8'],fence)
        for price,additional in [('firm_only',None),('blended_25','anchor25_MWh'),('blended_50','anchor50_MWh')]:
            bills=[]
            for g in groups[k]:
                var=variable[t['id'],g['group'].replace('_','')]*factor
                energy=float(g['firm_MWh'])+(float(g[additional]) if additional else 0.)
                bills.append(costs(net,hardware,bool(additional),band,rate,var,energy)['plug_USD_MWh'])
            match(t[price],max(bills))
        penalty=float(t['firm_only'])-fence
        match(t['penalty'],penalty)
        assert t['decision']==gate and t['kill']==str(gate!='CONTROL' and penalty>15)
    assert len(seen)==528
    print(f'PASS | 66 route arms, 528 bills, 1,584 firm/blended prices | largest numeric difference {max(errors):.3g}')
if __name__=='__main__':
    check()
