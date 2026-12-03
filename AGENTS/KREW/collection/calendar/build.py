#!/usr/bin/env python3
"""SET 4A calendar effects, by the rule in collection/QUESTIONS.md § 4A (commit 00a192c0d6, before the table).
Run from repo root: .venv/bin/python -I AGENTS/KREW/collection/calendar/build.py"""
import pathlib, numpy as np, pandas as pd
from scipy.stats import mannwhitneyu
D = pathlib.Path(__file__).resolve().parent; ROOT = next(p for p in D.parents if (p / ".git").exists()); C = ROOT / "AGENTS/KREW/collection"
raw = pd.read_csv(C / "2026-12-02_price-history/source/yahoo_daily_full.csv", header=[0, 1], index_col=0, parse_dates=True)["Adj Close"][["KRE", "SPY"]].dropna()
s2 = C / "studies/2026-12-02_SET2C/source"
tail = pd.DataFrame({t: pd.read_csv(s2 / f"yahoo_{t}.csv", index_col=0, parse_dates=True)["Adj Close"] for t in ("KRE", "SPY")}).loc["2026-12-02":]
px = pd.concat([raw, tail]); px = px[~px.index.duplicated(keep="last")]
r = px.pct_change().dropna(); r = r.loc["2006-06-23":]; r["REL"] = r.KRE - r.SPY
idx = r.index; dfm = pd.DataFrame(index=idx)
ym = idx.to_period("M"); pos = pd.Series(range(len(idx)), idx)
first = pos.groupby(ym).transform("min"); last = pos.groupby(ym).transform("max")
dfm["TOM"] = ((pos - first) < 3) | ((last - pos) < 3)
def third_friday(y, m):
    d = pd.Timestamp(y, m, 1); return d + pd.Timedelta(days=(4 - d.weekday()) % 7 + 14)
wk = idx.to_period("W-FRI")
tf = {pd.Timestamp(third_friday(y, m)).to_period("W-FRI") for y in range(2006, 2027) for m in range(1, 13)}
tfq = {pd.Timestamp(third_friday(y, m)).to_period("W-FRI") for y in range(2006, 2027) for m in (3, 6, 9, 12)}
dfm["OPEX"] = [w in tf for w in wk]; dfm["QOPEX"] = [w in tfq for w in wk]
reb = np.zeros(len(idx), bool)
for y in range(2006, 2027):
    for m in (3, 6, 9, 12):
        f = third_friday(y, m); j = idx.searchsorted(f)
        if j < len(idx) and idx[j] == f: reb[max(0, j - 2):j + 3] = True
dfm["REBAL"] = reb
rows = []
def add(name, a, b, kind):
    for col in ("KRE", "REL"):
        x, y = a[col].dropna(), b[col].dropna(); p = mannwhitneyu(x, y).pvalue
        rows.append(dict(reading=name, series=col, kind=kind, n=len(x), median_pct=round(x.median() * 100, 3), mean_pct=round(x.mean() * 100, 3), share_pos=round((x > 0).mean() * 100, 1),
                         base_n=len(y), base_median_pct=round(y.median() * 100, 3), base_share_pos=round((y > 0).mean() * 100, 1), p=p))
for k in ("TOM", "OPEX", "QOPEX", "REBAL"): add(k, r[dfm[k]], r[~dfm[k]], "daily")
gm = (1 + r).groupby(ym).prod() - 1; gm = gm.iloc[1:-1]   # drop partial first (Jun 2006) and last (Dec 2026) months
for m in range(1, 13): add(f"MONTH-{m:02d}", gm[gm.index.month == m], gm, "monthly")
cum10 = (1 + r).rolling(10).apply(np.prod, raw=True) - 1; cum10 = cum10.dropna()
yd, yj = [], []
for y in sorted(set(idx.year)):
    s = r[r.index.year == y]
    if y not in (2006, 2026) and len(s) > 20: yd.append((1 + s.iloc[-10:]).prod() - 1)
    if y != 2006 and len(s) >= 10: yj.append((1 + s.iloc[:10]).prod() - 1)
add("YE-DEC (last 10 sessions)", pd.DataFrame(yd), cum10, "10-session"); add("YE-JAN (first 10 sessions)", pd.DataFrame(yj), cum10, "10-session")
T = pd.DataFrame(rows); m = len(T)
T["bonferroni_survives"] = T.p < 0.05 / m
T["bh10_survives"] = False
ps = T.p.sort_values(); k = max([i for i, v in enumerate(ps.values, 1) if v <= 0.10 * i / m] or [0])
if k: T.loc[ps.index[:k], "bh10_survives"] = True
T["label"] = np.where(T.bonferroni_survives, "TESTED, INFORMATIVE (survives Bonferroni)", "SEEN"); T["p"] = T.p.round(5)
T.to_csv(D / "CALENDAR.tsv", sep="\t", index=False)
# December 2026 base rates
dec = []
for y in range(2006, 2026):
    s = px.KRE; a = s.loc[f"{y}-12-03":].index[0]; b1 = s.loc[:f"{y}-12-31"].index[-1]; b2 = s.loc[:f"{y+1}-01-15"].index[-1]
    if a < s.index[0] or b2 > s.index[-1]: continue
    dec.append(dict(year=y, to_dec31=(s[b1] / s[a] - 1) * 100, to_jan15=(s[b2] / s[a] - 1) * 100))
DC = pd.DataFrame(dec); DC.round(2).to_csv(D / "december_base_rates.csv", index=False)
out = [f"daily returns {idx[0].date()} to {idx[-1].date()} ({len(r)} sessions); {m} tests; Bonferroni threshold {0.05/m:.5f}; BH 10% survivors {int(T.bh10_survives.sum())}",
       T[["reading", "series", "n", "median_pct", "share_pos", "base_median_pct", "base_share_pos", "p", "bonferroni_survives", "bh10_survives"]].to_string(index=False),
       f"\nDECEMBER base rates (first session on/after 12/03 to 12/31, and to 1/15), years {DC.year.min()}-{DC.year.max()}, n {len(DC)}: "
       f"to 12/31 median {DC.to_dec31.median():+.2f}% (up {(DC.to_dec31>0).mean()*100:.0f}%); to 1/15 median {DC.to_jan15.median():+.2f}% (up {(DC.to_jan15>0).mean()*100:.0f}%); "
       f"to 12/31 worst {DC.to_dec31.min():+.2f}% ({int(DC.loc[DC.to_dec31.idxmin(),'year'])}), best {DC.to_dec31.max():+.2f}%"]
(D / "RESULT.txt").write_text("\n".join(out) + "\n"); print("\n".join(out))
