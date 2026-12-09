"""Curve move around the 12/09 FOMC from vendor 1-minute bars (NOT settlement, NOT official curve).
Base = last bar at or before 13:59 ET. Prints each later checkpoint that exists."""
import sys, warnings; warnings.filterwarnings("ignore")
import yfinance as yf, pandas as pd
T = {"^IRX": "13-week bill yield", "^FVX": "5Y yield", "^TNX": "10Y yield", "^TYX": "30Y yield",
     "ZT=F": "2Y note future (price)", "ZN=F": "10Y note future (price)", "ZB=F": "Bond future (price)", "UB=F": "Ultra bond future (price)"}
cps = ["13:59", "14:05", "14:15", "14:30", "14:45", "15:00", "15:15", "15:30", "15:45", "16:00"]
rows = {}
for t, nm in T.items():
    h = yf.Ticker(t).history(period="1d", interval="1m")
    if not len(h): print(t, "no bars"); continue
    h.index = h.index.tz_convert("America/New_York")
    vals = {}
    for c in cps:
        ts = pd.Timestamp(f"2026-12-09 {c}", tz="America/New_York")
        s = h["Close"][h.index <= ts]
        if len(s) and (ts - s.index[-1]).total_seconds() <= 300: vals[c] = (s.index[-1].strftime("%H:%M"), float(s.iloc[-1]))
    last = (h.index[-1].strftime("%H:%M"), float(h["Close"].iloc[-1]))
    base = vals.get("13:59")
    line = f"{t:6} {nm:26} base {base[1]:.3f}@{base[0]}" if base else f"{t:6} {nm:26} base n/a"
    for c in cps[1:]:
        if c in vals and base:
            d = vals[c][1] - base[1]
            line += f" | {c} {vals[c][1]:.3f} ({d*100:+.1f}bp)" if "yield" in nm else f" | {c} {vals[c][1]:.3f} ({d:+.3f})"
    line += f" | last {last[1]:.3f}@{last[0]}"
    print(line)
