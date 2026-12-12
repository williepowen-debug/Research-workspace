#!/usr/bin/env python3
"""Night-5 episode comparison (BRENT 2026-12-03; one-off, not a grader).
Same rule as the baseline note: night value = largest VIIRS night pass (UTC date); elevated = >=100 MW
AND >=10x median of the previous 60 observed nights; an episode ends at the first of two consecutive
observed non-elevated nights. Lists every episode per box with elevated-night count and span.
Usage: python3 -I episodes5.py <RAW_DIR>"""
import csv, gzip, io, os, statistics as st, sys
HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(HERE, "..", "2026-12-01_ghawar-firms-baseline")
sys.path.insert(0, BASE_DIR)
import analyze  # noqa: E402
new = analyze.passes(analyze.load(sys.argv[1]))
hist = list(csv.DictReader(io.TextIOWrapper(gzip.open(os.path.join(BASE_DIR, "passes.tsv.gz")), "utf-8"), delimiter="\t"))
cut = min(r["pass_utc"] for r in new)
rows = [r for r in hist if r["pass_utc"] < cut] + new
for box in ("UTH", "GHW"):
    s = {}
    for r in rows:
        if r["family"] == "VIIRS" and r["daynight"] == "N":
            d = r["pass_utc"][:10]; s[d] = max(s.get(d, 0.0), float(r[box + "_frp"]))
    keys = sorted(s); el = {}
    for i, d in enumerate(keys):
        if i < 60: continue
        b = st.median([s[x] for x in keys[i-60:i]]); el[d] = s[d] >= 100 and s[d] >= 10*b
    eps, cur, miss = [], None, 0
    for d in keys[60:]:
        if el[d]:
            if cur is None: cur = [d, d, 1, s[d]]
            else: cur[1] = d; cur[2] += 1; cur[3] = max(cur[3], s[d])
            miss = 0
        elif cur is not None:
            miss += 1
            if miss == 2: eps.append(cur); cur = None; miss = 0
    if cur: eps.append(cur + ["OPEN"])
    print(f"\n=== {box}: {len(eps)} episodes; those with >=3 elevated nights or still open:")
    for e in eps:
        if e[2] >= 3 or len(e) > 4:
            print(f"  {e[0]} to {e[1]}  elevated nights {e[2]}  peak {e[3]:.1f}  {'OPEN' if len(e) > 4 else ''}")
    from collections import Counter
    print("  elevated-night count distribution:", dict(sorted(Counter(e[2] for e in eps).items())))
    print("  consecutive-run (no gap) lengths >=4:", end=" ")
    run, start = 0, None
    out = []
    for d in keys[60:]:
        if el[d]:
            run += 1; start = start or d
        else:
            if run >= 4: out.append((start, run))
            run, start = 0, None
    if run >= 4: out.append((start, run, "OPEN"))
    print(out)
