#!/usr/bin/env python3
"""Refinancing leg, regional banks: maturity/repricing, troubled CRE and the banks' own funding, from FFIEC bulk Call Reports.
Usage: refi_bulk.py <bulk_dir>   (holds 09302026 06302026 12312025 09302025 06302025, unzipped TSV single-period sets)
Regional = bank charters with total assets $10B to $250B at 9/30/2026. Units $ thousands as filed. RCFD first, else RCON.
TROUBLED = nonaccrual + 90 days late still accruing + modified for a borrower in difficulty in the last 12 months and paying
           as modified (RC-C Memo 1; it excludes loans counted in RC-N, so no double count).
CRE      = construction (F158,F159) + multifamily (1460) + non-owner-occupied nonresidential (F161). Owner-occupied excluded.
"""
import csv, glob, os, statistics as st, sys
csv.field_size_limit(10**9)
Q = ["06302025", "09302025", "12312025", "06302026", "09302026"]
ITEMS = """2170 2122 2200 3210 1754 1771 1772 1773 A247 A570 A571 A572 A573 A574 A575 F158 F159 1460 F160 F161 1766 1763 1764 3123 1403
K158 K159 K160 K161 K162 K256 HK25 F172 F173 F174 F175 F176 F177 3499 3500 3501 F178 F179 F180 F181 F182 F183 1606 1607 1608
F055 F056 F057 F058 2651 F060 B571 3190 2365 HK07 HK08 HK09 HK10 HK12 HK13 HK14 HK15 K220 J473 J474 6648 5597 G803
4073 4508 0093 HK03 HK04 4172 4635 4107 4340 C891 C893 3588 C897 2150""".split()
NEED = {p + i for i in ITEMS for p in ("RCFD", "RCON", "RIAD", "RCFN", "RCOA", "RCFA")} | {"RCOA3792", "RCFA3792", "RCOAP742"}

def load(d):
    with open(glob.glob(os.path.join(d, "*Bulk POR*.txt"))[0], encoding="latin-1", newline="") as fh:
        r = csv.reader(fh, delimiter="\t"); next(r); names = {x[0].strip(): (x[5].strip(), x[8].strip() if len(x) > 8 else "") for x in r if x}
    out = {k: {} for k in names}
    for f in glob.glob(os.path.join(d, "*Call Schedule RC*.txt")) + glob.glob(os.path.join(d, "*Call Schedule RI *.txt")) + glob.glob(os.path.join(d, "*Call Schedule RIB*.txt")):
        with open(f, encoding="latin-1", newline="") as fh:
            r = csv.reader(fh, delimiter="\t"); h = next(r); next(r)
            ix = [(i, c) for i, c in enumerate(h) if c in NEED]
            if not ix: continue
            for x in r:
                if x and x[0].strip() in out:
                    o = out[x[0].strip()]
                    for i, c in ix:
                        if i < len(x) and x[i].strip() and c not in o:
                            try: o[c] = float(x[i])
                            except ValueError: pass
    return names, out

def g(r, *items, pre=("RCFD", "RCON")):
    t = 0.0
    for i in items:
        for p in pre:
            if p + i in r: t += r[p + i]; break
    return t

CRE = lambda r: g(r, "F158", "F159", "1460", "F161")
MOD = lambda r: g(r, "K158", "K159", "K160", "K162")
NA = lambda r: g(r, "F176", "F177", "3501", "F183")
P90 = lambda r: g(r, "F174", "F175", "3500", "F181")
P30 = lambda r: g(r, "F172", "F173", "3499", "F179")
TR = lambda r: MOD(r) + NA(r) + P90(r)
def ytd(cur, prev, *it): return g(cur, *it, pre=("RIAD",)) - (g(prev, *it, pre=("RIAD",)) if prev else 0)

if __name__ == "__main__":
    base = sys.argv[1]; D = {q: load(os.path.join(base, q)) for q in Q}
    N, C = D["09302026"]
    reg = [k for k, r in C.items() if 10e6 <= g(r, "2170") <= 250e6]
    m = [k for k in reg if all(k in D[q][1] and g(D[q][1][k], "2170") > 0 for q in Q)]
    print(f"filers 9/30/26 {len(C)}; regional {len(reg)}; matched in all five quarters {len(m)}; assets ${sum(g(C[k],'2170') for k in reg)/1e9:,.2f}T")
    S = lambda q, *i: sum(g(D[q][1][k], *i) for k in m) / 1e6
    print("\nA. MATURITY / REPRICING, matched, $B (RC-C Memo 2.b: all loans except closed-end 1-4 family; fixed by maturity, floating by next reset)")
    for q in Q: print(q, "| ".join(f"{l} {S(q,i):8,.1f} " for l, i in (("<=3m","A570"),("3-12m","A571"),("1-3y","A572"),("3-5y","A573"),("5-15y","A574"),(">15y","A575"),("MATURES<=1y A247","A247"),("loans","2122"))))
    print("\nB. CRE excl owner-occupied, matched, $B")
    for q in Q:
        R = [D[q][1][k] for k in m]; c, mo, na, p9, p3 = (sum(f(r) for r in R) / 1e6 for f in (CRE, MOD, NA, P90, P30))
        ci = S(q, "K256"); cib = S(q, "1763", "1764") + sum(g(D[q][1][k], "1766") for k in m if "RCFD1763" not in D[q][1][k]) / 1e6
        cina = S(q, "1608")
        print(f"{q} CRE {c:,.1f} mod {mo:.2f} NA {na:.2f} 90+ {p9:.2f} 30-89 {p3:.2f} TROUBLED {mo+na+p9:.2f} = {(mo+na+p9)/c:.3%} | mod share {mo/c:.3%} | by type mod con {S(q,'K158','K159'):.2f} mf {S(q,'K160'):.2f} noo {S(q,'K162'):.2f}; NA con {S(q,'F176','F177'):.2f} mf {S(q,'3501'):.2f} noo {S(q,'F183'):.2f}; bal con {S(q,'F158','F159'):.0f} mf {S(q,'1460'):.0f} noo {S(q,'F161'):.0f} | C&I {cib:.0f} mod {ci:.2f} NA {cina:.2f} | all mods {S(q,'HK25'):.1f}")
    print("\nC. FUNDING, matched, $B")
    for q in Q:
        print(f"{q} dep(dom) {S(q,'2200'):,.0f} brokered {S(q,'2365'):.1f} (recip {S(q,'G803'):.1f}) FHLB {S(q,'F055','F056','F057','F058'):.1f} <=1y {S(q,'F055'):.1f}; time {S(q,'HK07','HK08','HK09','HK10','HK12','HK13','HK14','HK15'):.0f} <=1y {S(q,'HK07','HK08','HK12','HK13'):.0f} | HTM {S(q,'1754'):.1f} fv {S(q,'1771'):.1f} | AFS cost {S(q,'1772'):.1f} fv {S(q,'1773'):.1f} | unins {S(q,'5597'):.0f}")
    for a, b in (("06302025", "09302025"), ("06302026", "09302026")):
        dep = sum((ytd(D[b][1][k], D[a][1][k], "4508", "0093", "HK03", "HK04", "4172")) for k in m); tot = sum(ytd(D[b][1][k], D[a][1][k], "4073") for k in m)
        ii = sum(ytd(D[b][1][k], D[a][1][k], "4107") for k in m); avd = sum((g(D[a][1][k], "2200") + g(D[b][1][k], "2200")) / 2 for k in m)
        td = sum(ytd(D[b][1][k], D[a][1][k], "HK03", "HK04") for k in m); avt = sum((g(D[a][1][k], *"HK07 HK08 HK09 HK10 HK12 HK13 HK14 HK15".split()) + g(D[b][1][k], *"HK07 HK08 HK09 HK10 HK12 HK13 HK14 HK15".split())) / 2 for k in m)
        ava = sum((g(D[a][1][k], "2170") + g(D[b][1][k], "2170")) / 2 for k in m)
        print(f"quarter to {b}: deposit cost {dep*4/avd:.3%}; time-deposit cost {td*4/avt:.3%}; total interest expense/assets {tot*4/ava:.3%}; interest income/assets {ii*4/ava:.3%}; NII/assets {(ii-tot)*4/ava:.3%}")
    print("\nD. RANK: TROUBLED CRE / CRE (excl owner-occupied), regional charters with CRE >= $1B, 9/30/26 (one year earlier)")
    rk = sorted((k for k in reg if CRE(C[k]) >= 1e6), key=lambda k: -TR(C[k]) / CRE(C[k])); v = [TR(C[k]) / CRE(C[k]) for k in rk]
    P = D["09302025"][1]
    print(f"n={len(rk)} median {st.median(v):.2%} p75 {sorted(v)[int(.75*len(v))]:.2%} p90 {sorted(v)[int(.9*len(v))]:.2%}; >=3%: {sum(x>=.03 for x in v)}; >=5%: {sum(x>=.05 for x in v)}")
    w = csv.writer(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rank_troubled_cre.tsv"), "w", newline=""), delimiter="\t", lineterminator="\n")
    w.writerow("rank rssd bank assets_b cre_b troubled_pct troubled_pct_1y_ago nonaccrual_m pd90_m modified_m pd3089_m cre_to_rbc_pct troubled_to_rbc_pct matures_le1y_pct_loans reprice_1_3y_pct_loans deposit_cost_q3_pct time_dep_cost_q3_pct brokered_pct_dep fhlb_pct_assets nii_to_assets_q3_pct".split())
    J = D["06302026"][1]
    for n, k in enumerate(rk, 1):
        r = C[k]; p = P.get(k); j = J.get(k); rbc = r.get("RCFA3792", r.get("RCOA3792", 0))
        TD = "HK07 HK08 HK09 HK10 HK12 HK13 HK14 HK15".split()
        dc = ytd(r, j, "4508", "0093", "HK03", "HK04", "4172") * 4 / ((g(r, "2200") + g(j, "2200")) / 2) if j and g(r, "2200") else None
        at = (g(r, *TD) + g(j, *TD)) / 2 if j else 0
        tc = ytd(r, j, "HK03", "HK04") * 4 / at if at else None
        ni = (ytd(r, j, "4107") - ytd(r, j, "4073")) * 4 / ((g(r, "2170") + g(j, "2170")) / 2) if j else None
        pc = lambda x: "" if x is None else f"{x*100:.2f}"
        row = [n, k, N[k][0], f"{g(r,'2170')/1e6:.1f}", f"{CRE(r)/1e6:.2f}", pc(TR(r)/CRE(r)), pc(TR(p)/CRE(p)) if p and CRE(p) else "", f"{NA(r)/1e3:.0f}", f"{P90(r)/1e3:.0f}", f"{MOD(r)/1e3:.0f}", f"{P30(r)/1e3:.0f}", pc(CRE(r)/rbc) if rbc else "", pc(TR(r)/rbc) if rbc else "", pc(g(r,"A247")/g(r,"2122")), pc(g(r,"A572")/g(r,"2122")), pc(dc), pc(tc), pc(g(r,"2365")/g(r,"2200")) if g(r,"2200") else "", pc(g(r,"F055","F056","F057","F058")/g(r,"2170")), pc(ni)]
        w.writerow(row)
        if n <= 25 or k in "694904 229801 2652092 3138146 107244 1929247 3938186 83638 2354985 276579 34537 3303298 12311 501105".split(): print("\t".join(map(str, row)))
