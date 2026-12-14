import json,sys,unittest,os,math
import numpy as np
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"src"))
import engine,cost_w8
from interface import load_plants
plants=load_plants()
from interface import H,root,limits,trace,independent_balance,build
from experiment import routes,simulate,guard_split,gates,reliable,report
from reliability import customer,masks,dual
from network import P,calc,design,valid
from independent import chronological,replay
class Acceptance(unittest.TestCase):
    def test_01_nonlinear_and_independent(self):
        err=0.
        for case in routes(False)+routes(True):
            net=case['net'];z=net['z'];s=case['solution']
            y,l,d,a=replay(net,s['fence_MW']/z,P)
            self.assertGreater(s['fence_MW'],50.)
            self.assertLess(calc(net,50/z)[0]*z,50.)
            err=max(err,abs(y*z-50),abs(s['fence_MW']-50-l*z),s['residual_MW'])
        print('Worst nonlinear residual MW',err)
        self.assertLess(err,1e-10)
    def test_02_voltage_limit(self):
        self.assertTrue(valid(.05,1))
        self.assertFalse(valid(.050001,.3))
        self.assertFalse(valid(.01,1.00001))
        net=design('D1',60)
        self.assertFalse(limits(net,root(net)['fence_MW'])['electrical'])
    def test_03_control_and_no_free_power(self):
        d=design('D1',5);n=100
        state=masks(d,97001,0,n,0);p=np.ones(n)*50;t=dict(export=p,mid=p,spare=p)
        old=simulate(d,t,state,1.,np.array([n]))
        new=simulate(d,t,state,root(d)['scale'],np.array([n]))
        self.assertEqual(old[1,0],0)
        self.assertGreater(new[6,0],old[6,0])
        self.assertLessEqual(new[6,0],n*50)
        self.assertGreater(new[7,0],old[7,0])
        t['mid']=0*p
        np.testing.assert_equal(old[:8],simulate(d,t,state,1.,np.array([n]))[:8])
        np.testing.assert_equal(state[1],masks(d,97001,0,n,0)[1])
    def test_04_saidi_saifi(self):
        # Four equally weighted groups. Three affected hours on one (two events),
        # two on everybody (one event). One overlaps a continuing local outage.
        lit=np.array([1,1,1,0,0,1,1,1],bool)
        rem,off,count=customer(lit,np.zeros(8,bool),{0:[(1,2),(2,4),(6,7)]},4)
        self.assertEqual(off.sum()*60,165)
        self.assertEqual(count.sum(),1.25)
        self.assertEqual(rem.sum(),7)
    def test_05_transfer(self):
        y=np.ones(12,bool);switch=~y;switch[2]=True
        _,a,b=customer(y,switch,{},100)
        self.assertEqual(a.sum()*60,5);self.assertEqual(b.sum(),1)
        _,a,b=customer(y,switch,{0:[(1,4)]},1)
        self.assertEqual(a.sum(),3);self.assertEqual(b.sum(),1)
    def test_06_chronological_overlap(self):
        rng=np.random.default_rng(100)
        for _ in range(50):
            n=96;nc=8;live=rng.random(n)>.08;sw=(rng.random(n)<.06)&live
            off={};actual=np.ones((nc,n,12),bool)
            actual[:,~live,:]=False;actual[:,sw,0]=False
            for j in range(35):
                k=int(rng.integers(nc));i=int(rng.integers(n));end=min(n,i+int(rng.integers(1,8)))
                off.setdefault(k,[]).append((i,end));actual[k,i:end]=False
            _,a,b=customer(live,sw,off,nc)
            np.testing.assert_allclose(a,(~actual).mean((0,2)),atol=1e-14)
            prior=np.column_stack([np.ones(nc,bool),actual[:,:-1,-1]])
            np.testing.assert_equal(b,(prior&~actual[:,:,0]).mean(0))
    def test_07_shared_trench(self):
        # Amplified failure frequency isolates beta logic without consuming live seeds.
        samples=[]
        for beta in [0,.05,.1]:
            a,b=dual(450000,.15,8,beta,lambda j:np.random.default_rng([801,j]))
            self.assertLess(abs((~a).mean()-.15),.006)
            self.assertLess(abs((~b).mean()-.15),.006)
            observed=(~a&~b).mean();fc=beta*.15
            self.assertLess(abs(observed-(fc+(.15-fc)**2/(1-fc))),.003)
            samples.append(observed)
        self.assertTrue(samples[0]<samples[1]<samples[2])
    def test_08_holdout_lock(self):
        guard_split(False,range(2014,2020),91001,97001)
        for years,p,g in [(range(2020,2024),91001,97001),(range(2014,2020),94001,97001),(range(2014,2020),91001,96001)]:
            with self.assertRaises(ValueError):guard_split(False,years,p,g)
        self.assertEqual([P[k] for k in ('production_search','G19','G20','promotion')],['NO-GO','HOLD','HOLD','HOLD'])
    def test_09_cost_scaling(self):
        for k,row in plants.items():
            label=k.split('|')[1]
            a,b=(build(row,label,s) for s in [1.,1.03])
            self.assertEqual(b['skids'],a['skids'])
            for field in ['MW_each','bus_MW_each','LFP_usable_MWh','pv_MW','engine_MW','long_usable_MWh']:
                self.assertAlmostEqual(b[field],a[field]*1.03)
            for w in a['cash']:
                self.assertEqual(a['cash'][w]['annual'],cost_w8.bill(row['g'],int(w)/100,mount=engine.ARMS[label][0])[0])
                self.assertGreater(b['cash'][w]['annual'],a['cash'][w]['annual'])
                self.assertAlmostEqual(b['cash'][w]['installed']['skids'],a['cash'][w]['installed']['skids']*1.03)
    def test_10_gates(self):
        self.assertEqual(gates(True,True,True,15),('PASS_50MW',False))
        self.assertEqual(gates(True,True,True,15.001),('PASS_50MW',True))
        self.assertEqual(gates(False,True,True,20),('CONTROL',False))
        self.assertEqual(gates(True,False,True,0)[0],'FAIL_50MW')
        q=np.ones((4,204,10,4))
        self.assertTrue(reliable(q,.999)['ok'])
        q[0,:100,1,0]=.989
        self.assertGreater(q[0,:,1].mean(),.99)
        self.assertFalse(reliable(q,.99)['ok'])
    def test_11_fixture_energy_and_identity(self):
        e=0.;w=0.;nt=0;seen=set()
        for site,d in fixtures():
            for key,p in plants.items():
                if not key.startswith(site+'|'):continue
                seen.add(p['id']);g=p['g'];mount=engine.ARMS[key.split('|')[1]][0]
                cases=routes(site=='pecos_texas')
                for v in range(4):
                    m=d['m'][0].copy()
                    if v%2:m[:,0]=m[:,1]
                    x=d[mount][v//2]
                    tr=trace(g,x,m,d['lon'],d['g'])
                    baseline,z=engine.probe(g,x,m)
                    np.testing.assert_array_equal(tr['t'],baseline)
                    np.testing.assert_equal(tr['export'],50-baseline[:,0])
                    self.assertEqual(tr['var'],z[5]*4+z[7]*30)
                    for factor in [1.,max(case['solution']['scale'] for case in cases)]:
                        e=max(e,independent_balance(g,x,m,tr,factor));nt+=len(x)
                    net=cases[0]['net'];n=len(x);zones,anchor=masks(net,97001,d['ix'],n,0)
                    result=simulate(net,tr,(zones,anchor),1.,d['l'])
                    # control scalar price-independent end-to-end check at coincident full demand
                    yy=replay(net,50/net['z'],P)[0]*net['z']
                    self.assertLess(yy,50)
                    w=max(w,abs(result[7].sum()-tr['export'].sum()))
                    self.assertEqual(max(result[1]),0)
        self.assertEqual(seen,set(P['cohort'].values()))
        self.assertLess(e,1e-11);self.assertLess(w,1e-6)
        print('Independent peak chronological residual MWh',e,'over',nt,'hour checks. Control aggregate error',w)
    def test_12_beta_count_and_pair_control(self):
        self.assertEqual(len(routes(True)),21);self.assertEqual(len(routes(False)),4)
        mask=masks(design('D4-33',5,True),97002,3,8760,.10)
        other=masks(design('D4-33',5,True),97002,3,8760,.10)
        for a,b in zip(mask[0][0][:3],other[0][0][:3]):np.testing.assert_equal(a,b)
        self.assertEqual(P['seeds'],[96001,96204])
    def test_13_firm_only(self):
        key=next(iter(plants));case=routes(True)[0]
        raw=np.ones((2,4,5,10,4))
        raw[:,:,:,6:8,:]=420000;raw[:,:,:,8:,:]=18000
        r=report(key,plants[key],case,raw,np.zeros((4,5)),False)
        q=r['arms'][1]['economics'][0]
        self.assertEqual(q['service_gate'],'PASS_50MW')
        self.assertAlmostEqual(q['total_delta_W8'],q['worst_firm_USD_MWh']-q['reference_W8'])
        self.assertLess(q['blended_50'][0]['plug_USD_MWh'],q['worst_firm_USD_MWh'])
        raw[:,:,:,1,:]=.97
        r=report(key,plants[key],case,raw,np.zeros((4,5)),False)
        self.assertEqual(r['arms'][1]['economics'][0]['service_gate'],'FAIL_50MW')
    def test_14_no_free_contingency(self):
        n=24;high=np.ones(n,bool);down=~high
        tr=dict(export=np.full(n,50.),mid=np.zeros(n),spare=np.zeros(n))
        for c in routes(True)+routes(False):
            net=c['net']
            if not net['dual']:continue
            states=[(high,down,down,{}) for j in range(net['z'])]
            healthy=simulate(net,tr,(states,high),c['solution']['scale'],np.array([n]))
            self.assertEqual(healthy[1,0],1.)
            states[0]=(down,high,down,{})
            affected=simulate(net,tr,(states,high),c['solution']['scale'],np.array([n]))
            self.assertEqual(affected[1,0],0.)
            self.assertEqual(affected[2,0],1.)
            self.assertAlmostEqual(affected[6,0]/n,c['bounds'][1]['N1_MW'])
            self.assertLess(affected[0,0],1)
    def test_15_d0_pairs(self):
        from experiment import pair_baselines
        key=next(iter(plants))
        cases=routes(True)[:7]
        dummy=np.ones((2,4,3,10,4));dummy[:,:,:,6:8,:]=410000
        rows=pair_baselines(cases,[report(key,plants[key],c,dummy,np.zeros((4,3)),False) for c in cases])
        for r in rows:
            self.assertEqual(r['reference'],rows[0]['route'])
            for j,arm in enumerate(r['arms']):
                for i,price in enumerate(arm['economics']):
                    ref=rows[0]['arms'][j]['economics'][i]['firm_only'][0]
                    self.assertAlmostEqual(price['D0_minus_route_by_group']['firm_only'][0],
                        ref['plug_USD_MWh']-price['firm_only'][0]['plug_USD_MWh'])
    def test_16_control_identity(self):
        # Every sampled hour at unit scale must reproduce the Phase 2 network functions.
        import network
        for net in (design('D0',25),design('D1',5),design('D4-69',5,True)):
            n=8760;z=net['z'];x=np.random.default_rng(519).uniform(21,50,n)
            state=masks(net,97003,0,n,0)
            a,b=network.service(net,x)
            p=np.zeros(n)
            for two,one,transfer,events in state[0]:
                w=np.ones(n)
                for intervals in events.values():
                    drop=np.zeros(n,bool)
                    for i,j in intervals:drop[i:j]=True
                    w-=drop/100
                p+=(a*two+b*one*(1-transfer/12))*w
            test=simulate(net,dict(export=x,mid=x*0,spare=x*0),state,1.,np.array([n]))
            self.assertAlmostEqual(test[6,0],p.sum(),places=8)
            self.assertAlmostEqual(test[1,0],0.)

def fixtures():
    """Synthetic dispatch fixtures exercise all four real genomes without external files."""
    for i,site in enumerate(sorted({key.split('|')[0] for key in plants})):
        n=24*14
        h=np.arange(n)
        sun=np.maximum(0.,np.sin((h%24-6)*np.pi/12))
        breeze=.2+.18*np.cos(h*.22)
        x=np.column_stack((sun,breeze,np.ones(n),sun*.8,sun*.9,sun,sun*.7,breeze*1.25))
        hot=x.copy()
        hot[:,2]=.90
        mask=np.tile(np.array([4095,4095,15,65535,3],np.uint16),(n,1))
        mask[50:66,1]=3
        mask[170:180,4]=1
        yield site,dict(m=[mask],sat=[x,hot],fixed=[x,hot],ix=i,lon=0,g=sun,l=np.array([n]))

if __name__ == '__main__':
    unittest.main(verbosity=2)
