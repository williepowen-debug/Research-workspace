#!/usr/bin/env python3
"""Freeze the price inputs for the CARL-DR-3 rebuild (RED-25). Public Yahoo data via yfinance, $0.
Writes data/prices_daily_adj.csv (daily adjusted closes) and data/prices_hourly_20261001.csv
(hourly bars for 2026-10-01, because the original 10/01 pull's last row was INTRADAY)."""
import pathlib, yfinance as yf
from cohorts import NAMES, ETFS
D = pathlib.Path(__file__).parent / "data"
tick = NAMES + ETFS
K = dict(progress=False, threads=4)
raw = yf.download(tick + ["CRMTQ"], start="2022-12-01", end="2026-10-02", auto_adjust=False, **K)
px = raw["Adj Close"].copy(); un = raw["Close"].copy()
for f in (px, un):                       # CRMT was renamed CRMTQ after the 10/01 report
    f["CRMT"] = f["CRMTQ"]
px, un = px[tick], un[tick]
px.to_csv(D / "prices_daily_adj.csv", float_format="%.8g")
print("daily", px.shape, px.index[0].date(), px.index[-1].date(), "NaN cells:", int(px.isna().sum().sum()))
h = yf.download(tick, start="2026-10-01", end="2026-10-02", interval="60m", auto_adjust=False, **K)["Open"][tick]
h = h * (px.loc["2026-10-01"] / un.loc["2026-10-01"])      # put bars on the daily adjusted basis
for t in tick:                           # hourly bars are not restated for splits after the bar date; daily history is
    sp = yf.Ticker("CRMTQ" if t == "CRMT" else t).splits
    f = sp[sp.index > "2026-10-02"].prod() if len(sp) else 1.0
    if f != 1.0:
        print("split after 10/01:", t, f); h[t] = h[t] / f
gap = (h / px.loc["2026-10-01"] - 1).abs().max()
assert (gap < 0.15).all(), gap[gap >= 0.15]
h.index = h.index.tz_convert("America/New_York").strftime("%H:%M")
h.to_csv(D / "prices_hourly_open_20261001_ET.csv", float_format="%.8g")
print("hourly opens", h.shape, list(h.index), "NaN cells:", int(h.isna().sum().sum()))
