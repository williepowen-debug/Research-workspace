#!/usr/bin/env python3
"""Overnight R1 Q-D: QQQ after KRE's largest one-day redemptions (KREW's dates). Definition: ../README.md § Q-D (db81db2634).
Run (repo root): .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-09_R1_positioning-census/scripts/qd_after_redemptions.py"""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parents[1]
q = pd.read_csv(H / "inputs/QQQ.csv", index_col=0, parse_dates=True).Close
COUNTS = {"2020-03-17": "-19.0% (by percent)", "2021-06-21": "-12.35M (by shares)", "2023-03-20": "-11.85M (by shares)",
          "2025-10-17": "-16.8% (by percent)", "2026-12-04": "-13.0M, -22.2% (today's case)"}
ix = q.index
def fwd(i):
    v = q.values; o = {}
    for h in (5, 21, 63): o[h] = v[i + h] / v[i] - 1 if i + h < len(v) else np.nan
    o["worst63"] = v[i + 1:i + 64].min() / v[i] - 1 if i + 63 < len(v) else (v[i + 1:].min() / v[i] - 1 if i + 1 < len(v) else np.nan)
    return o
base = q.loc["2004-01-01":]; bi = [ix.get_loc(d) for d in base.index if ix.get_loc(d) + 63 < len(q)]
B = pd.DataFrame([fwd(i) for i in bi])
print(f"ORDINARY QQQ (every session 2004-01-02..{ix[bi[-1]].date()}, n={len(B)}): median 5s {B[5].median():+.2%}, 21s {B[21].median():+.2%}, 63s {B[63].median():+.2%}, worst-in-63 {B['worst63'].median():+.2%}")
for label, shift in (("ORDER DAY (count date minus one session, KREW Q34)", 1), ("COUNT DATE itself", 0)):
    print(f"\n{label}")
    print(f"  {'count date':10} {'day 0':10} {'KRE fall':28} {'5s':>7} {'21s':>7} {'63s':>7} {'worst63':>8}  21s pctile")
    for c, what in COUNTS.items():
        i = ix.get_loc(pd.Timestamp(c)) - shift; f = fwd(i)
        pc = f"{100*(B[21] <= f[21]).mean():.0f}th" if not np.isnan(f[21]) else "n/a"
        s = lambda x: "  n/a " if np.isnan(x) else f"{x:+.2%}"
        print(f"  {c:10} {str(ix[i].date()):10} {what:28} {s(f[5]):>7} {s(f[21]):>7} {s(f[63]):>7} {s(f['worst63']):>8}  {pc}")
