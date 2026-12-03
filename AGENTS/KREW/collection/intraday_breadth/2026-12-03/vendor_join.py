#!/usr/bin/env python3
"""Descriptive, one snapshot: 12/03 intraday change of KRE holdings grouped by core vendor from DEWEY's map (AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv, read, never edited). Nothing graded."""
import sys, pathlib, pandas as pd
HERE = pathlib.Path(__file__).resolve().parent; R = HERE.parents[4]
snap = pd.read_csv(HERE / sys.argv[1])
m = pd.read_csv(R / "AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv", sep="\t")
d = snap.merge(m[["ticker", "core_vendor", "core_status", "digital_vendor"]], left_on="Ticker", right_on="ticker", how="left")
d["core_vendor"] = d.core_vendor.fillna("").str.strip().replace("", "UNKNOWN"); d["core_status"] = d.core_status.fillna("UNKNOWN")
def grp(v):
    v = v.upper()
    for k in ("FISERV", "JACK HENRY", "FIS"):
        if k in v: return k
    return "UNKNOWN" if v == "UNKNOWN" else "OTHER"
d["vendor"] = d.core_vendor.map(grp)
print(f"snapshot {sys.argv[1]}; {len(d)} holdings; KRE holdings median {d.chg.median():+.2f}%")
for label, g0 in (("any status", d), ("CONFIRMED (2024-26 filing) only", d[d.core_status == "CONFIRMED"])):
    t = g0.groupby("vendor").chg.agg(n="count", median="median", mean="mean").round(2)
    print(f"\nby core vendor, {label}:"); print(t.to_string())
print("\ndigital vendor Q2 (any status):", d[d.digital_vendor.fillna("").str.contains("Q2")][["Ticker", "chg"]].round(2).to_string(index=False))
print("\n10 worst with vendor:"); print(d.nsmallest(10, "chg")[["Ticker", "chg", "core_vendor", "core_status"]].round(2).to_string(index=False))
