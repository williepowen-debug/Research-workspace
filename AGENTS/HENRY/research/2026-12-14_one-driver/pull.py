import yfinance as yf, subprocess, pandas as pd, sys, io, datetime as dt
out="/home/willi/Research-workspace/AGENTS/HENRY/research/2026-12-14_one-driver/data"
import os; os.makedirs(out,exist_ok=True)
tk=["KRE","KBWB","QQQ","SMH","ORCL","SPY","HYG","^VIX","DX-Y.NYB","JPY=X"]
df=yf.download(tk,start="2026-08-01",end="2026-12-15",auto_adjust=False,progress=False,group_by="column")
c=df["Close"]; c.to_csv(f"{out}/vendor_close.csv")
a=df["Adj Close"]; a.to_csv(f"{out}/vendor_adjclose.csv")
print(c.tail(13).round(3).to_string())
for t in ["KRE","KBWB","QQQ","SMH","ORCL","SPY","HYG"]:
    d=yf.Ticker(t).dividends
    d=d[d.index>="2026-08-01"]
    print(t,"divs:",[(str(i.date()),round(v,4)) for i,v in d.items()])
for s in ["BAMLH0A0HYM2","BAMLH0A1HYBB","BAMLH0A3HYC","DGS2","DGS10","DGS30","VIXCLS","DTWEXBGS","DEXJPUS","SOFR","IORB"]:
    r=subprocess.run(["curl","-s","--max-time","30",f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2026-08-01"],capture_output=True,text=True)
    open(f"{out}/fred_{s}.csv","w").write(r.stdout)
    lines=r.stdout.strip().splitlines()
    print(s, len(lines)-1, "rows; last:", lines[-3:])
