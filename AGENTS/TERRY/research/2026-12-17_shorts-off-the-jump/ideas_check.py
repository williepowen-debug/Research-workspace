"""Odds and waiting-cost figures for the shortlisted ideas, 2026-12-17. FRESH 15:34 ET quotes. Read-only."""
import sys; sys.path.insert(0,'AGENTS/TERRY/scripts')
import pandas as pd, numpy as np, put_spread_screen as P
D='AGENTS/TERRY/research/2026-12-17_shorts-off-the-jump/'; today=pd.Timestamp('2026-12-17')
f=pd.read_csv(D+'FRESH_chains_1535ET.tsv',sep='\t'); p=f[f.type=='put']; C={}
def leg(t,e,k): r=p[(p.t==t)&(p.exp==e)&(p.strike==k)]; return r.iloc[0] if len(r) else None
for t,e,L,K in [('QQQ','2027-01-15',650,635),('QQQ','2027-01-15',650,630),('QQQ','2027-01-15',645,625),('QQQ','2027-02-19',630,610),('SMH','2027-01-15',450,440),('SMH','2027-01-15',440,425),('SMH','2027-02-19',430,415),
  ('NVDA','2027-01-15',135,125),('NVDA','2027-02-19',130,120),('ORCL','2027-01-15',115,105),('ORCL','2027-02-19',115,105),('ORCL','2027-02-19',110,100),('ORCL','2027-03-19',115,105),('ORCL','2027-03-19',110,100),('ORCL','2027-03-19',105,95),
  ('CRWV','2027-02-19',40,30),('HYG','2027-01-15',75,73),('HYG','2027-02-19',75,70),('HYG','2027-02-19',75,65),('HYG','2027-03-19',75,70),('DHI','2027-02-19',125,110),('DHI','2027-02-19',125,115),('DHI','2027-02-19',130,120),('KRE','2027-01-15',60,56),('KRE','2027-03-19',60,55)]:
    a,b=leg(t,e,L),leg(t,e,K)
    if a is None or b is None: print(t,e,L,K,'not listed in the snapshot'); continue
    if t not in C: C[t]=P.closes_for(t,today)
    h=P.history(C[t],P.sessions(today,e),0.); T=(pd.Timestamp(e)-today).days/365
    r=P.score(dict(t=t,S=a.S,mv=0,exp=e,L=L,K=K,Lb=a.bid,La=a.ask,Qb=b.bid,Qa=b.ask,time=a.time),h,T)
    x=p[(p.t==t)&(p.exp==e)&(p.bid>0)].sort_values('strike'); m=(x.bid+x.ask).values/2; k=x.strike.values; i=np.searchsorted(k,r['be']); imp=(m[i]-m[i-1])/(k[i]-k[i-1])
    print(t,e,f'{L}/{K}',f"legs {a.bid}/{a.ask} {b.bid}/{b.ask} oi {a.oi:.0f}/{b.oi:.0f}",{z:r[z] for z in('S','cost','gain','be','bepct','pay_vm','n_vm','ep_vm','pb_vm','pay_all','pb_all','iv','rv','iv_rv')},'implied',round(imp*100))
print('\nWaiting: model value (Black-Scholes, 4% rate, each strike at its own 15:34 ET implied volatility, one day later), $ per spread')
for t,e,L,K in [('QQQ','2027-01-15',650,635),('QQQ','2027-01-15',650,630),('SMH','2027-01-15',440,425),('ORCL','2027-02-19',115,105)]:
    a,b=leg(t,e,L),leg(t,e,K); T=(pd.Timestamp(e)-today).days/365; va,vb=P.put_iv((a.bid+a.ask)/2,a.S,L,T),P.put_iv((b.bid+b.ask)/2,b.S,K,T)
    print(t,e,f'{L}/{K}','mid now',round((a.bid+a.ask-b.bid-b.ask)*50),{f'{m:+.0%}':round((P.put_price(a.S*(1+m),L,T-1/365,va)-P.put_price(a.S*(1+m),K,T-1/365,vb))*100) for m in(-.04,-.03,-.02,-.01,0,.01,.02,.03)})
c=C['QQQ']; d=c.pct_change(); dd=(c/c.rolling(60).max()-1).shift(1); n=len(c)
for lab,m in(('narrow, since 2004, 8% under high',(d>=.035)&(dd<=-.08)&(c.index>='2004-01-01')),('all since 1999',d>=.035)):
    i=[j for j in np.where(m)[0] if j+9<n]; v=c.values; red=[j for j in i if v[j+1]<v[j]]
    # if next day is red, first later up day within 9 sessions, and whether it closes lower than the jump-day close
    g=[next((q for q in range(j+2,j+10) if v[q]>v[q-1]),None) for j in red]
    print('QQQ jump set',lab,'n',len(i),'next day red',len(red),'| then an up day within 9 sessions',sum(q is not None for q in g),'| that up day closes below the jump-day close',sum(q is not None and v[q]<v[j] for q,j in zip(g,red)),'| median level vs jump close',round(np.median([v[q]/v[j]-1 for q,j in zip(g,red) if q])*100,1),'%')
