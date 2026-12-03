import pathlib, numpy as np, pandas as pd
ROOT = pathlib.Path("/home/willi/Research-workspace"); C = ROOT / "AGENTS/KREW/collection"
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)["Adj Close"][["KRE", "SPY"]].dropna()
s2 = C / "studies/2026-12-02_SET2C/source"
tail = pd.DataFrame({t: pd.read_csv(s2 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"] for t in ("KRE", "SPY")}).loc["2026-12-02":]
px = pd.concat([raw, tail]); px = px[~px.index.duplicated(keep="last")]
d10 = pd.read_csv(s2 / "fred_DGS10.csv", index_col=0, parse_dates=True, na_values=".").iloc[:, 0].astype(float).dropna()
R = px.pct_change() * 100; R["REL"] = R.KRE - R.SPY
X = R.join(pd.DataFrame({"chg": d10.diff() * 100, "lvl_prev": d10.shift(1)}), how="inner").dropna().loc["2006-06-23":]
def row(name, g):
    b = np.polyfit(g.chg, g.KRE, 1)[0] if len(g) > 20 else np.nan
    br = np.polyfit(g.chg, g.REL, 1)[0] if len(g) > 20 else np.nan
    yrs = sorted(set(g.index.year))
    print(f"{name:28s} n {len(g):5d}  KRE beta {b*10:+.2f}%/10bp  KRE-SPY beta {br*10:+.2f}%/10bp  KRE ann {g.KRE.mean()*252:+6.1f}%  KRE-SPY ann {g.REL.mean()*252:+6.1f}%  years {yrs[0]}-{yrs[-1]}")
bins = [(-9, 2), (2, 3), (3, 4), (4, 4.5), (4.5, 9)]
for lo, hi in bins: row(f"10Y prior close {lo}-{hi}", X[(X.lvl_prev >= lo) & (X.lvl_prev < hi)])
hi = X[X.lvl_prev >= 4.5]
row(">=4.5 in 2006-2007", hi.loc[:"2007-12-31"]); row(">=4.5 in 2023-2026", hi.loc["2023-01-01":]); row(">=4.5 in 2026", hi.loc["2026-01-01":])
row(">=5.0 any", X[X.lvl_prev >= 5.0]); row(">=5.0 in 2026", X[X.lvl_prev >= 5.0].loc["2026-01-01":])
row("ALL", X)
print("last date", X.index[-1].date(), "last 10Y", d10.iloc[-1], d10.index[-1].date())
print("days >=5.0 by year:", X[X.lvl_prev>=5.0].groupby(X[X.lvl_prev>=5.0].index.year).size().to_dict())
