#!/usr/bin/env python3
"""ABS-EE region cells: Part S of BOND's bank-against-securitized comparison.

Built 2026-12-23 (DOCKET 1838). MANUAL TOOL. Executes section 5 of
AGENTS/BOND/analysis/2026-12-23_bank-vs-securitized/COMPARISON_SPEC.md, frozen at 84ee0c3a80.
Usage (.venv/bin/python3; caches come from absee_office_screen.py fetch):
  absee_region_cells.py selftest
  absee_region_cells.py extract CACHE METRO_TSV ZCTA_TXT OUT.pkl
  absee_region_cells.py report YEAR_EARLIER.pkl NOW.pkl OUT_PREFIX

PERIMETER: registered CMBS trusts filing ABS-EE. Not 144A single-asset deals, CRE CLO, agencies.
TRUST KEY: the issuing entity's CIK, i.e. the filer that is not the header's DEPOSITOR-CIK. The older
scripts key on the FIRST company name, which is sometimes the depositor, and so merge trusts.
PLACEMENT: state; for NY NJ MD VA WV the county name, else the ZIP's county, else the city.
A second note in the same trust (asset 6A) with blank property fields takes note 6's property fields.
"""
import collections, csv, datetime as dt, gzip, json, os, pickle, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import absee_office_screen as b
import absee_refi_wall as w

MF, NOO = {"MF", "MH"}, {"OF", "RT", "LO", "IN", "WH", "MU", "SS"}
REGIONS = ("NYC", "FL", "CA", "TX", "DC")
STATE_REGION = {"FL": "FL", "CA": "CA", "TX": "TX"}
SPLIT_STATES = {"NY", "NJ", "MD", "VA", "WV"}  # DC itself is one county
BLANK = {"", "NA", "NAP", "N/A", "ZZ", "XX", "VARIOUS", "NONE"}
ALIAS = {"manhattan": "new york", "brooklyn": "kings", "staten island": "richmond"}
FIPS_STATE = {"36": "NY", "34": "NJ", "24": "MD", "51": "VA", "54": "WV", "11": "DC", "12": "FL", "06": "CA", "48": "TX"}
CITY = {("NY", "new york"): "new york", ("NY", "manhattan"): "new york", ("NY", "brooklyn"): "kings", ("NY", "bronx"): "bronx",
        ("NY", "staten island"): "richmond", ("NY", "queens"): "queens", ("NY", "long island city"): "queens", ("NY", "flushing"): "queens",
        ("NY", "white plains"): "westchester", ("NY", "yonkers"): "westchester", ("NJ", "newark"): "essex", ("NJ", "jersey city"): "hudson",
        ("VA", "arlington"): "arlington", ("VA", "alexandria"): "alexandria", ("VA", "mclean"): "fairfax", ("VA", "reston"): "fairfax",
        ("VA", "herndon"): "fairfax", ("MD", "rockville"): "montgomery", ("MD", "bethesda"): "montgomery", ("MD", "silver spring"): "montgomery"}


def blank(x):
    return (x or "").strip().upper() in BLANK


def norm_county(x):
    if blank(x):
        return ""
    t = re.sub(r"[^a-z ]", " ", x.lower().replace("'", ""))
    t = re.sub(r"\b(county|city|of|the)\b", " ", t)
    t = " ".join(t.split())
    return ALIAS.get(t, t)


def load_geo(metro, zcta):
    m = {(r["state"], norm_county(r["county"])): r["region"] for r in csv.DictReader(open(metro), delimiter="\t")}
    best = {}
    for r in csv.DictReader(open(zcta, encoding="utf-8-sig"), delimiter="|"):
        z, a = r["GEOID_ZCTA5_20"], int(r["AREALAND_PART"])
        if z and a >= best.get(z, (-1,))[0]:
            best[z] = (a, r["GEOID_COUNTY_20"], norm_county(r["NAMELSAD_COUNTY_20"]))
    return m, best


def place(p, geo):
    """(region, basis). region None = cannot be placed, OTHER = placed outside the five."""
    metro, z2c = geo
    st = (p.get("propertyState") or "").strip().upper()
    z = z2c.get(b.norm_zip(p.get("propertyZip")))
    basis = "state"
    if blank(st):
        if not z:
            return None, "none"
        st, basis = FIPS_STATE.get(z[1][:2], "OTHER"), "zip"
    if st in STATE_REGION:
        return STATE_REGION[st], basis
    if st == "DC":
        return "DC", basis
    if st not in SPLIT_STATES:
        return "OTHER", basis
    c = norm_county(p.get("propertyCounty"))
    if c:
        return metro.get((st, c), "OTHER"), "county"
    if z and FIPS_STATE.get(z[1][:2]) == st:
        return metro.get((st, z[2]), "OTHER"), "zip"
    c = CITY.get((st, " ".join((p.get("propertyCity") or "").lower().split())))
    return (metro.get((st, c), "OTHER"), "city") if c else (None, "none")


def cell_type(types):
    if types and types <= MF:
        return "MF", "MF"
    if types and types <= NOO:
        one = next(iter(types)) if len(types) == 1 else ""
        return "NOO", {"OF": "office", "RT": "retail", "LO": "hotel"}.get(one, "other")
    if types and types <= MF | NOO:
        return "MIXED", ""
    return "UNTYPED" if not types or types & {"", "ZZ"} else "OUT", ""


def issuer(t):
    f = re.findall(r"COMPANY CONFORMED NAME:\s*(.+)\n\s*CENTRAL INDEX KEY:\s*(\d+)", t[:20000])
    d = re.search(r"<DEPOSITOR-CIK>(\d+)", t)
    rest = [x for x in f if not d or x[1] != d.group(1)] or f
    return rest[-1][0].strip(), rest[-1][1]


def year_before(d):
    return d.replace(year=d.year - 1, day=28) if (d.month, d.day) == (2, 29) else d.replace(year=d.year - 1)


def classify(r):
    """The spec's flags. r needs status, paid, end, legal, workout, mod, ss_transfer, ss_return."""
    s, end = r["status"], r["end"]
    blankst = not s
    current_blank = blankst and r["paid"] and (end - r["paid"]).days <= b.CURRENT_LAG_DAYS
    r["unknown_status"] = bool(blankst and not current_blank)
    matured = bool(r["legal"] and r["legal"] <= end) or s in {"4", "5"}
    r["late90"] = s == "3"
    r["fc"] = r["workout"] == "2"
    r["reo"] = r["workout"] == "7"
    r["mnp"] = s == "5" or (matured and s in {"1", "2", "3"})
    r["mod12"] = bool(r["mod"] and year_before(end) < r["mod"] <= end)
    r["ss"] = w.in_ss(r)
    r["s2"] = not r["reo"] and (r["late90"] or r["fc"] or r["mnp"] or r["mod12"])
    paying = matured and not r["mnp"] and not r["unknown_status"]
    r["s1"] = r["s2"] or r["reo"] or paying or r["ss"]
    r["hidden"] = "" if r["s2"] or not r["s1"] else "reo" if r["reo"] else "matured" if paying else "ss"
    return r


def extract(cache, metro, zcta, out):
    geo = load_geo(metro, zcta)
    man = [r for r in csv.DictReader(open(os.path.join(cache, "manifest.tsv")), delimiter="\t") if r["status"] == "OK"]
    heads, seen, notes = collections.defaultdict(list), set(), collections.Counter()
    oldkey = collections.defaultdict(set)
    for m in man:
        acc = m["path"].split("/")[-1][:-4]
        if acc in seen:
            continue
        seen.add(acc)
        t = gzip.open(os.path.join(cache, m["path"].replace("/", "_") + ".gz")).read().decode("latin1")
        name, cik = issuer(t)
        oldkey[b.header_value(t, "COMPANY CONFORMED NAME")].add(cik)
        rows = []
        for a in b.parse_assets(b.extract_ex102(t) or ""):
            r = w.record(a, f"{name}|{cik}", "")
            r.update(cik=cik, props=a["properties"], legal=b.parse_date(a.get("postModificationMaturityDate")) or r["contract"],
                     end=b.parse_date(a.get("reportingPeriodEndDate")), stat_prop={p.get("propertyStatusCode") for p in a["properties"]})
            rows.append(r)
        dist = b.header_value(t, "CONFORMED PERIOD OF REPORT") or ""
        heads[cik].append(dict(cik=cik, name=name, dist=dist, filed=m["date"], accession=acc, form=m["form"], rows=rows))
    pick = {}
    for cik, it in heads.items():
        it.sort(key=lambda x: (x["dist"], x["filed"], x["accession"]), reverse=True)
        pick[cik] = it[0]
    live = [dict(r, balance=r["bal"]) for h in pick.values() for r in h["rows"] if r["bal"] > 0]
    dup, dropped = b.find_duplicate_tapes(live), []
    for wrong, right in dup.items():
        cik = wrong.split("|")[1]
        dropped.append((wrong, right, pick[cik]["accession"]))
        pick[cik] = heads[cik][1] if len(heads[cik]) > 1 else None
    rows = []
    for h in filter(None, pick.values()):
        byasset = {r["asset"]: r for r in h["rows"]}
        for r in h["rows"]:
            if r["bal"] <= 0:
                rows.append(r); continue
            r["inherit"] = False
            P = r["props"]
            if all(blank(p.get("propertyTypeCode")) or blank(p.get("propertyState")) for p in P) and not r["defeased"]:
                stem = re.match(r"(\d+)[A-Za-z]", r["asset"] or "")
                kin = [byasset[k] for k in byasset if stem and k != r["asset"] and re.fullmatch(stem.group(1) + r"[A-Za-z]*", k or "")]
                kin = [k for k in kin if k["props"] and any(not blank(p.get("propertyState")) for p in k["props"])
                       and k["contract"] == r["contract"]]
                if kin:
                    P, r["inherit"] = kin[0]["props"], True
                    r["defeased"] = r["defeased"] or kin[0]["defeased"]
                    for k in ("name", "zip", "state", "nra", "city", "address", "dscr", "typ", "nprops"):
                        r[k] = kin[0][k]
            if len(P) > 1 and blank(P[0].get("propertyState")) and all(not blank(p.get("propertyState")) for p in P[1:]):
                P = P[1:]; notes["rollup rows skipped"] += 1
            pl = [place(p, geo) for p in P]
            regs = {x[0] for x in pl}
            r["basis_geo"] = "+".join(sorted({x[1] for x in pl}))
            r["touch"] = sorted(regs & set(REGIONS))
            r["region"] = next(iter(regs)) if len(regs) == 1 else ("UNPLACED" if None in regs else "MULTI")
            r["region"] = r["region"] or "UNPLACED"
            for p in P:  # diagnostic: does the ZIP agree with the stated county?
                z = geo[1].get(b.norm_zip(p.get("propertyZip"))); c = norm_county(p.get("propertyCounty"))
                if (p.get("propertyState") or "") in SPLIT_STATES and z and c:
                    zr = geo[0].get((p["propertyState"], z[2]), "OTHER")
                    notes["county/zip region agree" if zr == place(p, geo)[0] else "county/zip region DISAGREE"] += 1
                    if zr != place(p, geo)[0]: notes[f"  {p['propertyState']} {p.get('propertyCounty')} zip {p.get('propertyZip')}"] += 1
            r["ctype"], r["sub"] = cell_type({(p.get("propertyTypeCode") or "").strip().upper() for p in P})
            if r["end"] is None:
                notes["no period end"] += 1; r["end"] = dt.datetime.strptime(h["filed"], "%Y-%m-%d").date()
            classify(r)
            rows.append(r)
    for r in rows: r.pop("props", None)
    filings = [{k: v for k, v in h.items() if k != "rows"} | dict(live=sum(1 for r in h["rows"] if r["bal"] > 0), live_bal=sum(r["bal"] for r in h["rows"]),
               end=max((r["end"] for r in h["rows"] if r["end"]), default=None)) for h in pick.values() if h]
    pickle.dump(dict(rows=rows, filings=filings, dropped=dropped, notes=notes, merged={k: sorted(v) for k, v in oldkey.items() if len(v) > 1}), open(out, "wb"))
    print(len(seen), "filings", len(filings), "trusts", len(rows), "rows; live $bn", round(sum(f["live_bal"] for f in filings) / 1e9, 2))
    print("dropped as misfiled:", dropped); print("old key would merge:", {k: len(v) for k, v in oldkey.items() if len(v) > 1}); print(notes)


M = lambda rows: round(sum(r["bal"] for r in rows) / 1e6, 1)


def line(cell, date, rows, variant):
    bal = sum(r["bal"] for r in rows) / 1e6
    S = lambda f: sum(r["bal"] for r in rows if f(r)) / 1e6
    s2, s1 = S(lambda r: r["s2"]), S(lambda r: r["s1"])
    return dict(cell=cell, date=date, loans=len(w.groups(rows)), balance_musd=round(bal, 1), s2_musd=round(s2, 1), s2_pct=round(100 * s2 / bal, 2) if bal else None,
                matured_paying_musd=round(S(lambda r: r["hidden"] == "matured"), 1), special_servicing_only_musd=round(S(lambda r: r["hidden"] == "ss"), 1),
                reo_only_musd=round(S(lambda r: r["hidden"] == "reo"), 1), s1_musd=round(s1, 1), s1_pct=round(100 * s1 / bal, 2) if bal else None, variant=variant)


def report(basep, nowp, prefix):
    D = {"2025": pickle.load(open(basep, "rb")), "2026": pickle.load(open(nowp, "rb"))}
    both = {f["cik"] for f in D["2025"]["filings"]} & {f["cik"] for f in D["2026"]["filings"]}
    table, info, cells = [], {}, {}
    for y, d in D.items():
        live = [r for r in d["rows"] if r["bal"] > 0]
        nd = [r for r in live if not r["defeased"]]
        info[y] = dict(trusts=len(d["filings"]), live=M(live), defeased=M([r for r in live if r["defeased"]]), other_region=M([r for r in nd if r["region"] == "OTHER"]),
                       unplaced=[len([r for r in nd if r["region"] == "UNPLACED"]), M([r for r in nd if r["region"] == "UNPLACED"])],
                       unplaced_touching_a_region=M([r for r in nd if r["region"] == "UNPLACED" and r["touch"]]),
                       multi={g: M([r for r in nd if r["region"] == "MULTI" and g in r["touch"]]) for g in REGIONS},
                       multi_any=M([r for r in nd if r["region"] == "MULTI" and r["touch"]]),
                       unplaced_by_type={k: M([r for r in nd if r["region"] == "UNPLACED" and r["ctype"] == k]) for k in ("MF", "NOO", "MIXED", "UNTYPED", "OUT")},
                       unplaced_state_given={k: M([r for r in nd if r["region"] == "UNPLACED" and r["state"] == k]) for k in sorted(SPLIT_STATES)},
                       unplaced_s1=M([r for r in nd if r["region"] == "UNPLACED" and r["s1"]]),
                       inherited=[len([r for r in nd if r["inherit"]]), M([r for r in nd if r["inherit"]])],
                       placed_by={g: dict(collections.Counter(r["basis_geo"] for r in nd if r["region"] == g)) for g in REGIONS})
        for g in REGIONS:
            R = [r for r in nd if r["region"] == g]
            info[y][g] = {k: M([r for r in R if r["ctype"] == k]) for k in ("MIXED", "UNTYPED", "OUT")} | dict(defeased=M([r for r in live if r["defeased"] and r["region"] == g]))
            for ct in ("MF", "NOO"):
                c = f"{g} {ct}"; rows = cells[(c, y)] = [r for r in R if r["ctype"] == ct]
                table.append(line(c, y, rows, "primary"))
                small = [r for gr in w.groups(rows) if sum(x["bal"] for x in gr) < 25e6 for r in gr]
                table.append(line(c, y, small, "under_25m"))
                table.append(line(c, y, [r for r in rows if r["cik"] in both], "trusts_both_dates"))
                if ct == "NOO":
                    table.append(line(c, y, [r for r in rows if r["sub"] != "hotel"], "noo_ex_hotel"))
                    for s in ("office", "retail", "hotel", "other"):
                        table.append(line(c, y, [r for r in rows if r["sub"] == s], "noo_" + s))
                table.append(line(c, y, [r for r in rows if not r["inherit"]], "check_no_inherited_notes"))
                # a modification counted only where the loan is, or in the last 12 months was, in special servicing
                hard = lambda r: r["ss"] or bool(r["ss_return"] and r["ss_transfer"] and r["ss_return"] > year_before(r["end"]))
                table.append(line(c, y, [classify(dict(r, mod=r["mod"] if hard(r) else None)) for r in rows], "check_modified_only_if_serviced"))
                table.append(line(c, y, [classify(dict(r, mod=None)) for r in rows], "check_no_modification_leg"))
                info[y][c] = dict(components_musd={k: M([r for r in rows if r[k]]) for k in ("late90", "fc", "mnp", "mod12", "reo", "ss", "unknown_status")},
                    s2_only_because_modified=M([r for r in rows if r["s2"] and r["mod12"] and not (r["late90"] or r["fc"] or r["mnp"])]),
                    fc_or_reo_code_not_in_ss=M([r for r in rows if (r["fc"] or r["reo"]) and not r["ss"]]),
                    s2_only_because_fc_code_not_in_ss=M([r for r in rows if r["fc"] and not r["ss"] and not (r["late90"] or r["mnp"] or r["mod12"])]),
                    reo_by_property_code_only=M([r for r in rows if "2" in r["stat_prop"] and not r["reo"]]),
                    fc_by_property_code_only=M([r for r in rows if "1" in r["stat_prop"] and not r["fc"] and not r["s2"]]),
                    largest=[[g2[0]["name"], round(sum(r["bal"] for r in g2) / 1e6, 1), "S2" if any(r["s2"] for r in g2) else "S1-" + g2[0]["hidden"]]
                             for g2 in sorted(w.groups([r for r in rows if r["s1"]]), key=lambda q: -sum(r["bal"] for r in q))[:5]])
    # maturity outcomes
    now = {(r["cik"], r["asset"]): r for r in D["2026"]["rows"]}; have = {f["cik"] for f in D["2026"]["filings"]}
    coh = []
    for r in D["2025"]["rows"]:
        if not (r["bal"] > 0 and not r["defeased"] and r["legal"] and dt.date(2025, 11, 1) <= r["legal"] <= dt.date(2026, 9, 30)): continue
        e = now.get((r["cik"], r["asset"]))
        if e is None: o = "unknown"; why = "row gone" if r["cik"] in have else "trust absent"
        elif e["bal"] <= 0:
            o = "paid off" if e["liq"] in w.PAYOFF else "discounted" if e["liq"] in w.LOSS else "unknown"; why = f"code {e['liq']} loss {e['loss']:.0f}"
        elif e["legal"] and e["legal"] > r["legal"] and e["legal"] > e["end"]: o, why = "extended", ""
        else: o, why = "past due and unpaid", f"status {e['status']}"
        coh.append(dict(r, o=o, why=why, e=e))
    def oc(rows):
        gs = w.groups(rows); t = sum(r["bal"] for r in rows)
        dol = collections.Counter(); n = collections.Counter()
        for r in rows: dol[r["o"]] += r["bal"]
        for g in gs: n[max(g, key=lambda r: r["bal"])["o"]] += 1
        return dict(loans=len(gs), balance_musd=round(t / 1e6, 1), pct_of_balance={k: round(100 * v / t, 1) for k, v in dol.most_common()}, loans_by=dict(n))
    outc = {}
    for g in REGIONS:
        for ct in ("MF", "NOO"):
            rows = [r for r in coh if r["region"] == g and r["ctype"] == ct]
            if rows: outc[f"{g} {ct}"] = oc(rows)
    for ct, s in (("MF", None), ("NOO", None), ("NOO", "office"), ("NOO", "retail"), ("NOO", "hotel"), ("NOO", "other")):
        rows = [r for r in coh if r["ctype"] == ct and (s is None or r["sub"] == s)]
        if rows: outc["US " + ct + (" " + s if s else "")] = oc(rows)
    info["outcomes"] = outc; info["outcome_unknown_why"] = dict(collections.Counter(r["why"] for r in coh if r["o"] == "unknown"))
    # 1.25x test, due 2027 and 2028
    rows26 = D["2026"]["rows"]; asof = max(r["end"] for r in rows26 if r.get("end"))
    nr = w.new_rates(rows26, asof); rate = lambda t: nr[t][2] if t in nr and nr[t][0] >= 5 else nr["ALL"][2]
    test = {}
    for g in REGIONS:
        for ct in ("MF", "NOO"):
            for yr in (2027, 2028):
                due = [r for r in cells[(f"{g} {ct}", "2026")] if r["maturity"] and r["maturity"].year == yr]
                t = [(r, w.debt_yield(r) / (rate(r["typ"]) * 365 / 360)) for r in due if w.debt_yield(r) is not None]
                tb = sum(r["bal"] for r, _ in t)
                test[f"{g} {ct} {yr}"] = dict(due_musd=M(due), tested_loans=len(w.groups([r for r, _ in t])) if t else 0, tested_musd=round(tb / 1e6, 1),
                                              fail_pct=round(100 * sum(r["bal"] for r, c in t if c < 1.25) / tb, 1) if tb else None)
    info["refi_test"] = test; info["new_rates_pct"] = {k: [v[0], round(100 * v[2], 2)] for k, v in nr.items()}; info["asof"] = asof
    with open(prefix + ".tsv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(table[0]), delimiter="\t", lineterminator="\n"); wr.writeheader(); wr.writerows(table)
    with open(prefix + "_filings.tsv", "w", newline="") as fh:
        wr = csv.writer(fh, delimiter="\t", lineterminator="\n"); wr.writerow("date trust cik accession form filed distribution_date period_end live_rows live_balance_musd".split())
        for y, d in D.items():
            for f in sorted(d["filings"], key=lambda f: f["name"]): wr.writerow([y, f["name"], f["cik"], f["accession"], f["form"], f["filed"], f["dist"], f["end"], f["live"], round(f["live_bal"] / 1e6, 1)])
    with open(prefix + "_loans.tsv", "w", newline="") as fh:
        cols = "name city state sub bal trust asset legal status paid workout mod ss s2 hidden inherit basis_geo".split()
        wr = csv.writer(fh, delimiter="\t", lineterminator="\n"); wr.writerow(["cell", "date"] + cols)
        for (c, y), rows in cells.items():
            for r in sorted(rows, key=lambda r: -r["bal"]):
                if r["s1"]: wr.writerow([c, y] + [" ".join(str(r[k]).split()) if r[k] is not None else "" for k in cols])
    json.dump(info, open(prefix + "_detail.json", "w"), indent=1, default=str)
    for r in table: print(*r.values(), sep="\t")


def selftest():
    geo = ({("NY", "new york"): "NYC", ("NY", "kings"): "NYC", ("VA", "fairfax"): "DC", ("MD", "prince georges"): "DC"},
           {"11201": (1, "36047", "kings"), "14604": (1, "36055", "monroe"), "33180": (1, "12086", "miami dade")})
    P = lambda s="", c="", z="", t="": dict(propertyState=s, propertyCounty=c, propertyZip=z, propertyCity=t)
    for p, want in ((P("NY", "Manhattan"), "NYC"), (P("NY", "KINGS COUNTY"), "NYC"), (P("NY", "Monroe"), "OTHER"), (P("NY", "", "11201"), "NYC"),
                    (P("NY", "NA", "14604"), "OTHER"), (P("NY", "", "", "Brooklyn"), "NYC"), (P("NY"), None), (P("VA", "Fairfax (City)"), "DC"),
                    (P("MD", "Prince George's"), "DC"), (P("DC"), "DC"), (P("NA", "", "33180"), "FL"), (P("CA", "New York"), "CA"), (P("OH", "Kings"), "OTHER")):
        assert place(p, geo)[0] == want, (p, place(p, geo), want)
    e = dt.date(2026, 10, 13)
    L = lambda **k: classify(dict(dict(status="0", paid=e, end=e, legal=dt.date(2030, 1, 1), workout=None, mod=None, ss_transfer=None, ss_return=None), **k))
    past = dt.date(2026, 9, 1)
    for r, s2, h in ((L(), 0, ""), (L(status="3"), 1, ""), (L(status="2"), 0, ""), (L(legal=past), 0, "matured"), (L(legal=past, status="2"), 1, ""),
                     (L(status="4"), 0, "matured"), (L(status="5"), 1, ""), (L(workout="2"), 1, ""), (L(workout="7", status="3"), 0, "reo"), (L(mod=past), 1, ""),
                     (L(mod=dt.date(2025, 10, 13)), 0, ""), (L(ss_transfer=past), 0, "ss"), (L(ss_transfer=past, ss_return=e), 0, ""), (L(ss_transfer=past, legal=past), 0, "matured")):
        assert bool(s2) == bool(r["s2"]) and r["hidden"] == h, r
    assert cell_type({"OF", "RT"}) == ("NOO", "other") and cell_type({"MF", "OF"})[0] == "MIXED" and cell_type({"98"})[0] == "OUT" and cell_type({""})[0] == "UNTYPED"
    print("selftest ok")


if __name__ == "__main__":
    {"selftest": selftest, "extract": extract, "report": report}[sys.argv[1]](*sys.argv[2:])
