#!/usr/bin/env python3
"""SET 6, Q16-Q19, by the rules in collection/QUESTIONS.md § SET 6 (commit c3ff4048c1, 16:00:28 ET, before any pull).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-03_SET6/run.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
out = []; P = lambda *a: out.append(" ".join(str(x) for x in a))
# --- data
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)["Adj Close"][["KRE", "SPY"]].dropna()
s2 = C / "studies/2026-12-02_SET2C/source"
tail = pd.DataFrame({t: pd.read_csv(s2 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"] for t in ("KRE", "SPY")}).loc["2026-12-02":]
px = pd.concat([raw, tail]); px = px[~px.index.duplicated(keep="last")]
fred = lambda s: pd.read_csv(S / f"fred_{s}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
y10, real, be = fred("DGS10"), fred("DFII10"), fred("T10YIE")
gap = lambda n: y10 - y10.rolling(n).mean()
G = pd.DataFrame({"lvl": y10, "gap": gap(1260), "gap3": gap(756), "gap7": gap(1764), "dy": y10.diff() * 100})
G[["lvl_p", "gap_p", "gap3_p", "gap7_p"]] = G[["lvl", "gap", "gap3", "gap7"]].shift(1)
gspc = pd.read_csv(S / "yahoo_GSPC_daily.csv", index_col=0, parse_dates=True)["Close"]
mem = sorted(p.name[6:-10] for p in S.glob("yahoo_*_daily.csv") if "GSPC" not in p.name)
B = pd.DataFrame({t: pd.read_csv(S / f"yahoo_{t}_daily.csv", index_col=0, parse_dates=True)["Adj Close"] for t in mem})
BR = B.pct_change(fill_method=None) * 100
big = (BR.abs() > 50).sum().sum(); P(f"basket: {len(mem)} members; daily returns beyond +/-50%: {big} (kept; stated)")
zero_share = (BR.loc["1990":"2005"] == 0).sum().sum() / BR.loc["1990":"2005"].notna().sum().sum()
P(f"basket 1990-2005: share of member-days with a zero return {zero_share:.1%} (thin trading attenuates betas; stated)")
basket = BR.mean(axis=1, skipna=True).rename("BASK")
R = pd.DataFrame({"KRE": px.KRE.pct_change() * 100, "SPY": px.SPY.pct_change() * 100})
X = pd.concat([R, basket, gspc.pct_change().mul(100).rename("GSPC")], axis=1).join(G, how="inner")
def ols(y, *xs):
    m = pd.concat([y, *xs], axis=1).dropna(); Y = m.iloc[:, 0].values; Z = np.column_stack([np.ones(len(m))] + [m.iloc[:, i].values for i in range(1, m.shape[1])])
    b, *_ = np.linalg.lstsq(Z, Y, rcond=None); e = Y - Z @ b; s2_ = e @ e / (len(Y) - Z.shape[1]); se = np.sqrt(np.diag(s2_ * np.linalg.inv(Z.T @ Z)))
    return b, se, len(Y)
# --- fidelity
f = X.loc["2006-06-23":"2026-12-01", ["KRE", "BASK", "dy"]].dropna()
P(f"\nFIDELITY basket vs KRE 2006-06-23..2026-12-01: daily corr {f.KRE.corr(f.BASK):.3f}, n {len(f)}")
yb = pd.DataFrame({k: {yr: ols(g[k], g.dy)[0][1] for yr, g in f.groupby(f.index.year)} for k in ("KRE", "BASK")})
P(f"  yearly beta corr {yb.KRE.corr(yb.BASK):.3f}; mean KRE {yb.KRE.mean():+.3f}, basket {yb.BASK.mean():+.3f}; ratio basket/KRE (OLS through 0) {(yb.BASK*yb.KRE).sum()/(yb.KRE**2).sum():.2f}")
P("  by year KRE/basket: " + " ".join(f"{y}:{a:+.3f}/{b:+.3f}" for y, (a, b) in yb.iterrows()))
# --- Q16
P("\n== Q16 ==")
K = X.loc["2006-06-23":"2026-12-01"].dropna(subset=["KRE", "dy", "lvl_p", "gap_p"])
models = {}
for z in ("lvl_p", "gap_p"):
    b, se, n = ols(K.KRE, K.dy, K.dy * K[z]); models[z] = b; P(f"fit KRE on dy + dy*{z}: b {b[1]:+.4f} (se {se[1]:.4f}), c {b[2]:+.4f} (se {se[2]:.4f}), n {n}")
H = X.loc["1990-01-02":"2005-12-30"].dropna(subset=["BASK", "dy", "lvl_p", "gap_p"])
rows = []
for yr, g in H.groupby(H.index.year):
    b, se, n = ols(g.BASK, g.dy)
    rows.append(dict(year=yr, n=n, real=b[1], se=se[1], lvl=g.lvl_p.mean(), gap=g.gap_p.mean(),
                     LEVEL=models["lvl_p"][1] + models["lvl_p"][2] * g.lvl_p.mean(), GAP=models["gap_p"][1] + models["gap_p"][2] * g.gap_p.mean(), NAIVE=0.152))
T = pd.DataFrame(rows).set_index("year"); T.round(4).to_csv(D / "q16_years.csv")
P(T.round(3).to_string())
mae = {m: (T[m] - T.real).abs().mean() for m in ("LEVEL", "GAP", "NAIVE")}
P("MAE: " + ", ".join(f"{m} {v:.4f}" for m, v in mae.items()))
if mae["GAP"] <= 0.75 * mae["LEVEL"]: lab = "GAP FITS BETTER"
elif mae["LEVEL"] <= 0.75 * mae["GAP"]: lab = "LEVEL FITS BETTER"
else: lab = "NEITHER"
win = "GAP" if lab.startswith("GAP") else "LEVEL" if lab.startswith("LEVEL") else None
P(f"Q16 GRADED: {lab}" + (f"; {win} vs NAIVE: {'beats' if mae[win] < mae['NAIVE'] else 'no better than a constant'}" if win else ""))
P(f"  descriptive: basket 1990-2005 pooled beta {ols(H.BASK, H.dy)[0][1]:+.4f}; mean realized yearly {T.real.mean():+.4f}")
for z in ("gap3_p", "gap7_p"):
    K2 = K.dropna(subset=[z]); b, _, _ = ols(K2.KRE, K2.dy, K2.dy * K2[z]); H2 = H.dropna(subset=[z])
    pr = H2.groupby(H2.index.year)[z].mean() * b[2] + b[1]; P(f"  robustness {z}: fit c {b[2]:+.4f}; MAE vs realized {(pr - T.real.loc[pr.index]).abs().mean():.4f}")
# --- Q17
P("\n== Q17 ==")
rel = pd.concat([(X.BASK - X.GSPC).loc["1990-01-02":"2006-06-22"], (X.KRE - X.SPY).loc["2006-06-23":"2026-12-01"]]).dropna()
out_r = pd.concat([X.BASK.loc[:"2006-06-22"], X.KRE.loc["2006-06-23":"2026-12-01"]]).loc["1990-01-02":].dropna()
idx = rel.index; blocks = []
for i in range(0, len(idx) - 62, 63):
    s, e = idx[i], idx[i + 62]; gp = G.gap_p.asof(s)
    blocks.append(dict(start=s.date(), end=e.date(), gap=gp, rel=rel.loc[s:e].sum(), own=out_r.loc[s:e].sum()))
Bk = pd.DataFrame(blocks); Bk["HIGH"] = Bk.gap >= 1.0; Bk["period"] = np.where(pd.to_datetime(Bk.start).dt.year <= 2018, "TEST", "HOLDOUT")
Bk.round(3).to_csv(D / "q17_blocks.csv", index=False)
res = {}
for per in ("TEST", "HOLDOUT"):
    g = Bk[Bk.period == per]; h, r = g[g.HIGH], g[~g.HIGH]
    res[per] = (h.rel.median() - r.rel.median(), len(h), len(r)); P(f"{per}: HIGH n {len(h)} median rel {h.rel.median():+.2f} (own {h.own.median():+.2f}); REST n {len(r)} median rel {r.rel.median():+.2f} (own {r.own.median():+.2f}); diff {res[per][0]:+.2f}")
    if len(h): P("   HIGH blocks: " + "; ".join(f"{x.start} gap {x.gap:+.2f} rel {x.rel:+.1f}" for x in h.itertuples()))
dT, nT, _ = res["TEST"]; dH, nH, _ = res["HOLDOUT"]
if nT >= 8 and dT > -2.0: lab = "NO EDGE"
elif nT >= 8 and nH >= 8 and dT <= -2.0 and dH <= 0.5 * dT: lab = "INFORMATIVE"
else: lab = "TOO FEW TO SAY"
P(f"Q17 GRADED: {lab} (TEST {dT:+.2f} n {nT}; HOLDOUT {dH:+.2f} n {nH})")
# --- Q18
P("\n== Q18 (descriptive) ==")
ev = pd.read_csv(C / "events/EVENT_DATES.tsv", sep="\t"); pay = pd.to_datetime(ev[(ev["class"] == "PAYROLLS") & (ev.confirmed == "CONFIRMED")].session_date)
Q = X.loc["2006-06-23":"2026-12-01"].dropna(subset=["KRE", "SPY", "dy"]).copy(); Q["rel"] = Q.KRE - Q.SPY
cuts = [-99, -8, -3, 3, 8, 99]; labs = ["<=-8", "-8..-3", "-3..+3", "+3..+8", ">=+8"]
Q["bk"] = pd.cut(Q.dy, cuts, labels=labs, right=False); Q["pay"] = Q.index.isin(pay); Q["era"] = np.where(Q.index.year >= 2022, "2022-ON", "BEFORE-2022")
for era in ("BEFORE-2022", "2022-ON"):
    g = Q[(Q.era == era) & Q.pay]; t = g.groupby("bk", observed=False).rel.agg(["count", "median"]); P(f"(a) payroll days {era}: " + "; ".join(f"{k} n {int(r['count'])} med {r['median']:+.2f}" for k, r in t.iterrows()))
g = Q[Q.era == "2022-ON"]; t = g.groupby("bk", observed=False).rel.agg(["count", "median"]); P("(b) all days 2022-ON: " + "; ".join(f"{k} n {int(r['count'])} med {r['median']:+.2f}" for k, r in t.iterrows()))
t = g.groupby("bk", observed=False).KRE.median(); P("    KRE outright all days 2022-ON medians: " + "; ".join(f"{k} {v:+.2f}" for k, v in t.items()))
g = Q[(Q.era == "2022-ON") & Q.pay]; P("(c) 2022-ON payroll days with rel <= -1.0: " + "; ".join(f"{k} {int((gg.rel <= -1).sum())}/{len(gg)}" for k, gg in g.groupby("bk", observed=False)))
P("    2022-ON payroll days list: " + "; ".join(f"{d.date()} dy {r.dy:+.0f} KRE {r.KRE:+.2f} rel {r.rel:+.2f}" for d, r in g.iterrows()))
# --- Q19
P("\n== Q19 ==")
V = X.join(pd.DataFrame({"dr": real.diff() * 100, "db": be.diff() * 100}), how="inner").dropna(subset=["KRE", "SPY", "dr", "db"])
V["rel"] = V.KRE - V.SPY
per = {"EARLY": ("2006-06-23", "2021-12-31"), "TEST": ("2022-01-03", "2024-06-28"), "HOLDOUT": ("2024-07-01", "2026-12-01")}
Dd = {}
for k, (a, b_) in per.items():
    g = V.loc[a:b_]
    for yv in ("KRE", "rel"):
        b, se, n = ols(g[yv], g.dr, g.db)
        P(f"{k} {yv}: real {b[1]:+.4f} (95% {b[1]-1.96*se[1]:+.4f} to {b[1]+1.96*se[1]:+.4f}); breakeven {b[2]:+.4f} (95% {b[2]-1.96*se[2]:+.4f} to {b[2]+1.96*se[2]:+.4f}); D {b[1]-b[2]:+.4f}; n {n}")
        if yv == "KRE": Dd[k] = (b[1] - b[2], b[1] + 1.96 * se[1], b[2] + 1.96 * se[2])
dT, rhiT, ihiT = Dd["TEST"]; dH = Dd["HOLDOUT"][0]
if dT <= -0.03 and rhiT < 0 and dH <= 0.5 * dT: lab = "REAL HURTS MORE"
elif dT >= 0.03 and ihiT < 0 and dH >= 0.5 * dT: lab = "INFLATION PART HURTS MORE"
else: lab = "NO EDGE (neither part dominates)"
P(f"Q19 GRADED: {lab}")
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
