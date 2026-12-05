"""Three more views for Will's whiteboard (2026-12-04 evening): weekly 3y, hourly 1 month, leadership ratios. Descriptive only.
Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/charts/2026-12-04_chart-read/views.py"""
import pandas as pd, numpy as np
P = "AGENTS/QUBE/collection/prices/"; S = "AGENTS/QUBE/collection/charts/2026-12-04_chart-read/sources/"
rd = lambda t: pd.read_csv(P + f"{t}.csv", index_col=0, parse_dates=True)
q = rd("QQQ"); c = q.Close; r = lambda x: round(float(x), 2)
# ---- weekly ----
w = q.resample("W-FRI").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna()
w["S10"] = w.Close.rolling(10).mean(); w["S40"] = w.Close.rolling(40).mean()
w3 = w["2023-12-01":]
print("WEEKLY bars", len(w3), w3.index[0].date(), "to", w3.index[-1].date())
win = 8; piv = []
for i in range(win, len(w) - win):
    seg = w.Close.iloc[i - win:i + win + 1]
    if w.index[i] < pd.Timestamp("2023-12-01"): continue
    if w.Close.iloc[i] == seg.max(): piv.append((w.index[i].date(), "H", r(w.Close.iloc[i])))
    if w.Close.iloc[i] == seg.min(): piv.append((w.index[i].date(), "L", r(w.Close.iloc[i])))
print("weekly pivots (+/-8 weeks, close):", piv)
print("S40 now", r(w.S40.iloc[-1]), "S40 4 weeks ago", r(w.S40.iloc[-5]), "S10", r(w.S10.iloc[-1]))
print("weeks closed under S40 in a row:", int((w.Close < w.S40)[::-1].cumprod().sum()))
d = w.Close.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean(); wr = 100 - 100/(1 + up/dn)
print("weekly RSI14 now", r(wr.iloc[-1]), "at 11/20 week", r(wr.loc["2026-11-20"]), "min since 2023-12", r(wr["2023-12-01":].min()), wr["2023-12-01":].idxmin().date())
m = c.resample("ME").last(); s10m = m.rolling(10).mean()
print("monthly vs 10m avg:", [(i.strftime("%Y-%m"), r(a), r(b)) for i, a, b in zip(m.index[-6:], m[-6:], s10m[-6:])])
print("12m return", r((c.iloc[-1] / c[:"2025-12-04"].iloc[-1] - 1) * 100))
# rally 3/30 -> 10/06 retracement levels
lo, hi = 558.28, 759.66
print("rally 558.28->759.66 retracements", {f: r(hi - (hi - lo) * f) for f in (0.382, 0.5, 0.618, 0.786)}, "fall retraced", r((hi - 608.45) / (hi - lo) * 100))
# prior lows 2025: weekly closes in 2025-2026 under 620
print("2025-04 low week", w["2025-03-01":"2025-06-01"].Close.idxmin().date(), r(w["2025-03-01":"2025-06-01"].Close.min()))
# ---- hourly ----
h = pd.read_csv(S + "yahoo_QQQ_60m_1mo.csv", index_col=0); h.index = pd.to_datetime(h.index, utc=True).tz_convert("America/New_York")
print("HOURLY bars", len(h), h.index[0], h.index[-1])
hc = h.Close
print("hourly high since 11/20", r(h["2026-11-21":].High.max()), h["2026-11-21":].High.idxmax())
for day in ("2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04"):
    dd = h.loc[day]; print(day, "high", r(dd.High.max()), "at", dd.High.idxmax().strftime("%H:%M"), "low", r(dd.Low.min()), "at", dd.Low.idxmin().strftime("%H:%M"), "close", r(dd.Close.iloc[-1]))
# hourly swing lows inside rebound (close basis, +/-5 bars)
hw = 5; hp = []
hh = hc["2026-11-20":]
for i in range(hw, len(hh) - hw):
    seg = hh.iloc[i - hw:i + hw + 1]
    if hh.iloc[i] == seg.max(): hp.append((hh.index[i].strftime("%m-%d %H:%M"), "H", r(hh.iloc[i])))
    if hh.iloc[i] == seg.min(): hp.append((hh.index[i].strftime("%m-%d %H:%M"), "L", r(hh.iloc[i])))
print("hourly pivots since 11/20 (+/-5 bars):", hp)
# hourly 20/50 EMA
e20, e50 = hc.ewm(span=20, adjust=False).mean(), hc.ewm(span=50, adjust=False).mean(); print("hourly EMA20", r(e20.iloc[-1]), "EMA50", r(e50.iloc[-1]))
# rising rebound trend line on hourly closes through 11/20 low hour and 11/25 low
print("hourly 11/20 low close", r(hh["2026-11-20"].min()), hh["2026-11-20"].idxmin(), "; 11/24-25 low", r(hh["2026-11-24":"2026-11-25"].min()), hh["2026-11-24":"2026-11-25"].idxmin())
# anchored VWAP on DAILY bars (hourly volume for 12/04 is 6.8x the daily figure: vendor defect)
tp = (q.High + q.Low + q.Close) / 3
for a in ("2026-10-06", "2026-11-20"):
    seg = q[a:]; vw = (tp[a:] * seg.Volume).cumsum() / seg.Volume.cumsum(); print("anchored VWAP (daily bars) from", a, r(vw.iloc[-1]))
# overnight vs session over the month (daily bars)
o = (q.Open / q.Close.shift() - 1)["2026-11-05":]; s_ = (q.Close / q.Open - 1)["2026-11-05":]
print("since 11/05: overnight sum %", r(o.sum() * 100), "session sum %", r(s_.sum() * 100), "nights down", int((o < 0).sum()), "of", len(o))
# ---- leadership ----
smh, rsp, spy = rd("SMH").Close, rd("RSP").Close, rd("SPY").Close
for nm, num, den in (("SMH/QQQ", smh, c), ("QQQ/RSP", c, rsp), ("QQQ/SPY", c, spy)):
    rt = (num / den).dropna()["2025-11-01":]; s50 = rt.rolling(50).mean()
    hi_ = rt.idxmax(); print(nm, "now", round(rt.iloc[-1], 4), "50d", round(s50.iloc[-1], 4), "1y high", hi_.date(), round(rt.max(), 4), "from high %", r((rt.iloc[-1] / rt.max() - 1) * 100),
        "20s %", r((rt.iloc[-1] / rt.iloc[-21] - 1) * 100), "63s %", r((rt.iloc[-1] / rt.iloc[-64] - 1) * 100), "first close under 50d run start:", (rt < s50)[::-1].cumprod().sum())
