#!/usr/bin/env python3
"""v2 2026-12-03 (CATO KR-A2, applied to the class): the Baa spread enters on its publication day (fundcal.lag1); v1 output in RESULT_v1_superseded.txt.
Q26 by the rule in collection/QUESTIONS.md § Q26 (1eaf1e4e1b, before any 1986-2005 outcome).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q26/run.py"""
import pathlib, math, importlib.util, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
DW = ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history"
spec = importlib.util.spec_from_file_location("dewey_build", DW / "build.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s = pd.Series({d: r for d, r in m.load_ff()["EW"]}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
L = (1 + s).cumprod()
b = pd.read_csv(ROOT / "AGENTS/KREW/collection/studies/2026-12-03_funding-cases/source/fred_BAA10Y.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].dropna()
H = 19; v = L.values; n = len(v)
fmin = np.array([v[i+1:i+H+1].min() / v[i] - 1 if i + H < n else np.nan for i in range(n)])
f19 = np.array([v[i+H] / v[i] - 1 if i + H < n else np.nan for i in range(n)])
import sys; sys.path.insert(0, str(ROOT / "AGENTS/KREW/collection/scripts")); import fundcal
bb = fundcal.lag1(b).reindex(L.index).ffill()
X = pd.DataFrame({"pre": L / L.shift(20) - 1, "bc": (bb - bb.shift(20)) * 100, "A": fmin <= -0.03, "B": fmin <= -0.105, "f19": f19}, index=L.index).loc["1986-02-03":"2005-12-30"].dropna()
def eps(mk):
    out, last = [], -10**9; pos = {d: i for i, d in enumerate(L.index)}
    for d in X.index[mk]:
        i = pos[d]
        if i - last > H: out.append(d); last = i
    return X.loc[out]
WW = eps((X.pre <= -0.05) & (X.bc >= 20)); WC = eps((X.pre <= -0.05) & (X.bc < 20)); B = X
def z(a, c):
    p1, p2 = a.mean(), c.mean(); p = (a.sum() + c.sum()) / (len(a) + len(c)); se = math.sqrt(p * (1 - p) * (1 / len(a) + 1 / len(c)))
    return (p1 - p2) * 100, (p1 - p2) / se if se else float("nan")
d, zz = z(WW.A, WC.A)
hv = {h: (len(WW.loc[a:e]), WW.loc[a:e].A.mean(), WC.loc[a:e].A.mean(), (WW.loc[a:e].A.mean() - WC.loc[a:e].A.mean()) * 100) for h, (a, e) in {"1986-1995": ("1986", "1995"), "1996-2005": ("1996", "2005")}.items()}
lab = "INFORMATIVE" if zz >= 3 and len(WW) >= 10 and all(x[3] >= d / 2 for x in hv.values()) else ("NO EDGE" if abs(zz) < 2 and len(WW) >= 10 else "TOO FEW TO SAY")
out = [f"Banks EW {X.index[0].date()} to {X.index[-1].date()}; WEAK-WIDE {len(WW)} episodes, WEAK-CALM {len(WC)}, BASE {len(B)} days",
       f"A (further 3% fall within 19): WEAK-WIDE {WW.A.mean():.1%} vs WEAK-CALM {WC.A.mean():.1%} (BASE {B.A.mean():.1%}): diff {d:+.1f} pts, z {zz:+.2f} -> {lab}",
       "halves: " + " | ".join(f"{h}: WW n {x[0]}, {x[1]:.1%} vs WC {x[2]:.1%}, diff {x[3]:+.1f}" for h, x in hv.items()),
       f"descriptive: B (10.5%) WW {WW.B.mean():.1%} WC {WC.B.mean():.1%} BASE {B.B.mean():.1%}; median 19-session WW {WW.f19.median():+.2%} WC {WC.f19.median():+.2%} BASE {B.f19.median():+.2%}",
       "WEAK-WIDE episodes: " + "; ".join(f"{i.date()} {r.pre:+.1%} baa{r.bc:+.0f} A{int(r.A)} {r.f19:+.1%}" for i, r in WW.iterrows())]
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
