#!/usr/bin/env python3
"""Which bank-side conditions of spec section 8 step 2 each cell meets. NOT a verdict: step 1 needs CREED's S1, and BOND applies the rule.
Usage: conditions.py <report dir>. "Rose" = rate AND dollars rose (section 7); "up no more than" = rate alone.
E2 basis: the matching class if its banks hold 30% of the LOCAL roster balance, else REGION if 30%, else MISSING.
"""
import csv, os, sys
d = sys.argv[1]; R = lambda f: list(csv.DictReader(open(os.path.join(d, f)), delimiter="\t"))
E = {(r["cell"], r["variant"], "REGION" if r["basis"] == "REGION" else "TYPE"): r for r in R("E2_cells.tsv") if r["e2_chg_pt"]}
out = []
for r in R("changes.tsv"):
    c, v = r["cell"], r["variant"]
    if v in ("flagstar_only", "with_flagstar", "plus_national", "desk_all_local_b1_without_modified"): continue
    ev = v if (c, v, "REGION") in E else "primary"
    e = next((E[k] for k in ((c, ev, "TYPE"), (c, ev, "REGION")) if k in E and float(E[k]["coverage_of_roster_pct"]) >= 30), None)
    x = E.get((c, ev, "REGION")) if e is None else e
    b1, b1d, m, md, e1, e1d = (float(r[k]) for k in "b1_chg_pt b1_chg_musd mod_chg_pt mod_chg_musd e1_chg_pt e1_chg_musd".split())
    e2, e2d = (float(e["e2_chg_pt"]), float(e["e2_chg_musd"])) if e else (None, None)
    hid = [n for n, p, q, t in (("E2", e2, e2d, 1.0), ("E1", e1, e1d, .25), ("MODIFIED", m, md, .25)) if p is not None and p >= t and q > 0]
    if b1 >= .5 and b1d > 0: k = "B1 ROSE 0.50+"
    elif hid: k = "EARLY WARNING ROSE: " + ",".join(hid)
    elif b1 <= .1 and e1 <= .1 and m <= .1 and e2 is not None and e2 <= .5: k = "ALL FOUR STEADY"
    else: k = "NONE OF THE THREE: " + ", ".join(n for n, bad in (("B1 +%.2f" % b1, b1 > .1), ("E1 +%.2f" % e1, e1 > .1), ("modified +%.2f" % m, m > .1), ("E2 missing", e2 is None), ("E2", e2 is not None and e2 > .5)) if bad)
    out.append([c, v, r["banks"], f"{b1:.3f}", f"{e1:.3f}", f"{m:.3f}", "" if e2 is None else f"{e2:.3f}", (e["basis"] if e else "MISSING"), x["coverage_of_roster_pct"] if x else "", x["coverage_of_usable_pct"] if x else "", k])
h = "cell variant banks b1_chg_pt e1_chg_pt modified_chg_pt e2_chg_pt e2_basis e2_coverage_roster_pct e2_coverage_usable_pct condition_met".split()
with open(os.path.join(d, "conditions.tsv"), "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n"); w.writerow(h); w.writerows(out)
