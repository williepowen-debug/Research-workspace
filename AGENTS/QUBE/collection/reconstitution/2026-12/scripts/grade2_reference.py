"""Grade 2, step 2: the same units at 11/30 (reference-date) closes; per = weight in points per $1T of full value (4.5418 = uncapped)."""
import pandas as pd, yfinance as yf
D='AGENTS/QUBE/collection/reconstitution/2026-12/'
g=pd.read_csv(D+'out/grade2_weights.csv'); a=pd.read_csv('AGENTS/QUBE/collection/2026-12-02_A2_holdings/holdings_nport.csv')
r=pd.read_csv(D+'out/ranking_all.csv')
px=yf.download([t for t in g.ticker],start='2026-11-24',end='2026-12-02',auto_adjust=False,progress=False)['Close'].loc['2026-11-30']
g['p30']=g.ticker.map(px); g['mv30']=g.units*g.p30; g['w30']=100*g.mv30/g.mv30.sum()
a=a[a.symbol.notna()].set_index('symbol'); g['u0']=g.ticker.map(a.balance); g['ur']=g.units/g.u0; g['ur']=g.ur/g.ur.median()
m={}
for _,x in r.iterrows():
    for t in x.tickers.split(): m[t]=x.mcap_ref
g['mc']=g.ticker.map(m)/1e9; g['per']=g.w30/g.mc*1000
g=g.sort_values('w30',ascending=False); g['cum']=g.w30.cumsum()
print(g[['ticker','p30','w30','w18','cum','ur','mc','per']].head(45).round(3).to_string()); print(g[['ur','per']].describe()); print(g.p30.isna().sum())
g.to_csv('AGENTS/QUBE/collection/reconstitution/2026-12/out/grade2_reference_weights.csv')
