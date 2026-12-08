#!/usr/bin/env python3
"""Rank the route screen written by ai_route_screen.py (D:L1537).

ROUTE A (lending to private funds and credit intermediaries) = RC-C Memo 10.b
business credit intermediaries (PV06) + 10.c private equity funds (PV07) + 10.e other
(PV09), funded, plus their unused commitments RC-L 1.e.3.b, c and e (PV13, PV14, PV16).
'Other' is included because banks move loans between these categories (KeyBank 12/31/25
to 9/30/26: PE funds $3.9B to $1.6B while other rose $4.8B to $11.1B). Mortgage (10.a)
and consumer (10.d) intermediaries are left out: warehouse and consumer-finance lines.
ROUTE B (non-residential construction) = RC-C 1.a.2 other construction and land
development (F159) + RC-L 1.c.1.b unused CRE, other construction and land
development commitments (F165; this line also holds non-construction CRE commitments).
Each is shown in $M and as % of tier 1 capital (RCFA8274) at 9/30/2026; change vs 12/31/2025.
The combined rank is by (A + B) / tier 1. ⚠️ Capacity to be reached, never a named loan.

    python3 AGENTS/REGINALD/scripts/ai_route_rank.py route_screen.tsv OUT.md
"""
import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
by = {}
for r in rows:
    by.setdefault(r["CERT"], {})[r["Quarter"]] = r


def n(r, k):
    v = r.get(k, "") if r else ""
    return None if v in ("", "MISSING", None) else int(v) / 1000.0  # $K -> $M


out, recs = [], []
for cert, q in by.items():
    a, p = q.get("9/30/2026"), q.get("12/31/2025")
    if not a or a.get("T1_K") in ("", "MISSING"):
        continue
    t1 = n(a, "T1_K")
    def route_a(r):
        parts = [n(r, k) for k in ("PV06", "PV07", "PV09", "PV13", "PV14", "PV16")]
        return None if any(x is None for x in parts) else sum(parts)
    def route_b(r):
        parts = [n(r, k) for k in ("F159", "F165")]
        return None if any(x is None for x in parts) else sum(parts)
    ra, rb = route_a(a), route_b(a)
    pa, pb = (route_a(p), route_b(p)) if p and p.get("T1_K") not in ("", "MISSING") else (None, None)
    loans = n(a, "2122")
    asset_p = n(p, "2122") if p else None
    merger = bool(loans and asset_p and loans / asset_p > 1.25)
    recs.append(dict(name=a["NAME"], state=a["STATE"], t1=t1, loans=loans, ndfi=n(a, "J454"),
                     ndfi_p=n(p, "J454") if p else None, pe=n(a, "PV07"), pe_p=n(p, "PV07") if p else None,
                     bus=n(a, "PV06"), un_ndfi=n(a, "PV11"), un_pe=n(a, "PV14"), un_bus=n(a, "PV13"),
                     cld=n(a, "F159"), cld_p=n(p, "F159") if p else None, cre_un=n(a, "F165"),
                     ra=ra, rb=rb, pa=pa, pb=pb, merger=merger, basis=a["basis"]))


def f(x, d=0):
    return "n/a" if x is None else f"{x:,.{d}f}"


def pct(x, t):
    return "n/a" if x is None or not t else f"{100 * x / t:.0f}%"


def chg(x, y):
    return "n/a" if x is None or y is None else f"{x - y:+,.0f}"


recs = [r for r in recs if r["ra"] is not None and r["rb"] is not None]
recs.sort(key=lambda r: -(r["ra"] + r["rb"]) / r["t1"])
out.append(f"Banks ranked: {len(recs)} (of {len(by)} in the cohort with a 9/30/2026 facsimile and every field present)\n")
out.append("| # | Bank | State | Tier 1 $M | Route A $M (% T1) | A chg since 12/31/25 $M | Route B $M (% T1) | B chg $M | (A+B) % T1 | NDFI total $M (% loans) | PE funds $M | Business credit $M | Unused PE $M | Non-res constr $M (chg) | Merger flag |")
out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for i, r in enumerate(recs, 1):
    out.append(f"| {i} | {r['name']} | {r['state']} | {f(r['t1'])} | {f(r['ra'])} ({pct(r['ra'], r['t1'])}) | {chg(r['ra'], r['pa'])} | "
               f"{f(r['rb'])} ({pct(r['rb'], r['t1'])}) | {chg(r['rb'], r['pb'])} | {pct(r['ra'] + r['rb'], r['t1'])} | "
               f"{f(r['ndfi'])} ({pct(r['ndfi'], r['loans'])}) | {f(r['pe'])} | {f(r['bus'])} | {f(r['un_pe'])} | "
               f"{f(r['cld'])} ({chg(r['cld'], r['cld_p'])}) | {'YES' if r['merger'] else ''} |")
miss = [r for r in by.values() if r.get("9/30/2026") and r["9/30/2026"].get("PV07", "") == ""]
out.append("\nCategory split not reported (RC-C Memo 10 / RC-L 1.e.3 a-e blank), NDFI total and non-res construction only:\n")
for q in miss:
    a = q["9/30/2026"]
    out.append(f"- {a['NAME']}: NDFI ${f(n(a, 'J454'))}M; unused NDFI ${f(n(a, 'PV11'))}M; non-res construction ${f(n(a, 'F159'))}M; tier 1 ${f(n(a, 'T1_K'))}M")
out.append("\nBy dollars, Route A (top 15):\n")
for r in sorted(recs, key=lambda r: -r["ra"])[:15]:
    out.append(f"- {r['name']}: Route A ${f(r['ra'])}M; PE funds ${f(r['pe'])}M (12/31/25 ${f(r['pe_p'])}M); unused PE ${f(r['un_pe'])}M")
out.append("\nBy dollars, non-residential construction F159 (top 15):\n")
for r in sorted(recs, key=lambda r: -(r["cld"] or 0))[:15]:
    out.append(f"- {r['name']}: ${f(r['cld'])}M (12/31/25 ${f(r['cld_p'])}M); unused CRE/construction commitments ${f(r['cre_un'])}M")
open(sys.argv[2], "w").write("\n".join(out) + "\n")
print("\n".join(out[:3]))
