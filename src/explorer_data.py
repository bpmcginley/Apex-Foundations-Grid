"""Generate the two explorer payloads from public CSVs. Default is read-only verification."""
from pathlib import Path
import csv, json, sys
H = Path(__file__).resolve().parents[1]
def records(name):
    with (H/'data/phase2b'/name).open(newline='',encoding='utf-8') as f:
        yield from csv.DictReader(f)

def identity(row):
    return dict(site=row['site'],id=int(row['id']),design=row['design'],km=float(row['km']),
                beta=float(row['beta']),arm=row['arm'])

def generate():
    routes={tuple(identity(r).values()):r for r in records('ROUTES.csv')}
    assert len(routes)==66
    for c in records('COSTS.csv'):
        r=routes[tuple(identity(c).values())]
        assert r['decision']==c['decision'] and c['kill'] in ('True','False')
        yield dict(**identity(c), wacc=int(c['wacc_pct']),grid=c['grid_case'],
           firm=float(c['firm_only']),b25=float(c['blended_25']),b50=float(c['blended_50']),
           w8=float(c['W8']),pen=float(c['penalty']),d0_sav=float(c['D0_min_saving']),
           dec=c['decision'],kill=c['kill']=='True',exp_mw=float(r['export_MW']),n1_mw=float(r['N1_MW']),
           E=100*float(r['E']),H=100*float(r['H_full']),avail=100*float(r['customer_availability']),
           saidi=float(r['SAIDI_min']),saifi=float(r['SAIFI']),share=100*float(r['seed_year_share']),
           lb95=100*float(r['lower95']),target=100*float(r['target']),energized=100*float(r['H_energized']))

def check(update=False):
    data=list(generate())
    assert len(data)==528 and len({tuple(r.values())[:8] for r in data})==528
    indexes={tuple(r.values())[:8]:r for r in data}
    for r in data:
        assert indexes[(r['site'],r['id'],r['design'],r['km'],r['beta'],'control',r['wacc'],r['grid'])]['H']==0
    payload=json.dumps(data,separators=(',',':'),allow_nan=False)
    assert '<' not in payload
    page=H/'docs/index.html'
    file=H/'docs/phase2b_data.json'
    start,tail=page.read_text(encoding='utf8').split('const DATA = ')
    original,end=tail.split(';\n',1)
    if update:
        page.write_text(start+'const DATA = '+payload+';\n'+end,encoding='utf8')
        file.write_text(payload+'\n',encoding='utf8')
    else:
        assert original == payload == file.read_text(encoding='utf8').strip()
        print('PASS | 528 unique explorer records match both published payloads')
if __name__=='__main__':
    check(sys.argv[1:]==['--update'])
