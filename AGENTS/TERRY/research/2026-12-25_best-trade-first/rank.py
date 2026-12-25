"""One basis for every listed idea that still has a usable structure. Quotes: vendor chain, last seen after the 12/24 13:00 ET close.
Value: lognormal at the long leg's mid implied vol, drift solved so that P(break-even event) = TERRY's locked CAL odds (same event).
Second column: same shape with zero drift (the options' own view, no TERRY odds). Not a history test. Fees 0.65 a leg, one way."""
import yfinance as yf, math, datetime as dt, sys
from statistics import NormalDist as N
from concurrent.futures import ThreadPoolExecutor
n=N(); T0=dt.date(2026,12,24); R=0.037
# id, ticker, expiry, type, long, short, CAL odds, CAL event level
I=[('QQQ 660/640P','QQQ','2027-01-15','P',660,640,.17,657.80),('QQQ 650/630P','QQQ','2027-01-15','P',650,630,.28,645.22),
('QQQ 630/610P','QQQ','2027-02-19','P',630,610,.20,625.75),('CRWV 50/40P','CRWV','2027-02-19','P',50,40,.35,47.24),
('ORCL 115/105P','ORCL','2027-02-19','P',115,105,.33,111.30),('HYG 75/65P','HYG','2027-02-19','P',75,65,.13,74.60),
('FXI 30P','FXI','2027-02-19','P',30,None,.25,29.58),('VST 155/165C','VST','2027-02-19','C',155,165,.33,158.75),
('FSK 9.80P','FSK','2027-05-21','P',9.8,None,.30,9.00),('DIS 120/110P','DIS','2027-09-17','P',120,110,.40,116.10)]
def bs(S,K,t,v,cp):
    d=(math.log(S/K)+(R+v*v/2)*t)/(v*t**.5); e=d-v*t**.5
    return S*n.cdf(d)-K*math.exp(-R*t)*n.cdf(e) if cp=='C' else K*math.exp(-R*t)*n.cdf(-e)-S*n.cdf(-d)
def iv(p,S,K,t,cp):
    a,b=.01,3
    for _ in range(60):
        m=(a+b)/2
        if bs(S,K,t,m,cp)>p: b=m
        else: a=m
    return m
def ev(mu,v,t,pay):   # mu = mean of ln S_T
    s=v*t**.5; m=4000; return sum(pay(math.exp(mu+s*n.inv_cdf((i+.5)/m))) for i in range(m))/m
def go(r):
    nm,tk,ex,cp,L,Sh,p,lev=r
    try:
        y=yf.Ticker(tk); S=float(y.history(period='5d',auto_adjust=False)['Close'].dropna().iloc[-1]); ch=y.option_chain(ex); c=ch.calls if cp=='C' else ch.puts
        q=lambda k:(lambda z:(float(z.bid.iloc[0]),float(z.ask.iloc[0])))(c[(c.strike-k).abs()<.011])
        lb,la=q(L); sb,sa=q(Sh) if Sh else (0,0)
        nat=la-sb; mid=(la+lb)/2-(sa+sb)/2; t=(dt.date.fromisoformat(ex)-T0).days/365; v=iv((la+lb)/2,S,L,t,cp)
        w=abs(L-Sh) if Sh else 1e9
        pay=(lambda x:min(max(L-x,0),w)) if cp=='P' else (lambda x:min(max(x-L,0),w))
        s=v*t**.5; mine=math.log(lev)-s*n.inv_cdf(p if cp=='P' else 1-p); flat=math.log(S)+R*t-v*v*t/2
        fee=1.3 if Sh else .65; cost=nat*100+fee; a=ev(mine,v,t,pay)*100; b=ev(flat,v,t,pay)*100
        return f'{nm:14s} S{S:8.2f} bid/ask {lb:.2f}/{la:.2f} {sb:.2f}/{sa:.2f} nat{nat:6.2f} mid{mid:6.2f} iv{v:5.0%} cost{cost:6.0f} value@TERRY{a:6.0f} net{a-cost:6.0f} ({(a-cost)/cost:+.0%}) | value@options{b:6.0f} net{b-cost:6.0f} P_opt(event) {n.cdf((math.log(lev)-flat)/s) if cp=="P" else 1-n.cdf((math.log(lev)-flat)/s):.2f} vs {p}'
    except Exception as e: return f'{nm} ERR {e!r}'
with ThreadPoolExecutor(5) as x:
    for l in x.map(go,I): print(l)
