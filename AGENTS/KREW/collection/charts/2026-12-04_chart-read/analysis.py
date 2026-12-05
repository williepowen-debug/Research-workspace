"""Chart read of KRE for Will's whiteboard, 2026-12-04 evening (modelled on QUBE's QQQ read, AGENTS/QUBE/collection/charts/2026-12-04_chart-read/).
Descriptive only: nothing here is a gate, trigger, rule or ledger marking (workbook/CHART_MARKS.tsv unchanged).
Input: collection/prices/KRE.csv (Yahoo daily bars, unadjusted closes, regular session; no Open column, so no candle bodies).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_chart-read/analysis.py"""
import pandas as pd, numpy as np, pathlib, hashlib, datetime as dt
F = pathlib.Path("AGENTS/KREW/collection/prices/KRE.csv")
print("input sha256", hashlib.sha256(F.read_bytes()).hexdigest()[:16])
q = pd.read_csv(F, index_col=0, parse_dates=True)
c, h, l, v = q.Close, q.High, q.Low, q.Volume
r = lambda x: round(float(x), 2)
idx = {d.date(): i for i, d in enumerate(c.index)}
D = lambda s: idx[dt.date.fromisoformat(s)]
print("last bar", c.index[-1].date(), r(c.iloc[-1]))
for n in (20, 50, 100, 200):
    m = c.rolling(n).mean(); print(f"SMA{n}", r(m.iloc[-1]), "slope 10s", r(m.iloc[-1] - m.iloc[-11]))
m50, m200 = c.rolling(50).mean(), c.rolling(200).mean()
g = m50 - m200; print("50-200 gap", r(g.iloc[-1]), "change/day last 10", r((g.iloc[-1] - g.iloc[-11]) / 10))
x = np.sign(g).diff().fillna(0); xs = x[x != 0].index[-6:]
print("last 50/200 crosses", [(d.date(), "golden" if x[d] > 0 else "death") for d in xs])
for p in (66.77, 68.5, 70.0):
    cc = list(c.values)
    for k in range(1, 60):
        cc.append(p)
        if np.mean(cc[-50:]) < np.mean(cc[-200:]): print(f"flat at {p}: 50-day under 200-day after {k} sessions (s50 {r(np.mean(cc[-50:]))} s200 {r(np.mean(cc[-200:]))})"); break
    else: print(f"flat at {p}: no cross within 59 sessions")
# pivots: close-basis turning points within +/-10 sessions (the ledger's 12/02 selection rule)
win = 10; s = c["2025-06-01":]; piv = []
for i in range(win, len(s) - win):
    seg = s.iloc[i - win:i + win + 1]
    if s.iloc[i] == seg.max(): piv.append((s.index[i].date(), "H", r(s.iloc[i])))
    if s.iloc[i] == seg.min(): piv.append((s.index[i].date(), "L", r(s.iloc[i])))
print("pivots (close, +/-10s) since 2025-06:", piv)
# looser pivots (+/-5) since the 8/14 top, to see the bounce staircase
win = 5; s = c["2026-08-01":]; piv5 = []
for i in range(win, len(s) - win):
    seg = s.iloc[i - win:i + win + 1]
    if s.iloc[i] == seg.max(): piv5.append((s.index[i].date(), "H", r(s.iloc[i])))
    if s.iloc[i] == seg.min(): piv5.append((s.index[i].date(), "L", r(s.iloc[i])))
print("pivots (close, +/-5s) since 2026-08:", piv5)
print("last 20 closes", [(d.date(), r(x_)) for d, x_ in c.iloc[-20:].items()])
# the 2026 rally 3/18 low -> 8/14 high and its retracements
lo, hi = r(c["2026-01-01":].min()), r(c["2026-01-01":"2026-09-01"].max())
print("2026 low close", c["2026-01-01":].idxmin().date(), lo, "2026 high close", c["2026-01-01":"2026-09-01"].idxmax().date(), hi)
print("retracements of the 3/18->8/14 rally (close)", {f: r(hi - (hi - lo) * f) for f in (0.236, 0.382, 0.5, 0.618, 0.786)})
print("12/04 close has given back", r((hi - c.iloc[-1]) / (hi - lo) * 100), "% of the rally")
# double top: 7/16 77.92, 8/14 77.93; low between
mid = c["2026-07-17":"2026-08-13"]; nk = r(mid.min()); print("double top neckline (lowest close between)", mid.idxmin().date(), nk, "height", r(77.93 - nk), "measured target", r(nk - (77.93 - nk)))
br = c["2026-08-14":][c["2026-08-14":] < nk]; print("first close under the neckline", br.index[0].date() if len(br) else None)
tgt = nk - (77.93 - nk); hit = c["2026-08-14":][c["2026-08-14":] <= tgt]; print("first close at/under measured target", hit.index[0].date() if len(hit) else "not reached")
# CM-KRW-004 lower-high line through closes 8/14 77.93 and 11/04 74.13
i0, i1 = D("2026-08-14"), D("2026-11-04"); sl = (74.13 - 77.93) / (i1 - i0)
for s_ in ("2026-11-27", "2026-12-03", "2026-12-04"): print("CM-KRW-004 line", s_, r(77.93 + sl * (D(s_) - i0)))
print("line slope $/session", r(sl), "value +5 sessions", r(77.93 + sl * (len(c) - 1 + 5 - i0)))
# RSI 14 Wilder
d = c.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
rsi = 100 - 100 / (1 + up / dn)
for p in piv5[-8:] + [(c.index[-1].date(), "now", r(c.iloc[-1]))]:
    print("RSI14", p[0], p[1], r(rsi.loc[str(p[0])]), "close", p[2])
print("RSI min since 8/14", r(rsi["2026-08-14":].min()), rsi["2026-08-14":].idxmin().date(), "RSI at 3/18 low", r(rsi.loc["2026-03-18"]))
e12, e26 = c.ewm(span=12, adjust=False).mean(), c.ewm(span=26, adjust=False).mean(); macd = e12 - e26; sig = macd.ewm(span=9, adjust=False).mean()
print("MACD", r(macd.iloc[-1]), "signal", r(sig.iloc[-1]), "hist", r((macd - sig).iloc[-1]))
xm = np.sign(macd - sig).diff().fillna(0); print("last MACD crosses", [(dd.date(), "up" if xm[dd] > 0 else "down") for dd in xm[xm != 0].index[-4:]])
print("MACD min since 8/14", r(macd["2026-08-14":].min()), macd["2026-08-14":].idxmin().date())
# weekly
w = q.resample("W-FRI").agg({"High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna()
w["SMA10"] = w.Close.rolling(10).mean(); w["SMA40"] = w.Close.rolling(40).mean()
print("weekly last 10:"); print(w.tail(10).round(2).to_string())
wk = w.iloc[-1]; print("this week close position in range", r((wk.Close - wk.Low) / (wk.High - wk.Low) * 100), "% ; range", r(wk.High - wk.Low))
# decline since top
seg = c["2026-08-14":]; print("decline from 8/14 close high", r(seg.max()), "to", seg.idxmin().date(), r(seg.min()), "pct", r((seg.min() / seg.max() - 1) * 100), "sessions", len(seg) - 1)
print("intraday high since 8/1", r(h["2026-08-01":].max()), h["2026-08-01":].idxmax().date(), "intraday low since 8/14", r(l["2026-08-14":].min()), l["2026-08-14":].idxmin().date())
for a, b, lab in (("2026-08-15", "2026-12-04", "decline"), ("2026-03-19", "2026-08-14", "rally"), ("2026-11-21", "2026-11-27", "late-Nov bounce")):
    print("median volume", lab, int(v[a:b].median()))
print("vol last 8", {d.date().isoformat(): int(x_) for d, x_ in v.iloc[-8:].items()})
# gaps since 2026-09 (intraday high/low, no opens needed)
gaps = []
for i in range(1, len(q)):
    if q.index[i] < pd.Timestamp("2026-09-01"): continue
    later = q.iloc[i + 1:]
    if l.iloc[i] > h.iloc[i - 1]: gaps.append((q.index[i].date(), "up", r(h.iloc[i - 1]), r(l.iloc[i]), "filled" if (later.Low <= h.iloc[i - 1]).any() else "OPEN"))
    if h.iloc[i] < l.iloc[i - 1]: gaps.append((q.index[i].date(), "down", r(h.iloc[i]), r(l.iloc[i - 1]), "filled" if (later.High >= l.iloc[i - 1]).any() else "OPEN"))
print("gaps since 2026-09:", gaps)
ret = np.log(c).diff(); print("RV21 ann %", r(ret.iloc[-21:].std() * np.sqrt(252) * 100))
tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1); print("ATR14", r(tr.ewm(alpha=1/14, adjust=False).mean().iloc[-1]))
# the support zone and the three-touch history
z = c["2026-09-01":]; print("closes within 68.32-68.54 or touched intraday since 9/1:", [(d.date(), r(z[d]), r(l[d])) for d in z.index if l[d] <= 68.6 and z[d] >= 68.2][:12])
print("distance: to 62.62", r((62.62 / c.iloc[-1] - 1) * 100), "%; to 65", r((65 / c.iloc[-1] - 1) * 100), "%; to 68.32", r((68.32 / c.iloc[-1] - 1) * 100), "%")
