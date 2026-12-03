#!/usr/bin/env python3
"""SET 3C rate sensitivity by period, by the rule in collection/QUESTIONS.md § 3C (commit 11512196fe, before the run).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/rates/build.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)["Adj Close"][["KRE", "SPY"]].dropna()
s2 = C / "studies/2026-12-02_SET2C/source"
tail = pd.DataFrame({t: pd.read_csv(s2 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"] for t in ("KRE", "SPY")}).loc["2026-12-02":]
px = pd.concat([raw, tail]); px = px[~px.index.duplicated(keep="last")]
fred = lambda s: pd.read_csv(s2 / f"fred_{s}.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
d2, d10 = fred("DGS2"), fred("DGS10")
Y = pd.DataFrame({"DGS2": d2.diff() * 100, "DGS10": d10.diff() * 100, "CURVE": (d10 - d2).dropna().diff() * 100})
R = (px.pct_change() * 100).rename(columns={"KRE": "KRE", "SPY": "SPY"}); R["REL"] = R.KRE - R.SPY
X = R.join(Y, how="inner").dropna().loc["2006-06-23":]
def fit(y, x):
    n = len(y)
    if n < 20 or x.std() == 0: return dict(n=n, beta=np.nan, se=np.nan, t=np.nan, corr=np.nan, lo=np.nan, hi=np.nan)
    b, a = np.polyfit(x, y, 1); e = y - (a + b * x); se = np.sqrt((e @ e) / (n - 2) / ((x - x.mean()) @ (x - x.mean())))
    return dict(n=n, beta=round(b, 4), se=round(se, 4), t=round(b / se, 2), corr=round(np.corrcoef(x, y)[0, 1], 3), lo=round(b - 1.96 * se, 4), hi=round(b + 1.96 * se, 4))
REG = {"BEFORE-2022": ("2006-06-23", "2021-12-31"), "2022-2023": ("2022-01-01", "2023-12-31"), "2024-ON": ("2024-01-01", "2026-12-31")}
rows = []
for ret in ("KRE", "REL"):
    for yv in ("DGS2", "DGS10", "CURVE"):
        for yr, g in X.groupby(X.index.year): rows.append(dict(ret=ret, yield_=yv, cut=str(yr), days="all", **fit(g[ret].values, g[yv].values)))
        for rn, (a, b) in REG.items():
            g = X.loc[a:b]
            rows.append(dict(ret=ret, yield_=yv, cut=rn, days="all", **fit(g[ret].values, g[yv].values)))
            for side, m in (("up", g[yv] > 0), ("down", g[yv] < 0)): rows.append(dict(ret=ret, yield_=yv, cut=rn, days=side, **fit(g[ret][m].values, g[yv][m].values)))
        g = X; rows.append(dict(ret=ret, yield_=yv, cut="FULL", days="all", **fit(g[ret].values, g[yv].values)))
T = pd.DataFrame(rows); T.to_csv(D / "rate_betas.csv", index=False)
out = [f"common dates {X.index[0].date()} to {X.index[-1].date()} ({len(X)} days); beta = % return per +1 bp; KRE and SPY Yahoo adjusted, yields FRED"]
for ret in ("KRE", "REL"):
    for yv in ("DGS2", "DGS10", "CURVE"):
        sub = T[(T.ret == ret) & (T.yield_ == yv)]
        reg = sub[sub.cut.isin(REG) & (sub.days == "all")].set_index("cut")
        b0 = reg.loc["BEFORE-2022"]
        verdict = []
        for rn in ("2022-2023", "2024-ON"):
            r = reg.loc[rn]; diff = r.hi < b0.lo or r.lo > b0.hi; verdict.append(f"{rn} {'DIFFERENT' if diff else 'not different'} from BEFORE-2022")
        out.append(f"\n{ret} on {yv}: " + " | ".join(f"{c} {r.beta:+.4f} (95% {r.lo:+.4f} to {r.hi:+.4f}, n {r.n}, corr {r['corr']:+.2f})" for c, r in reg.iterrows()) + " -> " + "; ".join(verdict))
        ud = sub[sub.cut.isin(REG) & (sub.days != "all")]
        out.append("  up/down days: " + " | ".join(f"{r.cut} {r.days} {r.beta:+.4f} (n {r.n})" for r in ud.itertuples()))
        yrs = sub[sub.cut.str.isdigit()]
        out.append("  by year: " + " ".join(f"{r.cut}:{r.beta:+.3f}" for r in yrs.itertuples()))
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
