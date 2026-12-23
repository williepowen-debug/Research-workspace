"""12/23 close reads (D:L1830). DATA FAULT 12/23: vendor histories lost their 12/22 bars, so one-day changes use the 12/22 closes saved on 12/22 (../2026-12-22_1222-close/read_close_output.txt), never the vendor's previous row. One request per Nasdaq URL, no retry."""
import json, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
import yfinance as yf
P={"KRE":60.61,"RSP":214.52,"SPY":728.70,"^GSPC":7318.07,"^VIX":17.35,"^VIX9D":15.00,"^VIX3M":20.13,"HYG":76.12,"JNK":91.11,"QQQ":669.19,"SMH":443.85,"ORCL":118.06,"KBE":56.70,"KBWB":78.60,"IWM":265.58,"LQD":102.92,"TLT":79.88}
now = lambda: datetime.now(ZoneInfo("America/New_York")).strftime("%Y-%m-%d %H:%M:%S ET")
print("START", now())
for t in ["KRE", "RSP", "SPY", "^GSPC", "^VIX", "^VIX9D", "^VIX3M", "HYG", "JNK", "QQQ", "SMH", "ORCL", "KBE", "KBWB", "IWM", "LQD", "TLT"]:
    h = yf.Ticker(t).history(period="5d", auto_adjust=False)
    r = h[["Open", "High", "Low", "Close", "Volume"]].tail(3)
    c = h["Close"]
    has = "2026-12-22" in [str(x.date()) for x in c.index]
    print(f"{t:7s} {c.index[-1].date()} close {c.iloc[-1]:.4f} | 12/22 row in vendor history: {has} | chg vs saved 12/22 {P[t]}: {100*(c.iloc[-1]/P[t]-1):+.3f}% low {r['Low'].iloc[-1]:.4f} high {r['High'].iloc[-1]:.4f} vol {int(r['Volume'].iloc[-1])}")
print("VENDOR", now())
m = yf.Ticker("KRE").history(start="2026-12-23", end="2026-12-24", interval="1m", auto_adjust=False, prepost=False)
print("KRE 1m last bars:\n", m[["High", "Low", "Close", "Volume"]].tail(3).to_string())
print("KRE minutes with low < 60:", int((m["Low"] < 60).sum()), [i.strftime("%H:%M") for i in m.index[m["Low"] < 60]][:12])
def get(u):
    q = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    return json.load(urllib.request.urlopen(q, timeout=25))
for t in ["KRE", "RSP", "SPY"]:
    for k, u in [("display", f"https://api.nasdaq.com/api/quote/{t}/info?assetclass=etf"),
                 ("historical", f"https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf&fromdate=2026-12-21&todate=2026-12-24&limit=10")]:
        try:
            d = (get(u).get("data") or {})
            if k == "display":
                print(t, k, now(), json.dumps({x: d.get(x) for x in ("marketStatus", "primaryData", "secondaryData")}))
            else:
                print(t, k, now(), json.dumps((d.get("tradesTable") or {}).get("rows")))
        except Exception as e:
            print(t, k, now(), "FAILED", type(e).__name__, e)
print("END", now())
v = yf.Ticker("^VIX")
print("VIX regularMarketTime", datetime.fromtimestamp(v.info.get("regularMarketTime", 0), ZoneInfo("America/New_York")), v.info.get("regularMarketPrice"), "previousClose", v.info.get("regularMarketPreviousClose"))
g = yf.Ticker("^GSPC").info
print("SPX regularMarketTime", datetime.fromtimestamp(g.get("regularMarketTime", 0), ZoneInfo("America/New_York")), g.get("regularMarketPrice"), "previousClose", g.get("regularMarketPreviousClose"))
print("KRE dividends", [(str(k.date()), round(x, 4)) for k, x in yf.Ticker("KRE").dividends.tail(2).items()])
