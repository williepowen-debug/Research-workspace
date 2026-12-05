"""KRE at several zoom levels (week, month, quarter, year, multi-year), 2026-12-04 evening. Descriptive only: no gate, trigger, rule or ledger marking.
Inputs: collection/prices/*.csv (Yahoo daily, unadjusted closes + dividends, to the 12/04 settled close); source/*_30m.csv, *_5m.csv (Yahoo intraday, pulled 2026-12-04 20:13 ET).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/charts/2026-12-04_timeframes/analysis.py"""
import pandas as pd, numpy as np, pathlib
B = pathlib.Path("AGENTS/KREW/collection"); S = B / "charts/2026-12-04_timeframes/source"
r = lambda x: round(float(x), 2)
P = {t: pd.read_csv(B / f"prices/{t}.csv", index_col=0, parse_dates=True) for t in ("KRE", "KBWB", "KBE", "XLF", "IWM", "SPY")}
TR = {t: ((df.Close + df.Dividends.fillna(0)) / df.Close.shift()).fillna(1).cumprod() for t, df in P.items()}
k = P["KRE"]; c, h, l, v = k.Close, k.High, k.Low, k.Volume
last = c.index[-1]; print("last bar", last.date(), r(c.iloc[-1]))
W = {"1 week": 5, "1 month": 21, "3 months": 63, "6 months": 126, "1 year": 252, "3 years": 756}
print("\n== total return by window (dividends reinvested), % ==")
ytd0 = c[:"2025-12-31"].index[-1]
rows = []
for t in TR:
    row = {"ticker": t}
    for lab, n in W.items(): row[lab] = r((TR[t].iloc[-1] / TR[t].iloc[-1 - n] - 1) * 100)
    row["YTD"] = r((TR[t].iloc[-1] / TR[t].loc[ytd0] - 1) * 100); rows.append(row)
print(pd.DataFrame(rows).set_index("ticker").to_string())
print("\n== KRE per window: range, position, drawdown, volatility, volume ==")
ret = np.log(c).diff()
for lab, n in list(W.items()) + [("5 years", 1260)]:
    s = c.iloc[-n - 1:]; hh, ll = h.iloc[-n:].max(), l.iloc[-n:].min(); ch, cl = s.max(), s.min()
    pos = (c.iloc[-1] - cl) / (ch - cl) * 100 if ch > cl else np.nan
    print(f"{lab:9s} start {s.index[0].date()} {r(s.iloc[0])} | close range {r(cl)} ({s.idxmin().date()}) to {r(ch)} ({s.idxmax().date()}) | intraday {r(ll)}-{r(hh)} | position in close range {r(pos)}% | off high {r((c.iloc[-1]/ch-1)*100)}% | RV ann {r(ret.iloc[-n:].std()*np.sqrt(252)*100)}% | median vol {int(v.iloc[-n:].median())}")
print("\n== where today's realized volatility sits ==")
rv21 = ret.rolling(21).std() * np.sqrt(252) * 100
print("RV21 now", r(rv21.iloc[-1]), "percentile since 2012", r((rv21["2012":] <= rv21.iloc[-1]).mean() * 100), "; RV5 now", r(ret.iloc[-5:].std() * np.sqrt(252) * 100))
print("\n== volume profile (daily bars, volume spread evenly over each day's high-low range, $0.25 buckets) ==")
def profile(df, step=0.25):
    acc = {}
    for _, b in df.iterrows():
        lo, hi = np.floor(b.Low / step) * step, np.ceil(b.High / step) * step
        bins = np.arange(lo, hi, step); 
        if len(bins) == 0: bins = np.array([lo])
        for x in bins: acc[round(x, 2)] = acc.get(round(x, 2), 0) + b.Volume / len(bins)
    pr = pd.Series(acc).sort_index(); poc = pr.idxmax(); tot = pr.sum()
    # value area: grow from POC until 70% of volume
    inc = {poc}; cum = pr[poc]; keys = list(pr.index); i = keys.index(poc); lo_i, hi_i = i, i
    while cum < 0.7 * tot:
        up = pr.iloc[hi_i + 1] if hi_i + 1 < len(pr) else -1; dn = pr.iloc[lo_i - 1] if lo_i - 1 >= 0 else -1
        if up >= dn: hi_i += 1; cum += up
        else: lo_i -= 1; cum += dn
    return poc, keys[lo_i], keys[hi_i] + step, pr
for lab, n in (("1 month", 21), ("3 months", 63), ("1 year", 252)):
    poc, va_lo, va_hi, pr = profile(k.iloc[-n:])
    below = pr[pr.index < c.iloc[-1]].sum() / pr.sum() * 100
    print(f"{lab}: busiest price ${poc:.2f}-{poc+0.25:.2f}; 70% of volume traded ${va_lo:.2f}-{va_hi:.2f}; share of the window's volume traded BELOW today's close {r(below)}%")
# intraday month: overnight vs session
print("\n== where the moves happened, last 21 sessions (30-min bars): overnight (prior close to open) vs regular session (open to close) ==")
for t in ("KRE", "KBWB", "SPY"):
    m = pd.read_csv(S / f"{t}_30m.csv", index_col=0); m.index = pd.to_datetime(m.index, utc=True).tz_convert("America/New_York")
    d = m.groupby(m.index.date).agg(Open=("Open", "first"), Close=("Close", "last"))
    dc = P[t].Close; d.index = pd.to_datetime(d.index); d["PrevClose"] = dc.shift().reindex(d.index)
    d = d.iloc[1:]
    on = (np.log(d.Open / d.PrevClose)).sum() * 100; ss = (np.log(d.Close / d.Open)).sum() * 100
    print(f"{t}: {len(d)} sessions {d.index[0].date()} to {d.index[-1].date()}: overnight sum {r(on)}% | session sum {r(ss)}% | sessions closing below their open {int((d.Close < d.Open).sum())} of {len(d)}")
    if t == "KRE":
        # time of day: average 30-min return by bar start, KRE minus SPY
        pass
km = pd.read_csv(S / "KRE_30m.csv", index_col=0); km.index = pd.to_datetime(km.index, utc=True).tz_convert("America/New_York")
sm = pd.read_csv(S / "SPY_30m.csv", index_col=0); sm.index = pd.to_datetime(sm.index, utc=True).tz_convert("America/New_York")
def barret(m):  # close-to-close within the session; first bar from the session open, so slots sum to the session move
    out = []
    for _, g_ in m.groupby(m.index.date):
        prev = g_.Close.shift(); prev.iloc[0] = g_.Open.iloc[0]; out.append(np.log(g_.Close / prev) * 100)
    return pd.concat(out)
kr = barret(km); sr = barret(sm)
tod = pd.DataFrame({"KRE": kr, "SPY": sr}); tod["slot"] = tod.index.strftime("%H:%M")
g = tod.groupby("slot").agg(KRE_sum=("KRE", "sum"), SPY_sum=("SPY", "sum"), n=("KRE", "size"))
print("\n== KRE by half-hour across the month (sum of % moves, prior bar close to bar close; first bar from the open; slots sum to the session total) ==")
print(g.round(2).to_string()); print("first 90 min (09:30-10:59) KRE", r(g.KRE_sum.iloc[:3].sum()), "SPY", r(g.SPY_sum.iloc[:3].sum()), "; rest of day KRE", r(g.KRE_sum.iloc[3:].sum()), "SPY", r(g.SPY_sum.iloc[3:].sum()))
# the week, 5-minute
print("\n== the week (5-minute bars) ==")
k5 = pd.read_csv(S / "KRE_5m.csv", index_col=0); k5.index = pd.to_datetime(k5.index, utc=True).tz_convert("America/New_York")
s5 = pd.read_csv(S / "SPY_5m.csv", index_col=0); s5.index = pd.to_datetime(s5.index, utc=True).tz_convert("America/New_York")
b5 = pd.read_csv(S / "KBWB_5m.csv", index_col=0); b5.index = pd.to_datetime(b5.index, utc=True).tz_convert("America/New_York")
tp = (k5.High + k5.Low + k5.Close) / 3; print("week VWAP", r((tp * k5.Volume).sum() / k5.Volume.sum()), "week volume (5m bars)", int(k5.Volume.sum()))
for day, g5 in k5.groupby(k5.index.date):
    vw = (((g5.High + g5.Low + g5.Close) / 3) * g5.Volume).sum() / g5.Volume.sum()
    fh = g5.between_time("09:30", "10:25"); lh = g5.between_time("15:00", "15:55")
    sp = s5[s5.index.date == day]; bw = b5[b5.index.date == day]
    print(f"{day}: open {r(g5.Open.iloc[0])} high {r(g5.High.max())} at {g5.High.idxmax().strftime('%H:%M')} low {r(g5.Low.min())} at {g5.Low.idxmin().strftime('%H:%M')} close {r(g5.Close.iloc[-1])} | VWAP {r(vw)} close vs VWAP {r((g5.Close.iloc[-1]/vw-1)*100)}% | first hour {r((fh.Close.iloc[-1]/g5.Open.iloc[0]-1)*100)}% last hour {r((lh.Close.iloc[-1]/lh.Open.iloc[0]-1)*100)}% | open-to-close KRE {r((g5.Close.iloc[-1]/g5.Open.iloc[0]-1)*100)}% KBWB {r((bw.Close.iloc[-1]/bw.Open.iloc[0]-1)*100)}% SPY {r((sp.Close.iloc[-1]/sp.Open.iloc[0]-1)*100)}% | volume first hour share {r(fh.Volume.sum()/g5.Volume.sum()*100)}% last hour {r(lh.Volume.sum()/g5.Volume.sum()*100)}%")
d5 = k[-5:]; print("daily bars this week:", [(x.date(), r(c[x]), r(h[x]), r(l[x]), int(v[x])) for x in d5.index])
# multi-year: weekly and monthly
print("\n== longer views ==")
mo = c.resample("ME").last(); m10 = mo.rolling(10).mean()
print("monthly close Nov-2026", r(mo.loc["2026-11"].iloc[0]), "10-month average", r(m10.loc["2026-11"].iloc[0]), "; Dec so far", r(c.iloc[-1]))
print("months above the 10-month average in 2026:", [(d.strftime("%b"), r(mo[d]), r(m10[d])) for d in mo["2026"].index])
wk = c.resample("W-FRI").last(); w40 = wk.rolling(40).mean(); print("weekly close", r(wk.iloc[-1]), "40-week avg", r(w40.iloc[-1]), "40-week slope over 10 weeks", r(w40.iloc[-1] - w40.iloc[-11]))
yr = c.resample("YE").last(); print("year-end closes", {d.year: r(x) for d, x in yr["2019":].items()})
print("all-time closing high", r(c.max()), c.idxmax().date(), "; 2023 low", r(c["2023"].min()), c["2023"].idxmin().date(), "; now vs ATH", r((c.iloc[-1]/c.max()-1)*100), "%; now vs 2023 low", r((c.iloc[-1]/c["2023"].min()-1)*100), "%")
kb = P["KBWB"].Close; sp = P["SPY"].Close
rat = (c / sp); print("KRE/SPY price ratio now vs its 5-year range: percentile", r((rat.iloc[-1260:] <= rat.iloc[-1]).mean()*100), "; 1-year", r((rat.iloc[-252:] <= rat.iloc[-1]).mean()*100))
rat2 = (c / kb); print("KRE/KBWB price ratio percentile 1-year", r((rat2.iloc[-252:] <= rat2.iloc[-1]).mean()*100), "; 3-month", r((rat2.iloc[-63:] <= rat2.iloc[-1]).mean()*100))
