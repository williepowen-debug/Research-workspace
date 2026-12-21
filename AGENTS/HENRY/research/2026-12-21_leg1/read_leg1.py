"""12/21 leg 1 (D:L1759): official 12/18 cells. FRED through fetch.py (keyed host api.stlouisfed.org; the chart host is a stop since 12/19 and is NOT contacted). Nasdaq historical: one request per URL, no retry."""
import json, subprocess, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
import yfinance as yf
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
print("START", now())
for s in ["SP500", "VIXCLS", "BAMLH0A0HYM2", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A3HYC", "DGS10"]:
    r = subprocess.run(["../../../.venv/bin/python", "fetch.py", "fred", s, "--json"], cwd="FORGE/tools/market-data", capture_output=True, text=True)
    try:
        obs = json.loads(r.stdout)["observations"][:3]
        print(f"FRED {s:13s} {now()} " + " | ".join(f"{o['date']} {o['value']}" for o in obs))
    except Exception as e:
        print("FRED", s, now(), "FAILED", r.stdout[:200], r.stderr[:200])
def get(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=25))
for t in ["KRE", "RSP"]:
    u = f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf&fromdate=2026-12-16&todate=2026-12-21&limit=10"
    try:
        d = get(u).get("data") or {}
        print(t, "historical", now(), json.dumps((d.get("tradesTable") or {}).get("rows")))
    except Exception as e:
        print(t, "historical", now(), "FAILED", type(e).__name__, e)
for t in ["KRE", "RSP"]:
    h = yf.Ticker(t).history(period="5d", auto_adjust=False)
    print(t, "vendor daily", now(), [(str(i.date()), round(c, 4)) for i, c in h["Close"].tail(3).items()], "| dividends col", [(str(i.date()), round(x, 4)) for i, x in h["Dividends"].tail(3).items()])
print("KRE dividend history", [(str(k.date()), round(x, 4)) for k, x in yf.Ticker("KRE").dividends.tail(5).items()])
print("END", now())
