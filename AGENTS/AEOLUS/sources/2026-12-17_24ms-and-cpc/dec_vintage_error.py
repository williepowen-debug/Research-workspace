import re,csv,glob
from datetime import date
d={}
for r in csv.reader(open('mead.csv')):
    try:d[date.fromisoformat(r[0][:10])]=float(r[1])
    except: pass
import calendar
M={m:i for i,m in enumerate(calendar.month_abbr) if m}
for f in sorted(glob.glob('DEC*.txt')):
    y=2000+int(f[3:5]); t=open(f).read()
    best={}
    for pg in t.split('\f'):
        if 'Hoover Dam' not in pg or 'SNWP' not in pg: continue
        for l in pg.splitlines():
            m=re.match(r'\s*\*?\s*([A-Z][a-z]{2})\s+(20\d\d)\s+(.*)',l)
            if not m: continue
            el=[float(x.replace(',','')) for x in re.findall(r'[\d,]+\.\d\d\b',m[3]) ]
            el=[x for x in el if 950<x<1230]
            if el: best[(int(m[2]),M[m[1]])]=el[-1]
    out=[]
    for (yy,mm) in ((y,12),(y+1,3),(y+1,4),(y+1,6),(y+1,7)):
        e=date(yy,mm,calendar.monthrange(yy,mm)[1]); p=best.get((yy,mm)); a=d.get(e)
        out.append(f'{yy}-{mm:02d} p{p} a{a} e{(a-p) if p and a else float("nan"):+.2f}')
    print(y,len(best),' | '.join(out))
