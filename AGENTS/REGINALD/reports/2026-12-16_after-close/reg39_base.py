# REG-39 context, unscored. Basket ex KEY-PI (redeemed 12/15). How often does any of the next 10 three-session
# windows reach -2.00% or lower, given the last two sessions summed to about tonight's figure? Yahoo bars, dividends added back.
import yfinance as yf,pandas as pd,numpy as np,datetime as dt
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","TFC-PR"]
MAN={"WAL-PA":0.5225}
R={}
for t in B:
    h=yf.Ticker(t).history(start="2023-11-01",end="2026-12-17",auto_adjust=False); h.index=h.index.strftime("%Y-%m-%d")
    if t in MAN and not h.loc["2026-12-15","Dividends"]: h.loc["2026-12-15","Dividends"]=MAN[t]
    R[t]=((h.Close+h.Dividends)/h.Close.shift(1)-1)*100
r=pd.DataFrame(R); m=r.mean(axis=1)[r.count(axis=1)>=8].dropna(); v=m.values
print("pulled",dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),"days",len(v),m.index[0],m.index[-1]); print("last five sessions",{k:round(x,2) for k,x in m.tail(5).items()})
w3=np.array([v[i-2:i+1].sum() if i>1 else np.nan for i in range(len(v))]); N=10
lab=m.index
def run(mask,txt):
    i=[k for k in range(2,len(v)-N) if mask(k)]
    br=[np.nanmin(w3[k+1:k+N+1])<=-1.995 for k in i]
    print(f"{txt}: starts {len(i)} (overlapping), any of the next {N} windows at or below -2.00%: {sum(br)} = {np.mean(br):.1%}")
two=v[-1]+v[-2]; print("last two sessions sum %.2f"%two)
run(lambda k:True,"all"); run(lambda k:lab[k]>="2025-01-01","since 2025")
run(lambda k:v[k]+v[k-1]<=-.5,"after two sessions summing to -0.5% or lower")
run(lambda k:w3[k]<=-.85,"after a three-session window of -0.85% or lower")
run(lambda k:w3[k]<=-.85 and lab[k]>="2025-01-01","same, since 2025")
