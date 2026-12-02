#!/usr/bin/env python3
"""RED S75 (2026-12-01): age-matched check on OTTO's 10-D panel (CHG-RED-059).

Read-only. Reads AGENTS/OTTO/workbook/PANEL_10D.tsv (split on tab, never csv).
Prints:
  (1) OTTO's measure: same deal, same collection month, one year apart
      (the deal is 12 months OLDER in the second reading);
  (2) the age-matched read: a NEWER vintage of the same issuer at the SAME
      issuer-stated age (months_seasoned), the later reading 9-12 months on.
Pairs exactly 12 months apart match both loan age AND calendar month.
Run from the repo root: python3 AGENTS/RED/research/2026-12-01_otto_age_match.py
"""
import collections, sys

PATH = "AGENTS/OTTO/workbook/PANEL_10D.tsv"
lines = open(PATH, encoding="utf-8").read().splitlines()
hdr = lines[0].split("\t")
ix = {c: i for i, c in enumerate(hdr)}
d = collections.defaultdict(dict)  # deal -> 'YYYY-MM' -> (age, dq60)
for ln in lines[1:]:
    c = ln.split("\t")
    if c[ix["status"]] != "OK" or not c[ix["dq_60plus_pct"]]:
        continue
    m = c[ix["collection_period"]][:7]
    d[c[ix["deal"]]][m] = (int(c[ix["months_seasoned"]]), float(c[ix["dq_60plus_pct"]]))

ym = lambda s: int(s[:4]) * 12 + int(s[5:7])
issuer = lambda x: x.split()[0]

same_deal = []
for dl, obs in d.items():
    for m, (a, q) in obs.items():
        for m2, (a2, q2) in obs.items():
            if ym(m2) - ym(m) == 12:
                same_deal.append((dl, m, m2, a, a2, q2 - q))
w = sum(x[5] > 0 for x in same_deal)
print(f"(1) OTTO's measure, same deal one year apart: n={len(same_deal)}, worse={w}, "
      f"mean {sum(x[5] for x in same_deal)/len(same_deal):+.2f}pp (loan age +12 months in every pair)")

print("\n(2) Age-matched: newer vintage vs older vintage, same issuer, same issuer-stated age")
groups = collections.defaultdict(list)
for d1 in d:
    for d2 in d:
        if d1 == d2 or issuer(d1) != issuer(d2):
            continue
        for m, (a, q) in d[d1].items():
            for m2, (a2, q2) in d[d2].items():
                gap = ym(m2) - ym(m)
                if a == a2 and 9 <= gap <= 12:
                    groups[(d1, d2, gap)].append((a, m, m2, q, q2, q2 - q))
for (d1, d2, gap), L in sorted(groups.items()):
    L.sort()
    diffs = [x[5] for x in L]
    print(f"  {d2} vs {d1} (+{gap} months, {'same calendar month' if gap == 12 else 'calendar month differs'}): "
          f"n={len(L)}, newer worse in {sum(x > 0 for x in diffs)}, mean {sum(diffs)/len(diffs):+.2f}pp")
    for a, m, m2, q, q2, df in L:
        print(f"      age {a:2d}: {m} {q:6.2f} -> {m2} {q2:6.2f}  {df:+.2f}")
none = [i for i in ("BLAST",) if not any(issuer(k[0]) == i for k in groups)]
if none:
    print(f"\n  No age-matched pair 9-12 months apart for: {', '.join(none)} (Carvana tier untested)")
