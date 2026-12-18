#!/usr/bin/env python3
"""P4 compression clause: how often would each candidate reference level fire? (WATT, 2026-12-15)

Daily spark = PJM-RTO verified hourly RT price, mean of hours 07-22 EPT, weekdays with a gas close,
minus 7.0 x NG=F vendor close of the same date (gas close is vendor, unadjusted for contract rolls).
Candidates, each 'spark <= 50% of reference on 3 consecutive weekdays':
  A trailing: median of the 60 weekdays immediately before the day (corrected 2026-12-18 on CATO's
     finding; the first version skipped the latest 5 and gave 8 episodes in 426 days)
  B seasonal: median of the same calendar month one year earlier
Run from repo root:  python3 AGENTS/WATT/research/2026-12-15_spark_compression_test.py
"""
import json, statistics as st
from datetime import date
from collections import defaultdict
S = "AGENTS/WATT/sources/2026-12-15/"
gas = json.load(open(S + "ngf-daily-closes-2023-2026-vendor.json"))
h = defaultdict(list)
for r in json.load(open(S + "dm2-rt-hrl-verified-2025-2026.json")):
    d, t = r["datetime_beginning_ept"].split("T")
    if 7 <= int(t[:2]) <= 22:
        h[d].append(float(r["total_lmp_rt"]))
days = [d for d in sorted(h) if date.fromisoformat(d).weekday() < 5 and d in gas and len(h[d]) == 16]
sp = {d: st.mean(h[d]) - 7 * gas[d] for d in days}
print("weekdays", len(days), days[0], days[-1], "negative:", sum(v < 0 for v in sp.values()))
mon = defaultdict(list)
for d in days:
    mon[d[:7]].append(sp[d])
print("month  n  median  min  negative_days")
for m, v in sorted(mon.items()):
    print(m, len(v), round(st.median(v), 2), round(min(v), 2), sum(x < 0 for x in v))


def refA(i):
    w = [sp[x] for x in days[i - 60:i]] if i >= 60 else []
    return st.median(w) if w else None


def refB(i):
    y, m = days[i][:4], days[i][5:7]
    v = mon.get(f"{int(y) - 1}-{m}")
    return st.median(v) if v else None


def episodes(test):
    run, out, graded = [], [], 0
    for i, d in enumerate(days):
        t = test(i)
        graded += t is not None
        if t:
            run.append(d)
        else:
            if len(run) >= 3:
                out.append((run[0], run[-1], len(run)))
            run = []
    if len(run) >= 3:
        out.append((run[0], run[-1], len(run)))
    return graded, out


for name, ref in (("A trailing-60", refA), ("B same month last year", refB)):
    g, e = episodes(lambda i: None if ref(i) is None or ref(i) <= 0 else sp[days[i]] <= 0.5 * ref(i))
    print(name, "graded", g, "episodes", len(e), "days inside", sum(x[2] for x in e), e)
g, e = episodes(lambda i: sp[days[i]] < 0)
print("NEGATIVE 3+ (standing rule)", "graded", g, "episodes", len(e), e)
