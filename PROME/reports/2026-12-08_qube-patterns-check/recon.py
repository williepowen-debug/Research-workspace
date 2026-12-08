import yfinance as yf, numpy as np, math
q=yf.Ticker('QQQ').history(start='2026-09-25',end='2026-12-08',auto_adjust=False)
q['pc']=q.Close.shift(); w=q.loc['2026-10-07':'2026-12-07'].copy()
w['on']=np.log(w.Open/w.pc); w['rs']=np.log(w.Close/w.Open)
print('sessions',len(w),w.index[0].date(),w.index[-1].date())
print('daily bars, ALL sessions, log sums: overnight %.1f%%  session %.1f%%  total %.1f%%  (simple total %.1f%%)'%(w.on.sum()*100,w.rs.sum()*100,(w.on.sum()+w.rs.sum())*100,(w.Close.iloc[-1]/w.pc.iloc[0]-1)*100))
print('simple sums: overnight %.1f%%  session %.1f%%'%(((w.Open/w.pc-1)*100).sum(),((w.Close/w.Open-1)*100).sum()))
for d in ['2026-11-25','2026-11-27','2026-11-30']:
    if d in w.index.strftime('%Y-%m-%d'):
        r=w.loc[d]; print(d,'overnight %.2f%% session %.2f%%'%((r.Open/r.pc-1)*100,(r.Close/r.Open-1)*100))
print('dividends in window:', q.loc['2026-10-07':'2026-12-07'].Dividends[q.Dividends>0].to_dict() if 'Dividends' in q else 'n/a')
# arcsine baseline from QUBE's own per-30-minute median |move| (output_2m.txt, last 42 sessions)
v=[0.29,0.29,0.27,0.27,0.16,0.16,0.13,0.13,0.11,0.11,0.12,0.14,0.12]
s=[x*x for x in v]; tot=sum(s)
for lab,k in [('first 30 min',1),('to 11:30',4)]:
    share=sum(s[:k])/tot; print(lab,'variance share %.0f%%, chance that the day high (or low) falls there %.0f%%'%(share*100, 2/math.pi*math.asin(math.sqrt(share))*100))
# simulation for "either extreme in first 30 min" under a driftless walk with that volatility shape
rng=np.random.default_rng(7); n=200000
steps=np.concatenate([rng.normal(0,x/math.sqrt(6),(n,6)) for x in v],axis=1)  # 78 five-minute steps
p=np.concatenate([np.zeros((n,1)),np.cumsum(steps,axis=1)],axis=1)
hi=p.argmax(1); lo=p.argmin(1)
print('simulated: high in first 30 min %.0f%%, low %.0f%%, either %.0f%%; high before 11:30 %.0f%%'%((hi<=6).mean()*100,(lo<=6).mean()*100,((hi<=6)|(lo<=6)).mean()*100,(hi<=24).mean()*100))
from math import comb
def tail_ge(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def tail_le(k,n,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(0,k+1))
pe=((hi<=6)|(lo<=6)).mean(); pl=(lo<=6).mean()
print('chance of 30+ of 41 days with either extreme early: %.3f; of 18+ of 41 lows early: %.3f'%(tail_ge(30,41,pe),tail_ge(18,41,pl)))
print('gap fills: 4 or fewer of 16 at 51%%: %.3f; at 37%%: %.3f | 6 or fewer of 22 at 54%%: %.3f; at 39%%: %.3f'%(tail_le(4,16,.51),tail_le(4,16,.37),tail_le(6,22,.54),tail_le(6,22,.39)))
