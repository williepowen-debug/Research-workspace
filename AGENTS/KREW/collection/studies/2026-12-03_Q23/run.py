#!/usr/bin/env python3
"""Q23 by the rule in collection/QUESTIONS.md § Q23 (c84b642c00, before any outcome).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_Q23/run.py"""
import pathlib, math, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
k = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True)
c, v = k.Close, k.Volume; n = len(c); H = 19
r = c.pct_change(); vr = v / v.shift(1).rolling(50).mean()
cv = c.values
fmin = np.array([cv[i+1:i+H+1].min() / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
fmax = np.array([cv[i+1:i+H+1].max() / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
f19 = np.array([cv[i+H] / cv[i] - 1 if i + H < n else np.nan for i in range(n)])
O = pd.DataFrame({"A": fmin <= -0.03, "B": fmin <= -0.105, "C": fmax >= 0.019, "f19": f19, "ok": ~np.isnan(fmin), "r": r.values, "vr": vr.values}, index=c.index)
O = O[O.ok & O.vr.notna() & (O.index >= "2006-08-01")]
def eps(mask):
    out, last = [], -10**9
    pos = {d: i for i, d in enumerate(c.index)}
    for d in O.index[mask]:
        i = pos[d]
        if i - last > H: out.append(d); last = i
    return O.loc[out]
HV = eps((O.r <= -0.015) & (O.vr >= 2.5)); DO = eps((O.r <= -0.015) & (O.vr < 1.5)); B = O
def z2(a, b):
    p1, p2, n1, n2 = a.mean(), b.mean(), len(a), len(b); p = (a.sum() + b.sum()) / (n1 + n2)
    se = math.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)) if 0 < p < 1 else float("nan")
    return (p1 - p2) * 100, (p1 - p2) / se if se else float("nan")
P = {"TEST": ("2006-08-01", "2016-12-31"), "HOLDOUT": ("2017-01-01", "2026-12-31")}
out = [f"KRE {O.index[0].date()} to {O.index[-1].date()}; HV-DOWN {len(HV)} episodes, DOWN-ORD {len(DO)}, BASE {len(B)} days"]
lab = {}
for oc in ("A", "B", "C"):
    d, z = z2(HV[oc], DO[oc]); per = {}
    for pn, (a, b) in P.items():
        h, o = HV.loc[a:b], DO.loc[a:b]; per[pn] = (len(h), z2(h[oc], o[oc])[0] if len(h) and len(o) else float("nan"), h[oc].mean(), o[oc].mean(), B.loc[a:b][oc].mean())
    ok = abs(z) >= 3 and all(per[p][0] >= 10 and np.sign(per[p][1]) == np.sign(d) and abs(per[p][1]) >= abs(d) / 2 for p in P)
    L = "INFORMATIVE" if ok else ("NO EDGE" if abs(z) < 2 and len(HV) >= 20 else "TOO FEW TO SAY")
    lab[oc] = L
    out.append(f"{oc}{' (primary)' if oc == 'A' else ' (secondary)'}: HV-DOWN {HV[oc].mean():.1%} vs DOWN-ORD {DO[oc].mean():.1%} vs BASE {B[oc].mean():.1%}; diff {d:+.1f} pts, z {z:+.2f} -> {L} | "
               + " | ".join(f"{p}: n {x[0]}, HV {x[2]:.1%} DO {x[3]:.1%} BASE {x[4]:.1%} diff {x[1]:+.1f}" for p, x in per.items()))
# fragility on A: remove one HV hit in the weaker period
wk = min(P, key=lambda p: abs(z2(HV.loc[P[p][0]:P[p][1]].A, DO.loc[P[p][0]:P[p][1]].A)[0]))
h2 = HV.copy(); idx = h2.loc[P[wk][0]:P[wk][1]][h2.loc[P[wk][0]:P[wk][1]].A].index
if len(idx): h2.loc[idx[0], "A"] = False
out.append(f"A fragility (one {wk} hit removed): diff {z2(h2.A, DO.A)[0]:+.1f}, z {z2(h2.A, DO.A)[1]:+.2f}")
out.append(f"median 19-session return: HV-DOWN {HV.f19.median():+.2%}, DOWN-ORD {DO.f19.median():+.2%}, BASE {B.f19.median():+.2%}")
out.append(f"12/03/2026 qualifies: return {r.iloc[-1]:+.2%}, volume ratio {vr.iloc[-1]:.2f} (window incomplete; in no count)")
out.append("HV-DOWN episodes: " + "; ".join(f"{d.date()} {x.r:+.1%} x{x.vr:.1f} A{int(x.A)}B{int(x.B)}C{int(x.C)}" for d, x in HV.iterrows()))
HV.round(4).to_csv(D / "episodes_hv.csv"); (D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
