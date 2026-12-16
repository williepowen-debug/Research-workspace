#!/usr/bin/env python3
"""How often does KRE's base-rate history (THESIS.md section 2, rung 0) already contain a US bank failure?
Descriptive count for the WILL_QUEUE 934 draft. Not a test of price effects; moves no odds line.
Run from the repository root: .venv/bin/python -I AGENTS/KREW/collection/studies/2026-12-16_failure-windows/failure_windows.py"""
import pathlib, numpy as np, pandas as pd
R = next(p for p in pathlib.Path(__file__).resolve().parents if (p / ".git").exists())
d = pd.read_csv(R / "AGENTS/REGINALD/domain/sources/2026-10-28_boot/h8_deepdive/fdic_failures.csv", encoding="latin1")
cd = list(pd.to_datetime(d.iloc[:, 5], format="%d-%b-%y"))
cd.append(pd.Timestamp("2026-11-27"))  # United Fidelity, after the saved file; REGINALD: FDIC list unchanged since, re-pulled 12/09
cd = pd.Series(sorted(x for x in cd if x >= pd.Timestamp("2012-01-01")))
c = pd.read_csv(R / "AGENTS/KREW/collection/prices/KRE.csv", index_col=0, parse_dates=True).Close.dropna().loc["2012":]
ix, n, H = c.index, len(c), 10
pos = ix.searchsorted(pd.DatetimeIndex(cd.unique()), side="right")  # first session after the closing date
has = np.array([((pos > i) & (pos <= i + H)).any() for i in range(n - H)])
print(f"last KRE close {ix[-1].date()}; failures since 2012-01-01: {len(cd)}; by year {cd.dt.year.value_counts().sort_index().to_dict()}")
print(f"{H}-session windows holding the first session after a failure: {has.sum()} of {n - H} ({has.mean():.1%}; overlapping)")
y = cd[cd >= pd.Timestamp("2026-01-01")]; s = [t for t in ix if t >= pd.Timestamp("2026-01-01")]
off = {t for t in s for f in y if f < t <= f + pd.Timedelta(days=14)}
print(f"2026 failures {[str(x.date()) for x in y]}; if odds were off for two weeks after each (REGINALD's United Fidelity example): {len(off)} of {len(s)} sessions ({len(off)/len(s):.0%})")
