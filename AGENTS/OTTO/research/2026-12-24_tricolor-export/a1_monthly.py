"""Read Dkt 1523 Exhibit A-1 (Holman's VIN-by-VIN sales report) and total it by month sold.

Run:  .venv/bin/python -I <this file> <pdf> [out.tsv]
Read-only on the PDF. Prints no owner name or VIN. Controls: row count, and the three
column totals printed on the report's own last line, must match to the cent or it exits 1.
"""
import sys, re, collections
from decimal import Decimal as D
import pymupdf

PRINTED = dict(n=9705, buy=D('71603872.20'), recv=D('65399841.99'), defi=D('-188442.11'), net=D('65211399.88'))
# On 11 rows the lien-holder text ends in "P116187" and runs straight into the date.
date = re.compile(r'(?:\b|(?<=P116187))(\d{1,2}/\d{1,2}/20\d\d)\b')
money = re.compile(r'\(\s*[\d,]+\.\d\d\)|[\d,]+\.\d\d|(?<=\s)-(?=\s|$)')
def val(s):
    if s == '-': return D(0)
    v = D(re.sub(r'[(),\s]', '', s)); return -v if '(' in s else v

rows, bad = [], []
doc = pymupdf.open(sys.argv[1])
for i in range(19, 121):
    for line in doc[i].get_text(sort=True).split('\n'):
        m = re.match(r'\s*(\d{1,4})\s+\S+/\S+/\S+', line)
        if not m: continue
        d = date.search(line)
        if not d: bad.append((i + 1, m.group(1), 'no date')); continue
        c = [val(x) for x in money.findall(line[d.end():])]
        if len(c) < 16: bad.append((i + 1, m.group(1), f'{len(c)} cells')); continue
        # One blank cell on three rows shifts the last columns left by one: find received + deficiency = net.
        j = 13 if c[13] + c[14] == c[15] else 12
        mm, dd, yy = map(int, d.group(1).split('/'))
        rows.append(dict(row=int(m.group(1)), page=i + 1, day=f'{yy}-{mm:02d}-{dd:02d}', buy=c[0],
                         adv=c[2], recv=c[j], defi=c[j + 1], net=c[j + 2], ok=c[j] + c[j + 1] == c[j + 2]))
print('rows', len(rows), 'unread', len(bad), bad[:20])
ids = [r['row'] for r in rows]
print('row numbers', min(ids), max(ids), 'missing', sorted(set(range(2, 9707)) - set(ids))[:10], 'dupes', len(ids) - len(set(ids)))
tot = {k: sum(r[k] for r in rows) for k in ('buy', 'recv', 'defi', 'net')}
print('sums', tot); print('printed', PRINTED)
print('rows where received + deficiency != net:', [(r['row'], r['page']) for r in rows if not r['ok']][:20])
ok = len(rows) == PRINTED['n'] and all(tot[k] == PRINTED[k] for k in tot)
print('CONTROL', 'PASS' if ok else 'FAIL')
by = collections.defaultdict(lambda: [0, D(0), 0, D(0), D(0), D(0)])
for r in rows:
    b = by[r['day'][:7]]; b[0] += 1; b[1] += r['net']; b[2] += r['defi'] < 0; b[3] += -r['defi']; b[4] += r['buy']; b[5] += -r['adv']
out = ['month_sold\tvehicles\tnet_sale_proceeds\tdeficiency_vehicles\tdeficiency\tgross_sale_price\tadvanced_charges']
for k in sorted(by): out.append('\t'.join(map(str, [k] + by[k])))
print('\n'.join(out))
print('first day', min(r['day'] for r in rows), 'last day', max(r['day'] for r in rows))
if len(sys.argv) > 2: open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
sys.exit(0 if ok else 1)
