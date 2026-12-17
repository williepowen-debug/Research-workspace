#!/usr/bin/env python3
"""Night-19 band split (BRENT 2026-12-16 night; copy of the night-18 diagnostic, glob widened to the 12/16 file; one-off diagnostic, not the count rule).
Splits the GHW box by latitude for each VIIRS night pass, to see whether the fall sits under the
modeled cloud (north) or the modeled clear sky (south). Usage: python3 -I bands.py <RAW_DIR>"""
import csv, glob, os, sys, collections
BANDS = [(23.5, 24.5), (24.5, 24.95), (24.95, 25.45), (25.45, 26.1)]
P = collections.defaultdict(list)
for f in glob.glob(os.path.join(sys.argv[1], "api_VIIRS_*_2026-12-1[16].csv")):
    if open(f).read(9) != "latitude,": continue
    for r in csv.DictReader(open(f)):
        la, lo = float(r["latitude"]), float(r["longitude"])
        if r["daynight"] == "N" and 48.90 <= lo <= 49.55 and 23.5 <= la <= 26.1:
            P[(r["acq_date"], r["acq_time"].zfill(4)[:3] + "x", r["satellite"])].append((la, float(r["frp"])))
print("pass                        " + "  ".join(f"{a}-{b}N MW (px)" for a, b in BANDS))
for k in sorted(P):
    print(" ".join(k).ljust(26), "  ".join(f"{sum(f for l, f in P[k] if a <= l < b):8.1f} ({sum(1 for l, f in P[k] if a <= l < b):3d})   " for a, b in BANDS))
