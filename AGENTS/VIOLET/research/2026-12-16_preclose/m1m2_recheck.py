"""KB-VIO-310 re-check: roll-adjusted monthly M1:M2 over VX_TERM_HISTORY.tsv (skip M1 with DTE<=5)."""
import csv, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
L = Path(__file__).resolve().parents[2] / "workbook/VX_TERM_HISTORY.tsv"
d = defaultdict(list)
for r in csv.DictReader(L.open(), delimiter="\t"):
    if int(r["dte"]) > 5:
        d[r["trade_date"]].append((r["expiry"], float(r["settle"])))
s = {k: (sorted(v)[1][1] / sorted(v)[0][1] - 1) * 100 for k, v in d.items() if len(v) > 1}
def show(lab, lo, hi):
    a = np.array([v for k, v in sorted(s.items()) if lo <= k <= hi])
    print(f"{lab:34s} n={len(a)} mean={a.mean():.2f} median={np.median(a):.2f} p70={np.percentile(a,70):.2f} p75={np.percentile(a,75):.2f} p90={np.percentile(a,90):.2f}")
end = max(s)
show("to 2026-08-03 (KB-VIO-310 check)", "2013", "2026-08-03")
show(f"full to {end}", "2013", end)
for y in ("2018", "2021", "2024"): show(f"since {y}", y, end)
k = sorted(s); show("last 252", k[-252], end)
for x in k[-6:]: print(x, round(s[x], 3))
