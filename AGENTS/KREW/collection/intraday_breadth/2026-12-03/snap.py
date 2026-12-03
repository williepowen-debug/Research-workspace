#!/usr/bin/env python3
"""Descriptive intraday snapshot of KRE's holdings vs their 12/02 close: breadth, weighted contribution, largest movers. One batched Yahoo request (1-minute bars, today). Nothing graded."""
import pathlib, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; RB = HERE.parents[1] / "rebalance/2026-12-18"
h = pd.read_excel(RB / "source/holdings-daily-us-en-kre.xlsx", header=4, dtype=str).dropna(subset=["Identifier"])
h = h[h.Ticker.str.strip().ne("-")]; h["Ticker"] = h.Ticker.str.strip(); h["w"] = h.Weight.astype(float)
prev = {t: pd.read_csv(RB / f"source/px/{t}.csv", index_col=0, parse_dates=True).Close.iloc[-1] for t in h.Ticker if (RB / f"source/px/{t}.csv").exists()}
stamp = pd.Timestamp.now(tz="America/New_York").strftime("%Y-%m-%d %H:%M ET")
tick = sorted(prev) + ["KRE", "KBWB", "SPY"]
d = yf.download([t.replace(".", "-") for t in tick], period="1d", interval="1m", auto_adjust=False, progress=False, group_by="ticker", threads=False)
last = {}
for t in tick:
    try: s = d[t.replace(".", "-")]["Close"].dropna(); last[t] = (s.iloc[-1], s.index[-1].tz_convert("America/New_York").strftime("%H:%M"))
    except Exception: pass
d.to_csv(HERE / f"bars_{stamp[:10]}_{stamp[11:13]}{stamp[14:16]}.csv")
h = h[h.Ticker.isin(last) & h.Ticker.isin(prev)].copy()
h["prev"] = h.Ticker.map(prev); h["now"] = h.Ticker.map(lambda t: last[t][0]); h["bar"] = h.Ticker.map(lambda t: last[t][1])
h["chg"] = (h.now / h.prev - 1) * 100; h["contrib"] = h.w * h.chg / 100
h[["Ticker", "Name", "w", "prev", "now", "bar", "chg", "contrib"]].sort_values("chg").to_csv(HERE / f"snapshot_{stamp[11:13]}{stamp[14:16]}.csv", index=False, float_format="%.4f")
print(f"read {stamp}; {len(h)} holdings with a 12/02 close and a bar today; weights State Street 12/02")
kprev = 68.45
print(f"KRE {last['KRE'][0]:.2f} ({(last['KRE'][0]/kprev-1)*100:+.2f}%, bar {last['KRE'][1]}); weighted sum of holdings {h.contrib.sum():+.2f}% ; KBWB bar {last.get('KBWB',('?','?'))[1]}")
print(f"down {int((h.chg<0).sum())}, up {int((h.chg>0).sum())}, flat {int((h.chg==0).sum())}; median {h.chg.median():+.2f}%; down 3%+: {int((h.chg<=-3).sum())}; down 5%+: {int((h.chg<=-5).sum())}; down 10%+: {int((h.chg<=-10).sum())}")
top = h.nsmallest(12, "chg"); print("largest decliners:"); print(top[["Ticker", "Name", "w", "chg", "contrib", "bar"]].round(3).to_string(index=False))
c = h.sort_values("contrib"); print(f"10 largest negative contributions sum {c.head(10).contrib.sum():+.3f} pts of {h.contrib.sum():+.3f}")
print("largest gainers:"); print(h.nlargest(4, "chg")[["Ticker", "w", "chg"]].round(3).to_string(index=False))
