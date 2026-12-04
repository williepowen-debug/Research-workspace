#!/usr/bin/env python3
"""v2 2026-12-03 (CATO KR-A2, applied to the class): the Baa spread enters on its publication day (fundcal.lag1); v1 output in RESULT_v1_superseded.txt.
Q25 by the rule in collection/QUESTIONS.md § Q25 (2c66b91063, before any 2006-2017 outcome).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q25/run.py"""
import pathlib, math, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
K = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close
b = pd.read_csv(ROOT / "AGENTS/KREW/collection/studies/2026-12-03_funding-cases/source/fred_BAA10Y.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].dropna()
H = 19; v = K.values; n = len(v)
fmax = np.array([v[i+1:i+H+1].max() / v[i] - 1 if i + H < n else np.nan for i in range(n)])
fmin = np.array([v[i+1:i+H+1].min() / v[i] - 1 if i + H < n else np.nan for i in range(n)])
f19 = np.array([v[i+H] / v[i] - 1 if i + H < n else np.nan for i in range(n)])
import sys; sys.path.insert(0, str(ROOT / "AGENTS/KREW/collection/scripts")); import fundcal
bb = fundcal.lag1(b).reindex(K.index).ffill()
X = pd.DataFrame({"pre": K / K.shift(20) - 1, "bc": (bb - bb.shift(20)) * 100, "C": fmax >= 0.019, "A": fmin <= -0.03, "f19": f19}, index=K.index)
X = X.loc["2006-08-01":"2017-12-31"].dropna()
def eps(m):
    out, last = [], -10**9; pos = {d: i for i, d in enumerate(K.index)}
    for d in X.index[m]:
        i = pos[d]
        if i - last > H: out.append(d); last = i
    return X.loc[out]
WC = eps((X.pre <= -0.05) & (X.bc < 20)); WW = eps((X.pre <= -0.05) & (X.bc >= 20)); B = X
def z(a, b):
    p1, p2 = a.mean(), b.mean(); p = (a.sum() + b.sum()) / (len(a) + len(b)); se = math.sqrt(p * (1 - p) * (1 / len(a) + 1 / len(b)))
    return (p1 - p2) * 100, (p1 - p2) / se
d, zz = z(WC.C, B.C)
halves = {"2006-08 to 2011": ("2006-08-01", "2011-12-31"), "2012 to 2017": ("2012-01-01", "2017-12-31")}
hd = {h: (len(WC.loc[a:e]), WC.loc[a:e].C.mean(), B.loc[a:e].C.mean(), (WC.loc[a:e].C.mean() - B.loc[a:e].C.mean()) * 100) for h, (a, e) in halves.items()}
lab = "INFORMATIVE" if zz >= 3 and len(WC) >= 20 and all(x[3] >= d / 2 for x in hd.values()) else ("NO EDGE" if abs(zz) < 2 and len(WC) >= 20 else "TOO FEW TO SAY")
out = [f"KRE {X.index[0].date()} to {X.index[-1].date()}; WEAK-CALM {len(WC)} episodes, WEAK-WIDE {len(WW)}, BASE {len(B)} days",
       f"C (1.9% rise within 19): WEAK-CALM {WC.C.mean():.1%} vs BASE {B.C.mean():.1%}: diff {d:+.1f} pts, z {zz:+.2f} -> {lab}; WEAK-WIDE {WW.C.mean():.1%}",
       "halves: " + " | ".join(f"{h}: n {x[0]}, {x[1]:.1%} vs {x[2]:.1%}, diff {x[3]:+.1f}" for h, x in hd.items()),
       f"descriptive: median 19-session WEAK-CALM {WC.f19.median():+.2%}, WEAK-WIDE {WW.f19.median():+.2%}, BASE {B.f19.median():+.2%}; further 3% fall (A) WEAK-CALM {WC.A.mean():.1%}, WEAK-WIDE {WW.A.mean():.1%}, BASE {B.A.mean():.1%}"]
if lab == "INFORMATIVE":
    h2 = WC.loc["2012":]; p1, p0 = h2.C.mean(), B.loc["2012":].C.mean(); out.append(f"odds ratio (2012-2017 half): {(p1/(1-p1))/(p0/(1-p0)):.2f}")
out.append("WEAK-CALM episodes: " + "; ".join(f"{i.date()} {r.pre:+.1%} baa{r.bc:+.0f} C{int(r.C)} {r.f19:+.1%}" for i, r in WC.iterrows()))
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
