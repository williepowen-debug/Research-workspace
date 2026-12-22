"""10Y par context for the 12/21 red cross. Treasury par from WALTER's saved copy of the 2026 CSV (read 12/21 22:05Z; my own 12/22 08:08 ET pull of the same URL matches the top rows). History: vendor ^TNX closes, base rates only."""
import pandas as pd, yfinance as yf, numpy as np
t=pd.read_csv("AGENTS/WALTER/research/2026-12-21_followups/treasury-par-2026.csv"); t["Date"]=pd.to_datetime(t["Date"]); t=t.set_index("Date").sort_index()
y=t["10 Yr"]; print("rows",len(t),t.index[0].date(),t.index[-1].date())
over=y[y>5.0]; print("closes over 5.0 in 2026:",len(over)); print([(str(d.date()),v) for d,v in over.items()])
print("2026 high",y.max(),y.idxmax().date()); print(t[["2 Yr","5 Yr","10 Yr","30 Yr"]].tail(12))
ups=[(d,v) for d,p,v in zip(y.index[1:],y[:-1],y[1:]) if p<=5.0<v]; print("up-crosses:")
for d,v in ups:
    i=y.index.get_loc(d); r=y.iloc[i:]; b=(r<=5.0).to_numpy(); n=int(b.argmax()) if b.any() else len(r); print(d.date(),v,"closes over before first <=5.0:",n,"max next 7:",y.iloc[i:i+8].max())
x=yf.Ticker("^TNX").history(period="max",auto_adjust=False)["Close"].dropna(); x.index=x.index.tz_localize(None)
x=x[:"2026-12-21"]
print("TNX last",x.index[-1].date(),round(x.iloc[-1],3))
h=7
for lab,s in (("2010",x["2010":]),("2022",x["2022":])):
    end=(s.shift(-h)-s).dropna(); mx=(pd.concat([s.shift(-i) for i in range(1,h+1)],axis=1).max(axis=1,skipna=False)-s).dropna()
    f=pd.concat([s.shift(-i) for i in range(1,h+1)],axis=1).dropna(); f=f.sub(s.loc[f.index],axis=0)
    print(lab,"n",len(end),"P(7th close still over 5.0: change>=-1bp)",round((end>=-.0149).mean(),3),"P(at least one close <=5.0)",round((f.min(axis=1)<=-.0151).mean(),3),"P(any close >=5.10)",round((mx>=.0751).mean(),3),"P(any close <=4.90)",round((f.min(axis=1)<=-.1151).mean(),3))
d=(x.shift(-1)-x).dropna()
for lab,s in (("2010",d["2010":]),("2022",d["2022":])): print(lab,"next close still over 5.0 (change >= -1bp):",round((s>=-.0149).mean(),3),"n",len(s))
s=yf.Ticker("^GSPC").history(start="2026-01-01",end="2026-12-22")["Close"]; s.index=s.index.tz_localize(None).normalize()
j=pd.concat([y,s],axis=1,keys=["y","s"]).dropna(); r=j.s.pct_change()*100; o=j.y.shift(1)>5.0
print("S&P next-session mean % after a close over 5.0:",round(r[o].mean(),3),"n",int(o.sum()),"| other 2026 days:",round(r[~o].mean(),3),"| 10Y on 10/06 record:",j.y["2026-10-06"])
a,b=r[o].dropna(),r[~o].dropna(); print("same test: median",round(a.median(),3),"vs",round(b.median(),3),"| t on the mean gap",round((a.mean()-b.mean())/np.sqrt(a.var()/len(a)+b.var()/len(b)),2))
