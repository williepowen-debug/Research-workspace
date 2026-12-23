"""FXI Feb-19-2027 30P: value on implied vol, and price-only history. 12/22 bar is absent from the vendor history, so the last 1-day change spans two sessions; harmless to the 39-session windows, noted for realized vol."""
import yfinance as yf, numpy as np
from math import log,sqrt,erf,exp
N=lambda x:.5*(1+erf(x/sqrt(2)))
S=31.52;T=58/365;be=30-.42
for v in (.17,.203,.25,.30):
    s=v*sqrt(T); P=lambda K:N((log(K/S)+s*s/2)/s)
    d1=(log(S/30)+s*s/2)/s; put=30*N(-(d1-s))-S*N(-d1)
    print(f"vol {v:.3f}: P(close<={be:.2f})={P(be):.3f} P(<=30)={P(30):.3f} P(<=28)={P(28):.3f} value of 30P ${100*put:.0f}")
h=yf.Ticker('FXI').history(period='max',auto_adjust=False).Close.dropna()
r=np.log(h/h.shift()).dropna(); print('last bars',h.tail(4).round(2).to_dict()); print('realized 21',round(r.tail(21).std()*252**.5,3),'63',round(r.tail(63).std()*252**.5,3),'(one of the returns spans 12/21-12/23)')
n=38 # NYSE sessions 12/24/2026..2/19/2027: 5 (12/24,28-31) + 19 Jan (no 1/1, 1/18) + 14 Feb (no 2/15)
f=(h.shift(-n)/h-1).dropna(); x=be/S-1
for a,b in (('all since '+str(h.index[0].date()),f),('since 2015',f[f.index>='2015'])):
    pay=np.maximum(30/S-(1+b),0)*S*100
    print(a,'starts',len(b),'separate windows',len(b)//n,f'finish<= {100*x:.1f}%:',round((b<=x).mean(),3),'mean payoff $',round(pay.mean(),0))
v=r.rolling(21).std()*252**.5; cur=v.iloc[-1]; m=(v>cur*.8)&(v<cur*1.25); b=f[m.reindex(f.index).fillna(False)]
print('vol-matched',len(b),round((b<=x).mean(),3),'mean payoff $',round((np.maximum(30/S-(1+b),0)*S*100).mean(),0))
