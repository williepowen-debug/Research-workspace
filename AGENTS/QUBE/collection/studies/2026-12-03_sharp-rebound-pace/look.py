#!/usr/bin/env python3
"""After-the-fact look (NOT a pre-defined question; label SEEN): ^NDX closes that rose >=10% off the lowest close of the
last 10 sessions, where that low was >=15% under the running high. Episodes = first signal day, then 21 sessions apart.
1999-2003 excluded (collection/RESEARCH.md s1). Forward 10/21/63-session returns against every-day drift. Run from repo root:
  .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-03_sharp-rebound-pace/look.py"""
import pandas as pd, numpy as np
d=pd.read_csv('AGENTS/QUBE/collection/prices/NDX.csv',parse_dates=['Date'],index_col='Date').Close.dropna()
d=d[(d.index>='1990-01-01')&(d.index<='2026-12-02')]
hi=d.cummax(); r9=d/d.rolling(10).min()-1; lowdd=d.rolling(10).min()/hi.rolling(10).max()-1
ex=~((d.index.year>=1999)&(d.index.year<=2003))
sig=((r9>=0.10)&(lowdd<=-0.15))&ex
ep=[];last=None
for t in sig[sig].index:
    if last is None or (d.index.get_loc(t)-d.index.get_loc(last))>21: ep.append(t)
    last=t
f10=d.shift(-10)/d-1; f21=d.shift(-21)/d-1; f63=d.shift(-63)/d-1
print('drift, every day ex-1999-2003: 10d median %.2f%% (up %.0f%%); 21d median %.2f%% (up %.0f%%); 63d median %.2f%%'%(
  f10[ex].median()*100,(f10[ex]>0).mean()*100,f21[ex].median()*100,(f21[ex]>0).mean()*100,f63[ex].median()*100))
rows=[]
for t in ep:
    i=d.index.get_loc(t); fut=d.iloc[i+1:i+22]
    rows.append((t.date(),r9[t]*100,f10[t]*100,f21[t]*100,f63[t]*100,(fut.min()/d[t]-1)*100))
df=pd.DataFrame(rows,columns=['first_day','rise_pct','fwd10','fwd21','fwd63','worst21']).round(1)
print(df.to_string())
print('n',len(df),'| fwd10 median',df.fwd10.median(),'up',round((df.fwd10>0).mean(),2),'| fwd21 median',df.fwd21.median(),'up',round((df.fwd21>0).mean(),2),
      '| fwd21 >= +5%',int((df.fwd21>=5).sum()),'of',len(df),'| worst point in next 21, median',df.worst21.median(),'| fwd63 median',df.fwd63.median(),'up',round((df.fwd63>0).mean(),2))
