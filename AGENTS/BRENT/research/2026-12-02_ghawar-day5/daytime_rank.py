#!/usr/bin/env python3
"""Rank a daytime VIIRS pass against every daytime VIIRS pass in the baseline history (2012-01-20 to 2026-11-30).
Usage (from this folder): python3 -I daytime_rank.py <UTH_MW> <GHW_MW>"""
import csv, gzip, io, os, sys, statistics as st
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "2026-12-01_ghawar-firms-baseline", "passes.tsv.gz")
rows = list(csv.DictReader(io.TextIOWrapper(gzip.open(BASE), "utf-8"), delimiter="\t"))
d = [r for r in rows if r["family"] == "VIIRS" and r["daynight"] == "D"]
print("VIIRS day passes", len(d), d[0]["pass_utc"], "to", d[-1]["pass_utc"])
for box, v in (("UTH", float(sys.argv[1])), ("GHW", float(sys.argv[2]))):
    hits = sorted(((r["pass_utc"], float(r[box + "_frp"])) for r in d if float(r[box + "_frp"]) >= v), key=lambda x: -x[1])
    recent = [float(r[box + "_frp"]) for r in d if r["pass_utc"] >= "2026-09-28"]
    print(f"{box} >= {v}: {len(hits)} passes {hits}; day median since 2026-09-28 {st.median(recent):.1f} MW over {len(recent)} passes")
