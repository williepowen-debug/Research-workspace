#!/usr/bin/env python3
"""SET 3C: QQQ beta to the 10-year (percent per bp) by calendar year and by Q5 sign regime, all days and rate-up / rate-down
days separately. Same saved sources as run.py (Yahoo adjusted QQQ; FRED DGS10). Beta = OLS slope of QQQ daily % return on the
daily change in DGS10 (bp). Rate-up / rate-down: days with change > 0 / < 0 bp (0-bp days in neither). Descriptive.
Run from repo root: .venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-02_SET2C_relationships/run_3c.py"""
import pathlib, numpy as np, pandas as pd
H = pathlib.Path(__file__).resolve().parent; S = H / "sources"
px = pd.read_csv(S / "yahoo_adjusted_closes.csv", index_col=0, parse_dates=True)["QQQ"].dropna()
y = pd.to_numeric(pd.read_csv(S / "fred_DGS10.csv", index_col=0, parse_dates=True).iloc[:, 0], errors="coerce")
d = pd.DataFrame({"q": px.pct_change() * 100, "bp": y.reindex(px.index).diff() * 100}).dropna()
d = d[d.index >= "2010-01-01"]
fl = pd.read_csv(H / "Q5_10y_flips.csv", parse_dates=["date"])
def b(g):
    return (np.polyfit(g.bp, g.q, 1)[0] if len(g) > 20 and g.bp.std() > 0 else np.nan, len(g))
def row(label, g):
    a, n = b(g); u, nu = b(g[g.bp > 0]); w, nw = b(g[g.bp < 0])
    return dict(period=label, beta_all=a, n_all=n, beta_up=u, n_up=nu, beta_down=w, n_down=nw)
R = [row(str(yr), g) for yr, g in d.groupby(d.index.year)]
edges = [d.index[0]] + list(fl.date) + [d.index[-1] + pd.Timedelta(days=1)]
start_sign = "+" if fl.iloc[0]["to"] == "to -" else "-"
for i in range(len(edges) - 1):
    g = d[(d.index >= edges[i]) & (d.index < edges[i + 1])]
    sign = start_sign if i == 0 else ("+" if fl.iloc[i - 1]["to"] == "to +" else "-")
    R.append(row(f"regime {sign} {edges[i].date()}..{(edges[i+1]-pd.Timedelta(days=1)).date()}", g))
R.append(row("all 2010-2026", d))
T = pd.DataFrame(R); T.round(4).to_csv(H / "Q5b_3C_rate_beta.csv", index=False)
pos = d.index.map(lambda x: None)
print(T.round(3).to_string(index=False))
