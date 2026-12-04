#!/usr/bin/env python3
"""Q28 by the rule in collection/QUESTIONS.md § Q28 (50d1b4aa42, written 2026-12-03 20:43 ET, before any run).
Run on Will's word in KREW's window, 2026-12-04 17:36 ET ("ok go").
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-04_Q28/run.py"""
import pathlib, math, sys, importlib.util, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists())
S = D / "source"; H = 19
sys.path.insert(0, str(ROOT / "AGENTS/KREW/collection/scripts")); import fundcal

def fred(name):
    return pd.read_csv(S / f"fred_{name}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].dropna()

def fwd(L):
    v = L.values; n = len(v)
    fmin = np.array([v[i+1:i+H+1].min() / v[i] - 1 if i + H < n else np.nan for i in range(n)])
    f19 = np.array([v[i+H] / v[i] - 1 if i + H < n else np.nan for i in range(n)])
    return fmin, f19

def eps(X, mk, idx):
    out, last = [], -10**9; pos = {d: i for i, d in enumerate(idx)}
    for d in X.index[mk]:
        i = pos[d]
        if i - last > H: out.append(d); last = i
    return X.loc[out]

def frame(L, bc, a, e):
    fmin, f19 = fwd(L)
    X = pd.DataFrame({"pre": L / L.shift(20) - 1, "bc": bc, "A": (fmin <= -0.03).astype(float), "B": (fmin <= -0.105).astype(float), "f19": f19}, index=L.index)
    X.loc[np.isnan(fmin), ["A", "B"]] = np.nan
    X = X.loc[a:e].dropna()
    WW = eps(X, (X.pre <= -0.05) & (X.bc >= 20), L.index); WC = eps(X, (X.pre <= -0.05) & (X.bc < 20), L.index)
    return X, WW, WC

# S1: Ken French Banks equal-weighted daily (DEWEY's folder, read only), 1926-07-01 to 1985-12-31
DW = ROOT / "AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history"
spec = importlib.util.spec_from_file_location("dewey_build", DW / "build.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
s = pd.Series({d: r for d, r in m.load_ff()["EW"]}); s.index = pd.to_datetime(s.index, format="%Y%m%d"); s = s.sort_index().astype(float)
L1 = (1 + s).cumprod()
baa, lt, gs = fred("BAA"), fred("LTGOVTBD"), fred("GS10")
gov = pd.concat([lt.loc[:"1953-03-01"], gs.loc["1953-04-01":]])            # splice at 1953-04, stated in the definition
sp = (baa - gov).dropna()                                                    # monthly, percentage points
dsp = (sp - sp.shift(1)) * 100                                               # change from M-1 to M, bp, labelled at M
mon = L1.index.to_period("M")
bc1 = pd.Series([dsp.get((p - 1).to_timestamp(), np.nan) for p in mon], index=L1.index)  # day in M reads the M-2 -> M-1 change (labelled M-1)
X1, WW1, WC1 = frame(L1, bc1, "1926-07-01", "1985-12-31")

# S2: KRE unadjusted closes 2018-04-02 to the last complete window; BAA10Y daily on its publication day, 20-session change
K = pd.read_csv(ROOT / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close
bb = fundcal.lag1(fred("BAA10Y")).reindex(K.index).ffill()
bc2 = (bb - bb.shift(20)) * 100
X2, WW2, WC2 = frame(K, bc2, "2018-04-02", K.index[-1])

def z(a, c):
    p1, p2 = a.mean(), c.mean(); p = (a.sum() + c.sum()) / (len(a) + len(c)); se = math.sqrt(p * (1 - p) * (1 / len(a) + 1 / len(c)))
    return (p1 - p2) * 100, ((p1 - p2) / se if se else float("nan"))

WW = pd.concat([WW1, WW2]); WC = pd.concat([WC1, WC2])
d, zz = z(WW.A, WC.A)
src = {"S1 banks 1926-1985": (X1, WW1, WC1), "S2 KRE 2018-2026": (X2, WW2, WC2)}
per = {k: (len(w), w.A.mean(), c.A.mean(), (w.A.mean() - c.A.mean()) * 100, len(c)) for k, (x, w, c) in src.items()}
held = all(v[0] >= 5 and (v[3] >= d / 2 if d > 0 else v[3] <= d / 2) for v in per.values())
if len(WW) < 20: lab = "TOO FEW TO SAY"
elif zz >= 3 and held: lab = "INFORMATIVE"
elif abs(zz) < 2: lab = "NO EDGE"
else: lab = "INCONCLUSIVE"
out = [f"Q28 run {pd.Timestamp.now(tz='America/New_York'):%Y-%m-%d %H:%M %Z}; FRED read: {(S / 'READ_AT.txt').read_text().strip()}",
       f"S1 window {X1.index[0].date()} to {X1.index[-1].date()} ({len(X1)} days); S2 window {X2.index[0].date()} to {X2.index[-1].date()} ({len(X2)} days)",
       f"POOLED: WEAK-WIDE {len(WW)} episodes, A {WW.A.mean():.1%} vs WEAK-CALM {len(WC)} episodes, A {WC.A.mean():.1%}: diff {d:+.1f} pts, z {zz:+.2f} -> {lab}"]
for k, v in per.items():
    x, w, c = src[k]
    out.append(f"{k}: WEAK-WIDE n {v[0]}, A {v[1]:.1%} | WEAK-CALM n {v[4]}, A {v[2]:.1%} | diff {v[3]:+.1f} pts | BASE A {x.A.mean():.1%} | "
               f"B (10.5%) WW {w.B.mean():.1%} WC {c.B.mean():.1%} BASE {x.B.mean():.1%} | median 19-session WW {w.f19.median():+.2%} WC {c.f19.median():+.2%} BASE {x.f19.median():+.2%}")
out.append(f"held-back check (each source same direction at half the pooled difference or more, 5+ WEAK-WIDE): {'PASS' if held else 'FAIL'}")
for k, (x, w, c) in src.items():
    out.append(f"{k} WEAK-WIDE episodes: " + "; ".join(f"{i.date()} {r.pre:+.1%} credit{r.bc:+.0f}bp A{int(r.A)} {r.f19:+.1%}" for i, r in w.iterrows()))
pd.concat([WW1.assign(src="S1", sit="WW"), WC1.assign(src="S1", sit="WC"), WW2.assign(src="S2", sit="WW"), WC2.assign(src="S2", sit="WC")]).to_csv(D / "episodes.csv")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
