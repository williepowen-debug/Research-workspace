# REG-38 settled grade, windows ending 12/04 to 12/11 (copied from ../2026-12-10_after-close/grade_settled.py,
# window 12/11 added, day read moved to 12/10 -> 12/11, bars end 12/14), on the PREDICTIONS.tsv letter:
# equal-weight mean of 3-session returns, Yahoo daily bars (yfinance, auto_adjust off),
# cash dividends with an ex-date inside (base, end] added back; a window counts if >=8 of 10 names
# have both bars; two decimals, rounded half away from zero.
# Time guard (MEMORY 12/08 lesson): refuses to run before 16:15 ET on the grade day.
import sys, json, urllib.request, datetime as dt
from zoneinfo import ZoneInfo
now = dt.datetime.now(ZoneInfo("America/New_York"))
if now < now.replace(hour=16, minute=15, second=0, microsecond=0):
    print("REFUSED: before 16:15 ET", now.strftime("%H:%M:%S")); sys.exit(2)
import yfinance as yf
from decimal import Decimal, ROUND_HALF_UP
B=["ZIONP","WAL-PA","OZKAP","VLYPO","VLYPP","CFG-PE","HBANL","HBANM","KEY-PI","TFC-PR"]
W={"2026-12-04":"2026-12-01","2026-12-07":"2026-12-02","2026-12-08":"2026-12-03","2026-12-09":"2026-12-04","2026-12-10":"2026-12-07","2026-12-11":"2026-12-08"}
print("pulled", now.strftime("%Y-%m-%d %H:%M:%S"), "ET")
def bars(t):
    h=yf.Ticker(t).history(start="2026-11-25",end="2026-12-14",auto_adjust=False)
    if h.index.tz is not None: h.index=h.index.tz_localize(None)
    h.index=[x.strftime("%Y-%m-%d") for x in h.index]; return h
H={t:bars(t) for t in B+["PFF","KRE","WAL","SPY","HYG","^VIX","^TNX","IWM","KBWB","KBE","XLF"]}
for end,base in W.items():
    rs=[]
    print(f"\n=== window {base} -> {end}")
    for t in B:
        h=H[t]
        if base not in h.index or end not in h.index: print(f"{t:7s} MISSING bar"); continue
        c0=h.loc[base,"Close"]; c1=h.loc[end,"Close"]
        d=h["Dividends"]; div=sum(v for k,v in d.items() if base<k<=end and v)
        r=((c1+div)/c0-1)*100; rs.append(r)
        print(f"{t:7s} {c0:.3f} -> {c1:.3f} div {div:.4f} {r:+.3f}% vol_end {int(h.loc[end,'Volume'])}")
    m=sum(rs)/len(rs)
    print(f"n={len(rs)} counted={len(rs)>=8} mean {m:+.4f}% rounded {Decimal(str(m)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP):+}% TRUE={float(Decimal(str(m)).quantize(Decimal('0.01'),rounding=ROUND_HALF_UP))<=-2.00}")
    for e in ["PFF","HYG","KRE","SPY"]:
        h=H[e]; print(f"{e:4s} {h.loc[base,'Close']:.2f} -> {h.loc[end,'Close']:.2f} {(h.loc[end,'Close']/h.loc[base,'Close']-1)*100:+.2f}%")
print("\n=== day 12/10 -> 12/11 per name")
dd=[]
for t in B:
    h=H[t]
    if "2026-12-10" in h.index and "2026-12-11" in h.index:
        r=(h.loc["2026-12-11","Close"]/h.loc["2026-12-10","Close"]-1)*100; dd.append(r); print(f"{t:7s} {r:+.3f}%")
print(f"basket day mean {sum(dd)/len(dd):+.3f}% (n={len(dd)})")
print()
for t in ["KRE","WAL","SPY","IWM","KBWB","KBE","XLF","PFF","HYG","^VIX","^TNX"]:
    h=H[t]; print(f"{t:5s} last {h.index[-1]} close {h['Close'].iloc[-1]:.3f} prev {h['Close'].iloc[-2]:.3f} day {(h['Close'].iloc[-1]/h['Close'].iloc[-2]-1)*100:+.2f}% vol {int(h['Volume'].iloc[-1])}")
print("\n=== Nasdaq witness (secondaryData = 4:00 PM close)")
for t in ["KRE","WAL"]:
    for cls in ("etf","stocks"):
        try:
            req=urllib.request.Request(f"https://api.nasdaq.com/api/quote/{t}/info?assetclass={cls}",headers={"User-Agent":"Mozilla/5.0","Accept":"application/json"})
            d=json.load(urllib.request.urlopen(req,timeout=25)).get("data")
            if d: print(t, json.dumps({"primary":d.get("primaryData"),"secondary":d.get("secondaryData"),"status":d.get("marketStatus")})); break
        except Exception as e: print(t, cls, "ERR", e)
