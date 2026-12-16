import json, collections, sys, datetime as dt, csv
r = json.load(open(sys.argv[1]))
ok = lambda x: any(k in x['resort'] for k in ['Disney', 'Copper Creek', 'Bay Lake', 'Villas at']) or x['resort'] == ''
seen = {}
for x in sorted(r, key=lambda x: (x['issue'][4:6], x['issue'][0:4])):
    if not ok(x) or x['stage'] == 'UNKNOWN' or not x['file_no']: continue
    key = (x['file_no'], x['stage'], x['kind'])
    if key in seen: continue
    seen[key] = x
rows = list(seen.values())
def ym(issue): return f"20{issue[4:6]}-{issue[0:2]}"
agg = collections.defaultdict(collections.Counter)
for x in rows:
    m = ym(x['issue'])
    riv = 'Riviera' in x['resort']
    agg[m][x['stage'] + '|' + x['kind']] += 1
    if riv: agg[m]['RIV|' + x['stage'] + '|' + x['kind']] += 1
cols = ['DEFAULT_NOTICE|MORTGAGE', 'DEFAULT_NOTICE|DUES_LIEN', 'SALE_NOTICE|MORTGAGE', 'SALE_NOTICE|DUES_LIEN',
        'RIV|DEFAULT_NOTICE|MORTGAGE', 'RIV|DEFAULT_NOTICE|DUES_LIEN', 'RIV|SALE_NOTICE|MORTGAGE', 'RIV|SALE_NOTICE|DUES_LIEN']
w = csv.writer(sys.stdout); w.writerow(['month'] + cols)
for m in sorted(agg): w.writerow([m] + [agg[m][c] for c in cols])
json.dump(rows, open(sys.argv[2], 'w'), indent=0)
print('unique notices', len(rows), file=sys.stderr)
