"""WQ-750 back-score (2026-11-29, BOND). AUDIT, rolling trailing-12 bars (2dp published rounding), not the
frozen snapshots in force at each print: the registered grades on record govern where they differ.
VX-BND-13: every NOMINAL coupon auction 2025-11-29..2026-11-28 (TIPS excluded; FRNs excluded by the grader's
load()); per tenor trailing-12 strictly prior MIN indirect / MAX dealer.
VX-BND-02: ICE HY OAS (FRED BAMLH0A0HYM2) sessions in the same window."""
import sys, datetime as dt, csv
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "monitors"))
import grade_auction as g
W0, W1 = "2025-11-29", "2026-11-28"
recs = g.load()
TERMS = [f"{y}-Year" for y in g.STD_YEARS]
ev = []
for x in recs:
    if x["tips"] or x["term"] not in TERMS or not (W0 <= x["date"] <= W1) or x["btc"] is None:
        continue
    b = g.bench(recs, x["term"], False, x["date"], 12)
    if not b or b["n"] < 12:
        continue
    mn, mx = g.published_bar(b["ind"]["min"]), g.published_bar(b["dlr"]["max"])
    ev.append(dict(date=x["date"], term=x["term"], cusip=x["cusip"], ind=x["ind"], dlr=x["dlr"],
                   below_min=x["ind"] < mn, conj=(x["ind"] < mn and x["dlr"] > mx), mn=mn, mx=mx))
print(f"nominal coupon auctions graded in window: {len(ev)}")
bm = [e for e in ev if e["below_min"]]
print(f"indirect below own trailing-12 MIN: {len(bm)}")
for e in bm:
    print(f"   {e['date']} {e['term']:8} {e['cusip']}  ind {e['ind']:.2f} vs min {e['mn']:.2f} ({e['ind']-e['mn']:+.2f}pp)  dlr {e['dlr']:.2f} vs max {e['mx']:.2f}{'  CONJUNCT' if e['conj'] else ''}")
print(f"conjunct (below MIN AND dealer above MAX, same auction): {sum(e['conj'] for e in ev)}")
# 2+ below-MIN inside 30 days: list the dates where the rolling 30-day count reaches >=2
d = [dt.date.fromisoformat(e["date"]) for e in bm]
hits = []
for i, di in enumerate(d):
    n = sum(1 for dj in d if di - dt.timedelta(days=30) < dj <= di)
    if n >= 2:
        hits.append((di, n))
print("dates the 'below MIN at 2+ auctions inside 30 days' red text is met (count in trailing 30d):",
      ", ".join(f"{a} ({n})" for a, n in hits) or "none")
# HY
p = Path(__file__).resolve().parent / "fred_HY_full.csv"
rows = [r for r in csv.reader(open(p)) if r and r[0][:2] == "20" and r[1] not in ("", ".")]
hy = [(r[0], float(r[1]) * 100) for r in rows if W0 <= r[0] <= W1]
print(f"\nHY OAS sessions in window: {len(hy)} (FRED cells; a 11/26 holiday cell included if present)")
for lv in (300, 350):
    above = [a for a, v in hy if v > lv]
    print(f"  > {lv}: {len(above)} cells; first {above[0] if above else '-'}, last {above[-1] if above else '-'}")
print("  max:", max(hy, key=lambda t: t[1]))
