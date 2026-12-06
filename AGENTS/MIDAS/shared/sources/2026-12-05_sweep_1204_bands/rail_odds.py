"""Forward view only (not a registered prediction), 2026-12-05: how often in 2026 a five-session
window would have taken GLD down >= 6.93% or the PRIMARY real 10Y down >= 13 bp, the two ways the
11/20 -> 12/11 rail window fails from the 12/04 levels (GLD 346.91 vs base 322.87; real 2.90 vs 2.77).
MIRROR GLD via FORGE fetch.py; real 10Y from the Treasury CSVs in this folder. Run from repo root."""
import sys, csv, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
D = "AGENTS/MIDAS/shared/sources/2026-12-05_sweep_1204_bands/"
real = {}
for f in ["par_real_2026_as_of_1204capture.csv", "par_real_current_month.csv"]:
    for r in csv.DictReader(open(D + f)): real[pd.Timestamp(r["Date"])] = float(r["10 YR"])
r = pd.Series(real).sort_index()
g = pd.Series({pd.Timestamp(x["date"]): x["close"] for x in fetch.price_history(["GLD"], days=760)["GLD"]["history"]})
g = g[g.index <= "2026-12-04"]
j = pd.DataFrame({"g": g / g.shift(5) - 1, "r": r - r.shift(5)}).dropna()
fail = (j.g <= -0.0693) | (j.r <= -0.13 + 1e-9)
print("2026 five-session windows:", len(j), "share that would fail:", round(fail.mean(), 3), "-> met share", round(1 - fail.mean(), 3))
