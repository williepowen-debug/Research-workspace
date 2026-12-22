# US market moves around yen jumps. Vendor daily closes (yfinance), unadjusted; USDJPY daily bar is NOT a session grade.
import yfinance as yf,pandas as pd,warnings; warnings.filterwarnings('ignore')
T=['USDJPY=X','TLT','SPY','HYG','^VIX','^TNX']
d=yf.download(T,start='2022-01-01',end='2026-12-22',progress=False,auto_adjust=False)['Close'].ffill(limit=3); d=d[d.SPY.notna()]
def ch(e,b,k): return round((e[k]-b[k])*100,1) if k=='^TNX' else round((e[k]/b[k]-1)*100,2)
for day in ('2026-04-30','2026-07-30','2024-07-31'):
    i=d.index.searchsorted(pd.Timestamp(day)); b=d.iloc[i-1]
    for n in (0,3,5,10,15):
        e=d.iloc[i+n]; print(day,'+%d'%n,{k:float(ch(e,b,k)) for k in T if k!='^VIX'},'VIX',round(b['^VIX'],1),'->',round(e['^VIX'],1))
r=d['USDJPY=X'].pct_change(2)*100; keep=[]
for i in r[r<=-2].index:
    if not keep or (i-keep[-1]).days>7: keep.append(i)
x=pd.DataFrame({k:(d[k].pct_change(2)*100).loc[keep] for k in ('TLT','SPY','HYG')})
print('episodes: USDJPY down 2%+ over 2 sessions, 7-day spacing: n',len(x),'| up counts',{k:int((x[k]>0).sum()) for k in x},'| medians',x.median().round(2).to_dict())
