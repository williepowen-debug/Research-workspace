#!/usr/bin/env python3
"""Q21 by the rule in collection/QUESTIONS.md § Q21 (commit 82b4fc1f0d, 17:54:59 ET, before any outcome).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q21/run.py"""
import pathlib, sys, importlib.util, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
DW = ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history"
spec = importlib.util.spec_from_file_location("dewey_build", DW / "build.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
ff = m.load_ff()
out = []; P = lambda *a: (out.append(" ".join(str(x) for x in a)))
ew = ff["EW"]  # list of (yyyymmdd, decimal return)
s = pd.Series({d: r for d, r in ew}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
idx = (1 + s).cumprod(); P(f"Banks EW: {idx.index[0].date()} to {idx.index[-1].date()}, {len(idx)} days; daily ret median abs {s.abs().median():.4f}")
def study(lvl, name, start=None):
    dd = lvl / lvl.rolling(252, min_periods=252).max() - 1
    r = lvl.pct_change(); rv = r.rolling(21).std() * np.sqrt(252) * 100
    n = len(lvl); v = lvl.values
    fmin19 = pd.Series([v[i+1:i+20].min() / v[i] - 1 if i + 19 < n else np.nan for i in range(n)], index=lvl.index)
    ddv = dd.values; mx = lvl.rolling(252, min_periods=252).max().values
    # C: drawdown reaching -30% within 63 sessions (drawdown measured against each later day's trailing max)
    c63 = pd.Series([np.nanmin(ddv[i+1:i+64]) <= -0.30 if i + 63 < n else np.nan for i in range(n)], index=lvl.index, dtype=object)
    ok = fmin19.notna() & c63.notna() & dd.notna()
    if start: ok &= lvl.index >= pd.Timestamp(start)
    q = ok & dd.between(-0.16, -0.12)
    eps = []; last = -10**9
    pos = {d: i for i, d in enumerate(lvl.index)}
    for d in lvl.index[q]:
        i = pos[d]
        if i - last > 63: eps.append(d); last = i
    E = pd.DataFrame({"dd": dd[eps], "A": fmin19[eps] <= -0.105, "B": fmin19[eps] <= -0.03, "C": c63[eps].astype(bool), "rv21": rv[eps], "fmin19": fmin19[eps]})
    B = pd.DataFrame({"A": fmin19[ok] <= -0.105, "B": fmin19[ok] <= -0.03, "C": c63[ok].astype(bool)}, index=lvl.index[ok])
    return E, B
E, B = study(idx, "Banks EW", "1927-07-01")
E.round(4).to_csv(D / "episodes.csv")
res = {}
for per, a, b in (("TEST", "1927-07-01", "1989-12-31"), ("HOLDOUT", "1990-01-01", "2026-12-31"), ("ALL", "1927-07-01", "2026-12-31")):
    e, bb = E.loc[a:b], B.loc[a:b]
    res[per] = (e.A.mean() * 100 - bb.A.mean() * 100, len(e))
    P(f"{per}: DD14 n {len(e)}: A {e.A.mean():.1%} B {e.B.mean():.1%} C {e.C.mean():.1%} | BASE n {len(bb)}: A {bb.A.mean():.1%} B {bb.B.mean():.1%} C {bb.C.mean():.1%} | A diff {res[per][0]:+.1f} pts | episode RV21 median {e.rv21.median():.1f}")
dT, nT = res["TEST"]; dH, nH = res["HOLDOUT"]
if nT >= 8 and dT < 5: lab = "NO EDGE"
elif nT >= 8 and nH >= 8 and dT >= 5 and dH >= 0.5 * dT: lab = "INFORMATIVE"
else: lab = "TOO FEW TO SAY"
P(f"Q21 GRADED (A): {lab} (TEST {dT:+.1f} pts, n {nT}; HOLDOUT {dH:+.1f}, n {nH})")
P("HOLDOUT episodes: " + "; ".join(f"{d.date()} dd {r.dd:+.1%} A {int(r.A)} B {int(r.B)} C {int(r.C)} rv {r.rv21:.0f}" for d, r in E.loc["1990":].iterrows()))
# descriptive: same on KRE
kre = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close
Ek, Bk = study(kre, "KRE", "2007-06-22")
P(f"KRE (descriptive, unadjusted closes): DD14 n {len(Ek)}: A {Ek.A.mean():.1%} B {Ek.B.mean():.1%} C {Ek.C.mean():.1%} | BASE A {Bk.A.mean():.1%} B {Bk.B.mean():.1%} C {Bk.C.mean():.1%}")
P("KRE episodes: " + "; ".join(f"{d.date()} A {int(r.A)} B {int(r.B)} C {int(r.C)} rv {r.rv21:.0f}" for d, r in Ek.iterrows()))
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
