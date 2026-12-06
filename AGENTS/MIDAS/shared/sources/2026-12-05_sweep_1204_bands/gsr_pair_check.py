"""L1303 support, 2026-12-05: December vs March same-month GSR pair on closes 11/05 -> 12/04
(MIRROR vendor bars via FORGE fetch.py); counts closes where the 85/90/95 band differs. Run from repo root."""
import sys, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
T = ["GCZ26.CMX", "SIZ26.CMX", "GCH27.CMX", "SIH27.CMX"]
h = fetch.price_history(T, days=60)
s = {t: pd.Series({pd.Timestamp(r["date"]): r["close"] for r in h[t]["history"]}) for t in T}
d = (s["GCZ26.CMX"] / s["SIZ26.CMX"]).dropna(); m = (s["GCH27.CMX"] / s["SIH27.CMX"]).dropna()
x = pd.DataFrame({"dec": d, "mar": m}).dropna(); x = x[(x.index >= "2026-11-05") & (x.index <= "2026-12-04")]
band = lambda v: 4 if v > 95 else 3 if v > 90 else 2 if v > 85 else 1
x["diff"] = x.mar - x.dec; x["bd"] = x.dec.map(band); x["bm"] = x.mar.map(band)
print(x.round(3).to_string()); print("n", len(x), "mean diff", round(x["diff"].mean(), 3), "max abs", round(x["diff"].abs().max(), 3), "band disagreements", int((x.bd != x.bm).sum()))
