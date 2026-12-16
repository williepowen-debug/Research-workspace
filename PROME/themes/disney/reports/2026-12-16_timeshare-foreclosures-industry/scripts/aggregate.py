"""Deduplicate notice-units and aggregate by month.
usage: python3 -I aggregate.py <rows.json> [<rows2.json> ...] --out <monthly.csv> [--issues <issue_list.txt>]
Dedup key: (part, developer, stage, kind, key); a unit is counted once, in the month of the first issue it appears in.
Series names: TRUSTEE (parts A, B, B0 together: the Disney report's series, generalised) and COURT (part C).
Judicial units are not split loan/dues (kind = ALL) because Disney's court plaintiff is the same entity for both.
"""
import json, sys, collections, csv
args = sys.argv[1:]; out = args[args.index('--out') + 1]
files = [a for a in args[:args.index('--out')]]
rows = []
for f in files: rows += json.load(open(f))
def ymd(issue): return f"20{issue[4:6]}-{issue[0:2]}-{issue[2:4]}"
rows.sort(key=lambda x: ymd(x['issue']))
seen = {}; raw = collections.Counter(); dups = collections.Counter()
for x in rows:
    if x['stage'] == 'UNKNOWN': continue
    series = 'COURT' if x['part'] == 'C' else 'TRUSTEE'
    kind = 'ALL' if series == 'COURT' else x['kind']
    k = (series, x['dev'], x['stage'], kind, x['key'])
    raw[k[:4]] += 1
    if k in seen: dups[k[:4]] += 1; continue
    seen[k] = ymd(x['issue'])[:7]
agg = collections.Counter()
for k, m in seen.items(): agg[(m,) + k[:4]] += 1
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(['month', 'series', 'developer', 'stage', 'kind', 'count_distinct_units', 'unit', 'source', 'counted_by'])
    for k in sorted(agg):
        unit = 'one court notice (case number + counts + stage)' if k[1] == 'COURT' else 'one contract (trustee file number, or one Exhibit A OBLIGOR row in a bundled notice)'
        w.writerow(list(k) + [agg[k], unit, 'La Gaceta (Tampa) legal advertisements, Orange County, weekly PDF legals2MMDDYY.pdf', 'parse_all.py + aggregate.py'])
print('distinct units', len(seen))
for k in sorted(raw):
    if raw[k] >= 50: print(k, 'raw', raw[k], 'distinct', raw[k] - dups[k], 'ratio %.2f' % (raw[k] / max(1, raw[k] - dups[k])))
