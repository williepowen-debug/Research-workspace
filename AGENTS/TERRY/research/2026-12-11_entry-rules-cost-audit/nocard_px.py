import sys, re, csv, yfinance as yf, pandas as pd
src=sys.argv[1]; out=sys.argv[2]
rows=[l.rstrip('\n').split('\t') for l in open(src) if l.strip()]
h=rows[0]; rows=[dict(zip(h,r)) for r in rows[1:] if r and r[0]!='verdict_date']
skip={'NONE','NA','ETF','CDS','HY','OAS','FL','PE','IG','BDC','AI','US','UST','LNG','TTF','KXFED','CME'}
def tick(s):
    for t in re.findall(r'\b[A-Z]{2,5}\b', s or ''):
        if t not in skip: return t
    return None
for r in rows: r['_t']=tick(r.get('instrument',''))
ts=sorted({r['_t'] for r in rows if r['_t'] and r.get('direction') in ('BEARISH','BULLISH')})
d=yf.download(ts, start='2026-08-25', end='2026-12-11', auto_adjust=False, progress=False)['Close']
d.index=d.index.strftime('%Y-%m-%d')
def close(t,dt):
    if t not in d.columns: return None,None
    s=d[t].dropna(); s=s[s.index<=dt]
    if s.empty: return None,None
    return s.index[-1], float(s.iloc[-1])
res=[]
for r in rows:
    if r.get('direction') not in ('BEARISH','BULLISH'): continue
    t=r['_t']; dt=r['verdict_date'][:10]
    a=close(t,dt) if t else (None,None); b=close(t,'2026-12-10') if t else (None,None)
    if a[1] and b[1] and a[0]<'2026-12-10':
        mv=(b[1]/a[1]-1)*100
        sgn = -1 if r['direction']=='BEARISH' else 1
        dirmv=sgn*mv
        v='COST' if dirmv>2 else ('SAVED' if dirmv<-2 else 'FLAT')
    else: mv=None; v='NO-PRICE' if not (a[1] and b[1]) else 'TOO-RECENT'
    res.append([dt,r['idea_id_or_short_name'],r['instrument'],t or '',r['direction'],r['verdict'],r['blocking_class'],f"{a[1]:.2f} ({a[0]})" if a[1] else '',f"{b[1]:.2f}" if b[1] else '',f"{mv:+.1f}%" if mv is not None else '',v,r.get('source_file_line','')])
with open(out,'w') as f:
    w=csv.writer(f,delimiter='\t'); w.writerow(['verdict_date','idea','instrument','ticker','direction','verdict','blocking_class','underlying_close_on_verdict_date','close_12_10','move','waiting_in_direction_terms','source'])
    w.writerows(res)
import collections
c=collections.Counter((x[5].split()[0] if x[5] else '',x[10]) for x in res)
print(len(res),'directional rows'); print(collections.Counter(x[10] for x in res))
print(collections.Counter((x[6],x[10]) for x in res if 'NO CARD' in x[5]).most_common(40))
