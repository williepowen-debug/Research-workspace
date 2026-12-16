"""Dense monthly csv for the repo (aggregates only). usage: python3 -I make_csv.py <monthly.csv> <txtdir> [<txtdir>...] --out <file.csv>"""
import csv, sys, os, collections
a = sys.argv[1:]; out = a[a.index('--out') + 1]; src = a[0]; dirs = a[1:a.index('--out')]
C = collections.Counter(); combos = set()
for r in csv.DictReader(open(src)):
    k = (r['series'], r['developer'], r['stage'], r['kind']); C[(r['month'],) + k] += int(r['count_distinct_units']); combos.add(k)
iss = collections.defaultdict(list)
for d in dirs:
    for fn in os.listdir(d):
        if fn.startswith('l') and fn.endswith('.txt') and os.path.getsize(os.path.join(d, fn)) > 50000: iss[f"20{fn[5:7]}-{fn[1:3]}"].append(f"20{fn[5:7]}-{fn[1:3]}-{fn[3:5]}")
months = [f"{y}-{m:02d}" for y in range(2022, 2027) for m in range(1, 13)]
with open(out, 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['month', 'issues_read', 'series', 'developer', 'stage', 'kind', 'count', 'unit', 'note'])
    for m in months:
        n = len(iss[m])
        for k in sorted(combos):
            unit = 'court notice (case number + counts + stage)' if k[0] == 'COURT' else 'contract (trustee file number, or one Exhibit A OBLIGOR row of a bundled notice)'
            note = ''
            if m == '2022-01': note = 'first month read: includes notices first printed in December 2021'
            if m == '2026-12': note = 'partial: issues of 4 and 11 December only'
            w.writerow([m, n, *k, C[(m,) + k], unit, note])
print(len(months), 'months x', len(combos), 'series')
for m in months:
    if len(iss[m]) not in (4, 5): print('issues in', m, len(iss[m]))
