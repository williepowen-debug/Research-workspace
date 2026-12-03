#!/usr/bin/env python3
"""Relationships SET 1 for QQQ — five readings plus the Nasdaq-100 volatility index as a plain series.
Rebuild (repo root): .venv/bin/python -I AGENTS/QUBE/collection/relationships/<date>/build.py [--asof YYYY-MM-DD]
Inputs: A1 sources (QQQ, SPY, QQEW, SMH; unadjusted closes, price-only ratios), FRED DGS10 (observation dates),
Nasdaq-100 member closes pulled once into sources/members_close.csv (today's 101 securities from A2: SURVIVORSHIP —
today's members applied backwards), ^VXN (Yahoo) and FRED VXNCLS as its second source.
Every reading is descriptive. Percentiles are over overlapping daily windows, 2004 onward unless stated.
Breadth basis follows HENRY's (AGENTS/HENRY/research/2026-10-31_L616_breadth/NOTES.md): close > simple average of the
last 50/200 closes, full window required, denominator printed. HENRY's universe is the S&P 500/400/600; this is the
Nasdaq-100 (no prior series exists for it in the fleet).
"""
import sys, json, time, urllib.request, urllib.parse, pathlib, datetime as dt
import numpy as np, pandas as pd, yfinance as yf
HERE = pathlib.Path(__file__).resolve().parent; SRC = HERE / "sources"; SRC.mkdir(exist_ok=True)
ROOT = next(p for p in HERE.parents if (p / ".git").exists()); A1 = ROOT / "AGENTS/QUBE/collection/2026-12-02_A1_price-history/sources"
A2 = ROOT / "AGENTS/QUBE/collection/2026-12-02_A2_holdings/constituents_nasdaq.csv"
ASOF = pd.Timestamp(sys.argv[sys.argv.index("--asof") + 1]) if "--asof" in sys.argv else pd.Timestamp("2026-12-01")
out, rows = [], []
def say(s): print(s); out.append(str(s))
def row(rel, measure, value, obs, context, source, basis, notes=""):
    rows.append(dict(Relationship=rel, Measure=measure, Value=value, As_Of=str(obs.date()), Context=context, Source=source, Basis=basis, Notes=notes))
cl = lambda t: pd.read_csv(A1 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Close"].dropna()[:ASOF]
Q, S, E, M = cl("QQQ"), cl("SPY"), cl("QQEW"), cl("SMH")
say(f"Relationships build {dt.datetime.now().isoformat(timespec='seconds')} ET box; as-of {ASOF.date()} (last date every input has a settled close)")
def ratio(num, den, name, lbl):
    r = (num / den).dropna(); r = r[r.index >= "2004-01-01"]
    for n in (20, 63):
        ch = (r / r.shift(n) - 1) * 100; v = ch.iloc[-1]; pct = (ch.dropna() < v).mean() * 100
        row(name, f"{lbl} ratio, {n}-session % change", f"{v:+.2f}%", r.index[-1], f"{pct:.0f}th pctile of all {n}-session changes since {r.index[0].date()} (n={ch.notna().sum()} overlapping)",
            "Yahoo daily closes (A1)", "REPRODUCED (one vendor)")
        say(f"  {name}: {n}-session change {v:+.2f}% ({pct:.0f}th pctile)")
ratio(Q, S, "QQQ vs SPY (leading or lagging the broad market)", "QQQ/SPY")
ratio(E, Q, "Equal-weight Nasdaq-100 vs QQQ (is leadership broadening)", "QQEW/QQQ")
ratio(M, Q, "SMH vs QQQ (are chips confirming)", "SMH/QQQ")
key = next(l.split("=", 1)[1].strip() for l in open(ROOT / "FORGE/tools/market-data/.env") if l.startswith("FRED_API_KEY="))
def fred(sid):
    u = "https://api.stlouisfed.org/fred/series/observations?" + urllib.parse.urlencode({"series_id": sid, "api_key": key, "file_type": "json", "observation_start": "2003-01-01"})
    obs = json.load(urllib.request.urlopen(u, timeout=60))["observations"]
    s = pd.Series({pd.Timestamp(o["date"]): float(o["value"]) for o in obs if o["value"] != "."}); s.to_csv(SRC / f"fred_{sid}.csv", header=[sid]); return s
y = fred("DGS10")[:ASOF]
j = pd.concat([Q.pct_change() * 100, y.diff() * 100], axis=1, keys=["qqq_pct", "dy_bp"]).dropna()
j = j[j.index >= "2004-01-01"]
b = j.qqq_pct.rolling(63).cov(j.dy_bp) / j.dy_bp.rolling(63).var(); c = j.qqq_pct.rolling(63).corr(j.dy_bp)
bv, cv = b.iloc[-1], c.iloc[-1]
row("QQQ sensitivity to the 10-year yield", "63-session rolling beta: QQQ daily % return on daily change in DGS10 (bp)", f"{bv:+.3f}% per bp (correlation {cv:+.2f})", b.index[-1],
    f"beta {(b.dropna() < bv).mean()*100:.0f}th pctile since 2004 (more negative = more rate-sensitive); 1-year-ago beta {b.iloc[-253]:+.3f}; 10Y {y.iloc[-1]:.2f}% on {y.index[-1].date()}",
    "Yahoo QQQ closes (A1); FRED DGS10 by observation date", "REPRODUCED (two sources, one each)", "days where either series has no print are dropped")
say(f"  rates: beta {bv:+.3f}%/bp corr {cv:+.2f}; 10Y {y.iloc[-1]:.2f} on {y.index[-1].date()}")
# participation
syms = pd.read_csv(A2).symbol.tolist()
p = SRC / "members_close.csv"
if not p.exists():
    d = yf.download([s.replace(".", "-") for s in syms], period="3y", interval="1d", auto_adjust=False, progress=False, threads=False)["Close"]
    d.to_csv(p)
mc = pd.read_csv(p, index_col=0, parse_dates=True)[:ASOF]
if "GOOG" in mc and "GOOGL" in mc: mc = mc.drop(columns=["GOOG"])  # one company, one vote
res = {}
for n in (50, 200):
    sma = mc.rolling(n).mean(); valid = sma.notna() & mc.notna()
    above = ((mc > sma) & valid).sum(axis=1); den = valid.sum(axis=1); share = 100 * above / den
    res[n] = (share, den)
    hist = share[den >= 80].iloc[-252:]
    row("Participation: Nasdaq-100 members above their averages", f"% of members with close > {n}-day simple average (full window required)", f"{share.iloc[-1]:.1f}% ({int(above.iloc[-1])} of {int(den.iloc[-1])})", share.index[-1],
        f"1-year range {hist.min():.0f}%-{hist.max():.0f}%; 20 sessions earlier {share.iloc[-21]:.1f}%", "Yahoo daily closes of today's members (pulled once, sources/members_close.csv)", "REPRODUCED (one vendor)",
        "SURVIVORSHIP: today's members applied backwards; GOOG dropped (one company); HENRY's basis, different universe")
    say(f"  participation {n}d: {share.iloc[-1]:.1f}% of {int(den.iloc[-1])}; 20 sessions earlier {share.iloc[-21]:.1f}%")
pd.DataFrame({"pct_above_50d": res[50][0].round(2), "den_50": res[50][1], "pct_above_200d": res[200][0].round(2), "den_200": res[200][1]}).to_csv(HERE / "participation_daily.csv")
vx = yf.Ticker("^VXN").history(period="5y", auto_adjust=False)["Close"]; vx.index = vx.index.tz_localize(None); vx = vx[:ASOF]; vx.to_csv(SRC / "yahoo_VXN.csv", header=["VXN"])
vf = fred("VXNCLS")[:ASOF]
row("Nasdaq-100 volatility index, plain level", "^VXN close", f"{vx.iloc[-1]:.2f}", vx.index[-1], f"FRED VXNCLS {vf.iloc[-1]:.2f} on {vf.index[-1].date()}; 1-year pctile {(vx.iloc[-252:] < vx.iloc[-1]).mean()*100:.0f}",
    "Yahoo ^VXN; FRED VXNCLS", "REPORTED-ONLY", "what it implies for option prices is VIOLET's, by ASK")
say(f"  VXN {vx.iloc[-1]:.2f} ({vx.index[-1].date()}); FRED {vf.iloc[-1]:.2f} ({vf.index[-1].date()})")
pd.DataFrame(rows).to_csv(HERE / "readings.csv", index=False)
(HERE / "summary.txt").write_text("\n".join(out) + "\n")
