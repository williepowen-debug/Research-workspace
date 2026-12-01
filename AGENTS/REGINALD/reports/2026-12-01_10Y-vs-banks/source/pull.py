import yfinance as yf, pandas as pd, io, urllib.request, sys
tick=["KRE","KBWB","IWM","SPY","^TNX","WAL","OZK","FLG","EGBN","VLY","ZION","CFG","HBAN","MTB","SSB","BKU","SBCF","CUBI","AMTB"]
d=yf.download(tick,start="2026-07-25",end="2026-12-02",auto_adjust=False,progress=False,group_by="column")
c=d["Close"]; c.to_csv("closes.csv")
print(c.tail(4).T.round(3))
for sid in ["DGS10","BAMLH0A0HYM2","DGS2"]:
    u=f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}&cosd=2026-07-25"
    r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"}),timeout=30).read().decode()
    open(f"{sid}.csv","w").write(r); print(sid, r.strip().splitlines()[-3:])
