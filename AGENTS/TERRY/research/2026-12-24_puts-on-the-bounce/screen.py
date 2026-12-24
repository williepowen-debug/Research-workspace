"""Puts on the 12/24 bounce: same-basis screen. Ranking basis: zero-drift lognormal at the name's own 60-session realized vol.
Check: raw overlapping history of same-horizon returns (n separate windows shown). Natural prices (buy ask, sell bid), vendor chain, plus $1.30 fees."""
import yfinance as yf,math,datetime as dt,random
from concurrent.futures import ThreadPoolExecutor
now=dt.datetime.now(); random.seed(1)
Z=[random.gauss(0,1) for _ in range(40000)]
C=[("QQQ","2027-01-15",660,640),("QQQ","2027-02-19",650,630),("SMH","2027-02-19",420,400),("ORCL","2027-02-19",110,100),("CRWV","2027-02-19",55,45),("CRWV","2027-02-19",50,40),("CRWV","2027-02-19",45,35),("CRWV","2027-01-15",50,45),("AVGO","2027-02-19",370,360),("AVGO","2027-02-19",380,370),("AVGO","2027-02-19",360,350),("NVDA","2027-02-19",130,120),("HYG","2027-02-19",75,65),("KRE","2027-02-19",60,55),("IWM","2027-02-19",255,245),("NCLH","2027-02-19",18,16),("VST","2027-02-19",140,130),("XLF","2027-02-19",54,51)]
def go(c):
    t,e,a,b=c
    try:
        k=yf.Ticker(t);S=float(k.history(period="1d",interval="1m").Close.iloc[-1]);h=k.history(start="2016-01-01",auto_adjust=False).Close.dropna()
        h=h[h.index.date<dt.date.today()]
        p=k.option_chain(e).puts.set_index("strike")
        A,B=p.loc[a],p.loc[b]; q=lambda r:f"{r.bid:.2f}/{r.ask:.2f}"
        if min(A.bid,A.ask,B.ask)<=0:return f"{t} {a}/{b} UNUSABLE {q(A)} {q(B)}"
        nat=A.ask-B.bid;mid=(A.bid+A.ask-B.bid-B.ask)/2;cost=nat*100+1.3
        import numpy as np
        D=np.busday_count(now.date(),dt.date.fromisoformat(e))-(2 if e>"2027-02-01" else 1)-(0 if e<"2027-01-18" else 1)
        D=int(D); T=D/252; r=np.log(h/h.shift(1)).dropna(); v=float(r.tail(60).std()*252**.5)
        pay=lambda s:max(0,min(a-b,a-s))*100
        x=[S*math.exp(-v*v*T/2+v*T**.5*z) for z in Z]
        ev=sum(map(pay,x))/len(x);BE=a-nat
        H=(h.shift(-D)/h).dropna()*S; hv=sum(map(pay,H))/len(H)
        f=lambda L,s:sum(y<=L for y in s)/len(s)
        return f"{t:5}{e[5:]} {a}/{b}P S {S:.2f} legs {q(A)} {q(B)} nat {nat:.2f} mid {mid:.2f} cost ${cost:.0f} max+ ${(a-b)*100-cost:.0f} BE {BE:.2f} ({(BE/S-1)*100:+.1f}%) | rv60 {v*100:.0f}% iv_long {A.impliedVolatility*100:.0f} | LN: P(BE) {f(BE,x):.2f} P(max) {f(b,x):.2f} worth ${ev:.0f} ratio {ev/cost:.2f} | HIST D={D} nsep {len(H)//D}: P(BE) {f(BE,H):.2f} worth ${hv:.0f} ratio {hv/cost:.2f}"
    except Exception as x:return f"{t} {e} {a}/{b} ERR {x!r}"
print("pulled",now)
with ThreadPoolExecutor(5) as x:print("\n".join(x.map(go,C)))
