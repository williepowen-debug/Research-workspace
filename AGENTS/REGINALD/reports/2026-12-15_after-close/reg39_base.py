# REG-39 context, unscored: how often the 10-name basket (>=8 names) falls enough next session, or breaches -2.00% in any of the next 11 three-session windows
import yfinance as yf,pandas as pd,numpy as np
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
R={}
for t in B:
    h=yf.Ticker(t).history(start="2023-11-01",end="2026-12-15",auto_adjust=False); h.index=h.index.strftime("%Y-%m-%d"); R[t]=((h.Close+h.Dividends)/h.Close.shift(1)-1)*100
r=pd.DataFrame(R); m=r.mean(axis=1)[r.count(axis=1)>=8].dropna(); v=m.values
w3=np.array([v[i-2:i+1].sum() if i>1 else np.nan for i in range(len(v))])
print("days",len(v),m.index[0],m.index[-1],"daily sd %.2f"%v.std())
print("next session <= -0.74%%: all %.1f%% (%d)"%((v<=-.74).mean()*100,(v<=-.74).sum()))
two=v[1:]+v[:-1]
i=[k for k in range(1,len(v)-11) if v[k]+v[k-1]<=-1.0]
br=[min(min(w3[k+1:k+12]),9)<=-2 for k in i]; nx=[v[k+1]<=-.74 for k in i]
print("after a 2-session fall of 1.0%% or more: n=%d, next session <= -0.74%%: %d, any of next 11 windows <= -2.00%%: %d; dates %s"%(len(i),sum(nx),sum(br),[m.index[k] for k in i]))
