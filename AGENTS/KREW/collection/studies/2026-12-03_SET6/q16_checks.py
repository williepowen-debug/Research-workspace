#!/usr/bin/env python3
"""Q16 descriptive checks written AFTER the graded run (not graded): thin trading and the market's own yield beta. Run from repo root with .venv/bin/python -I."""
import pathlib, numpy as np, pandas as pd
D = pathlib.Path(__file__).resolve().parent; S = D / "source"
y10 = pd.read_csv(S / "fred_DGS10.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
gspc = pd.read_csv(S / "yahoo_GSPC_daily.csv", index_col=0, parse_dates=True)["Close"]
mem = sorted(p.name[6:-10] for p in S.glob("yahoo_*_daily.csv") if "GSPC" not in p.name)
B = pd.DataFrame({t: pd.read_csv(S / f"yahoo_{t}_daily.csv", index_col=0, parse_dates=True)["Adj Close"] for t in mem})
lvl = B.pct_change(fill_method=None).mean(axis=1).add(1).cumprod()
big5 = ["TFC", "RF", "HBAN", "MTB", "ZION", "FHN", "CFR", "CBSH", "BPOP", "ASB"]
lvl10 = B[big5].pct_change(fill_method=None).mean(axis=1).add(1).cumprod()
def beta(y, x): m = pd.concat([y, x], axis=1).dropna(); return np.polyfit(m.iloc[:, 1], m.iloc[:, 0], 1)[0] if len(m) > 20 else np.nan
rows = []
for freq, lab in (("D", "daily"), ("W-FRI", "weekly")):
    yb = y10.resample(freq).last() if freq != "D" else y10
    dy = yb.diff() * 100
    for nm, s in (("BASKET44", lvl), ("TOP10", lvl10), ("GSPC", gspc)):
        r = (s.resample(freq).last() if freq != "D" else s).pct_change() * 100
        mk = (gspc.resample(freq).last() if freq != "D" else gspc).pct_change() * 100
        for yr in range(1990, 2027):
            sl = slice(f"{yr}-01-01", f"{yr}-12-31")
            rows.append(dict(freq=lab, series=nm, year=yr, beta_dy=beta(r.loc[sl], dy.loc[sl]), beta_mkt=beta(r.loc[sl], mk.loc[sl]) if nm != "GSPC" else 1.0))
T = pd.DataFrame(rows); T.round(4).to_csv(D / "q16_checks.csv", index=False)
for lab in ("daily", "weekly"):
    print(f"\n{lab}: beta to 10Y change (% per bp) by year — BASKET44 / TOP10 / GSPC ; basket market beta")
    t = T[T.freq == lab].pivot(index="year", columns="series", values="beta_dy"); m = T[(T.freq == lab) & (T.series == "BASKET44")].set_index("year").beta_mkt
    for y in t.index: print(f"  {y}: {t.loc[y,'BASKET44']:+.3f} / {t.loc[y,'TOP10']:+.3f} / {t.loc[y,'GSPC']:+.3f} ; mkt {m.loc[y]:.2f}")
    for a, b in ((1990, 1997), (1998, 2005), (2006, 2021), (2022, 2026)):
        s = t.loc[a:b]; print(f"  mean {a}-{b}: basket {s.BASKET44.mean():+.3f} top10 {s.TOP10.mean():+.3f} GSPC {s.GSPC.mean():+.3f}")
