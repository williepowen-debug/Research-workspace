"""Sweep 2026-11-30: SLV/PPLT/PALL band legs (d200, dd252) and GSR on the 11/27 closes,
plus the kill-cond #3 weekly rail on Friday endpoints 11/06 -> 11/27. MIRROR vendor
closes via FORGE fetch.py; real 10Y from the Treasury real par curve CSV (PRIMARY),
copied from gold/sources/2026-11-29_WQ763_M1_grade/. Run from the repo root."""
import sys, csv, pathlib, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
here = pathlib.Path(__file__).parent
h = fetch.price_history(["SLV", "PPLT", "PALL", "GLD", "GCZ26.CMX", "SIZ26.CMX"], days=420)
def ser(t):
    s = pd.Series({pd.Timestamp(r["date"]): r["close"] for r in h[t]["history"]})
    return s[s.index <= "2026-11-27"]
print("=== band legs at the 11/27 close (MIRROR)")
for t in ["SLV", "PPLT", "PALL"]:
    c = ser(t); d = (c / c.rolling(200).mean() - 1) * 100
    d2 = (c / c.rolling(252, min_periods=200).max() - 1) * 100
    print(t, c.index[-1].date(), c.iloc[-1], "d200", {str(k.date()): round(float(v), 2) for k, v in d.iloc[-3:].items()}, "dd252", round(float(d2.iloc[-1]), 2))
g, s = ser("GCZ26.CMX"), ser("SIZ26.CMX")
print("GSR Dec pair", {str(k.date()): round(float(g[k] / s[k]), 2) for k in g.index[-3:] if k in s.index})
rows = list(csv.DictReader(open(here / "treasury_real_2026.csv")))
key = [k for k in rows[0] if "10" in k and "YR" in k.upper()][0]
real = pd.Series({pd.Timestamp(r["Date"]): float(r[key]) for r in rows}).sort_index()
gld = ser("GLD"); fr = ["2026-11-06", "2026-11-13", "2026-11-20", "2026-11-27"]
print("=== kill-cond #3 weekly rail, Friday endpoints (real 10Y column:", key, ")")
for a, b in zip(fr, fr[1:]):
    ra, rb = real[:a].iloc[-1], real[:b].iloc[-1]; ga, gb = gld[:a].iloc[-1], gld[:b].iloc[-1]
    print(f"{a} -> {b}: real {ra:.2f} -> {rb:.2f} ({(rb-ra)*100:+.0f} bp); GLD {ga:.2f} -> {gb:.2f} ({(gb/ga-1)*100:+.2f}%); joint-up {rb>ra and gb>ga}")
ra, rb = real[:fr[0]].iloc[-1], real[:fr[-1]].iloc[-1]; ga, gb = gld[:fr[0]].iloc[-1], gld[:fr[-1]].iloc[-1]
print(f"3 weeks {fr[0]} -> {fr[-1]}: real {(rb-ra)*100:+.0f} bp, GLD {(gb/ga-1)*100:+.2f}%")
# copper I1 price leg: HGH27 QoQ (63 sessions back, the 8/27 -> 11/25 convention) and vs 200-day
hc = pd.Series({pd.Timestamp(r["date"]): r["close"] for r in fetch.price_history(["HGH27.CMX"], days=420)["HGH27.CMX"]["history"]})
hc = hc[hc.index <= "2026-11-27"]
for end in ["2026-11-25", "2026-11-27"]:
    c = hc[:end]; base = c.iloc[-64]
    print(f"HGH27 {c.index[-1].date()} {c.iloc[-1]}: QoQ vs {c.index[-64].date()} {base} = {(c.iloc[-1]/base-1)*100:+.2f}%; vs 200-day {(c.iloc[-1]/c.iloc[-200:].mean()-1)*100:+.2f}% (n={min(200,len(c))})")
