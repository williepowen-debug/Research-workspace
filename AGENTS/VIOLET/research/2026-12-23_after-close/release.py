#!/usr/bin/env python3
"""VIX, 10-year and S&P future around the 08:30 ET 12/23 releases. Yahoo 5-minute bars, converted to ET; a bar labelled 08:25 CLOSES at 08:30."""
import yfinance as yf, datetime as dt
print("read", dt.datetime.now().isoformat(timespec="seconds"))
for t in ("^VIX", "ES=F", "^TNX", "^VIX9D"):
    c = yf.Ticker(t).history(period="1d", interval="5m", prepost=True)["Close"].dropna(); c.index = c.index.tz_convert("America/New_York")
    c = c[c.index.date == dt.date(2026, 12, 23)]
    out = []
    for h in ("07:30", "08:00", "08:30", "08:35", "08:40", "08:50", "09:00", "09:30", "10:00", "11:00", "12:00", "14:00", "15:00", "16:00", "16:15"):
        x = c[c.index + dt.timedelta(minutes=5) <= f"2026-12-23 {h}:00-05:00"]
        if len(x): out.append(f"{h} {x.iloc[-1]:.2f}")
    print(t, "first bar", c.index[0].strftime("%H:%M"), "last bar", c.index[-1].strftime("%H:%M"), "|", " ".join(out))
