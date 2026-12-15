"""12/14 close re-grade (MIDAS boot 2026-12-15): copy of ../2026-12-11_rail_1211/grade.py with END 12/14; last rail leg is an interim read, not an endpoint.
12/11 due-row grade (MIDAS session midas-5b, 2026-12-11, DOCKET L1303), copied from
shared/sources/2026-12-05_sweep_1204_bands/grade.py with END 12/11 and Friday endpoints 11/20 -> 12/11.
Original docstring follows. Catch-up 2026-12-05: SLV/PPLT/PALL band legs (d200, dd252), GSR (December and March pairs),
copper I1 price leg, M1 flip/kill checks on GCG27, and the kill-cond #3 weekly rail on Friday
endpoints 11/13 -> 12/04. Same arithmetic as shared/sources/2026-11-30_sweep_1127_bands/grade.py.
MIRROR vendor closes via FORGE fetch.py (Yahoo); real 10Y from the Treasury par real yield curve
CSV (PRIMARY): par_real_current_month.csv (retrieved 2026-12-05 21:56 ET) for December, the 12/04
capture's 2026 archive for November. Run from the repo root."""
import sys, csv, pathlib, pandas as pd
sys.path.insert(0, "FORGE/tools/market-data"); import fetch
here = pathlib.Path(__file__).parent
END = "2026-12-14"
T = ["SLV", "PPLT", "PALL", "GLD", "GCZ26.CMX", "SIZ26.CMX", "GCG27.CMX", "GCH27.CMX", "SIH27.CMX",
     "HGH27.CMX", "PLF27.NYM", "PAH27.NYM"]
h = fetch.price_history(T, days=420)
def ser(t, vol=False):
    s = pd.Series({pd.Timestamp(r["date"]): (r.get("volume") if vol else r["close"]) for r in h[t]["history"]})
    return s[s.index <= END]
print("=== last two bars per ticker (MIRROR vendor daily bars; not exchange settles)")
for t in T:
    c, v = ser(t), ser(t, vol=True)
    print(t, [(str(k.date()), float(c[k]), v.get(k)) for k in c.index[-2:]])
print("=== band legs at the 12/04 close (MIRROR)")
for t in ["SLV", "PPLT", "PALL"]:
    c = ser(t); d = (c / c.rolling(200).mean() - 1) * 100
    d2 = (c / c.rolling(252, min_periods=200).max() - 1) * 100
    print(t, c.index[-1].date(), c.iloc[-1], "d200", {str(k.date()): round(float(v), 2) for k, v in d.iloc[-5:].items()}, "dd252", round(float(d2.iloc[-1]), 2))
for a, b in [("GCZ26.CMX", "SIZ26.CMX"), ("GCH27.CMX", "SIH27.CMX"), ("GCG27.CMX", "SIH27.CMX")]:
    g, s = ser(a), ser(b)
    print("GSR", a, "/", b, {str(k.date()): round(float(g[k] / s[k]), 2) for k in g.index[-5:] if k in s.index})
# real 10Y, PRIMARY
real = {}
for f in ["par_real_2026_archive.csv", "par_real_current_month.csv"]:
    for r in csv.DictReader(open(here / f)):
        key = [k for k in r if k.strip().upper() == "10 YR"][0]
        real[pd.Timestamp(r["Date"])] = float(r[key])
real = pd.Series(real).sort_index()
print("real 10Y last 6:", {str(k.date()): v for k, v in real.iloc[-6:].items()})
gld = ser("GLD"); fr = ["2026-11-27", "2026-12-04", "2026-12-11", "2026-12-14"]
print("=== kill-cond #3 weekly rail, Friday endpoints")
for a, b in zip(fr, fr[1:]):
    ra, rb = real[:a].iloc[-1], real[:b].iloc[-1]; ga, gb = gld[:a].iloc[-1], gld[:b].iloc[-1]
    print(f"{a} -> {b}: real {ra:.2f} -> {rb:.2f} ({(rb-ra)*100:+.0f} bp); GLD {ga:.2f} -> {gb:.2f} ({(gb/ga-1)*100:+.2f}%); joint-up {rb>ra and gb>ga} (diagnostic)")
ra, rb = real[:fr[0]].iloc[-1], real[:fr[-1]].iloc[-1]; ga, gb = gld[:fr[0]].iloc[-1], gld[:fr[-1]].iloc[-1]
print(f"ENDPOINT {fr[0]} -> {fr[-1]}: real {ra:.2f} -> {rb:.2f} ({(rb-ra)*100:+.0f} bp), GLD {ga:.2f} -> {gb:.2f} ({(gb/ga-1)*100:+.2f}%); test met: {rb>ra and gb>ga}")
print(f"next window 11/27 -> 12/18 base: real {real[:'2026-11-27'].iloc[-1]:.2f}, GLD {gld[:'2026-11-27'].iloc[-1]:.2f}")
# M1 rules 1 and 5 on GCG27 (rule 4)
g = ser("GCG27.CMX")
for k in g.index[-5:]:
    r = real[:k].iloc[-1]
    print(f"GCG27 {k.date()} {g[k]:.2f}: below 4050 {g[k] < 4050}, real {r:.2f} >= 2.40 {r >= 2.40}; kill: below 3317 {g[k] < 3317}, real < 2.6 {r < 2.6}; above shelf {(g[k]/3317-1)*100:.2f}%")
# copper I1 price leg
hc = ser("HGH27.CMX")
for end in ["2026-12-04", END]:
    c = hc[:end]; base = c.iloc[-64]
    print(f"HGH27 {c.index[-1].date()} {c.iloc[-1]}: QoQ vs {c.index[-64].date()} {base} = {(c.iloc[-1]/base-1)*100:+.2f}%; vs 200-day {(c.iloc[-1]/c.iloc[-200:].mean()-1)*100:+.2f}% (n={min(200,len(c))})")
