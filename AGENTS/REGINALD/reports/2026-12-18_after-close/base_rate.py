# Base rates for the 12/31 outlook on KRE unadjusted closes: any close under 60.00 (from the last close), any close >= 68.32, in the next 8 sessions
import yfinance as yf,numpy as np,datetime as dt
c=yf.Ticker("KRE").history(start="2006-06-01",end="2026-12-19",auto_adjust=False).Close.dropna()
print("pulled",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"last",c.index[-1].date(),round(c.iloc[-1],2),"n",len(c))
v=c.values; N=8; P0=round(float(v[-1]),2); L=60.0/P0-1; U=68.32/P0-1
print("needs %.2f%% down, %.2f%% up, N=%d"%(L*100,U*100,N))
def run(mask,lab):
    i=[k for k in range(12,len(v)-N) if mask(k)]
    if not i: print(lab,"n=0"); return
    dn=np.mean([min(v[k+1:k+N+1])/v[k]-1<L for k in i]); up=np.mean([max(v[k+1:k+N+1])/v[k]-1>=U for k in i]); nx=np.mean([v[k+1]/v[k]-1<L for k in i])
    print(f"{lab}: starts {len(i)} (overlapping), any close under line {dn:.0%}, next session under {nx:.0%}, any close at the upper line {up:.0%}")
yr=c.index.year.values
run(lambda k:True,"all since 2006"); run(lambda k:yr[k]>=2023,"since 2023")
run(lambda k:v[k]/v[k-12]-1<=-.10,"after a 12-session fall of 10% or more")
run(lambda k:v[k]/v[k-12]-1<=-.10 and yr[k]>=2010,"same, since 2010")
d=np.diff(v)<0; b=m=0
for x,t in zip(d,c.index[1:]):
    b=b+1 if x else 0
    if b>=10: print("down streak",b,t.date())
lo=c[c.index<c.index[-1]]; z=lo[lo<=v[-1]]; print("last close at or below today:",z.index[-1].date(),round(z.iloc[-1],2))
