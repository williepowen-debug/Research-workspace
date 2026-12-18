"""Is the vendor's next-day figure the exchange's settlement-window price? Compare minute bars (Yahoo, MIRROR) at each metal's
COMEX settlement window (copper 12:59-13:00 ET, gold 13:29-13:30, silver 13:24-13:25) with the 17:01 last trade and the re-read daily bar."""
import yfinance as yf, datetime
print("read", datetime.datetime.now().astimezone().isoformat(timespec="seconds"))
for t, w, n in (("HGH27.CMX", ("12:58", "13:00"), 4), ("GCG27.CMX", ("13:28", "13:30"), 2), ("SIH27.CMX", ("13:23", "13:25"), 3)):
    k = yf.Ticker(t); m = k.history(period="5d", interval="1m")["Close"].tz_convert("America/New_York"); d = k.history(period="10d")["Close"]
    for day in ("2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"):
        x = m[m.index.strftime("%Y-%m-%d") == day]; hm = x.index.strftime("%H:%M")
        s = x[(hm >= w[0]) & (hm <= w[1])]; l = x[hm < "17:00"]; b = d[d.index.strftime("%Y-%m-%d") == day]
        print(t, day, "settle window", [round(float(v), n) for v in s], "| last before 17:00", round(float(l.iloc[-1]), n) if len(l) else None, "| daily bar now", round(float(b.iloc[-1]), n) if len(b) else None)
