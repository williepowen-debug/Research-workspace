# KRE under $60.00 by 12/31 from the 12/18 close, allowing for the 12/21 ex-dividend (about $0.41, not announced). Uses total-return daily moves since 2006,
# so past dividends do not count twice; from the first session on (12/21) the price is lowered by $0.41. Eight sessions, 12/21 to 12/31 (12/24 is an early close) (12/25 closed). Unscored context.
import yfinance as yf,numpy as np,datetime as dt
h=yf.Ticker("KRE").history(start="2006-06-22",end="2026-12-19",auto_adjust=False).dropna(subset=["Close"])
c=h.Close.values; g=((h.Close+h.Dividends)/h.Close.shift(1)).values; yr=h.index.year.values; S=round(float(c[-1]),2); D=.41; N=8
print("pulled",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"last",h.index[-1].date(),round(c[-1],2))
def hit(k,div):
    p=S
    for j in range(1,N+1):
        if j==1: p-=div
        p*=g[k+j]
        if round(p,2)<60: return 1
    return 0
def run(mask,t):
    i=[k for k in range(12,len(c)-N) if mask(k)]
    print(f"{t}: starts {len(i)} (overlapping), no dividend {np.mean([hit(k,0) for k in i]):.0%}, with $0.41 off on 12/21 {np.mean([hit(k,D) for k in i]):.0%}")
run(lambda k:True,"all since 2006"); run(lambda k:yr[k]>=2023,"since 2023")
run(lambda k:c[k]/c[k-12]-1<=-.10,"after a 12-session fall of 10% or more"); run(lambda k:c[k]/c[k-12]-1<=-.10 and yr[k]>=2010,"same, since 2010")
