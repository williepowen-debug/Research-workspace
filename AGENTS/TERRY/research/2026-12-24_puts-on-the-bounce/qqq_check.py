"""QQQ Jan-15-2027 put spreads: payoff on history after similar volatility states. D=15 sessions, close to close, unadjusted."""
import yfinance as yf,numpy as np,datetime as dt
d=yf.download(["QQQ","^VXN"],start="2003-01-01",progress=False,auto_adjust=False)["Close"].dropna()
live=float(yf.Ticker("QQQ").history(period="1d",interval="1m").Close.iloc[-1]); vx=float(d["^VXN"].iloc[-1])
d=d[d.index.date<dt.date.today()]; q,v=d["QQQ"],d["^VXN"]; D=15
r=np.log(q/q.shift(1)); rv=r.rolling(60).std()*252**.5*100
f=q.shift(-D)/q; ch=v/v.shift(20)-1
ch0=vx/v.iloc[-20]-1
print(dt.datetime.now(),"QQQ",live,"VXN",vx,f"20d chg {ch0:.2f} rv60 {rv.iloc[-1]:.1f} vs200d {live/q.tail(200).mean()-1:.3f}")
p=yf.Ticker("QQQ").option_chain("2027-01-15").puts.set_index("strike")
sp={}
for a,b in [(670,650),(660,640),(650,630),(640,620)]:
    c=(p.loc[a].ask-p.loc[b].bid)*100+1.3; sp[(a,b)]=c
    print(f"{a}/{b} {p.loc[a].bid}/{p.loc[a].ask} {p.loc[b].bid}/{p.loc[b].ask} cost ${c:.0f} implied P(<{(a+b)/2:.0f}) {(p.loc[a].bid+p.loc[a].ask-p.loc[b].bid-p.loc[b].ask)/2/(a-b):.3f}")
def sep(ix):
    n=0;last=-99
    for i in ix:
        if i-last>=D:n+=1;last=i
    return n
S={"all since 2003":f.notna(),"since 2016":f.notna()&(f.index>="2016"),"VXN 18-23":f.notna()&v.between(18,23),
"VXN down 30%+ in 20d":f.notna()&(ch<=-.30),"VXN down 30%+ & VXN 17-25":f.notna()&(ch<=-.30)&v.between(17,25),
"rv60 at least 10 pts over VXN":f.notna()&(rv-v>=10),"rv60>=VXN+5 & VXN 17-25":f.notna()&(rv-v>=5)&v.between(17,25)}
for n,m in S.items():
    x=(f[m]*live).values; ix=np.where(m.values)[0]
    if len(x)==0:print(n,"none");continue
    print(f"{n}: starts {len(x)} separate {sep(ix)} P(<=657.8) {np.mean(x<=657.8):.3f} P(<=650) {np.mean(x<=650):.3f} P(<=640) {np.mean(x<=640):.3f} | "+" ".join(f"{a}/{b} ${np.mean(np.clip(a-x,0,a-b))*100:.0f} ({np.mean(np.clip(a-x,0,a-b))*100/c:.2f})" for (a,b),c in sp.items()))
