import yfinance as yf, numpy as np, pandas as pd, datetime as dt
print("pulled",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
T=["KRE","SPY","IWM","^TNX","KBWB","^TYX"]
D={}
for t in T:
    h=yf.Ticker(t).history(start="2025-11-01",end="2026-12-11",auto_adjust=True)
    h.index=[x.strftime("%Y-%m-%d") for x in h.index]; D[t]=h["Close"]
df=pd.DataFrame(D).dropna()
print("last row",df.index[-1],df.iloc[-1].round(3).to_dict())
def win(a,b):
    a=df.index[df.index>=a][0]; b=df.index[df.index<=b][-1]
    r=lambda t:(df.loc[b,t]/df.loc[a,t]-1)*100
    d10=(df.loc[b,"^TNX"]-df.loc[a,"^TNX"])*100
    rel=r("KRE")-r("SPY"); reli=r("KRE")-r("IWM")
    print(f"{a}->{b}: 10Y {df.loc[a,'^TNX']:.3f}->{df.loc[b,'^TNX']:.3f} ({d10:+.0f}bp) 30Y {df.loc[a,'^TYX']:.3f}->{df.loc[b,'^TYX']:.3f} | KRE {r('KRE'):+.1f}% SPY {r('SPY'):+.1f}% IWM {r('IWM'):+.1f}% KBWB {r('KBWB'):+.1f}% | KRE-SPY {rel:+.1f} KRE-IWM {reli:+.1f} | fit -0.71/10bp -> {d10/10*-0.71:+.1f}; fit -1.11 -> {d10/10*-1.11:+.1f}")
for a in ["2025-12-10","2026-06-01","2026-07-06","2026-08-04","2026-10-05","2026-10-22","2026-11-30","2026-12-07"]:
    win(a,"2026-12-10")
# 30Y first >=5% streak start
s=df["^TYX"]; 
print("10Y 1y min/max",df["^TNX"].min().round(3),df["^TNX"].idxmin(),df["^TNX"].max().round(3),df["^TNX"].idxmax())
print("KRE 1y min/max",df["KRE"].min().round(2),df["KRE"].idxmin(),df["KRE"].max().round(2),df["KRE"].idxmax())
# rolling regression daily, last 90 sessions: KRE-SPY on d10Y
x=df["^TNX"].diff()*100; y=(df["KRE"].pct_change()-df["SPY"].pct_change())*100
for n in [60,90,250]:
    xx=x.iloc[-n:];yy=y.iloc[-n:]; b=np.polyfit(xx,yy,1)[0]*10; c=np.corrcoef(xx,yy)[0,1]
    print(f"last {n} sessions: KRE-SPY per +10bp {b:+.2f} corr {c:+.2f}")
# today
print("12/10 day: 10Y", round((df['^TNX'].iloc[-1]-df['^TNX'].iloc[-2])*100,1),"bp; KRE-SPY", round(y.iloc[-1],2), "KRE-IWM", round((df['KRE'].pct_change()-df['IWM'].pct_change()).iloc[-1]*100,2))
