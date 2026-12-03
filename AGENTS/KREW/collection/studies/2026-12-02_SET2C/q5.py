#!/usr/bin/env python3
"""Q5 as defined in collection/QUESTIONS.md (commit a12af1b1f7). Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-02_SET2C/q5.py"""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; SRC = D / "source"
N = ["JPM", "BAC", "WFC", "C", "USB", "PNC", "COF", "FITB", "KEY"]
px = pd.DataFrame({t: pd.read_csv(SRC / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"] for t in N + ["KRE"]}).loc["2016-01-04":"2026-12-02"]
r = px.pct_change(fill_method=None).iloc[1:]; r["BASKET"] = r[N].mean(axis=1)
P = {"2016-2019": ("2016-01-01", "2019-12-31"), "2020-2022": ("2020-01-01", "2022-12-31"), "2023-2026": ("2023-01-01", "2026-12-02"), "FULL": ("2016-01-01", "2026-12-02")}
def ols_t(y, X):
    X = np.column_stack([np.ones(len(y))] + X); b, *_ = np.linalg.lstsq(X, y, rcond=None); e = y - X @ b
    s2 = e @ e / (len(y) - X.shape[1]); se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X))); return b, b / se
rows = []
for nm in N + ["BASKET"]:
    for pn, (a, b_) in P.items():
        d = pd.DataFrame({"k": r.KRE, "b": r[nm]}).loc[a:b_]
        row = {"name": nm, "period": pn, "n": 0, "corr0": round(d.k.corr(d.b), 3)}
        for kk in (1, 2, 3):
            row[f"bank_leads_{kk}"] = round(d.k.corr(d.b.shift(kk)), 3); row[f"kre_leads_{kk}"] = round(d.b.corr(d.k.shift(kk)), 3)
        z = pd.DataFrame({"y": d.k, "k1": d.k.shift(1), "b1": d.b.shift(1)}).dropna(); bb, tt = ols_t(z.y.values, [z.k1.values, z.b1.values])
        row.update({"n": len(z), "c_bank_lag1": round(bb[2], 4), "t_c": round(tt[2], 2), "b_kre_lag1": round(bb[1], 4), "t_b": round(tt[1], 2)}); rows.append(row)
T = pd.DataFrame(rows); T.to_csv(D / "q5_bigbanks.csv", index=False)
out = [f"Q5: Yahoo adjusted closes 2016-01-04 to {px.index[-1].date()}; one vendor", T.to_string(index=False), ""]
for nm in N + ["BASKET"]:
    sub = T[(T.name == nm) & (T.period != "FULL")]; t = sub.t_c.values; c = sub.c_bank_lag1.values
    if (np.abs(t) >= 2).all() and (np.sign(c) == np.sign(c[0])).all(): v = "TESTED, INFORMATIVE (one-day follow, same sign all three periods)"
    elif (np.abs(t) < 2).sum() >= 2: v = "TESTED, NO EDGE"
    else: v = "REGIME-BOUND: " + "; ".join(f"{p} t={x:+.2f}" for p, x in zip(sub.period, t))
    out.append(f"{nm}: {v}")
(D / "q5_RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
