"""D:L1710: FRED cells through 12/16 and Nasdaq historical KRE/RSP. One request per URL, no retry. No 12/17 close is read."""
import json, subprocess, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
for s in ["SP500", "VIXCLS", "BAMLH0A0HYM2", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A3HYC"]:
    r = subprocess.run(["curl", "-s", "--max-time", "30", "-w", "\nHTTP %{http_code}", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2026-12-07"], capture_output=True, text=True)
    print(s, now(), r.stdout.strip().splitlines()[1:])
def get(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=25))
for t in ["KRE", "RSP"]:
    u = f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf&fromdate=2026-12-10&todate=2026-12-16&limit=10"
    try:
        print(t, "nasdaq historical", now(), json.dumps(((get(u).get("data") or {}).get("tradesTable") or {}).get("rows")))
    except Exception as e:
        print(t, "nasdaq historical", now(), "FAILED", type(e).__name__, e)
import yfinance as yf
for t in ["KRE", "RSP", "^GSPC", "^VIX", "HYG", "JNK", "QQQ", "SMH", "ORCL", "SPY"]:
    c = yf.Ticker(t).history(start="2026-12-14", end="2026-12-17", auto_adjust=False)["Close"]
    print(t, "vendor daily bars to 12/16", now(), {str(i.date()): round(v, 4) for i, v in c.items()})
