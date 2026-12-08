# Follow-on to check.py (same saved sources, no new pull): by calendar half-year, the count of |QQEW-QQQE| > 0.30%
# days, the sd of the daily difference, and each fund's beta and correlation to QQQ on unadjusted closes.
import pathlib, pandas as pd, numpy as np
S = pathlib.Path(__file__).resolve().parent / "sources"
c = pd.DataFrame({t: pd.read_csv(S / f"yahoo_{t}_daily_actions.csv", index_col=0, parse_dates=True)["Close"] for t in ("QQEW", "QQQE", "QQQ")})
r = c.pct_change().dropna().loc["2024-07-01":]
grp = r.index.year.astype(str) + np.where(r.index.month <= 6, "H1", "H2")
print(f"{'period':8} {'n':>4} {'>0.3%':>6} {'sd diff':>8} {'beta QQEW':>10} {'beta QQQE':>10} {'corr QQEW':>10} {'corr QQQE':>10}")
for g, x in r.groupby(grp):
    d = (x.QQEW - x.QQQE) * 100
    b = {t: np.cov(x[t], x.QQQ)[0, 1] / x.QQQ.var() for t in ("QQEW", "QQQE")}
    print(f"{g:8} {len(x):4d} {(d.abs() > 0.3).sum():6d} {d.std():8.3f} {b['QQEW']:10.2f} {b['QQQE']:10.2f} {x.QQEW.corr(x.QQQ):10.3f} {x.QQQE.corr(x.QQQ):10.3f}")
m = r.loc["2025-12-01":"2026-02-15"]; d = (m.QQEW - m.QQQE) * 100
print("\nfirst dates with |diff| > 0.30% from 2025-12-01:", ", ".join(str(i.date()) for i in d[d.abs() > 0.3].index[:6]))
