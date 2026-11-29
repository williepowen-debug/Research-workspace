#!/usr/bin/env python3
"""2026-11-29 fix-now refresh of two 10/26 baselines (imports, intermediate PPI).
Same row format as research/2026-10-26_buildout/build_baselines.py; fresh pulls saved
under sources/; every value that differs from the 10/26 vintage is recorded in REVISIONS.tsv."""
import csv, json, re, urllib.request, hashlib, datetime, pathlib
HERE = pathlib.Path(__file__).resolve().parent
DESK = HERE.parents[1]
SRC = HERE / 'sources'
DATE = '2026-11-29'
AMS = json.load(open(DESK/'research/2026-10-26_buildout/manifest_trade.json'))['url']
def get(url, name):
    with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'}), timeout=60) as r:
        code=r.status; b=r.read()
    (SRC/name).write_bytes(b)
    idx.append([f'sources/{name}', len(b), hashlib.sha256(b).hexdigest(), url, code, datetime.datetime.now().astimezone().isoformat(timespec='seconds')])
    return json.loads(b)
def read_old(rel, keys):
    lines=[l for l in open(DESK/rel) if not l.startswith('#')]
    return {tuple(r[k] for k in keys): r for r in csv.DictReader(lines, delimiter='\t')}
def write(rel, rows):
    with open(DESK/rel,'w') as f:
        f.write(f'# Last real data refresh: {DATE}\n')
        f.write('# Maintenance: DATA_ROUTES.md; source observation dates are row-specific. Refreshed 2026-11-29 by research/2026-11-29_refresh/refresh_baselines.py; values revised from the 2026-10-26 vintage are listed in research/2026-11-29_refresh/REVISIONS.tsv.\n')
        w=csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    print(rel, len(rows), 'rows')
idx=[]; rev=[]
# imports
trade=get(AMS,'ams_imports_2025_2026.json'); assert len(trade)<10000
old=read_old('data/US_FERTILIZER_IMPORTS.tsv',['month','hs','nutrient'])
rows=[dict(month=r['date'][:7], hs=r['hs'], product=r['tfi_name'], nutrient=r['nutrient'],
     value=r['nutrient_short_tons'], unit='nutrient-equivalent short tons (AMS/TFI convention)',
     direction='Import', trade_type='Consumption', geography='United States; all countries and customs districts',
     state='MEASURED', source='research/2026-11-29_refresh/sources/ams_imports_2025_2026.json',
     note='Converted by AMS/TFI; not product weight. Preserve separate N/P components; phosphorus elemental-versus-oxide convention not independently verified.') for r in trade]
assert len({(r['month'],r['hs'],r['nutrient']) for r in rows})==len(rows)
new={(r['month'],r['hs'],r['nutrient']):r for r in rows}
for k,r in old.items():
    if k not in new: rev.append(['US_FERTILIZER_IMPORTS', '|'.join(k), r['value'], 'ABSENT in 11/29 pull'])
    elif abs(float(new[k]['value'])-float(r['value']))>0.0005: rev.append(['US_FERTILIZER_IMPORTS','|'.join(k),r['value'],new[k]['value']])
write('data/US_FERTILIZER_IMPORTS.tsv', rows)
# PPI
old=read_old('data/INTERMEDIATE_PRICES.tsv',['month','series'])
rows=[]
for series,label in [('WPU01','Farm products'),('WPU02','Processed foods and feeds'),('WPU0651','Mixed fertilizers')]:
    j=get(f'https://api.bls.gov/publicAPI/v1/timeseries/data/{series}', f'bls_{series}.json')
    assert j['status']=='REQUEST_SUCCEEDED' and j['Results']['series'][0]['seriesID']==series
    for r in j['Results']['series'][0]['data']:
        if not re.fullmatch('M(0[1-9]|1[0-2])',r['period']): continue
        rows.append(dict(month=r['year']+'-'+r['period'][1:], series=series, measure=label, value=r['value'],
             unit='index 1982=100; not seasonally adjusted', state='MEASURED',
             preliminary='yes' if any(f.get('code')=='P' for f in r['footnotes']) else 'no',
             source=f'research/2026-11-29_refresh/sources/bls_{series}.json',
             note='Producer-price indexes; compare changes within series, not raw index levels across series; no fertilizer causation identified.'))
assert len({(r['month'],r['series']) for r in rows})==len(rows)
new={(r['month'],r['series']):r for r in rows}
for k,r in old.items():
    if k not in new: rev.append(['INTERMEDIATE_PRICES','|'.join(k),r['value'],'ABSENT in 11/29 pull (outside the v1 API window)'])
    elif new[k]['value']!=r['value']: rev.append(['INTERMEDIATE_PRICES','|'.join(k),r['value'],new[k]['value']])
# keep months the v1 window no longer returns, verbatim from the 10/26 vintage
for k,r in old.items():
    if k not in new: rows.append(r)
rows.sort(key=lambda r:r['month'], reverse=True); rows.sort(key=lambda r:r['series'])  # original order: series, month descending
write('data/INTERMEDIATE_PRICES.tsv', rows)
with open(HERE/'REVISIONS.tsv','w') as f:
    f.write('# 2026-11-29: values in the 11/29 pull that differ from the 2026-10-26 vintage (old kept here; data/ carries the new)\nfile\tkey\tvalue_2026-10-26\tvalue_2026-11-29\n')
    for r in rev: f.write('\t'.join(map(str,r))+'\n')
with open(HERE/'SOURCE_INDEX.tsv','w') as f:
    f.write('file\tbytes\tsha256\turl\thttp\tfetched\n')
    for r in idx: f.write('\t'.join(map(str,r))+'\n')
print('revisions', len(rev))
