"""Benchmark for 'top 5 days share of absolute movement' over 48 sessions.
Usage: /home/willi/Research-workspace/.venv/bin/python g4_benchmark.py <dir>
(a) simulated normal and fat-tailed (Student t, 4 degrees of freedom) days; (b) Disney's own
non-overlapping 48-session windows 2024-01 to 2026-10-06 from raw_g1_closes.csv."""
import sys, numpy as np, pandas as pd
d = sys.argv[1] if len(sys.argv) > 1 else "."
rng = np.random.default_rng(20261215)
def share(x): a = np.sort(np.abs(x))[::-1]; return a[:5].sum() / a.sum()
lines = []
for lab, gen in [("normal", lambda: rng.standard_normal(48)), ("t4", lambda: rng.standard_t(4, 48))]:
    s = np.array([share(gen()) for _ in range(20000)])
    lines.append(f"{lab}: median {100*np.median(s):.1f}%  p10 {100*np.percentile(s,10):.1f}%  p90 {100*np.percentile(s,90):.1f}%")
px = pd.read_csv(f"{d}/raw_g1_closes.csv", index_col=0, parse_dates=True)
for t in ["DIS", "CMCSA", "CHTR", "FOXA"]:
    lr = np.log1p(px[t].pct_change()).loc["2024-01-03":"2026-10-06"].dropna().values
    w = [share(lr[i:i+48]) for i in range(0, len(lr) - 47, 48)]
    lines.append(f"{t} own non-overlapping 48-session windows 2024-01 to 2026-10-06 (n={len(w)}): median {100*np.median(w):.1f}%, range {100*min(w):.1f}% to {100*max(w):.1f}%")
print("\n".join(lines)); open(f"{d}/raw_g4_benchmark.txt", "w").write("\n".join(lines) + "\n")
