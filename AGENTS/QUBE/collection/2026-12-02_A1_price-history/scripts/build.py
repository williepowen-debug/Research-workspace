#!/usr/bin/env python3
"""A1 — QQQ full price/volume history with the Nasdaq-100 beside it, plus SPY, RSP, SMH, IWM, QQEW.
Rebuild (from repo root):  .venv/bin/python -I AGENTS/QUBE/collection/<folder>/scripts/build.py [--out <folder>]
Writes sources/*.csv (vendor raw, unadjusted + Adj Close), sources/fred_NASDAQ100.csv (second source for the index),
and derived/*.csv + summary.txt. One vendor (Yahoo via yfinance) except the index, which FRED cross-checks.
⚠️ 1999-2003: QQQ and ^NDX disagree (collection/RESEARCH.md § 1). Every derived table flags bubble-era rows.
"""
import sys, os, json, urllib.request, urllib.parse, datetime as dt, pathlib
import numpy as np, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parents[1]
if "--out" in sys.argv: HERE = pathlib.Path(sys.argv[sys.argv.index("--out") + 1]).resolve()
SRC, DER = HERE / "sources", HERE / "derived"; SRC.mkdir(exist_ok=True, parents=True); DER.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / ".git").exists())
TICKERS = ["QQQ", "^NDX", "SPY", "RSP", "SMH", "IWM", "QQEW"]
BUB = (pd.Timestamp("1999-01-01"), pd.Timestamp("2003-12-31"))
out = []
def say(s): print(s); out.append(s)
say(f"A1 build run {dt.datetime.now().isoformat(timespec='seconds')} (local clock, ET box)")
closes = {}
for t in TICKERS:
    h = yf.Ticker(t).history(period="max", interval="1d", auto_adjust=False, prepost=False)
    h.index = h.index.tz_localize(None)
    h.to_csv(SRC / f"yahoo_{t.replace('^','')}.csv")
    blank = h["Close"].isna().sum()
    say(f"  {t:5s} {h.index[0].date()} .. {h.index[-1].date()} rows {len(h)} blank closes {blank}")
    closes[t] = h
# FRED second source for the index
key = None
for line in open(ROOT / "FORGE/tools/market-data/.env"):
    if line.startswith("FRED_API_KEY="): key = line.split("=", 1)[1].strip()
fred = None
if key:
    q = urllib.parse.urlencode({"series_id": "NASDAQ100", "api_key": key, "file_type": "json", "observation_start": "1986-01-01"})
    with urllib.request.urlopen("https://api.stlouisfed.org/fred/series/observations?" + q, timeout=60) as r:
        obs = json.load(r)["observations"]
    fred = pd.Series({pd.Timestamp(o["date"]): float(o["value"]) for o in obs if o["value"] != "."}, name="NASDAQ100")
    fred.to_csv(SRC / "fred_NASDAQ100.csv", header=True)
    say(f"  FRED NASDAQ100 {fred.index[0].date()} .. {fred.index[-1].date()} rows {len(fred)} (realtime = as of pull; FRED serves current vintage)")
    n = closes["^NDX"]["Close"].dropna()
    j = pd.concat([n.rename("yahoo"), fred.rename("fred")], axis=1).dropna()
    gap = (j.yahoo / j.fred - 1).abs() * 100
    say(f"  ^NDX Yahoo vs FRED: overlap {len(j)} days {j.index[0].date()}..{j.index[-1].date()}; |gap| median {gap.median():.4f}% max {gap.max():.3f}% on {gap.idxmax().date()}; days >0.1%: {(gap>0.1).sum()}")
    for a, b in (("1986", "1998"), ("1999", "2003"), ("2004", "2015"), ("2016", "2026")):
        g = gap[a:b]; say(f"    {a}-{b}: days {len(g)}, >0.1% {(g>0.1).sum()}, max {g.max():.3f}%, last 30 days >0.01%: {(gap.iloc[-30:]>0.01).sum() if b=='2026' else '-'}")
else:
    say("  FRED key absent: index is ONE vendor")

def drawdowns(c, thr=-10.0):
    """Every close-to-close fall of thr% or more from a running peak: peak, the day thr is first crossed,
    trough, recovery (first close >= peak). Forward 63-session returns from the cross day (knowable then)
    and from the trough (hindsight)."""
    c = c.dropna(); rows = []; i = 0; idx = c.index; v = c.values; n = len(v)
    peak_i = 0
    while i < n:
        if v[i] >= v[peak_i]: peak_i = i
        if (v[i] / v[peak_i] - 1) * 100 <= thr:
            cross_i = i; j = i; trough_i = i
            while j < n and v[j] < v[peak_i]:
                if v[j] < v[trough_i]: trough_i = j
                j += 1
            rec_i = j if j < n else None
            f = lambda a, k: (v[a + k] / v[a] - 1) * 100 if a + k < n else np.nan
            rows.append(dict(peak=idx[peak_i].date(), peak_close=round(v[peak_i], 2), cross_10=idx[cross_i].date(),
                trough=idx[trough_i].date(), trough_close=round(v[trough_i], 2), depth_pct=round((v[trough_i]/v[peak_i]-1)*100, 2),
                sessions_peak_to_trough=trough_i - peak_i, recovered=idx[rec_i].date() if rec_i is not None else "NOT YET",
                sessions_trough_to_recovery=(rec_i - trough_i) if rec_i is not None else np.nan,
                fwd63_from_cross=round(f(cross_i, 63), 2), fwd63_from_trough=round(f(trough_i, 63), 2),
                bubble_era=BUB[0] <= idx[cross_i] <= BUB[1]))
            if rec_i is None: break
            i = rec_i; peak_i = rec_i
        i += 1
    return pd.DataFrame(rows)
for t, lbl in (("QQQ", "QQQ"), ("^NDX", "NDX")):
    d = drawdowns(closes[t]["Close"])
    d.to_csv(DER / f"drawdowns_10pct_{lbl}.csv", index=False)
    ex = d[~d.bubble_era]
    say(f"\n{lbl} falls of 10%+ (close basis): {len(d)} total, {len(ex)} outside 1999-2003")
    say(d.tail(12).to_string(index=False))
    done = ex.dropna(subset=["fwd63_from_cross"])
    if len(done):
        say(f"  ex-bubble, 63 sessions after the -10% cross: n={len(done)} median {done.fwd63_from_cross.median():.1f}% up {100*(done.fwd63_from_cross>0).mean():.0f}%")
# volatility regimes (QQQ, 2004+, and ^NDX 1987+ ex-bubble)
for t, start in (("QQQ", "2004-01-01"), ("^NDX", "1987-01-01")):
    c = closes[t]["Close"].dropna(); r = np.log(c).diff()
    rv = (r.rolling(20).std() * np.sqrt(252) * 100)[start:].dropna()
    rv = rv[~((rv.index >= BUB[0]) & (rv.index <= BUB[1]))]
    qs = rv.quantile([.2, .4, .6, .8]).round(1).tolist()
    pct = (rv < rv.iloc[-1]).mean() * 100
    say(f"\n{t} RV20 regimes since {start[:4]} ex-1999-2003 (n={len(rv)} overlapping days): quintile cuts {qs}; last {rv.iloc[-1]:.1f}% on {rv.index[-1].date()} = {pct:.0f}th pctile")
    pd.DataFrame({"rv20": rv.round(2)}).to_csv(DER / f"rv20_{t.replace('^','')}.csv")
# relative performance table since key dates
tbl = []
common = min(closes[t]["Close"].dropna().index[-1] for t in TICKERS)
say(f"\nCommon last date with a close for all {len(TICKERS)} series: {common.date()} (later bars blank at the vendor are left out)")
for t in TICKERS:
    c = closes[t]["Close"].dropna()[:common]
    row = {"ticker": t, "last": round(c.iloc[-1], 2), "last_date": c.index[-1].date()}
    for lbl, d in (("since_2026-10-06", "2026-10-06"), ("since_2026-11-20", "2026-11-20"), ("since_2026-08-04", "2026-08-04"), ("ytd", "2025-12-31")):
        b = c[:d].iloc[-1]; row[lbl] = round((c.iloc[-1] / b - 1) * 100, 2)
    tbl.append(row)
t = pd.DataFrame(tbl); t.to_csv(DER / "relative_performance.csv", index=False)
say("\nRelative performance (price only, unadjusted closes; last bar per vendor):"); say(t.to_string(index=False))
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
