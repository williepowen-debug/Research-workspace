import yfinance as yf
from math import log,sqrt,exp,erf
N=lambda x:.5*(1+erf(x/sqrt(2)))
k=yf.Ticker("FSK");d=k.dividends;print(d.tail(8).to_string());
h=k.history(period="max",auto_adjust=False)["Close"].dropna();S=float(h.iloc[-1]);print("close",h.index[-1].date(),S,"n",len(h))
for e in("2027-05-21","2028-01-21"):
    p=k.option_chain(e).puts;p=p[(p.strike<11)&(p.bid>0)];print(e,p[["contractSymbol","strike","bid","ask","openInterest","contractSize"]].to_string(index=False))
def bs(F,K,v,t,r=.04):
    a=(log(F/K)+v*v*t/2)/(v*sqrt(t));return exp(-r*t)*(K*N(v*sqrt(t)-a)-F*N(-a)),N(v*sqrt(t)-a)
def iv(F,K,t,px):
    lo,hi=.05,2
    for _ in range(80):
        m=(lo+hi)/2
        if bs(F,K,m,t)[0]>px:hi=m
        else:lo=m
    return lo
t=150/365
for div in(.0,.42,.84,.88):
    F=S*exp(.04*t)-div
    v=iv(F,9.80,t,.60);print("May 9.80P mid .60, dividends",div,"iv %.3f"%v,"P(<=9.00) %.3f P(<=9.80) %.3f"%(bs(F,9.00,v,t)[1],bs(F,9.80,v,t)[1]))
n=103;r=[h.iloc[i+n]/h.iloc[i] for i in range(len(h)-n)];x=9.00/S
print("price-only history, %d-session windows: %d overlapping, about %d separate; finished <= %.3fx: %.1f%%"%(n,len(r),len(r)//n,x,100*sum(q<=x for q in r)/len(r)))
