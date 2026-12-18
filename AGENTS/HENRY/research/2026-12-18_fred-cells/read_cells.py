"""Official 12/17 cells (D:L1742 leg 1): FRED, Nasdaq historical KRE/RSP, vendor bars beside them. One request per URL, no retry."""
import io, json, subprocess, urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from zoneinfo import ZoneInfo
import pandas as pd, yfinance as yf
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
print("START", now())
S = ["SP500", "VIXCLS", "BAMLH0A0HYM2", "BAMLH0A1HYBB", "BAMLH0A2HYB", "BAMLH0A3HYC", "BAMLC0A0CM", "DGS10"]
def fred(s):
    r = subprocess.run(["curl", "-s", "--max-time", "40", f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}&cosd=2026-12-07"], capture_output=True, text=True)
    return s, r.stdout
with ThreadPoolExecutor(3) as ex:
    for s, t in ex.map(fred, S):
        print("FRED", s, " | ".join(l for l in t.strip().splitlines()[1:]) or "EMPTY")
print("FRED done", now())
def get(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=25))
for t in ["KRE", "RSP"]:
    try:
        d = get(f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf&fromdate=2026-12-15&todate=2026-12-18&limit=10").get("data") or {}
        print(t, "nasdaq historical", now(), json.dumps((d.get("tradesTable") or {}).get("rows")))
    except Exception as e:
        print(t, "nasdaq historical FAILED", type(e).__name__, e)
for t in ["^GSPC", "^VIX", "KRE", "RSP", "HYG", "JNK", "LQD", "IWM", "QQQ", "SMH", "KBWB"]:
    c = yf.Ticker(t).history(period="7d", auto_adjust=False)["Close"].dropna()
    print(f"VENDOR {t:6s}", " | ".join(f"{i.date()} {v:.4f}" for i, v in c.tail(3).items()), f"| last chg {100*(c.iloc[-1]/c.iloc[-2]-1):+.2f}%")
print("END", now(), "(the 12/18 vendor row is intraday, not a close, if read before 16:00 ET)")
