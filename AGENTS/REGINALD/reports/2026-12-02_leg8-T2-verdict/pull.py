import sys, json, datetime
import yfinance as yf
tag = sys.argv[1]
basket = ["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
ctx = ["KRE","SPY","WAL","OZK","FLG","SBCF","IWM","KBWB","PFF","FCNCA","MTB","^VIX","^TNX","VLY","EGBN","BKU","AMTB","ZION","HYG"]
out = {"pulled": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "rows": {}, "divs": {}}
for t in basket + ctx:
    tk = yf.Ticker(t)
    h = tk.history(start="2026-11-20", end="2026-12-03", auto_adjust=False, actions=True)
    rows = {}
    for idx, r in h.iterrows():
        rows[idx.strftime("%Y-%m-%d")] = {"close": None if r["Close"] != r["Close"] else round(float(r["Close"]), 4), "vol": int(r["Volume"]) if r["Volume"]==r["Volume"] else None, "div": float(r.get("Dividends", 0.0))}
    out["rows"][t] = rows
json.dump(out, open(f"/tmp/claude-1000/-home-willi-Research-workspace-PROME/1032555a-2ed6-48bf-ae37-d19c04d1951e/scratchpad/bars/{tag}.json","w"), indent=1)
print("saved", tag, out["pulled"])
