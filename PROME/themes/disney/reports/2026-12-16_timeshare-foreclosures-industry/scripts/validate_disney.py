"""Compare this build's Disney trustee counts with the Disney report's csv, month by month.
usage: python3 -I validate_disney.py <monthly.csv> <dvc_foreclosure_monthly_series.csv>"""
import csv, sys, collections
C = collections.Counter()
for r in csv.DictReader(open(sys.argv[1])):
    if r['series'] == 'TRUSTEE' and r['developer'] == 'DISNEY': C[(r['month'], r['stage'], r['kind'])] += int(r['count_distinct_units'])
cols = [('lg_all_resorts_default_notices_mortgage', 'DEFAULT_NOTICE', 'MORTGAGE'), ('lg_all_resorts_default_notices_dues', 'DEFAULT_NOTICE', 'DUES_LIEN'),
        ('lg_all_resorts_sale_notices_mortgage', 'SALE_NOTICE', 'MORTGAGE'), ('lg_all_resorts_sale_notices_dues', 'SALE_NOTICE', 'DUES_LIEN')]
n = same = 0; diffs = []
for r in csv.DictReader(open(sys.argv[2], encoding='utf-8-sig')):
    if not r['lg_all_resorts_default_notices_mortgage']: continue
    for col, st, k in cols:
        n += 1; a = int(r[col]); b = C[(r['month'], st, k)]
        if a == b: same += 1
        else: diffs.append((r['month'], col, 'report', a, 'this build', b))
print(f'cells compared {n}, identical {same}')
for d in diffs: print(d)
