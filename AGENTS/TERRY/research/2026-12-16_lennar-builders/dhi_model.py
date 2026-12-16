"""DHI put-spread model and history, 2026-12-16 after hours. Run with .venv/bin/python. Vendor data."""
import yfinance as yf, statistics as st, numpy as np
from math import log,sqrt,erf
N=lambda x:.5*(1+erf(x/2**.5))
def put(S,K,s,T):
    d1=(log(S/K)+.5*s*s*T)/(s*sqrt(T)); return K*N(-(d1-s*sqrt(T)))-S*N(-d1)
def pb(S,K,s,T): return N(-(log(S/K)-.5*s*s*T)/(s*sqrt(T)))
T=65/365
for S in (125,129.87,132.73,135,137):
    print(f"S={S}: model 125/110 {put(S,125,.414,T)-put(S,110,.455,T):.2f}  P(close<=120.70) at 42% vol {pb(S,120.70,.42,T):.3f}  P(<=110) {pb(S,110,.45,T):.3f}")
# subjective two-branch odds from 129.87: HOMER 40% that DHI's 1/19 margin is at or below 17.5%
for dn,up in ((-.08,.03),(-.10,.03),(-.05,.02)):
    for v in (.34,.38):
        a=pb(129.87*(1+dn),120.70,v,T); b=pb(129.87*(1+up),120.70,v,T); print('branches',dn,up,'vol',v,f'{a:.2f} {b:.2f} mix {0.4*a+0.6*b:.3f}')
px={s:yf.Ticker(s).history(period='max',auto_adjust=False).Close for s in ('LEN','DHI')}
for s in px: px[s].index=px[s].index.tz_localize(None).normalize()
def react(s):
    c=px[s]; r=c.pct_change()*100; out=[]
    e=yf.Ticker(s).get_earnings_dates(limit=100)
    for d in sorted(e.index):
        dd=d.tz_localize(None).normalize(); n=c.index[c.index>dd] if d.hour>=12 else c.index[c.index>=dd]
        if len(n) and dd>=c.index[1] and (not out or n[0]!=out[-1][0]): out.append((n[0],r[n[0]]))
    return out
d=react('DHI'); v=[x[1] for x in d]
for l,w in (('all',v),('last 12',v[-12:])): print('DHI reports',l,'n',len(w),'down',sum(x<0 for x in w),'median abs %.2f mean %.2f'%(st.median(map(abs,w)),st.mean(w)))
print('DHI last 12',[(str(a.date()),round(b,1)) for a,b in d[-12:]])
L=react('LEN'); c=px['DHI']; rows=[]
for day,m in L:
    if m<=-5:
        i=c.index.get_loc(day); 
        if i+42<len(c): rows.append((str(day.date()),round(m,1),round((c.iloc[i]/c.iloc[i-1]-1)*100,1),round((c.iloc[i+42]/c.iloc[i]-1)*100,1)))
print('LEN report days at -5% or worse: date, LEN, DHI same day, DHI next 42 sessions'); [print(r) for r in rows]
f=[r[3] for r in rows]; print('n',len(f),'down',sum(x<0 for x in f),'median %.1f'%st.median(f),'<= -8%:',sum(x<=-8 for x in f))
b=c.pct_change(42).dropna()*100; b=b[b.index>=rows[0][0]]; print('any 42-session stretch: down %.2f  <=-8%% %.2f median %.1f'%((b<0).mean(),(b<=-8).mean(),b.median()))
