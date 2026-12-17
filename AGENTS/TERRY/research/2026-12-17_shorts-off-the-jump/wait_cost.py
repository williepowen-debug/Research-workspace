"""Cost of waiting for the next up day, QQQ Jan-15-2027 650/630 put spread. FRESH 15:34 ET quotes, model at fixed volatility per strike. Read-only.
For each past jump of 3.5%+: entry at the close of the first later up day (within 9 sessions). Value today's spread at that day's level relative to the jump close, with the days passed."""
import sys; sys.path.insert(0,'AGENTS/TERRY/scripts')
import numpy as np, pandas as pd, put_spread_screen as P
f=pd.read_csv('AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/FRESH_chains_1535ET.tsv',sep='\t'); g=lambda k: f[(f.t=='QQQ')&(f.type=='put')&(f.exp=='2027-01-15')&(f.strike==k)].iloc[0]
a,b=g(650),g(630); S=a.S; T=29/365; va=P.put_iv((a.bid+a.ask)/2,S,650,T); vb=P.put_iv((b.bid+b.ask)/2,S,630,T); half=(a.ask-b.bid-(a.bid+a.ask-b.bid-b.ask)/2)
V=lambda m,q: (P.put_price(S*(1+m),650,T-q*1.45/365,va)-P.put_price(S*(1+m),630,T-q*1.45/365,vb)+half)*100
now=V(0,0); print('buy now (natural, model)',round(now)); c=P.closes_for('QQQ',pd.Timestamp('2026-12-17')); v=c.values; d=c.pct_change(); dd=(c/c.rolling(60).max()-1).shift(1)
for lab,m in(('narrow: since 2004, 8%+ under high',(d>=.035)&(dd<=-.08)&(c.index>='2004-01-01')),('all since 1999',d>=.035)):
    R=[]
    for j in np.where(m)[0]:
        if j+9>=len(v): continue
        q=next((q for q in range(1,10) if v[j+q]>v[j+q-1]),None); R.append((q,V(v[j+q]/v[j]-1,q)-now if q else np.nan))
    R=pd.DataFrame(R,columns=['wait','extra'])
    for l,x in(('next day red',R[R.wait!=1]),('every case',R)):
        e=x.extra.dropna(); print(f"{lab} | {l}: n {len(x)}, no up day {int(x.wait.isna().sum())}, extra cost $ median {e.median():.0f}, worst quarter {e.quantile(.75):.0f}+, worst tenth {e.quantile(.9):.0f}+, over the $4.95 limit {np.mean(e+now>495)*100:.0f}%, cheaper than now {np.mean(e<0)*100:.0f}%")
