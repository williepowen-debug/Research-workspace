"""12/21 close reads (D:L1759 leg 2), read Tue 12/22 pre-open: vendor daily bars, Nasdaq's closing display, Nasdaq historical. One request per Nasdaq URL, no retry."""
import json, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
import yfinance as yf
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
print("START", now())
for t in ["KRE", "RSP", "SPY", "^GSPC", "^VIX", "^VIX9D", "^VIX3M", "HYG", "JNK", "QQQ", "SMH", "ORCL", "KBE", "KBWB", "IWM", "LQD", "TLT", "ORCL"]:
    h = yf.Ticker(t).history(period="5d", auto_adjust=False)
    r = h[["Open", "High", "Low", "Close", "Volume"]].tail(3)
    c = h["Close"]
    print(f"{t:7s} {c.index[-1].date()} close {c.iloc[-1]:.4f} prior {c.index[-2].date()} {c.iloc[-2]:.4f} chg {100*(c.iloc[-1]/c.iloc[-2]-1):+.3f}% low {r['Low'].iloc[-1]:.4f} high {r['High'].iloc[-1]:.4f} vol {int(r['Volume'].iloc[-1])}")
print("VENDOR", now())
m = yf.Ticker("KRE").history(start="2026-12-21", end="2026-12-22", interval="1m", auto_adjust=False, prepost=False)
print("KRE 1m last bars:\n", m[["High", "Low", "Close", "Volume"]].tail(3).to_string())
print("KRE minutes with low < 60:", int((m["Low"] < 60).sum()), [i.strftime("%H:%M") for i in m.index[m["Low"] < 60]][:12])
def get(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=25))
for t in ["KRE", "RSP"]:
    for k, u in [("display", f"https://api.nasdaq.com/api/quote/{t}/info?assetclass=etf"),
                 ("historical", f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf&fromdate=2026-12-17&todate=2026-12-22&limit=10")]:
        try:
            d = (get(u).get("data") or {})
            if k == "display":
                print(t, k, now(), json.dumps({x: d.get(x) for x in ("marketStatus", "primaryData", "secondaryData")}))
            else:
                print(t, k, now(), json.dumps((d.get("tradesTable") or {}).get("rows")))
        except Exception as e:
            print(t, k, now(), "FAILED", type(e).__name__, e)
print("END", now())
v = yf.Ticker("^VIX"); i = v.history(start="2026-12-21", end="2026-12-22", interval="1m")["Close"]
print("VIX last minute bar", i.index[-1], round(i.iloc[-1], 2), "| regularMarketTime", datetime.fromtimestamp(v.info.get("regularMarketTime", 0), ZoneInfo("America/New_York")))
import subprocess
print("TREASURY", now(), subprocess.run(["curl", "-s", "--max-time", "30", "-A", "Mozilla/5.0", "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/2026/all?type=daily_treasury_yield_curve&field_tdr_date_value=2026&page&_format=csv"], capture_output=True, text=True).stdout[:420])
print("KRE dividends", [(str(k.date()), round(x, 4)) for k, x in yf.Ticker("KRE").dividends.tail(6).items()])
