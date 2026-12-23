"""Base rates from the 12/23 close for the five sessions 12/24 to 12/31 and for Thu 12/24 alone. Inputs: vendor closes (history before 12/22) and FRED DGS10-like vendor ^TNX in bp; tonight's levels typed on the command line (KRE SPX VIX). 10Y level is Treasury par 5.03. History ends 12/21 on purpose (vendor dropped 12/22)."""
import sys, pandas as pd, yfinance as yf
kre,spx,vix=map(float,sys.argv[1:4]); h=5
g=lambda t,s:(lambda c:c.set_axis(c.index.tz_localize(None)))(yf.Ticker(t).history(start=s,end="2026-12-22",auto_adjust=False)["Close"].dropna())
def paths(c,rel):
    f=pd.concat([c.shift(-i) for i in range(1,h+1)],axis=1).dropna(); b=c.loc[f.index]
    return f.div(b,axis=0)-1 if rel else f.sub(b,axis=0)
def show(lab,s): print(f"  {lab}: "+" | ".join(f"{k} {100*s[m].mean():.0f}% (n={int(m.sum())})" for k,m in (("all",s.index>="1900"),("since 2022",s.index>="2022-01-01"))))
y=(g("^TNX","2010-01-01")*100).round(0); p=paths(y,False)
print("10Y from 5.03, bp moves"); show("next close over 5.0 (>=-2bp)",p.iloc[:,0]>=-2); show("5th close over 5.0",p.iloc[:,-1]>=-2); show("any close <=5.00",p.min(axis=1)<=-3); show("any close >=5.10",p.max(axis=1)>=7); show("any close <=4.90",p.min(axis=1)<=-13); show("next move >=+5bp",p.iloc[:,0]>=5); show("next close >=5.10",p.iloc[:,0]>=7); show("next move <=-5bp",p.iloc[:,0]<=-5)
for n,t,s,l,lv in (("KRE under 60","KRE","2006-06-22",60,kre),("S&P under 7200","^GSPC","1990-01-01",7200,spx),("S&P under 7037.04","^GSPC","1990-01-01",7037.04,spx)):
    c=g(t,s); q=paths(c,True); need=l/lv-1; v=c.pct_change().rolling(20).std(); v0=v.iloc[-1]; k=(v.loc[q.index]/v0).between(.8,1.2)
    print(n,f"needs {100*need:.2f}%, 20d vol {100*v0:.2f}%"); show("next close",q.iloc[:,0]<need); show("any of 5",q.min(axis=1)<need); print(f"  vol within 20%: next {100*(q.iloc[:,0]<need)[k].mean():.0f}% any {100*(q.min(axis=1)<need)[k].mean():.0f}% (n={int(k.sum())})")
c=g("^VIX","1990-01-01"); q=paths(c,True); need=14.995/vix-1; k=c.loc[q.index].between(15,16.5)
print("VIX under 15 needs",round(100*need,2),"%"); show("next close",q.iloc[:,0]<need); show("any of 5",q.min(axis=1)<need); print(f"  VIX 15 to 16.5: next {100*(q.iloc[:,0]<need)[k].mean():.0f}% any {100*(q.min(axis=1)<need)[k].mean():.0f}% (n={int(k.sum())})")
yr=[]
for Y in range(1990,2026):
    s=c[(c.index.year==Y)&(c.index.month==12)]; a=s[s.index.day<=23]; b=s[s.index.day>23]
    if len(a) and len(b): yr.append((b.min()/a.iloc[-1]-1)<need)
print("  year-end windows 12/24 to 12/31, 1990-2025: any close at or under that ratio",sum(yr),"of",len(yr))
