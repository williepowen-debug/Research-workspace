"""Three checks on Dkt 1523 Exhibit A-1. Run: .venv/bin/python -I <this> <Dkt1523.pdf> <Dkt1484.pdf>
Prints counts and dollars only, never a name or VIN."""
import sys, re, collections
from decimal import Decimal as D
import pymupdf
date = re.compile(r'(?:\b|(?<=P116187))(\d{1,2}/\d{1,2}/20\d\d)\b')
money = re.compile(r'\(\s*[\d,]+\.\d\d\)|[\d,]+\.\d\d|(?<=\s)-(?=\s|$)')
def val(s):
    if s == '-': return D(0)
    v = D(re.sub(r'[(),\s]', '', s)); return -v if '(' in s else v
R = []
doc = pymupdf.open(sys.argv[1])
for i in range(19, 121):
    for l in doc[i].get_text(sort=True).split('\n'):
        if not re.match(r'\s*\d{1,4}\s+\S+/\S+/\S+', l): continue
        d = date.search(l); c = [val(x) for x in money.findall(l[d.end():])]
        j = 13 if c[13] + c[14] == c[15] else 12
        m, dd, y = map(int, d.group(1).split('/'))
        v = re.search(r'\b[A-HJ-NPR-Z0-9]{17}\b', l[:d.start()])
        R.append((f'{y}-{m:02d}-{dd:02d}', c[j+2], -c[j+1], c[j+3], sum(c[j+4:]), v.group(0) if v else None, c[0]))
print('rows', len(R), 'VIN read', sum(1 for r in R if r[5]), 'unique', len({r[5] for r in R if r[5]}))
print('CONTROL admin', sum(r[3] for r in R), 'printed 2705805.00 | title', sum(r[4] for r in R), 'printed 557965.96')
f = collections.defaultdict(lambda: [0, D(0), D(0), D(0)])
for r in R:
    b = f[r[0][:7]]; b[0] += 1; b[1] += r[3]; b[2] += r[4]; b[3] += r[2]
print('fees by month sold: vehicles, admin, title, deficiency, total')
for k in sorted(f): print(k, *f[k], sum(f[k][1:]))
print('cumulative net by day sold, September; trustee at 9/30 = 53,783,885.63')
day = collections.Counter()
for r in R: day[r[0]] += r[1]
cum = D(0)
for k in sorted(day):
    cum += day[k]
    if '2026-09-01' <= k <= '2026-10-02': print(k, day[k], cum)
nt = set()
for p in pymupdf.open(sys.argv[2]):
    nt |= {w for w in re.findall(r'\b[A-HJ-NPR-Z0-9]{17}\b', p.get_text()) if re.search(r'\d', w)}
hit = [r for r in R if r[5] in nt]
print('no-title VINs', len(nt), 'of which in the sold report', len(hit), 'net', sum(r[1] for r in hit), collections.Counter(r[0][:7] for r in hit))
nov = [r for r in R if r[0][:7] == '2026-11']; octo = [r for r in R if r[0][:7] == '2026-10']
for n, s in (('Oct', octo), ('Nov', nov)):
    x = sorted(r[6] for r in s); print(n, 'median sale price', x[len(x)//2], 'mean', sum(x)/len(x), 'median net', sorted(r[1] for r in s)[len(s)//2])
