#!/usr/bin/env python3
"""Freeze the bank roster for the bank-vs-securitized comparison. BALANCES AND BRANCH DEPOSITS ONLY: no loan-quality field is requested or read.
Usage: build_roster.py <dir with fdic.json (FDIC financials 9/30/2026) and sod_all.json (FDIC Summary of Deposits 6/30/2026)> <out dir>
Rule: assets $1B-$250B; multifamily + non-owner-occupied nonresidential >= $0.5B; >= 60% of branch deposits in ONE region.
"""
import collections, csv, json, os, sys
src, out = sys.argv[1:3]
R = json.load(open(os.path.join(src, "sod_all.json")))
F = {x["data"]["CERT"]: x["data"] for x in json.load(open(os.path.join(src, "fdic.json")))["data"]}
NAT = {"EVERBANK", "RAYMOND JAMES BANK", "AXOS BANK", "DEUTSCHE BANK TR", "HSBC BANK USA", "SAFRA NB", "BANK HAPOALIM", "BANK OF CHINA",
       "ISRAEL DISCOUNT", "NEXBANK", "STATE BANK OF TEXAS", "CITY FIRST BANK"}   # BOND's judgment: lends well outside its branch region
READ = {"VALLEY NATIONAL BANK": 1, "PROVIDENT BANK": 1, "OCEANFIRST": 1, "CONNECTONE": 1, "COLUMBIA BANK": 1, "DIME COMMERCIAL": 1, "BANKUNITED": 1, "SEACOAST": 1,
        "AMERANT": 1, "EAST WEST BANK": 1, "CATHAY BANK": 1, "CITIZENS BUSINESS": 1, "BANC OF CALIFORNIA": 1, "PROSPERITY BANK": 1, "FROST BANK": 1,
        "TEXAS CAPITAL BANK": 1, "SOUTHSIDE BANK": 1, "EAGLEBANK": 1, "JOHN MARSHALL": 1}
def reg(b):
    m = int(b["MSABR"] or 0)
    return "NYC" if m == 35620 else "DC" if m == 47900 else {"FL": "FL", "CA": "CA", "TX": "TX"}.get(b["STALPBR"])
tot, by, cty = collections.Counter(), collections.defaultdict(collections.Counter), set()
for b in R:
    c, d, g = int(b["CERT"]), b["DEPSUMBR"] or 0, reg(b)
    tot[c] += d
    if g: by[c][g] += d
    if g in ("NYC", "DC"): cty.add((g, b["STALPBR"], str(b["STCNTYBR"]).zfill(5), b["CNTYNAMB"]))
rows = []
for c, x in F.items():
    mf, no = (x["LNREMULT"] or 0) / 1e6, (x["LNRENROT"] or 0) / 1e6
    if mf + no < .5 or not tot[c] or not by[c]: continue
    g, v = by[c].most_common(1)[0]
    if v / tot[c] < .6: continue
    n = x["NAME"]
    rows.append([g, c, n, x["STALP"], f"{x['ASSET']/1e6:.1f}", f"{v/tot[c]:.2f}", f"{mf:.2f}", f"{no:.2f}",
                 "NATIONAL" if any(n.startswith(k) for k in NAT) else "LOCAL", "READ-10Q" if any(n.startswith(k) for k in READ) else ""])
rows.sort(key=lambda r: (r[0], -float(r[6]) - float(r[7])))
with open(os.path.join(out, "roster.tsv"), "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n")
    w.writerow("region fdic_cert bank hq_state assets_b_2026q3 deposit_share_in_region mf_b noo_b lender_class tenq_list".split()); w.writerows(rows)
with open(os.path.join(out, "metro_counties.tsv"), "w", newline="") as fh:
    w = csv.writer(fh, delimiter="\t", lineterminator="\n"); w.writerow(["region", "state", "fips", "county"]); w.writerows(sorted(cty))
for g in ("NYC", "FL", "CA", "TX", "DC"):
    L = [r for r in rows if r[0] == g and r[8] == "LOCAL"]; A = [r for r in rows if r[0] == g]
    s = lambda q, i: sum(float(r[i]) for r in q)
    T = [r for r in L if r[9]]
    print(g, "all", len(A), f"local {len(L)} mf {s(L,6):.1f} noo {s(L,7):.1f}", f"10-Q list {len(T)}: covers mf {s(T,6)/s(L,6):.0%} noo {s(T,7)/s(L,7):.0%}", "largest local", L[0][2], f"{(float(L[0][6])+float(L[0][7]))/(s(L,6)+s(L,7)):.0%}")
