#!/usr/bin/env python3
"""Part E2 of BOND's COMPARISON_SPEC.md (84ee0c3a80): criticized loans from each listed bank's Q3 2026 10-Q.
Usage: e2_criticized.py <dir with TICKER.htm and index.json> <out dir (holds bank_detail.tsv from b1_cells.py)>
Reads the inline-XBRL facts of the credit-quality note, amortized cost by internal grade. $ millions.
Criticized = special mention + substandard + doubtful in the bank's own grades (GR below). Class balance = all grades, pass included.
"""
import collections, csv, json, os, re, sys
src, out = sys.argv[1:3]
# ticker: (roster cert, region, [(XBRL class member, name printed in the filing, mapped_to, note)])
B = {
 "VLY": ("9396", "NYC", [("RealEstateLoan", "Commercial real estate", "COMBINED", "includes apartments and owner-occupied; construction is a separate class")]),
 "PFS": ("12010", "NYC", [("MultiFamilyMortgageLoan", "Multi-family", "MF", ""), ("CommercialMortgage", "Commercial mortgage", "NOO", "owner-occupied is filed under commercial loans")]),
 "OCFC": ("28359", "NYC", [("CommercialRealEstateInvestor", "Commercial real estate - investor", "COMBINED", "includes apartments AND construction; Flushing loans re-risked at acquisition, which the bank says raised this line")]),
 "CNOB": ("57919", "NYC", [("CommercialRealEstatePortfolioSegment", "Commercial real estate", "COMBINED", "includes apartments, owner-occupied and land")]),
 "CLBK": ("28834", "NYC", [("MultifamilyLoan", "Multifamily", "MF", "excludes purchased credit-deteriorated loans"), ("CommercialRealEstate", "Commercial real estate", "COMBINED", "exceeds the Call Report NOO line, so read as including owner-occupied; excludes purchased credit-deteriorated loans")]),
 "DCOM": ("6976", "NYC", [("MultifamilyResidentialAndResidentialMixedUseAllowance", "Multifamily residential and residential mixed-use", "MF", ""), ("NonOwnerOccupiedCommercialRealEstatePortfolioSegment", "Non-owner-occupied commercial real estate", "NOO", "")]),
 "BKU": ("58979", "FL", [("CommercialRealEstatePortfolioSegment", "CRE", "COMBINED", "includes apartments AND construction and land; owner-occupied is in C&I")]),
 "SBCF": ("131", "FL", [("CommercialRealEstatePortfolioSegmentNonOwnerOccupied", "CRE - non-owner occupied", "COMBINED", "ties to the Call Report only with apartments added, so read as including them")]),
 "AMTB": ("22953", "FL", [("MultiFamilyResidentialCommercialRealEstateLoans", "Multi-family residential", "MF", ""), ("NonownerOccupiedCommercialRealEstateLoans", "Non-owner occupied", "NOO", "")]),
 "EWBC": ("31628", "CA", [("Multifamily", "Multifamily residential", "MF", "grades printed as criticized accrual and criticized nonaccrual"), ("CommercialRealEstate", "CRE", "COMBINED", "19% owner-occupied at 9/30/2026; grades printed as criticized accrual and nonaccrual")]),
 "BANC": ("24045", "CA", [("Multifamily", "Real estate mortgage: multi-family", "MF", "held for investment only"), ("CommercialRealEstate", "Real estate mortgage: commercial", "COMBINED", "exceeds the Call Report NOO line, so read as including owner-occupied; held for investment only")]),
 "CATY": ("18503", "CA", [("CommercialRealEstatePortfolioSegment", "Commercial real estate loans", "COMBINED", "includes apartments and owner-occupied (26%)")]),
 "CVBF": ("21716", "CA", [("CommercialRealEstateLoans", "Commercial real estate loans", "COMBINED", "includes owner-occupied (about 31%) and apartments")]),
 "PB": ("16835", "TX", [("CommercialRealEstateIncludesMultifamilyResidential", "Commercial real estate (includes multifamily residential)", "COMBINED", "includes owner-occupied; the 10-Q prints 9/30/2026 ONLY")]),
 "CFR": ("5510", "TX", [("CommercialRealEstateNonOwnerOccupied", "Commercial real estate: non-owner occupied", "COMBINED", "ties to the Call Report only with apartments added; grade 10 = special mention, 11 to 13 = classified, grade 9 watch is pass")]),
 "TCBI": ("34383", "TX", [("CommercialRealEstatePortfolioSegment", "Commercial real estate", "COMBINED", "one property class; contents not defined in the 10-Q text")]),
 "SBSI": ("18297", "TX", [("CommercialRealEstatePortfolioSegment", "Commercial real estate", "COMBINED", "includes apartments and farmland; owner-occupied is separate")]),
 "EGBN": ("34742", "DC", [("IncomeProducingPortfolioSegment", "Income producing - commercial real estate", "COMBINED", "includes apartments; the MD&A splits it by collateral type, see README")]),
 "JMSB": ("58243", "DC", [("CommercialRealEstate", "Real estate - commercial", "COMBINED", "includes apartments and owner-occupied")]),
}
PASS = {"Pass", "PassWatch", "InternalInvestmentGrade", "Prime", "InternalInvestmentGradeMember", "Grade3", "Grade4", "RiskGradeOneToEight", "RiskGradeNine"}
CRIT = {"SpecialMention", "Substandard", "Doubtful", "SubstandardAndNonImpaired", "SubstandardAndImpaired", "CriticizedAccrual", "CriticizedNonaccrual", "NonAccrual", "Classified",
        "RiskGradeTen", "RiskGradeEleven", "RiskGradeTwelve", "RiskGradeThirteen"}
SKIP = {"TotalClassifiedAndCriticized", "A12HighPass", "A34.5Pass", "A5SpecialMention", "A68Classified"}   # subtotals of the above
NOW, DEC = "2026-09-30", "2025-12-31"
TOT = re.compile(r"(BeforeAllowanceForCreditLoss|NotesReceivableGross|ReceivableHeldForSaleAmount|BeforeAllowanceForCreditLossFeeAndLoanInProcess)$")

def facts(t):
    x = open(os.path.join(src, t + ".htm"), encoding="utf8", errors="replace").read(); C = {}
    for m in re.finditer(r'<xbrli:context[^>]*id="([^"]+)"[^>]*>(.*?)</xbrli:context>', x, re.S):
        d = re.search(r"<xbrli:instant>\s*([^<\s]+)", m[2])
        C[m[1]] = (d[1] if d else None, dict(re.findall(r'<xbrldi:explicitMember[^>]*dimension="([^"]+)"[^>]*>\s*([^<\s]+)', m[2])))
    for m in re.finditer(r"<ix:nonFraction([^>]*)>(.*?)</ix:nonFraction>", x, re.S):
        a = dict(re.findall(r'([\w:]+)="([^"]*)"', m[1])); v = re.sub(r"<[^>]+>", "", m[2]).replace(",", "").strip()
        if a.get("contextRef") not in C: continue
        try: v = float(v) if v not in ("-", "—", "") else 0.0
        except ValueError: continue
        yield a["name"], *C[a["contextRef"]], v * 10 ** int(a.get("scale") or 0)

idx = {r[0]: r for r in json.load(open(os.path.join(src, "index.json")))}
det = {(r["cell"], r["fdic_cert"]): r for r in csv.DictReader(open(os.path.join(out, "bank_detail.tsv")), delimiter="\t")}
rows, V = [], {}
for t, (cert, reg, classes) in B.items():
    G = collections.defaultdict(dict)
    for n, d, dm, v in facts(t):
        ax = [a for a in dm if a.endswith("InternalCreditAssessmentAxis")]
        if not ax or d not in (NOW, DEC) or not TOT.search(n): continue
        for a, b in dm.items():
            if a in ax: continue
            G[(b.split(":")[1].removesuffix("Member"), d)].setdefault(dm[ax[0]].split(":")[1].removesuffix("Member"), v / 1e6)
    name = det[(f"{reg}-MF", cert)]["bank"]; bal = lambda y: sum(float(det[(f"{reg}-{k}", cert)][f"bal_{y}"]) for k in ("MF", "NOO"))
    for mem, printed, mp, note in classes:
        for d in (DEC, NOW):
            g = G.get((mem, d))
            if not g: rows.append([name, printed, mp, d, "", "", idx[t][4]]); print(t, mem, d, "NOT PRINTED"); continue
            bad = set(g) - PASS - CRIT - SKIP
            if bad: sys.exit(f"{t} {mem}: unknown grade {bad}")
            b, c = sum(v for k, v in g.items() if k in PASS | CRIT), sum(v for k, v in g.items() if k in CRIT)
            V[(t, mem, d)] = (b, c); rows.append([name, printed, mp, d, f"{b:.1f}", f"{c:.1f}", idx[t][4]])
    mf, no = (float(det[(f"{reg}-{k}", cert)]["bal_26"]) for k in ("MF", "NOO"))
    print(f"{t:5} Call Report 9/30/26 MF {mf:,.0f} NOO {no:,.0f} | " + " | ".join(f"{p} [{mp}] {V.get((t,m,DEC),(0,0))[0]:,.0f}->{V[(t,m,NOW)][0]:,.0f} crit {V.get((t,m,DEC),(0,0))[1]:,.1f}->{V[(t,m,NOW)][1]:,.1f}" for m, p, mp, _ in classes))
def w(fn, head, data):
    with open(os.path.join(out, fn), "w", newline="") as fh:
        z = csv.writer(fh, delimiter="\t", lineterminator="\n"); z.writerow(head.split()); z.writerows(data)
w("E2.tsv", "bank class_as_filed mapped_to date balance_musd criticized_musd accession", rows)
w("E2_class_notes.tsv", "bank class_as_filed mapped_to note", [[det[(f"{r}-MF", c)]["bank"], p, m, n] for c, r, cl in B.values() for _, p, m, n in cl])

# cell roll-up. Coverage on both readings of "the cell's LOCAL balance": whole LOCAL roster, and the banks usable in B1.
DE = list(det.values()); GROW = {r["fdic_cert"] for r in DE if float(r["growth_mf_noo_pct"]) > 25}
def cov(reg, kinds, certs, which):
    L = [r for r in DE if r["cell"] in {f"{reg}-{k}" for k in kinds} and r["group"] == "LOCAL" and (which == "roster" or r["in_primary"] == "yes")]
    return 100 * sum(float(r["bal_26"]) for r in L if r["fdic_cert"] in certs) / sum(float(r["bal_26"]) for r in L)
big = {r: {k: max((x for x in DE if x["cell"] == f"{r}-{k}" and x["group"] == "LOCAL" and x["in_primary"] == "yes"), key=lambda x: float(x["bal_26"]))["fdic_cert"] for k in ("MF", "NOO")} for r in ("NYC", "FL", "CA", "TX", "DC")}
res = []
def roll(reg, mp, label, kinds, excl, variant):
    use = [(t, m, B[t][0]) for t in B if B[t][1] == reg and B[t][0] not in excl for m, _, k, _ in B[t][2] if (mp == "REGION" or k == mp) and (t, m, DEC) in V and (t, m, NOW) in V]
    certs = {c for *_, c in use}
    if not use: return res.append([label, variant, mp, 0] + [""] * 8 + ["none"])
    s = [sum(V[(t, m, d)][i] for t, m, _ in use) for d in (DEC, NOW) for i in (0, 1)]
    r0, r1 = 100 * s[1] / s[0], 100 * s[3] / s[2]
    res.append([label, variant, mp, len(certs), f"{cov(reg, kinds, certs, 'roster'):.1f}", f"{cov(reg, kinds, certs, 'usable'):.1f}", f"{s[1]:.1f}", f"{s[3]:.1f}", f"{r0:.3f}", f"{r1:.3f}", f"{r1-r0:.3f}", f"{s[3]-s[1]:.1f}", " ".join(sorted({t for t, *_ in use}))])
for reg in big:
    for k in ("MF", "NOO"):
        lab = f"{reg}-{k}"
        for mp, kinds in ((k, [k]), ("REGION", ["MF", "NOO"])):
            roll(reg, mp, lab, kinds, set(), "primary"); roll(reg, mp, lab, kinds, {big[reg][k]}, "ex_largest")
            roll(reg, mp, lab, kinds, GROW, "ex_growth_over_25pct")
            if reg == "CA": roll(reg, mp, lab, kinds, {"24045"}, "ex_banc_of_california")
w("E2_cells.tsv", "cell variant basis banks coverage_of_roster_pct coverage_of_usable_pct criticized_dec_musd criticized_sep_musd e2_dec_pct e2_sep_pct e2_chg_pt e2_chg_musd tickers", res)
