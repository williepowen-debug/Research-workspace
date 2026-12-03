#!/usr/bin/env python3
"""Q8 per collection/QUESTIONS.md (e9141990b3, before this run)."""
import pathlib, numpy as np, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; C = HERE.parents[1]
def ld(p):
    d = pd.read_csv(p, index_col=0, parse_dates=True, comment="#"); return (d.Close + d.Dividends) / d.Close.shift(1) - 1, d.Close
k, kc = ld(C / "volatility/source/KRE_ohlc.csv"); s, _ = ld(C / "volatility/source/SPY_ohlc.csv")
y = pd.read_csv(C / "studies/2026-12-02_SET2C/source/fred_DGS10.csv", index_col=0, parse_dates=True).iloc[:, 0]
y = pd.to_numeric(y, errors="coerce").dropna(); dy = (y.diff() * 100).reindex(k.index)  # bp; sessions without a FRED value -> NaN
dy[~k.index.isin(y.index)] = np.nan
df = pd.DataFrame({"k": k, "s": s, "dy": dy}).dropna(subset=["k", "s"])
n = len(kc); idx = kc.index
def fwd(h): return kc.shift(-h) / kc - 1
f5, f21, f63 = fwd(5), fwd(21), fwd(63)
sc = None
_, spc = ld(C / "volatility/source/SPY_ohlc.csv"); rel = lambda h: (kc.shift(-h) / kc) - (spc.shift(-h) / spc)
r21, r63 = rel(21), rel(63)
fall21 = pd.Series([kc.iloc[i + 1:i + 22].min() / kc.iloc[i] - 1 if i + 21 < n else np.nan for i in range(n)], index=idx)
ok = f63.notna()
arms = {"SPLIT": (df.k <= -0.03) & (df.s > -0.01) & (df.dy <= 0), "MARKET": (df.k <= -0.03) & (df.s <= -0.01),
        "RATES": (df.k <= -0.03) & (df.s > -0.01) & (df.dy > 0)}
def decl(m):
    days = [d for d in m[m].index if ok.get(d, False)]; out, last = [], None
    for d in days:
        i = idx.get_loc(d)
        if last is None or i - last > 10: out.append(d); last = i
    return out, len(days)
L = []
def say(x): L.append(x); print(x)
say(f"Q8 run {pd.Timestamp.now(tz='America/New_York'):%Y-%m-%d %H:%M} ET; KRE/SPY Yahoo to {idx[-1].date()}; DGS10 FRED to {y.index[-1].date()}")
rows = []
for name, m in list(arms.items()) + [("DRIFT", None)]:
    e = list(idx[ok & idx.isin(df.index)]) if m is None else decl(m.reindex(idx).fillna(False).astype(bool))[0]
    nd = len(e) if m is None else decl(m.reindex(idx).fillna(False).astype(bool))[1]
    e = pd.Index(e)
    rows.append(dict(arm=name, episodes=len(e), days=nd, med5=f5[e].median() * 100, med21=f21[e].median() * 100, med63=f63[e].median() * 100,
                     up21=(f21[e] > 0).mean() * 100, rel21=r21[e].median() * 100, rel63=r63[e].median() * 100, fall5_21=(fall21[e] <= -0.05).mean() * 100))
    if name == "SPLIT": say("SPLIT episodes: " + "; ".join(f"{d.date()} KRE {df.k[d]*100:+.1f} SPY {df.s[d]*100:+.1f} 10Y {df.dy[d]:+.0f}bp -> 21d {f21[d]*100:+.1f}%" for d in e))
t = pd.DataFrame(rows).set_index("arm"); t.to_csv(HERE / "arms.csv", float_format="%.3f"); say(t.round(1).to_string())
sp, mk, dr = t.loc["SPLIT"], t.loc["MARKET"], t.loc["DRIFT"]
d1, d2 = sp.med21 - mk.med21, sp.med21 - dr.med21
lab = "TOO FEW TO SAY" if sp.episodes < 8 else ("TESTED, INFORMATIVE" if abs(d1) >= 3 and abs(d2) >= 3 else ("TESTED, NO EDGE" if abs(d1) < 3 and abs(d2) < 3 else "TOO FEW TO SAY (mixed: one difference over 3 pts, one under)"))
say(f"SPLIT 21-session median {sp.med21:+.2f}% vs MARKET {mk.med21:+.2f}% ({d1:+.2f}) and DRIFT {dr.med21:+.2f}% ({d2:+.2f}); n={int(sp.episodes)} -> {lab}")
(HERE / "OUTPUT.txt").write_text("\n".join(L) + "\n")
