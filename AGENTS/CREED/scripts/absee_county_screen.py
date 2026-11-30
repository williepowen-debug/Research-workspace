#!/usr/bin/env python3
"""ABS-EE county screen: securitized CMBS collateral in a named list of counties.

Built 2026-11-29 for DOCKET L1283 (DR-4956-FL securitized-exposure screen,
Will's standing Florida-thread permission). Reuses the tape cache and parsers
of absee_office_screen.py; run `absee_office_screen.py fetch` first.

PERIMETER: registered CMBS trusts that file Form ABS-EE (roughly 2017+ conduits
and public SASB). It does NOT see 144A SASB, CRE CLO, agency multifamily
(Freddie K, Fannie DUS), pre-2017 conduits or bank balance sheets. Never call
its output "Florida CRE exposure"; it is the ABS-EE perimeter only.

Rules:
- Every property of every live loan is read, not just the first, so a
  portfolio loan with one Florida property is found.
- Location: the tape's propertyCounty when present; otherwise propertyState
  'FL' plus a city in CITY_COUNTY. Each row says which basis placed it.
- Dollars: the trust's own note balance, split across the loan's properties by
  each property's share of securitization-date value
  (valuationSecuritizationAmount). That split is CREED's, not a servicer's
  allocated loan amount; a loan with no values splits evenly and says so.
- The newest filing per trust is used. Misfiled tapes are repaired the same way
  as the office screen (find_duplicate_tapes).
- Pari-passu notes in two trusts are two trusts' dollars; counts of properties
  are de-duplicated by (name, address, city).

Usage: absee_county_screen.py --cache DIR --out-prefix PATH
"""
import argparse
import collections
import csv
import gzip
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import absee_office_screen as base  # noqa: E402

# Groups are the UNION of both November 2026 Florida declarations (corrected 2026-11-30, PROME
# packet: the 11/29 run used DR-4956 only). DR-4956-FL: household aid Brevard, Indian River,
# Martin, Okeechobee, Palm Beach, St. Lucie; public aid only Hardee. DR-4957-FL (declared 11/26):
# household aid Brevard, Broward; emergency work Brevard, Broward, Flagler, Indian River, Orange,
# Putnam, Seminole, Volusia. Lake is in neither. Re-check both declarations before any re-run.
DECLARED_IH = ["Brevard", "Indian River", "Martin", "Okeechobee", "Palm Beach", "St. Lucie", "Broward"]
DECLARED_PA_ONLY = ["Hardee", "Flagler", "Orange", "Putnam", "Seminole", "Volusia"]
UNDECLARED_FLOOD = ["Lake"]
COUNTIES = DECLARED_IH + DECLARED_PA_ONLY + UNDECLARED_FLOOD

# Fallback only, used when propertyCounty is blank. Principal cities of each county.
CITY_COUNTY = {
    "Brevard": "melbourne palm bay titusville cocoa cocoa beach rockledge merritt island viera "
               "satellite beach indialantic west melbourne cape canaveral",
    "Indian River": "vero beach sebastian",
    "Martin": "stuart jensen beach palm city hobe sound",
    "Okeechobee": "okeechobee",
    "Palm Beach": "west palm beach boca raton delray beach boynton beach jupiter palm beach gardens "
                  "wellington lake worth lake worth beach riviera beach royal palm beach greenacres "
                  "palm beach juno beach tequesta belle glade lantana north palm beach",
    "St. Lucie": "port st. lucie port saint lucie fort pierce ft. pierce port st lucie",
    "Hardee": "wauchula",
    "Volusia": "daytona beach deland deltona ormond beach port orange new smyrna beach "
               "daytona beach shores debary orange city edgewater holly hill south daytona",
    "Seminole": "sanford altamonte springs lake mary oviedo winter springs longwood casselberry",
    "Lake": "clermont leesburg mount dora tavares eustis lady lake groveland minneola",
    "Orange": "orlando winter park apopka ocoee winter garden maitland windermere",
    "Putnam": "palatka",
    "Flagler": "palm coast bunnell flagler beach",
    "Broward": "fort lauderdale ft. lauderdale hollywood pembroke pines coral springs miramar "
               "pompano beach davie plantation sunrise deerfield beach weston lauderhill tamarac "
               "margate coconut creek dania beach hallandale beach lauderdale lakes oakland park "
               "pembroke park",
}
# Multi-word city names, longest first, so "west palm beach" is not read as "palm beach".
MULTI = sorted(
    {
        p
        for blob in CITY_COUNTY.values()
        for p in re.findall(
            r"(?:west palm beach|palm beach gardens|boca raton|delray beach|boynton beach|lake worth beach|"
            r"lake worth|riviera beach|royal palm beach|north palm beach|juno beach|belle glade|"
            r"palm bay|cocoa beach|merritt island|satellite beach|west melbourne|cape canaveral|"
            r"vero beach|jensen beach|palm city|hobe sound|port st\. lucie|port saint lucie|port st lucie|"
            r"fort pierce|ft\. pierce|daytona beach shores|daytona beach|ormond beach|port orange|"
            r"new smyrna beach|orange city|holly hill|south daytona|altamonte springs|lake mary|"
            r"winter springs|mount dora|lady lake|winter park|winter garden|palm coast|flagler beach|"
            r"fort lauderdale|ft\. lauderdale|pembroke pines|coral springs|pompano beach|deerfield beach|"
            r"coconut creek|dania beach|hallandale beach|lauderdale lakes|oakland park|pembroke park|"
            r"palm beach)",
            blob,
        )
    },
    key=len,
    reverse=True,
)


def county_from_city(city):
    c = re.sub(r"\s+", " ", (city or "").strip().lower())
    if not c:
        return None
    for county in CITY_COUNTY:
        if c in MULTI_BY_COUNTY[county]:
            return county
    return None


MULTI_BY_COUNTY = {}
for _county, _blob in CITY_COUNTY.items():
    rest = _blob
    found = []
    for phrase in MULTI:
        if re.search(r"(?:^|\s)" + re.escape(phrase) + r"(?:\s|$)", rest):
            found.append(phrase)
            rest = re.sub(r"(?:^|\s)" + re.escape(phrase) + r"(?=\s|$)", " ", rest)
    found.extend(rest.split())
    MULTI_BY_COUNTY[_county] = found


def norm_county(text):
    t = (text or "").strip().lower().replace("county", "").replace("saint", "st.").strip()
    t = re.sub(r"\bst\.?\s+", "st. ", re.sub(r"\s+", " ", t))
    for county in COUNTIES:
        if t == county.lower():
            return county
    return None


def load_filings(cache):
    with open(os.path.join(cache, "manifest.tsv"), encoding="utf-8") as fh:
        manifest = [r for r in csv.DictReader(fh, delimiter="\t") if r["status"] == "OK"]
    filings = collections.defaultdict(list)
    for rec in manifest:
        with gzip.open(os.path.join(cache, rec["path"].replace("/", "_") + ".gz"), "rb") as fh:
            text = fh.read().decode("latin1")
        trust = base.header_value(text, "COMPANY CONFORMED NAME") or rec["name"]
        period = base.header_value(text, "CONFORMED PERIOD OF REPORT") or ""
        filings[trust].append((period, rec["date"], rec["path"], text))
    for items in filings.values():
        items.sort(key=lambda f: (f[0], f[1]), reverse=True)
    return filings


def property_rows(text, trust, period):
    out = []
    for asset in base.parse_assets(base.extract_ex102(text) or ""):
        bal = base.parse_num(asset.get("reportPeriodEndActualBalanceAmount"))
        if not bal or bal <= 0:
            continue
        props = asset.get("properties") or []
        if not props:
            continue
        vals = [base.parse_num(p.get("valuationSecuritizationAmount")) or 0.0 for p in props]
        tot = sum(vals)
        even = tot <= 0
        status = asset.get("paymentStatusLoanCode", "")
        ss = base.parse_date(asset.get("mostRecentSpecialServicerTransferDate"))
        ret = base.parse_date(asset.get("mostRecentMasterServicerReturnDate"))
        in_ss = bool(ss and (ret is None or ret < ss))
        for p, v in zip(props, vals):
            share = (1.0 / len(props)) if even else (v / tot)
            county_raw = p.get("propertyCounty", "")
            state = (p.get("propertyState") or "").strip().upper()
            county = norm_county(county_raw) if state in ("FL", "") else None
            basis = "propertyCounty" if county else None
            if not county and state == "FL":
                county = county_from_city(p.get("propertyCity"))
                basis = "city" if county else None
            out.append(
                {
                    "trust": trust,
                    "period": period,
                    "asset": asset.get("assetNumber"),
                    "name": p.get("propertyName", ""),
                    "address": p.get("propertyAddress", ""),
                    "city": p.get("propertyCity", ""),
                    "state": state,
                    "county_raw": county_raw,
                    "county": county or "",
                    "basis": basis or "",
                    "type": (p.get("propertyTypeCode") or "").upper(),
                    "n_props": len(props),
                    "loan_balance": bal,
                    "alloc_balance": bal * share,
                    "split": "even" if even else "value",
                    "status": status,
                    "delinquent": base.is_delinquent_status(status),
                    "in_ss": in_ss,
                    "maturity": str(base.effective_maturity(asset)[0] or ""),
                    "origination": base.parse_date(asset.get("originationDate")),
                    "occupancy": base.parse_num(p.get("mostRecentPhysicalOccupancyPercentage")),
                    "dscr": base.parse_num(p.get("mostRecentDebtServiceCoverageNetCashFlowpercentage")),
                    "value": v,
                }
            )
    return out


def run(cache):
    filings = load_filings(cache)
    rows, cycle = [], collections.Counter()
    for trust, items in filings.items():
        period, _, _, text = items[0]
        cycle[period[:6]] += 1
        if base.extract_ex102(text):
            rows.extend(property_rows(text, trust, period))
    # misfiled tapes: compare at loan level with the office screen's own test
    loan_level = []
    seen = set()
    for r in rows:
        key = (r["trust"], r["asset"])
        if key in seen:
            continue
        seen.add(key)
        loan_level.append({"trust": r["trust"], "asset": r["asset"], "balance": r["loan_balance"],
                           "name": r["name"], "origination": r["origination"], "maturity": r["maturity"]})
    repairs = []
    try:
        dup = base.find_duplicate_tapes(loan_level)
    except Exception as exc:  # the office helper expects its own row shape
        dup = {}
        repairs.append({"warning": f"duplicate-tape check not run: {type(exc).__name__}"})
    for wrong, right in dup.items():
        rows = [r for r in rows if r["trust"] != wrong]
        prior = filings[wrong][1] if len(filings[wrong]) > 1 else None
        if prior:
            rows.extend(property_rows(prior[3], wrong, prior[0]))
        repairs.append({"trust": wrong, "tape_actually_from": right, "replaced_with": prior[0] if prior else None})
    fl = [r for r in rows if r["state"] == "FL"]
    hit = [r for r in rows if r["county"]]
    unplaced_fl = [r for r in fl if not r["county"]]
    by = collections.defaultdict(lambda: {"props": set(), "loans": set(), "trusts": set(), "alloc": 0.0,
                                         "dq_alloc": 0.0, "ss_alloc": 0.0, "types": collections.Counter(),
                                         "basis": collections.Counter()})
    for r in hit:
        b = by[r["county"]]
        b["props"].add((r["name"].lower(), r["address"].lower(), r["city"].lower()))
        b["loans"].add((r["trust"], r["asset"]))
        b["trusts"].add(r["trust"])
        b["alloc"] += r["alloc_balance"]
        b["types"][r["type"]] += r["alloc_balance"]
        b["basis"][r["basis"]] += 1
        if r["delinquent"]:
            b["dq_alloc"] += r["alloc_balance"]
        if r["in_ss"]:
            b["ss_alloc"] += r["alloc_balance"]
    summary = {
        "trusts": len(filings),
        "cycle": dict(cycle),
        "repairs": repairs,
        "property_rows_all": len(rows),
        "fl_property_rows": len(fl),
        "fl_alloc_balance": sum(r["alloc_balance"] for r in fl),
        "fl_rows_with_propertyCounty": sum(1 for r in fl if r["county_raw"]),
        "fl_rows_not_placed": [len(unplaced_fl), sum(r["alloc_balance"] for r in unplaced_fl)],
        "by_county": {
            c: {
                "group": "declared_IH" if c in DECLARED_IH else ("declared_PA_only" if c in DECLARED_PA_ONLY else "not_declared"),
                "properties": len(v["props"]),
                "loans": len(v["loans"]),
                "trusts": len(v["trusts"]),
                "alloc_balance": round(v["alloc"]),
                "delinquent_alloc": round(v["dq_alloc"]),
                "special_servicing_alloc": round(v["ss_alloc"]),
                "by_type": {k: round(x) for k, x in v["types"].most_common()},
                "placed_by": dict(v["basis"]),
            }
            for c, v in sorted(by.items(), key=lambda kv: -kv[1]["alloc"])
        },
    }
    return summary, hit


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cache", required=True)
    ap.add_argument("--out-prefix", required=True)
    a = ap.parse_args()
    summary, hit = run(a.cache)
    with open(a.out_prefix + "_summary.json", "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=1, default=str)
    cols = ["county", "basis", "trust", "period", "asset", "name", "address", "city", "type", "n_props",
            "loan_balance", "alloc_balance", "split", "status", "delinquent", "in_ss", "maturity",
            "occupancy", "dscr", "value"]
    with open(a.out_prefix + "_properties.tsv", "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore")
        w.writeheader()
        for r in sorted(hit, key=lambda r: (r["county"], -r["alloc_balance"])):
            w.writerow(r)
    print(json.dumps(summary, indent=1, default=str))
    return 0


if __name__ == "__main__":
    sys.exit(main())
