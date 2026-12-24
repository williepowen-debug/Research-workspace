"""12/24 half day: when did each metal stop trading, and where was price in the vendor's minute bars? Yahoo, MIRROR.
Shows the last minutes, the usual settlement windows and candidate early windows. Copied in part from ../2026-12-18_close_1218/intraday_check.py."""
import yfinance as yf, datetime
print("read", datetime.datetime.now().astimezone().isoformat(timespec="seconds"))
for t, n in (("HGH27.CMX", 4), ("GCG27.CMX", 2), ("SIH27.CMX", 3), ("PLF27.NYM", 1), ("PLJ27.NYM", 1), ("PAH27.NYM", 1)):
    k = yf.Ticker(t); m = k.history(period="2d", interval="1m", prepost=True)["Close"].tz_convert("America/New_York"); d = k.history(period="10d")["Close"]
    x = m[m.index.strftime("%Y-%m-%d") == "2026-12-24"]; hm = x.index.strftime("%H:%M")
    print(t, "minutes", len(x), "first", x.index[0].strftime("%H:%M"), "last", [(i.strftime("%H:%M"), round(float(v), n)) for i, v in x.iloc[-3:].items()], "| daily bar", {str(i.date()): round(float(v), n) for i, v in d.iloc[-2:].items()})
    for a, b in (("11:58", "12:01"), ("12:13", "12:15"), ("12:28", "12:30"), ("12:43", "12:45"), ("12:58", "13:00"), ("13:03", "13:05"), ("13:23", "13:30"), ("13:42", "13:45")):
        y = x[(hm >= a) & (hm <= b)]; print("   ", a, b, [round(float(v), n) for v in y])
    print("    10:00-close range", round(float(x[hm >= "10:00"].min()), n), round(float(x[hm >= "10:00"].max()), n))
