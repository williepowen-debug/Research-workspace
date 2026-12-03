"""4B calendar effects. Rules: ../README.md (committed before this script ran).
Run from the repository root: .venv/bin/python -I AGENTS/QUBE/collection/calendar/scripts/run.py
"""
import pathlib, datetime as dt
import numpy as np, pandas as pd, yfinance as yf

D = pathlib.Path(__file__).resolve().parents[1]; OUT = D / "out"
rng = np.random.default_rng(20261203)
NPERM, NTESTS = 10000, 38
stamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
raw = yf.download(["QQQ", "SPY"], start="1999-03-01", end=dt.date.today().isoformat(), auto_adjust=True, progress=False)["Close"].dropna()
raw.index = pd.to_datetime(raw.index)
raw.to_csv(OUT / "prices_adjusted.csv")
c = raw[raw.index >= "1999-03-10"]
days = c.index
def win(i0, i1):  # return from close at position i0 to close at i1, QQQ and QQQ minus SPY, in %
    q = (c.QQQ.iloc[i1] / c.QQQ.iloc[i0] - 1) * 100; s = (c.SPY.iloc[i1] / c.SPY.iloc[i0] - 1) * 100
    return q, q - s

def third_friday(y, m):
    d = pd.Timestamp(y, m, 15); return d + pd.Timedelta(days=(4 - d.weekday()) % 7)
pos = {d: i for i, d in enumerate(days)}
def first_on_or_after(d): return days.searchsorted(d)
def last_on_or_before(d): return days.searchsorted(d, side="right") - 1

occ = {k: [] for k in range(1, 20)}   # reading -> list of (start_pos, end_pos)
ym = pd.Series(days, index=days).groupby([days.year, days.month])
month_ends = [g.index[-1] for _, g in ym]
if month_ends[-1].month == days[-1].month and days[-1].year == month_ends[-1].year:
    month_ends_all = month_ends; month_ends = month_ends[:-1]  # the current month is incomplete: never an occurrence
for i, me in enumerate(month_ends[1:], 1):           # 1-12 calendar months
    occ[me.month].append((pos[month_ends[i - 1]], pos[me]))
for me in month_ends[:-1]:                            # 13 turn of month
    p = pos[me]
    if p - 3 >= 0 and p + 3 < len(days): occ[13].append((p - 3, p + 3))
for y in range(1999, days[-1].year + 1):
    for m in range(1, 13):
        tf = third_friday(y, m)
        if tf > days[-1] or tf < days[0] + pd.Timedelta(days=7): continue
        mon = tf - pd.Timedelta(days=4)
        a = first_on_or_after(mon) - 1; b = last_on_or_before(tf)
        if a >= 0 and b > a: occ[15 if m in (3, 6, 9, 12) else 14].append((a, b))
        e = first_on_or_after(tf + pd.Timedelta(days=1))      # effective date E
        if e - 3 >= 0 and e + 2 < len(days) and m in (3, 6, 9, 12):
            occ[16 if m == 12 else 17].append((e - 3, e + 2))
years = sorted(set(days.year))
for y in years:
    yd = [pos[d] for d in days if d.year == y]
    if y < days[-1].year and len(yd) > 11: occ[18].append((yd[-11], yd[-1]))
    if y > years[0] and len(yd) >= 10: occ[19].append((yd[0] - 1, yd[9]))

names = {**{m: pd.Timestamp(2000, m, 1).strftime("%B") for m in range(1, 13)}, 13: "Turn of month (last 3 + first 3)",
         14: "Expiry week, non-quarterly", 15: "Expiry week, quarterly", 16: "5 sessions around Dec reconstitution",
         17: "5 sessions around Mar/Jun/Sep rebalance", 18: "Last 10 sessions of the year", 19: "First 10 sessions of the year"}
allmonths = [win(pos[month_ends[i - 1]], pos[month_ends[i]]) for i in range(1, len(month_ends))]
def base_windows(L, lo):  # all same-length windows starting at or after position lo
    return [win(i, i + L) for i in range(lo, len(days) - L)]

def perm_p(obs_vals, pool):
    pool = np.asarray(pool); n = len(obs_vals); obs = np.median(obs_vals); mid = np.median(pool)
    draws = np.median(pool[rng.integers(0, len(pool), size=(NPERM, n))], axis=1)
    return float((np.abs(draws - mid) >= abs(obs - mid)).mean())
rows = []
for span, lo_date in [("FULL", "1999-03-10"), ("EX-BUBBLE", "2004-01-02")]:
    lo = days.searchsorted(pd.Timestamp(lo_date))
    cache = {}
    for k in range(1, 20):
        o = [(a, b) for a, b in occ[k] if a >= lo]
        vals = [win(a, b) for a, b in o]
        if not vals: continue
        q = np.array([v[0] for v in vals]); x = np.array([v[1] for v in vals])
        if k <= 12:
            pool = [v for i, v in enumerate(allmonths, 1) if pos[month_ends[i - 1]] >= lo]
        else:
            L = int(round(np.median([b - a for a, b in o])))
            pool = cache.setdefault(L, base_windows(L, lo))
        pq, px = np.array([p[0] for p in pool]), np.array([p[1] for p in pool])
        for series, v, bp in [("QQQ", q, pq), ("QQQ-SPY", x, px)]:
            p = perm_p(v, bp) if span == "FULL" else float("nan")
            lab = ("TOO FEW TO SAY" if len(v) < 20 else "TESTED, INFORMATIVE" if p < 0.05 / NTESTS else
                   "NOMINAL" if p < 0.05 else "TESTED, NO EDGE") if span == "FULL" else "(shown beside)"
            rows.append(dict(span=span, reading=k, name=names[k], series=series, n=len(v), median=np.median(v),
                             share_pos=(v > 0).mean() * 100, base_median=np.median(bp), base_share_pos=(bp > 0).mean() * 100,
                             p=p, label=lab))
t = pd.DataFrame(rows)
t.round(3).to_csv(OUT / "readings.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
full = t[t.span == "FULL"].drop(columns="span"); ex = t[t.span == "EX-BUBBLE"][["reading", "series", "n", "median", "share_pos"]]
m = full.merge(ex, on=["reading", "series"], suffixes=("", "_2004"))
print(f"run {stamp} ET; QQQ/SPY adjusted closes {days[0].date()} .. {days[-1].date()} ({len(days)} sessions); {NPERM} permutations; {NTESTS} tests")
print(m.round(2).to_string(index=False))
print("exact p:", full[full.p < 0.05][["name", "series", "p"]].to_string(index=False))
print(f"\nSurvive Bonferroni (p < {0.05/NTESTS:.4f}): {int((full.label == 'TESTED, INFORMATIVE').sum())} of {NTESTS}; NOMINAL only: {int((full.label == 'NOMINAL').sum())}")

# December 2026 application
print("\nDECEMBER BASE RATES from the close of the 2nd session of December:")
for span, lo_date in [("FULL", "1999-03-10"), ("EX-BUBBLE", "2004-01-02")]:
    r_ye, r_115 = [], []
    for y in years:
        dd = [d for d in days if d.year == y and d.month == 12]
        if len(dd) < 2 or dd[1] < pd.Timestamp(lo_date) or y >= days[-1].year: continue
        a = pos[dd[1]]; b = pos[dd[-1]]; j = last_on_or_before(pd.Timestamp(y + 1, 1, 15))
        r_ye.append(win(a, b)[0]); r_115.append(win(a, j)[0])
    r_ye, r_115 = np.array(r_ye), np.array(r_115)
    print(f"  {span}: to year-end n={len(r_ye)} median {np.median(r_ye):.2f}% up {(r_ye>0).mean()*100:.0f}% | to 1/15 n={len(r_115)} "
          f"median {np.median(r_115):.2f}% up {(r_115>0).mean()*100:.0f}% | at or above -2.44% (QUB-01 line) {(r_115>=-2.44).mean()*100:.0f}% "
          f"({int((r_115>=-2.44).sum())} of {len(r_115)})")
