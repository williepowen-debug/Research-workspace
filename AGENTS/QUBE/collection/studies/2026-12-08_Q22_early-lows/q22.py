# Q22 as defined in AGENTS/QUBE/collection/QUESTIONS.md (commit 4b054bef4c, before any outcome).
import yfinance as yf, pandas as pd, numpy as np
from scipy.stats import binomtest
h=yf.Ticker('QQQ').history(period='730d',interval='1h'); h.index=h.index.tz_convert('America/New_York')
h=h[(h.index.time>=pd.Timestamp('09:30').time())&(h.index.time<pd.Timestamp('16:00').time())]
h=h[h.index<pd.Timestamp('2026-12-08',tz='America/New_York')]
slots=['09:30','10:30','11:30','12:30','13:30','14:30','15:30']
rows=[]; rets={s:[] for s in slots}
for day,g in h.groupby(h.index.date):
    g=g.sort_index(); lab=[t.strftime('%H:%M') for t in g.index]
    if lab!=slots: continue   # half days and incomplete days dropped
    rows.append(dict(day=pd.Timestamp(day),hi=lab[int(np.argmax(g.High.values))],lo=lab[int(np.argmin(g.Low.values))],up=g.Close.iloc[-1]>g.Open.iloc[0]))
    for s,o,c in zip(lab,g.Open.values,g.Close.values): rets[s].append(c/o-1)
t=pd.DataFrame(rows).set_index('day'); n=len(t)
print(f"days {n}, {t.index[0].date()} to {t.index[-1].date()}")
med={s:np.median(np.abs(rets[s])) for s in slots}
print("median |return| per hourly slot (the 15:30 slot is 30 minutes): "+", ".join(f"{s} {med[s]*100:.2f}%" for s in slots))
# simulation: 5-minute steps; 12 steps per 60-min slot, 6 for 15:30; per-step sd so that the slot's median |move| matches (median |N(0,s)| = 0.6745 s)
steps=[12]*6+[6]; sd=np.concatenate([np.full(k,med[s]/0.6745/np.sqrt(k)) for s,k in zip(slots,steps)])
rng=np.random.default_rng(22); N=200000
x=np.cumsum(rng.standard_normal((N,len(sd)))*sd,axis=1); x=np.concatenate([np.zeros((N,1)),x],axis=1)
first=13  # path points 0..12 lie in the first hour (open through 10:30)
ch_hi=(x.argmax(1)<first).mean(); ch_lo=(x.argmin(1)<first).mean()
def report(x_,name):
    for col,ch in [('lo',ch_lo),('hi',ch_hi)]:
        k=(x_[col]=='09:30').sum(); m=len(x_)
        print(f"   {name} {'LOWS' if col=='lo' else 'HIGHS'} in the first hour: {k}/{m} ({k/m*100:.0f}%) vs chance {ch*100:.0f}% (gap {(k/m-ch)*100:+.1f} pts, one-sided p {binomtest(k,m,ch,alternative='greater').pvalue:.4f})")
print(f"chance (driftless walk, this sample's slot volatility): high in first hour {ch_hi*100:.0f}%, low {ch_lo*100:.0f}%")
report(t,'ALL')
mid=t.index[0]+(t.index[-1]-t.index[0])/2
older,newer=t[t.index<t.index[-1]-pd.Timedelta(days=365)],t[t.index>=t.index[-1]-pd.Timedelta(days=365)]
report(older,'OLDER (before the last 365 days)'); report(newer,'NEWER (last 365 days)')
for col,ch in [('lo',ch_lo),('hi',ch_hi)]:
    k=(t[col]=='09:30').sum(); g=k/n-ch; p=binomtest(k,n,ch,alternative='greater').pvalue
    same=all(((x_[col]=='09:30').mean()-ch)>0 for x_ in [older,newer]) if g>0 else all(((x_[col]=='09:30').mean()-ch)<0 for x_ in [older,newer])
    lab='ABOVE CHANCE' if (g>=0.10 and p<=0.01 and same) else 'CHANCE'
    print(f"READING {'LOWS' if col=='lo' else 'HIGHS'}: {lab}")
print("descriptive: down days (close < open) low in first hour "+f"{(t[~t.up].lo=='09:30').mean()*100:.0f}% of {(~t.up).sum()}; up days {(t[t.up].lo=='09:30').mean()*100:.0f}% of {t.up.sum()}")
print("distribution of the low's slot: "+", ".join(f"{s} {(t.lo==s).mean()*100:.0f}%" for s in slots))
print("distribution of the high's slot: "+", ".join(f"{s} {(t.hi==s).mean()*100:.0f}%" for s in slots))
