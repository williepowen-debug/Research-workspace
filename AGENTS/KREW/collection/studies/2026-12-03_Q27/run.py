#!/usr/bin/env python3
"""Q27 by the rule in collection/QUESTIONS.md § Q27 (ecdf2d1b0e, before the run). Episodes as Q21.
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q27/run.py"""
import pathlib, math, importlib.util, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
DW = ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history"
spec = importlib.util.spec_from_file_location("dewey_build", DW / "build.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s = pd.Series({d: r for d, r in m.load_ff()["EW"]}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
lvl = (1 + s).cumprod(); n = len(lvl); v = lvl.values
dd = lvl / lvl.rolling(252, min_periods=252).max() - 1
rv = lvl.pct_change().rolling(21).std() * np.sqrt(252) * 100
fmin19 = pd.Series([v[i+1:i+20].min() / v[i] - 1 if i + 19 < n else np.nan for i in range(n)], index=lvl.index)
ddv = dd.values
c63 = pd.Series([np.nanmin(ddv[i+1:i+64]) <= -0.30 if i + 63 < n else np.nan for i in range(n)], index=lvl.index, dtype=object)
ok = fmin19.notna() & c63.notna() & dd.notna() & rv.notna() & (lvl.index >= "1927-07-01")
A = (fmin19 <= -0.105)
q = ok & dd.between(-0.16, -0.12); eps = []; last = -10**9; pos = {d: i for i, d in enumerate(lvl.index)}
for d in lvl.index[q]:
    i = pos[d]
    if i - last > 63: eps.append(d); last = i
P = {"1927-1989": ("1927-07-01", "1989-12-31"), "1990-2026": ("1990-01-01", "2026-12-31")}
rows = []
for pn, (a, b) in P.items():
    base = pd.DataFrame({"A": A[ok], "rv": rv[ok]}).loc[a:b]
    for d in [e for e in eps if pd.Timestamp(a) <= e <= pd.Timestamp(b)]:
        r0 = rv[d]; mt = base[(base.rv - r0).abs() <= 0.25 * r0]
        rows.append(dict(date=d.date(), period=pn, rv=r0, hit=bool(A[d]), expected=mt.A.mean(), matched_days=len(mt), uncond=base.A.mean()))
E = pd.DataFrame(rows); E.round(4).to_csv(D / "episodes.csv", index=False)
def zstat(e): H, Ex, V = e.hit.sum(), e.expected.sum(), (e.expected * (1 - e.expected)).sum(); return H, Ex, (H - Ex) / math.sqrt(V)
H, Ex, z = zstat(E); ex_pool = (H - Ex) / len(E) * 100
out = [f"episodes {len(E)} (as Q21: 54 + 30)", f"POOLED: hits {H}, volatility-matched expected {Ex:.2f}, excess {ex_pool:+.2f} pts per episode, z {z:+.2f}; unconditional expected {E.uncond.sum():.2f}"]
per = {}
for pn in P:
    e = E[E.period == pn]; h, x, zz = zstat(e); per[pn] = (h - x) / len(e) * 100
    out.append(f"{pn}: n {len(e)}, hits {h}, expected {x:.2f} (rate {x/len(e):.2%}), excess {per[pn]:+.2f} pts, z {zz:+.2f}; median matched days {int(e.matched_days.median())}")
lab = "INFORMATIVE" if z >= 3 and per["1990-2026"] > 0 and per["1990-2026"] >= ex_pool / 2 else ("NO EDGE" if z < 2 else "INCONCLUSIVE")
out.append(f"Q27 GRADED: {lab}")
h2 = E[E.period == "1990-2026"]; po, pe = h2.hit.mean(), h2.expected.mean()
out.append(f"1990-2026 observed {po:.2%} vs matched expected {pe:.2%}: odds ratio {(po/(1-po))/(pe/(1-pe)):.2f}")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
