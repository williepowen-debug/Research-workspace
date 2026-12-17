"""History figures behind PROME/inbox/2026-12-17_from-TERRY_shorts-off-the-jump.md.
Saved 2026-12-17 after Will asked for the method; the first run (13:45 to 13:47 ET) was unsaved inline code.
Run from the repo root: .venv/bin/python <this file>. Yahoo daily closes, unadjusted, through 2026-12-16. Windows overlap."""
import yfinance as y, numpy as np, pandas as pd
END='2026-12-17'
def H(t):
    s=y.Ticker(t).history(start='1999-03-01',end=END,auto_adjust=False)['Close'].dropna(); s.index=s.index.tz_localize(None).normalize(); return s
def jumps(t,th):
    s=H(t); c=s.values; d=s.pct_change(); dd=s/s.rolling(60).max()-1
    i=np.where((d>=th)&(dd.shift(1)<=-.08)&(s.index>='2004-01-01'))[0]; i_all=np.where(d>=th)[0]
    ep=0; last=-99
    for k in i:
        if k-last>19: ep+=1; last=k
    for lab,ix in (('2004+, prior close 8%+ under 60-day high',i),('all history, no drawdown test',i_all)):
        for k in (1,5,19,42):
            g=np.array([c[j+k]/c[j]-1 for j in ix if j+k<len(c)]); b=c[k:]/c[:-k]-1; b4=b[s.index[:-k]>='2004-01-01']
            print(f"{t} jump>={th:.1%} {lab}: {k}d later lower {np.mean(g<0)*100:.0f}% (n {len(g)}, median {np.median(g)*100:+.1f}%) | any day since 1999 {np.mean(b<0)*100:.0f}%, since 2004 {np.mean(b4<0)*100:.0f}%")
    print(t,'separate episodes in the 2004+ set (more than 19 sessions apart):',ep)
jumps('QQQ',.035); jumps('SMH',.065); jumps('NVDA',.10)
q=H('QQQ'); c=q.values; n=42; S=664.8
rv=(np.log(q).diff().rolling(21).std()*252**.5).values; now=rv[-1]; s4=q.index[:-n]>='2004-01-01'; vm=abs(rv[:-n]/now-1)<=.25
g=c[n:]/c[:-n]-1; mn=np.array([c[i+1:i+1+n].min()/c[i]-1 for i in range(len(c)-n)])
for lab,m in (('ends 42 sessions on at or under 625.79',g<=625.79/S-1),('closes at or under 608.45 within 42 sessions',mn<=608.45/S-1)):
    print(f"QQQ from {S} {lab}: 2004+ {m[s4].mean()*100:.1f}%, similar volatility {m[s4&vm].mean()*100:.1f}% (n {(s4&vm).sum()})")
o=[]
for d in y.Ticker('MU').get_earnings_dates(limit=32+8).index:
    d=d.tz_localize(None).normalize()
    if d>=pd.Timestamp(END) or d<pd.Timestamp('2018-01-01'): continue
    p=q.index.searchsorted(d)
    if p+1<len(q): o.append((str(d.date()),round((c[p+1]/c[p]-1)*100,2)))
v=np.array([x[1] for x in o]); print('QQQ day after Micron: n',len(v),'up',(v>0).sum(),'median size',np.median(abs(v)),'down 2%+',(v<=-2).sum()); print(o)
