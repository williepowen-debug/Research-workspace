"""How often KRE rises, and how often it beats SPY, on days FRED's 10-year rises. DESCRIPTIVE count, written when the yield-up invalidator came due; not pre-registered, grades nothing.
Run from the repo root: .venv/bin/python -I <this file> <fred_DGS10.csv>"""
import sys, pathlib, pandas as pd
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists()); P = R / "AGENTS/KREW/collection/prices"
ld = lambda t: pd.read_csv(P / f"{t}.csv", index_col=0, parse_dates=True)
tr = lambda x: ((x.Close + x.Dividends) / x.Close.shift(1) - 1) * 100
y = pd.read_csv(sys.argv[1], index_col=0, parse_dates=True).iloc[:, 0]
j = pd.concat([tr(ld("KRE")), tr(ld("SPY")), y.diff() * 100], axis=1, keys=["kre", "spy", "dy"], join="inner").dropna(); j["rel"] = j.kre - j.spy
for nm, a in (("2012 to 2021", j["2012":"2021"]), ("2022 to now", j["2022":]), ("2026", j["2026":]), ("since 2026-09-01", j["2026-09":])):
    for lab, k in (("any rise", a[a.dy > 0.5]), ("rise of 5 bp or more", a[a.dy >= 4.5])):
        if len(k): print(f"{nm:17s} {lab:21s} n={len(k):4d}  KRE up {(k.kre>0).mean():.0%}  KRE beat SPY {(k.rel>0).mean():.0%}  mean KRE {k.kre.mean():+.2f}%  mean KRE-SPY {k.rel.mean():+.2f}")
u = j["2026-12-02":]; print("\nDays since the view was written (12/02) with the 10-year up:"); print(u[u.dy > .5].round(2).to_string())
t = j["2022":]; h = ((t.dy > .5) & (t.kre > 0)).astype(int)
n1, n2 = len(j["2026-12-03":]), 20  # the condition was committed 2026-12-02 21:15 ET: first session 12/03; 20 sessions run to 12/31
for n, lab in ((n1, "sessions elapsed, 12/03 to the last row"), (n2, "the whole span, 12/03 to 12/31")):
    w = h.rolling(n).sum().dropna(); print(f"\nSince 2022, any {n} sessions in a row ({lab}) held 2 or more days with both the 10-year and KRE up: {(w >= 2).mean():.0%} of {len(w)} windows (overlapping); mean count {w.mean():.1f}")
