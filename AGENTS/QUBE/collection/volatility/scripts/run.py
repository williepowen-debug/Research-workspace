"""4F volatility profile. Rules: ../README.md (committed before this script ran).
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/volatility/scripts/run.py
"""
import pathlib, datetime as dt
import numpy as np, pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]; OUT = D / "out"; C = D.parent
stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
px = yf.download(["QQQ", "SPY"], start="1999-03-01", end=dt.date.today().isoformat(), auto_adjust=True, progress=False)
px.index = pd.to_datetime(px.index); px = px[px.index >= "1999-03-10"]
px.to_csv(OUT / "ohlc_adjusted.csv")
cl, op = px["Close"], px["Open"]
r = np.log(cl / cl.shift(1))
def rv(x, n): return x.rolling(n).std() * np.sqrt(252) * 100
def pct(series, v, since):  # percentile of v among readings since `since`
    s = series.loc[since:].dropna(); return (s <= v).mean() * 100
last = cl.index[-1]
print(f"run {stamp} ET; adjusted OHLC {cl.index[0].date()} .. {last.date()} ({len(cl)} sessions), Yahoo")

print("\n1. REALIZED VOLATILITY (annualized %, log close-to-close)")
for n in (10, 21, 63):
    q, s = rv(r.QQQ, n), rv(r.SPY, n); ratio = q / s
    print(f"  RV{n}: QQQ {q.iloc[-1]:.1f} (pctile {pct(q, q.iloc[-1], '1999'):.0f} since 1999, {pct(q, q.iloc[-1], '2004'):.0f} since 2004; "
          f"median since 2004 {q.loc['2004':].median():.1f}) | SPY {s.iloc[-1]:.1f} | QQQ/SPY {ratio.iloc[-1]:.2f} "
          f"(pctile {pct(ratio, ratio.iloc[-1], '1999'):.0f} / {pct(ratio, ratio.iloc[-1], '2004'):.0f}; median since 2004 {ratio.loc['2004':].median():.2f})")

print("\n2. OVERNIGHT vs SESSION, QQQ (share of variance from overnight)")
on = np.log(op.QQQ / cl.QQQ.shift(1)); se = np.log(cl.QQQ / op.QQQ)
def share(a, b): return (a ** 2).sum() / ((a ** 2).sum() + (b ** 2).sum()) * 100
print(f"  last 63 sessions: {share(on.iloc[-63:], se.iloc[-63:]):.1f}%   full span: {share(on.dropna(), se[on.notna()]):.1f}%   since 2004: {share(on.loc['2004':], se.loc['2004':]):.1f}%")
yr = pd.DataFrame({"on": on, "se": se}).dropna().groupby(lambda d: d.year).apply(lambda g: share(g.on, g.se)).round(1)
print("  by year: " + ", ".join(f"{y} {v}" for y, v in yr.items()))
yr.to_csv(OUT / "overnight_share_by_year.csv")

print("\n3. DOWN DAYS vs UP DAYS, QQQ (annualized RMS of daily log returns)")
def semi(x):
    d, u = x[x < 0], x[x > 0]
    return np.sqrt((d ** 2).mean() * 252) * 100, np.sqrt((u ** 2).mean() * 252) * 100
d63, u63 = semi(r.QQQ.iloc[-63:]); dA, uA = semi(r.QQQ.dropna())
roll = r.QQQ.rolling(63).apply(lambda x: (lambda d, u: d / u)(*semi(pd.Series(x))), raw=False)
print(f"  last 63: down {d63:.1f} up {u63:.1f} ratio {d63/u63:.2f} (pctile {pct(roll, roll.iloc[-1], '1999'):.0f} since 1999, {pct(roll, roll.iloc[-1], '2004'):.0f} since 2004)")
print(f"  full span: down {dA:.1f} up {uA:.1f} ratio {dA/uA:.2f}; rolling-63 ratio median since 2004 {roll.loc['2004':].median():.2f}")

print("\n4. AFTER EACH LOW (episode ledger troughs)")
ep = pd.read_csv(C / "episodes/EPISODES.tsv", sep="\t")
ndx = pd.read_csv(C / "prices/NDX.csv", parse_dates=["Date"]).set_index("Date")["Close"]
rn = np.log(ndx / ndx.shift(1))
rows = []
for _, e in ep.iterrows():
    series = r.QQQ if e.series == "QQQ" else rn
    s = series.dropna(); t = pd.Timestamp(e.trough)
    if t not in s.index: continue
    i = s.index.get_loc(t)
    def w(a, b): x = s.iloc[max(a, 0):b]; return x.std() * np.sqrt(252) * 100 if len(x) > 2 else np.nan
    rows.append(dict(series=e.series, trough=e.trough, depth=e.depth_pct, before21=w(i - 20, i + 1), after21=w(i + 1, i + 22),
                     before63=w(i - 62, i + 1), after63=w(i + 1, i + 64), sessions_after=min(len(s) - 1 - i, 63)))
t = pd.DataFrame(rows); t["partial"] = t.sessions_after < 63
t.round(2).to_csv(OUT / "after_lows.csv", index=False)
done = t[~t.partial]
print(t.round(1).to_string(index=False))
allq21, allq63 = rv(r.QQQ, 21).loc["2004":], rv(r.QQQ, 63).loc["2004":]
print(f"  completed lows n={len(done)}: median RV21 before {done.before21.median():.1f} -> after {done.after21.median():.1f}; "
      f"RV63 before {done.before63.median():.1f} -> after {done.after63.median():.1f}; after21 below before21 in {(done.after21 < done.before21).sum()} of {len(done)}")
print(f"  all rolling QQQ windows since 2004: RV21 median {allq21.median():.1f}, RV63 median {allq63.median():.1f}")

print("\n5. IMPLIED, beside realized (plain levels, dated)")
vx = yf.download("^VXN", period="10d", auto_adjust=False, progress=False)["Close"].dropna()
print(f"  ^VXN close {float(vx.iloc[-1].iloc[0] if hasattr(vx.iloc[-1], 'iloc') else vx.iloc[-1]):.2f} on {vx.index[-1].date()} (Yahoo)")
tk = yf.Ticker("QQQ"); exp = [e for e in tk.options if pd.Timestamp(e) >= pd.Timestamp(last) + pd.Timedelta(days=21)]
monthly = [e for e in exp if 15 <= pd.Timestamp(e).day <= 21 and pd.Timestamp(e).weekday() == 4][0]
ch = tk.option_chain(monthly); spot = float(cl.QQQ.iloc[-1])
iv = {}
for side, df in (("call", ch.calls), ("put", ch.puts)):
    k = df.iloc[(df.strike - spot).abs().argsort()[:1]]
    iv[side] = (float(k.strike.iloc[0]), float(k.impliedVolatility.iloc[0]) * 100)
print(f"  Yahoo chain read {dt.datetime.now():%Y-%m-%d %H:%M} ET (DEVIATION from the rule: the saved 12/03 09:13 snapshot carries no implied-vol field), "
      f"expiry {monthly}, spot {spot:.2f} [{last.date()} close]: call {iv['call'][0]:.0f} IV {iv['call'][1]:.1f}%, put {iv['put'][0]:.0f} IV {iv['put'][1]:.1f}% "
      f"(vendor-computed, REPORTED-ONLY; pre-open quotes may be stale)")
print(f"  beside RV21 {rv(r.QQQ, 21).iloc[-1]:.1f} and RV63 {rv(r.QQQ, 63).iloc[-1]:.1f}")
