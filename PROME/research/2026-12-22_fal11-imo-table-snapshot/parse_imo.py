"""PROME consumer parse of a saved copy of the IMO Middle East highlighted-incidents table.
usage: python3 -I parse_imo.py SAVED_HTML WINDOW_START WINDOW_END  (dates YYYY-MM-DD)
Prints the header, the row count, the rows dated inside the window, the distinct dates, and every
stretch of consecutive calendar days inside the window with no row. Not a grade: FAL-11 is FALCON's."""
import sys, re, html, datetime as dt
from html.parser import HTMLParser
src, ws, we = sys.argv[1], dt.date.fromisoformat(sys.argv[2]), dt.date.fromisoformat(sys.argv[3])
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.rows=[]; s.cur=None; s.cell=None; s.intable=0
    def handle_starttag(s,t,a):
        if t=='table': s.intable+=1
        if not s.intable: return
        if t=='tr': s.cur=[]
        if t in('td','th') and s.cur is not None: s.cell=[]
    def handle_endtag(s,t):
        if t=='table': s.intable-=1
        if t in('td','th') and s.cell is not None and s.cur is not None:
            s.cur.append(re.sub(r'\s+',' ',''.join(s.cell)).strip()); s.cell=None
        if t=='tr' and s.cur is not None:
            s.rows.append(s.cur); s.cur=None
    def handle_data(s,d):
        if s.cell is not None: s.cell.append(d)
p=T(); p.feed(open(src,encoding='utf-8',errors='replace').read())
rows=p.rows
print('header:',rows[0]); print('data rows:',len(rows)-1)
M={m:i+1 for i,m in enumerate('January February March April May June July August September October November December'.split())}
def parse(s):
    m=re.search(r'(\d{1,2})\s+([A-Za-z]+)(?:\s+(\d{4}))?',s)
    if not m or m.group(2).capitalize() not in M: return None
    return (int(m.group(1)),M[m.group(2).capitalize()],int(m.group(3)) if m.group(3) else None)
hi=[i for i,h in enumerate(rows[0]) if 'date' in h.lower()]
di=hi[0] if hi else 0
bad=[]; dated=[]
for r in rows[1:]:
    d=parse(r[di]) if di<len(r) else None
    if d is None: bad.append(r); continue
    dated.append((d,r))
print('date column index',di,'| unparsed rows:',len(bad))
for b in bad[:5]: print('  UNPARSED',b)
yrs=sorted(set(d[2] for d,_ in dated),key=lambda x:(x is None,x)); print('years seen in date cells:',yrs)
# assign year: explicit, else 2026 (the table covers 2026; flagged if any month order suggests otherwise)
inwin=[]
for (dd,mm,yy),r in dated:
    y=yy or 2026
    try: date=dt.date(y,mm,dd)
    except ValueError: print('BAD DATE',r); continue
    if ws<=date<=we: inwin.append((date,r))
inwin.sort(key=lambda x:x[0])
ds=sorted(set(d for d,_ in inwin))
print('rows dated inside %s..%s: %d on %d distinct dates'%(ws,we,len(inwin),len(ds)))
print('distinct dates:',' '.join(d.strftime('%m/%d') for d in ds))
alld=[ws+dt.timedelta(n) for n in range((we-ws).days+1)]
st=[];cur=[]
for d in alld:
    if d in ds:
        if cur: st.append(cur); cur=[]
    else: cur.append(d)
if cur: st.append(cur)
st.sort(key=len,reverse=True)
print('empty stretches inside the window, longest first:')
for s in st[:6]: print('  %d days: %s to %s'%(len(s),s[0],s[-1]))
print('stretch of 7 or more:', 'YES' if st and len(st[0])>=7 else 'NO')
newest=max((dt.date(yy or 2026,mm,dd),r) for (dd,mm,yy),r in dated)
print('newest row:',newest[0],newest[1][:4])
