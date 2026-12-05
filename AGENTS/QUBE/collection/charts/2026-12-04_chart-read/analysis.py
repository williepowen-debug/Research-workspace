"""Chart read for Will's whiteboard, 2026-12-04 evening. Descriptive only: nothing here is a gate, trigger or rule.
Input: collection/prices/QQQ.csv (Yahoo daily bars, unadjusted, regular session) + SMH, RSP. Run from repo root:
.venv/bin/python -I AGENTS/QUBE/collection/charts/2026-12-04_chart-read/analysis.py"""
import pandas as pd, numpy as np, pathlib
P = pathlib.Path("AGENTS/QUBE/collection/prices")
q = pd.read_csv(P/"QQQ.csv", index_col=0, parse_dates=True)
c = q.Close; h = q.High; l = q.Low; v = q.Volume
r = lambda x: round(float(x), 2)
print("last bar", c.index[-1].date(), r(c.iloc[-1]))
# moving averages
for n in (20, 50, 100, 200):
    m = c.rolling(n).mean(); print(f"SMA{n}", r(m.iloc[-1]), "slope 10s", r(m.iloc[-1]-m.iloc[-11]))
m50, m200 = c.rolling(50).mean(), c.rolling(200).mean()
gap = (m50-m200).iloc[-1]; sl = ((m50-m200).iloc[-1]-(m50-m200).iloc[-11])/10
print("50-200 gap", r(gap), "change/day last 10", r(sl), "sessions to cross at that pace", r(-gap/sl) if sl < 0 else "n/a")
x = np.sign(m50-m200).diff().fillna(0); xs = x[x != 0].index[-4:]
print("last 50/200 crosses", [(d.date(), "golden" if x[d] > 0 else "death") for d in xs])
# swing pivots: close-basis turning points within +/-10 sessions (the ledger's 12/02 selection rule)
win = 10; s = c["2025-06-01":]
piv = []
for i in range(win, len(s)-win):
    seg = s.iloc[i-win:i+win+1]
    if s.iloc[i] == seg.max(): piv.append((s.index[i].date(), "H", r(s.iloc[i])))
    if s.iloc[i] == seg.min(): piv.append((s.index[i].date(), "L", r(s.iloc[i])))
print("pivots (close, +/-10s) since 2025-06:", piv)
# last 10 sessions are not confirmable as pivots; show recent closes
print("last 15 closes", [(d.date(), r(x_)) for d, x_ in c.iloc[-15:].items()])
# fibonacci of the decline (close basis and intraday basis)
for lab, hi, lo in (("close", 759.66, 608.45), ("intraday", r(h["2026-10-06":"2026-10-07"].max()), r(l["2026-11-20":"2026-11-21"].min()))):
    print("fib", lab, hi, lo, {f: r(lo + (hi-lo)*f) for f in (0.236, 0.382, 0.5, 0.618)})
print("rebound high close 672.16 retrace", r((672.16-608.45)/(759.66-608.45)*100), "%; intraday high 12/03", r(h.loc["2026-12-03"]))
# RSI 14 (Wilder)
d = c.diff(); up = d.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-d.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
rsi = 100 - 100/(1+up/dn)
for dt in ("2026-10-06", "2026-10-29", "2026-11-05", "2026-11-13", "2026-11-20", "2026-12-01", "2026-12-03", "2026-12-04"):
    print("RSI14", dt, r(rsi.loc[dt]), "close", r(c.loc[dt]))
print("RSI min since 10/06", r(rsi["2026-10-06":].min()), rsi["2026-10-06":].idxmin().date())
# MACD 12/26/9
e12, e26 = c.ewm(span=12, adjust=False).mean(), c.ewm(span=26, adjust=False).mean(); macd = e12-e26; sig = macd.ewm(span=9, adjust=False).mean()
print("MACD", r(macd.iloc[-1]), "signal", r(sig.iloc[-1]), "hist", r((macd-sig).iloc[-1]), "macd min since 10/06", r(macd["2026-10-06":].min()), macd["2026-10-06":].idxmin().date())
xm = np.sign(macd-sig).diff().fillna(0); print("last MACD crosses", [(dd.date(), "up" if xm[dd] > 0 else "down") for dd in xm[xm != 0].index[-3:]])
# weekly
w = q.resample("W-FRI").agg({"Open": "first", "High": "max", "Low": "min", "Close": "last", "Volume": "sum"}).dropna()
w["SMA10"] = w.Close.rolling(10).mean(); w["SMA40"] = w.Close.rolling(40).mean()
print("weekly last 12:"); print(w.tail(12).round(2).to_string())
# drawdown legs since high
seg = c["2026-10-06":]
print("decline: high", seg.idxmax().date(), r(seg.max()), "low", seg.idxmin().date(), r(seg.min()), "pct", r((seg.min()/seg.max()-1)*100), "sessions", int((seg.index <= seg.idxmin()).sum()-1))
# volume on legs
for a, b, lab in (("2026-10-07", "2026-11-20", "decline"), ("2026-11-21", "2026-12-03", "rebound"), ("2026-06-01", "2026-10-06", "pre-high")):
    print("median volume", lab, int(v[a:b].median()))
# gaps unfilled since 2026-09 (intraday)
gaps = []
for i in range(1, len(q)):
    if q.index[i] < pd.Timestamp("2026-09-01"): continue
    hi_prev, lo_prev, hi, lo = h.iloc[i-1], l.iloc[i-1], h.iloc[i], l.iloc[i]
    later = q.iloc[i+1:]
    if lo > hi_prev:   # up gap
        filled = (later.Low <= hi_prev).any(); gaps.append((q.index[i].date(), "up", r(hi_prev), r(lo), "filled" if filled else "OPEN"))
    if hi < lo_prev:   # down gap
        filled = (later.High >= lo_prev).any(); gaps.append((q.index[i].date(), "down", r(hi), r(lo_prev), "filled" if filled else "OPEN"))
print("gaps since 2026-09:", gaps)
# rebound channel: linear fit of closes 11/20..12/03 and the lows
rb = c["2026-11-20":"2026-12-03"]; t = np.arange(len(rb)); k = np.polyfit(t, rb.values, 1); print("rebound slope $/session", r(k[0]), "n", len(rb))
# realized vol and ATR
ret = np.log(c).diff(); print("RV21 ann %", r(ret.iloc[-21:].std()*np.sqrt(252)*100))
tr = pd.concat([h-l, (h-c.shift()).abs(), (l-c.shift()).abs()], axis=1).max(axis=1); print("ATR14", r(tr.ewm(alpha=1/14, adjust=False).mean().iloc[-1]))
# lower highs on daily highs since 10/06 for a trend line: 10/06 intraday high and the rebound highs
print("intraday highs: 10/06", r(h.loc["2026-10-06"]), "10/29", r(h.loc["2026-10-29"]), "11/10-11/12 max", r(h["2026-11-10":"2026-11-12"].max()), h["2026-11-10":"2026-11-12"].idxmax().date(), "12/03", r(h.loc["2026-12-03"]))
# --- extras ---
idx = {dd.date(): i for i, dd in enumerate(c.index)}
import datetime as _dt
D = lambda s_: idx[_dt.date.fromisoformat(s_)]
i0, i1 = D("2026-10-06"), D("2026-11-13"); slope = (679.89-759.66)/(i1-i0)
for s_ in ("2026-12-03", "2026-12-04"):
    print("lower-high close line (10/06->11/13)", s_, r(759.66 + slope*(D(s_)-i0)), "close", r(c.loc[s_]))
print("line slope $/session", r(slope), "projected +5 sessions", r(759.66 + slope*(len(c)-1+5-i0)))
# flat-price projection of the 50/200 cross
cc = list(c.values)
for k in range(1, 30):
    cc.append(654.41); s50 = np.mean(cc[-50:]); s200 = np.mean(cc[-200:])
    if s50 < s200: print("50-day falls under 200-day after", k, "more sessions if QQQ closes flat at 654.41 (s50", r(s50), "s200", r(s200), ")"); break
cc = list(c.values)
for k in range(1, 30):
    cc.append(672.16); s50 = np.mean(cc[-50:]); s200 = np.mean(cc[-200:])
    if s50 < s200: print("... at 672.16 flat: after", k, "sessions"); break
else: print("... at 672.16 flat: no cross within 29 sessions")
# weekly candle shape this week
wk = w.iloc[-1]; rng = wk.High-wk.Low
print("week body", r(wk.Close-wk.Open), "range", r(rng), "upper wick share", r((wk.High-max(wk.Open, wk.Close))/rng*100), "% close position in range", r((wk.Close-wk.Low)/rng*100))
# June-Oct range and its measured move
print("range Jun-Oct closes: top 759.66 floor 704.54 height", r(759.66-704.54), "measured target", r(704.54-(759.66-704.54)), "first close <= target", c["2026-10-30":][c["2026-10-30":] <= 704.54-(759.66-704.54)].index[0].date())
print("breakdown close under 704.54:", c["2026-10-01":][c["2026-10-01":] < 704.54].index[0].date())
# pole/flag
print("pole 11/13 679.89 -> 11/20 608.45", r((608.45/679.89-1)*100), "% ; rebound retraced", r((672.16-608.45)/(679.89-608.45)*100), "% of the pole")
print("intraday decline", r((606.23/762.86-1)*100), "%")
# rebound-internal higher low
print("rebound higher low 11/25", r(c.loc["2026-11-25"]), "; 12/04 close above it by", r((654.41/633.93-1)*100), "%")
# volume of the two up days vs down day
print("vol", {s_: int(v.loc[s_]) for s_ in ("2026-11-23", "2026-12-01", "2026-12-02", "2026-12-03", "2026-12-04")})
