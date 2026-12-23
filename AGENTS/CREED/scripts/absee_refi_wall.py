#!/usr/bin/env python3
"""ABS-EE refinancing wall: maturities, today's-rate coverage, and 2026 outcomes.

Built 2026-12-22 (CREED leg of BOND's refinancing thread, DOCKET 1833). MANUAL TOOL.
Usage (two caches made by absee_office_screen.py fetch, one near year-end 2025, one current):
  absee_refi_wall.py extract CACHE OUT.pkl        (streams tapes; small memory)
  absee_refi_wall.py report BASE.pkl END.pkl OUT_PREFIX

PERIMETER: registered CMBS trusts that file ABS-EE (conduit and 5-year deals, 2016-2026
vintages). NOT seen: 144A single-asset deals, CRE CLOs, Freddie K, Fannie, banks, insurers.
Dollars add pari-passu pieces (each trust reports its own note); counts merge pieces.

THE MEASURE. debt yield = latest reported NCF coverage x (current debt service / balance),
debt service = rate x 365/360 + 12 x scheduled principal / balance. This avoids the pari-passu
trap (whole-property NCF over one piece's balance). Refi coverage = debt yield / (new rate x
365/360), interest only, at the SAME balance. Under 1.25x = cannot be replaced in full.
New rate = balance-weighted coupon of loans in these tapes originated in the last 120 days,
by property type (all-type figure where a type has under 5 loans). Interest-only and 1.25x are
the lenient choices: Trepp uses 1.35x, and amortization for amortizing loans.
"""
import collections, csv, datetime as dt, gzip, json, os, pickle, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import absee_office_screen as b

GROUP = {"OF": "Office", "RT": "Retail", "LO": "Hotel", "IN": "Industrial", "WH": "Industrial",
         "MF": "Apartment", "MH": "Apartment", "CH": "Co-op", "MU": "Mixed use", "SS": "Self storage"}  # SE = securities, a defeased loan
PAYOFF = {"2", "5", "8", "9"}
LOSS = {"3", "6", "7"}
MIN_COV = 1.25


def num(a, k):
    return b.parse_num(a.get(k))


def record(a, trust, period):
    ps = a.get("properties") or []
    f = ps[0] if ps else {}
    types = {(p.get("propertyTypeCode") or "").upper() for p in ps} - {""}
    groups = {GROUP.get(t, "Other") for t in types}
    typ = groups.pop() if len(groups) == 1 else ("Mixed portfolio" if groups else "Type not given")
    ncf = [num(p, "mostRecentNetCashFlowAmount") for p in ps]
    ds = [num(p, "mostRecentDebtServiceAmount") for p in ps]
    single = next((num(p, "mostRecentDebtServiceCoverageNetCashFlowpercentage") for p in ps
                   if num(p, "mostRecentDebtServiceCoverageNetCashFlowpercentage") is not None), None)
    if len(ps) > 1:
        pr = [(x, y) for x, y in zip(ncf, ds) if x is not None and y]
        dscr = sum(x for x, _ in pr) / sum(y for _, y in pr) if pr else single
    else:
        dscr = single if single is not None else (ncf[0] / ds[0] if ps and ncf[0] is not None and ds[0] else None)
    if not dscr:  # 0.0 is how some trusts write "not reported"; keep a real zero only if NCF was reported
        dscr = ncf[0] / ds[0] if ps and ncf[0] and ds[0] else None
    if dscr is not None and dscr > 20:
        dscr = None
    mat, basis = b.effective_maturity(a)
    rate = num(a, "reportPeriodInterestRatePercentage") or num(a, "originalInterestRatePercentage")
    if rate and rate > 0.3:  # some trusts file 4.26 for 4.26%
        rate /= 100
    vals = [num(p, "mostRecentValuationAmount") for p in ps]
    svals = [num(p, "valuationSecuritizationAmount") for p in ps]
    fe = [b.parse_date(p.get("mostRecentFinancialsEndDate")) for p in ps]
    fe = [x for x in fe if x]
    return dict(trust=trust, asset=a.get("assetNumber"), name=f.get("propertyName", ""), address=f.get("propertyAddress", ""),
        city=f.get("propertyCity", ""), state=f.get("propertyState", ""), states={p.get("propertyState", "") for p in ps},
        zip=b.norm_zip(f.get("propertyZip")), nra=num(f, "netRentableSquareFeetNumber") or num(f, "netRentableSquareFeetSecuritizationNumber"),
        nprops=len(ps), typ=typ, bal=num(a, "reportPeriodEndActualBalanceAmount") or 0, orig=num(a, "originalLoanAmount"),
        origination=b.parse_date(a.get("originationDate")), maturity=mat, basis=basis, contract=b.parse_date(a.get("maturityDate")),
        contract_maturity=b.parse_date(a.get("maturityDate")), balance=num(a, "reportPeriodEndActualBalanceAmount") or 0,
        rate=rate, sched_prin=num(a, "scheduledPrincipalAmount") or 0, dscr=dscr,
        fin_end=max(fe) if fe else None, status=(a.get("paymentStatusLoanCode") or "").upper(), paid=b.parse_date(a.get("paidThroughDate")),
        liq=a.get("liquidationPrepaymentCode"), liqd=b.parse_date(a.get("liquidationPrepaymentDate")), loss=num(a, "realizedLossToTrustAmount") or 0,
        mod=b.parse_date(a.get("lastModificationDate")), modmat=b.parse_date(a.get("postModificationMaturityDate")), modcode=a.get("modificationCode"),
        ss_transfer=b.parse_date(a.get("mostRecentSpecialServicerTransferDate")), ss_return=b.parse_date(a.get("mostRecentMasterServicerReturnDate")),
        workout=a.get("workoutStrategyCode"), defeased=any((p.get("DefeasedStatusCode") or "").upper() in b.DEFEASED_CODES or (p.get("propertyTypeCode") or "").upper() == "SE"
                                        or "defeas" in (p.get("propertyName") or "").lower() for p in ps),
        occ=num(f, "mostRecentPhysicalOccupancyPercentage"), value=sum(v for v in vals if v) or None,
        svalue=sum(v for v in svals if v) or None, period=period)


def extract(cache, out):
    man = [r for r in csv.DictReader(open(os.path.join(cache, "manifest.tsv")), delimiter="\t") if r["status"] == "OK"]
    tapes, heads, errors = {}, collections.defaultdict(list), []
    for r in man:
        t = gzip.open(os.path.join(cache, r["path"].replace("/", "_") + ".gz")).read().decode("latin1")
        trust = b.trust_key(t, r["name"])
        per = b.header_value(t, "CONFORMED PERIOD OF REPORT") or ""
        try:
            rows = [record(a, trust, per) for a in b.parse_assets(b.extract_ex102(t) or "")]
        except Exception as e:
            errors.append((r["path"], str(e))); continue
        heads[trust].append((per, r["date"], r["path"], rows))
    for tr, it in heads.items():
        it.sort(key=lambda x: (x[0], x[1]), reverse=True)
        tapes[tr] = it[0]
    # misfiled tapes: another trust's whole live tape
    live = [dict(r, balance=r["bal"]) for it in tapes.values() for r in it[3] if r["bal"] > 0]
    dup = b.find_duplicate_tapes(live)
    for wrong in dup:
        tapes[wrong] = heads[wrong][1] if len(heads[wrong]) > 1 else None
    rows = [r for it in tapes.values() if it for r in it[3]]
    pickle.dump(dict(rows=rows, trusts=len(tapes), dup=dup, errors=errors,
                     periods=collections.Counter(it[0] for it in tapes.values() if it)), open(out, "wb"))
    print(len(tapes), "trusts", len(rows), "rows", sum(r["bal"] for r in rows) / 1e9, "bn; dup", dup, "errors", errors[:5])


def in_ss(r):
    return bool(r["ss_transfer"]) and (r["ss_return"] is None or r["ss_return"] < r["ss_transfer"])


def debt_yield(r):
    if not (r["dscr"] is not None and r["rate"] and r["bal"]):
        return None
    return r["dscr"] * (r["rate"] * 365 / 360 + 12 * r["sched_prin"] / r["bal"])


def groups(rows):
    """b.piece_groups, then join multi-property notes (no zip) that share a loan name and maturity."""
    out, byname = [], {}
    for g in b.piece_groups(rows):
        k = (g[0]["name"].strip().upper(), g[0]["maturity"])
        if k[0] in ("", "NA", "N/A") or g[0]["defeased"] or all(r["zip"] for r in g) or k not in byname:
            byname.setdefault(k, g)
            out.append(g)
        else:
            byname[k].extend(r for r in g)
    return out


def new_rates(rows, asof):
    cell = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for r in rows:
        if r["origination"] and (asof - r["origination"]).days <= 120 and r["rate"] and r["orig"]:
            for k in (r["typ"], "ALL"):
                cell[k][0] += 1; cell[k][1] += r["orig"]; cell[k][2] += r["orig"] * r["rate"]
    return {k: (v[0], v[1], v[2] / v[1]) for k, v in cell.items()}


def pct(x, y):
    return round(100 * x / y, 1) if y else None


def report(basep, endp, prefix):
    B, E = pickle.load(open(basep, "rb")), pickle.load(open(endp, "rb"))
    asof = max(dt.datetime.strptime(p, "%Y%m%d").date() for p in E["periods"] if p)
    nr = new_rates(E["rows"], asof)
    rate_for = lambda t: nr[t][2] if t in nr and nr[t][0] >= 5 else nr["ALL"][2]
    out = dict(asof=str(asof), trusts=E["trusts"], base_trusts=B["trusts"], dup=E["dup"], base_dup=B["dup"],
               new_rates={k: [v[0], round(v[1] / 1e6), round(100 * v[2], 3)] for k, v in nr.items()})
    live = [r for r in E["rows"] if r["bal"] > 0]
    out["live_bn"] = round(sum(r["bal"] for r in live) / 1e9, 2)
    for r in live:
        r["dy"] = debt_yield(r); r["newrate"] = rate_for(r["typ"])
        r["cov"] = r["dy"] / (r["newrate"] * 365 / 360) if r["dy"] is not None else None

    def table(rows):
        nd = [r for r in rows if not r["defeased"]]
        t = [r for r in nd if r["cov"] is not None]
        bal = sum(r["bal"] for r in nd); tb = sum(r["bal"] for r in t)
        gs = groups(t)
        w = lambda k: sum(r["bal"] for r in t if r["cov"] < k)
        fix = [r for r in nd if r["rate"]]
        short = sum(max(0, r["bal"] * (1 - r["cov"] / MIN_COV)) for r in t)
        cnt = sum(1 for g in gs if max(g, key=lambda r: r["bal"])["cov"] < MIN_COV)
        return dict(pieces=len(rows), bal_musd=round(sum(r["bal"] for r in rows) / 1e6), defeased_musd=round(sum(r["bal"] for r in rows if r["defeased"]) / 1e6),
                    loans=len(groups(nd)), rate_now=round(100 * sum(r["bal"] * r["rate"] for r in fix) / sum(r["bal"] for r in fix), 2) if fix else None,
                    rate_new=round(100 * sum(r["bal"] * r["newrate"] for r in nd) / bal, 2) if bal else None,
                    tested_musd=round(tb / 1e6), tested_loans=len(gs), under125_loans=cnt, under125_count_pct=pct(cnt, len(gs)),
                    under125_bal_pct=pct(w(1.25), tb), under125_own_old_rate_pct=pct(sum(r["bal"] for r in t if r["dy"] / (r["rate"] * 365 / 360) < MIN_COV), tb),
                    under125_new_rate_plus50bp_pct=pct(sum(r["bal"] for r in t if r["dy"] / ((r["newrate"] + 0.005) * 365 / 360) < MIN_COV), tb),
                    under125_new_rate_minus100bp_pct=pct(sum(r["bal"] for r in t if r["dy"] / ((r["newrate"] - 0.01) * 365 / 360) < MIN_COV), tb), under135_bal_pct=pct(w(1.35), tb), under100_bal_pct=pct(w(1.0), tb),
                    now_under100_bal_pct=pct(sum(r["bal"] for r in t if r["dscr"] < 1), tb), shortfall_musd=round(short / 1e6),
                    ss_musd=round(sum(r["bal"] for r in nd if in_ss(r)) / 1e6))
    wall = [r for r in live if r["maturity"] and r["maturity"].year in (2027, 2028)]
    past = [r for r in live if r["maturity"] and r["maturity"] <= asof]
    out["wall"] = {}
    for y in (2027, 2028):
        for typ in ["ALL"] + sorted({r["typ"] for r in wall}):
            rs = [r for r in wall if r["maturity"].year == y and (typ == "ALL" or r["typ"] == typ)]
            if rs: out["wall"][f"{y} {typ}"] = table(rs)
    for typ in ["ALL"] + sorted({r["typ"] for r in wall}):
        rs = [r for r in wall if typ == "ALL" or r["typ"] == typ]
        out["wall"][f"both {typ}"] = table(rs)
        fl = [r for r in rs if r["state"] == "FL" and r["states"] <= {"FL", ""}]
        if fl: out["wall"][f"FL both {typ}"] = table(fl)
    q = collections.Counter()
    for r in wall:
        q[f"{r['maturity'].year}Q{(r['maturity'].month - 1) // 3 + 1}"] += r["bal"] / 1e6
    out["by_quarter_musd"] = {k: round(v) for k, v in sorted(q.items())}
    out["past_maturity_live"] = [len(past), round(sum(r["bal"] for r in past) / 1e6)]

    # 2026 outcomes: loans alive in the base tape, undefeased, maturing between base and end of Oct
    # match on the CIK: a trust's filed name can change between tapes
    cik = lambda r: r["trust"].rsplit("|", 1)[-1]
    end = {(cik(r), r["asset"]): r for r in E["rows"]}
    have = {cik(r) for r in E["rows"]}
    cohort = [r for r in B["rows"] if r["bal"] > 0 and r["maturity"] and dt.date(2026, 1, 1) <= r["maturity"] <= dt.date(2026, 10, 31)]
    res = []
    for r in cohort:
        e = end.get((cik(r), r["asset"]))
        if cik(r) not in have: o = "TRUST NOT IN END SET"
        elif e is None: o = "ROW GONE"
        elif e["bal"] <= 0:
            o = "PAID OFF" if e["liq"] in PAYOFF else ("LIQUIDATED OR DISCOUNTED" if e["liq"] in LOSS else ("REPURCHASED" if e["liq"] == "4" else "ZERO, NO CODE"))
        elif e["maturity"] and e["maturity"] > asof: o = "EXTENDED"
        else: o = "PAST MATURITY, UNPAID"
        res.append(dict(r, outcome=o, e=e, ss_now=bool(e and e["bal"] > 0 and in_ss(e))))
    def oc(rows):
        tb = sum(r["bal"] for r in rows); d = collections.Counter(); c = collections.Counter()
        for r in rows: d[r["outcome"]] += r["bal"]; c[r["outcome"]] += 1
        ss = sum(r["bal"] for r in rows if r["ss_now"])
        return dict(pieces=len(rows), bal_musd=round(tb / 1e6), share_bal={k: pct(v, tb) for k, v in d.most_common()}, count=dict(c), still_owed_in_ss_pct=pct(ss, tb))
    und = [r for r in res if not r["defeased"]]
    out["outcomes_2026"] = {"ALL": oc(und), "defeased": oc([r for r in res if r["defeased"]])}
    for typ in sorted({r["typ"] for r in und}):
        out["outcomes_2026"][typ] = oc([r for r in und if r["typ"] == typ])
    for typ in ["ALL"] + sorted({r["typ"] for r in und}):
        fl = [r for r in und if r["state"] == "FL" and r["states"] <= {"FL", ""} and (typ == "ALL" or r["typ"] == typ)]
        if fl: out["outcomes_2026"]["FL " + typ] = oc(fl)
    # does the measure separate? same test on the base tape at the new rate
    sep = collections.defaultdict(lambda: collections.Counter())
    for r in und:
        dy = debt_yield(r)
        if dy is None: continue
        c = dy / (rate_for(r["typ"]) * 365 / 360)
        k = "under 1.00x" if c < 1 else "1.00-1.25x" if c < 1.25 else "1.25-1.75x" if c < 1.75 else "over 1.75x"
        sep[k][r["outcome"]] += r["bal"]; sep[k]["TOTAL"] += r["bal"]; sep[k]["n"] += 1
    out["separation"] = {k: {o: (v if o == "n" else round(v / 1e6) if o == "TOTAL" else pct(v, s["TOTAL"])) for o, v in s.items()} for k, s in sep.items()}
    json.dump(out, open(prefix + "_summary.json", "w"), indent=1, default=str)
    cols = "name city state typ bal trusts maturity basis rate newrate dscr dy cov occ fin_end status ss value svalue".split()
    with open(prefix + "_loans.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(cols)
        recs = []
        for g in groups([r for r in wall if not r["defeased"] and r["cov"] is not None]):
            m = max(g, key=lambda r: r["bal"]); recs.append((m, sum(r["bal"] for r in g), sorted({r["trust"] for r in g}), any(in_ss(r) for r in g)))
        for m, bal, tr, ss in sorted(recs, key=lambda x: x[0]["cov"]):
            if m["cov"] >= MIN_COV: continue
            w.writerow([m["name"], m["city"], m["state"], m["typ"], round(bal), "; ".join(tr), m["maturity"], m["basis"], round(m["rate"], 5), round(m["newrate"], 5), round(m["dscr"], 2),
                        round(m["dy"], 4), round(m["cov"], 2), m["occ"], m["fin_end"], m["status"], ss, m["value"], m["svalue"]])
    print(json.dumps(out, indent=None, default=str))


if __name__ == "__main__":
    extract(*sys.argv[2:4]) if sys.argv[1] == "extract" else report(*sys.argv[2:5])
