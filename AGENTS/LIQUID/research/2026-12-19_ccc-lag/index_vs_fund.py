"""Stale-mark test: ICE index total return (FRED) against the market-traded tier fund's total return (vendor close + distributions), same dates.
If index marks lag, the fund falls more than the index in the selloff. Compared with each pair's own history of 10-session differences."""
import os,sys; os.environ['MKTDATA_REEXEC']='1'; sys.path.insert(0,'FORGE/tools/market-data')
import fetch,numpy as np,yfinance as yf,warnings; warnings.filterwarnings('ignore')
P={'CCC':('BAMLHYH0A3CMTRIV','XCCC'),'B':('BAMLHYH0A2BYTRIV','XB'),'BB':('BAMLHYH0A1BBTRIV','XBB'),'HY':('BAMLHYH0A0HYM2TRIV','SPHY')}
h=yf.download([v[1] for v in P.values()],start='2023-12-01',end='2026-12-19',auto_adjust=False,actions=True,progress=False)
for k,(s,t) in P.items():
    r=fetch.fred_fetch(s,780); o=r if isinstance(r,list) else r.get('observations') or r.get('data')
    if not o: print('\n',k,s,'NO DATA:',str(r)[:200]); continue
    I={x['date']:float(x['value']) for x in o if x.get('value') not in (None,'.')}
    c=h['Close'][t]; v=h['Dividends'][t].fillna(0); ret=((c+v)/c.shift(1)).fillna(1).cumprod(); F={i.strftime('%Y-%m-%d'):float(x) for i,x in ret.items()}
    if not I: print('\n',k,s,'EMPTY:',str(r)[:200]); continue
    d=sorted(set(I)&set(F)); i=np.array([I[x] for x in d]); f=np.array([F[x] for x in d]); ix={x:n for n,x in enumerate(d)}
    print(f'\n{k} {s} vs {t}: {len(d)} dates {d[0]}..{d[-1]}')
    for a,b in (('2026-11-27','2026-12-02'),('2026-12-02','2026-12-15'),('2026-12-03','2026-12-17'),('2026-12-15','2026-12-17'),('2026-11-27','2026-12-17')):
        if a not in ix or b not in ix: print('missing',a,b); continue
        n=ix[b]-ix[a]; g=(f[ix[b]]/f[ix[a]]-i[ix[b]]/i[ix[a]])*100; e=ix['2026-11-27'] if '2026-11-27' in ix else len(d)
        H=(f[n:e]/f[:e-n]-i[n:e]/i[:e-n])*100
        print(f'  {a[5:]}->{b[5:]} index {(i[ix[b]]/i[ix[a]]-1)*100:+.2f}% fund {(f[ix[b]]/f[ix[a]]-1)*100:+.2f}% fund minus index {g:+.2f} | history sd {H.std():.2f}, mean {H.mean():+.2f}, share at or below {(H<=g).mean()*100:.0f}%')
    print('  daily from 11/27 (index, fund, cum gap):',' '.join('%s %+.2f %+.2f %+.2f |'%(d[n][5:],(i[n]/i[n-1]-1)*100,(f[n]/f[n-1]-1)*100,(f[n]/f[ix['2026-11-27']]-i[n]/i[ix['2026-11-27']])*100) for n in range(ix['2026-11-27']+1,len(d))))
    n=8; e=ix['2026-11-27']; H=(f[n:e]/f[:e-n]-i[n:e]/i[:e-n])*100; nx=[H[q+n] for q in range(len(H)-n) if H[q]<=np.percentile(H,10)]
    print('  after the worst-tenth 8-session gaps, mean next 8-session gap %+.2f (n %d, overlapping)'%(np.mean(nx),len(nx)))
