#!/usr/bin/env python3
"""dtcc_cds_probe.py — read single-name CDS prints from the DTCC Public Price Dissemination
(SEC-regime) cumulative credit reports, $0, no login. Born 2026-09-26 (LIQUID, WQ-298 line 4 /
GATE-LIQ-069 leg 2 free-path check).

    python3 dtcc_cds_probe.py COREWEAVE 2026-09-23 2026-09-24 [...]

Source: https://pddata.dtcc.com/ppd/api/report/cumulative/sec/SEC_CUMULATIVE_CREDITS_YYYY_MM_DD.zip
(one file per business day, published ~20:15 ET; history reachable back to at least 2025-12-15).
Index CDS (CDX.NA.HY) is CFTC-regime: same path with cftc/CFTC_.

⚠️ PROBE, NOT A GRADED INSTRUMENT. HY names trade on a fixed coupon (CoreWeave 500bp) with an
UPFRONT (field 'Other payment amount', type UFRO); the par spread printed here is a FLAT-HAZARD
APPROXIMATION (r=4% flat, R=40%, quarterly premium, no accrual-on-default, upfront taken as
disseminated incl. any accrued) — NOT the ISDA Standard Model. Good to tens of bp, not to one.
Notional '5,000,000+' is a disseminated cap, parsed as 5,000,000. Trades are the name's NEWT rows after
corrections (CORR/MODI) and cancels (CANC/ERRO/EROR/TERM) from ALL files given are applied (2026-12-02); pass the
later days' files too, cancels have arrived 3 business days after the trade. Contracts under 0.125y print
SHORT-DATED, not a spread.

BATCH FILTER (2026-10-29, WQ-545): list/batch trades print MANY unrelated names in the same minute at
ONE identical upfront (10/22 13:38Z: 77 names incl. Occidental, Broadcom, Norfolk Southern, all
57,305.63 on 3,000,000). That is a common batch price, not a name's market level. A NEWT row whose
(minute, platform, notional, coupon, upfront) key is shared by >= BATCH_MIN distinct names that day is
labelled BATCH and EXCLUDED from levels by default (`--show-batch` prints it, still labelled).
`--selftest` checks the filter.
⚠️ UPFRONT DIRECTION IS NOT DISSEMINATED (KB-LIQ-150): the conversion assumes buyer-pays. Near the coupon it
can land on the wrong side (NextEra ~134bp converted vs 66bp disseminated, 10/23). Prefer disseminated spreads.
"""
import csv, io, math, sys, zipfile, urllib.request, datetime as dt

URL = "https://pddata.dtcc.com/ppd/api/report/cumulative/{r}/{R}_CUMULATIVE_CREDITS_{d}.zip"

def rpv01(s, T, r=0.04, R=0.4):
    h = s / (1 - R)
    return sum(0.25 * math.exp(-(r + h) * i / 4) for i in range(1, int(round(T * 4)) + 1))

def par_spread(upfront, coupon, T):
    s = coupon + upfront / 3.5
    for _ in range(60):
        s = coupon + upfront / rpv01(s, T)
    return s

def rows(day, regime="sec"):
    u = URL.format(r=regime, R=regime.upper(), d=day.replace("-", "_"))
    b = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-bot/1.0"}), timeout=90).read()
    z = zipfile.ZipFile(io.BytesIO(b))
    return list(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8", errors="replace")))

BATCH_MIN = 5

def batch_key(r):
    return ((r.get("Execution Timestamp") or "")[:16], r.get("Platform identifier", ""), r.get("Notional amount-Leg 1"),
            r.get("Fixed rate-Leg 1"), r.get("Other payment amount"))

def batch_keys(rs):
    """Keys shared by >= BATCH_MIN distinct names among NEWT upfront rows: a batch price, not a level."""
    names = {}
    for r in rs:
        if r["Action type"] == "NEWT" and r.get("Other payment amount"):
            names.setdefault(batch_key(r), set()).add((r["Underlying Asset Name"] or "").upper())
    return {k for k, v in names.items() if len(v) >= BATCH_MIN}

# 2026-12-02 (WQ-817 item 2, sweep C2/C3): cancels and corrections. The probe used to read NEWT rows only, day by
# day, so a cancelled or corrected print stayed a level. Every row of every file read is now one list; a correction
# (FIX) replaces its root trade and a cancel (KILL) removes it, matched by Original Dissemination Identifier across ALL
# rows (cancel rows often carry no name). The id->root map is built to a fixpoint first. Logic copied from
# crwv_cds_grade.crwv_rows (not imported: that file is a gate input and stays untouched).
KILL = ("CANC", "ERRO", "EROR", "TERM")
FIX = ("CORR", "MODI")
NAME_FIELDS = ("Underlying Asset Name", "UPI Underlier Name", "Underlier ID-Leg 1")

def matches(r, name):
    return name.upper() in "|".join((r.get(f) or "") for f in NAME_FIELDS).upper()

def live_trades(rs, name):
    """[(id, row)] for the name's trades after corrections and cancels, from all rows of all files read."""
    rs = sorted(rs, key=lambda x: (x.get("Event timestamp") or "", x.get("Dissemination Identifier") or ""))
    live = {x["Dissemination Identifier"]: dict(x, _first=x.get("_file")) for x in rs
            if matches(x, name) and x["Action type"] == "NEWT"}
    root = {i: i for i in live}
    fixes = [x for x in rs if x["Action type"] in FIX]
    grew = True
    while grew:
        grew = False
        for x in fixes:
            o, i = x.get("Original Dissemination Identifier"), x["Dissemination Identifier"]
            if o in root and i not in root:
                root[i] = root[o]; grew = True
    for x in fixes:
        r = root.get(x.get("Original Dissemination Identifier"))
        if r is not None:
            live[r] = dict(x, _corr=x["Action type"], _file=x.get("_file", live[r].get("_file")), _first=live[r].get("_first"))
    dead = {root[x["Original Dissemination Identifier"]] for x in rs
            if x["Action type"] in KILL and x.get("Original Dissemination Identifier") in root}
    return [(i, x) for i, x in live.items() if i not in dead], len(dead & set(live))

SHORT_T = 0.125   # under one quarterly premium period rpv01 has no term: not converted

def level(r):
    """The level text for one row. Never raises: a row that cannot be converted is labelled, the list goes on."""
    try:
        if r.get("Spread-Leg 1"):
            return f"spread {float(r['Spread-Leg 1'])*1e4:.0f}bp (disseminated)"
        if r.get("Other payment type") == "UFRO" and r.get("Other payment amount") and r.get("Fixed rate-Leg 1"):
            # batch read advisory 4: term is the REMAINING life from the later of the effective and execution dates
            start = max(dt.date.fromisoformat(r["Effective Date"]),
                        dt.date.fromisoformat((r.get("Execution Timestamp") or r["Effective Date"])[:10]))
            T = (dt.date.fromisoformat(r["Expiration Date"]) - start).days / 365.25
            if T <= 0:
                return "MATURED, not converted"
            if T < SHORT_T:
                return f"SHORT-DATED ({T:.3f}y), not converted"
            notl = float(r["Notional amount-Leg 1"].replace(",", "").replace("+", ""))
            up = float(r["Other payment amount"]) / notl; c = float(r["Fixed rate-Leg 1"])
            return f"cpn {c*1e4:.0f} upfront {up*100:.2f}pts ~par {par_spread(up, c, T)*1e4:.0f}bp (approx)"
        return "no level field"
    except Exception as e:
        return f"NOT CONVERTED ({type(e).__name__}: {e})"

def main(name, days, show_batch=False):
    rs, unavailable = [], []
    for day in days:
        try:
            part = rows(day)
        except Exception as e:
            print(f"{day} UNAVAILABLE ({e}): cancels or corrections it carries are NOT applied"); unavailable.append(day); continue
        for r in part:
            r["_file"] = day
        rs += part
        print(f"{day}: {len(part)} SEC credit rows")
    batch = batch_keys(rs)
    trades, killed = live_trades(rs, name)
    nb = sum(1 for _, r in trades if batch_key(r) in batch)
    print(f"'{name}': {len(trades)} live trades after corrections and cancels ({killed} cancelled); {nb} BATCH"
          f"{' (shown, labelled)' if show_batch else ' (excluded)'}; files read: {', '.join(d for d in days if d not in unavailable)}")
    for _, r in sorted(trades, key=lambda t: t[1].get("Execution Timestamp") or ""):
        is_batch = batch_key(r) in batch
        if is_batch and not show_batch:
            continue
        tag = ("BATCH, not a level | " if is_batch else "") + (f"{r['_corr']} | " if r.get("_corr") else "")
        print(f"  {(r.get('Execution Timestamp') or '')[:16]}Z exp {r.get('Expiration Date')} {r.get('Notional amount-Leg 1', ''):>11} | "
              f"{tag}{level(r)} | {r.get('Underlying Asset Name') or r.get('UPI Underlier Name')} | file {r.get('_first')}")

def selftest():
    def row(nm, ts, up, notl="3,000,000", plat="BILT"):
        return {"Underlying Asset Name": nm, "Action type": "NEWT", "Execution Timestamp": ts,
                "Platform identifier": plat, "Notional amount-Leg 1": notl, "Fixed rate-Leg 1": "0.01",
                "Other payment amount": up}
    lst = [row(f"NAME{i}", "2026-10-22T13:38:04Z", "57305.63") for i in range(5)]
    solo = [row("OCCIDENTAL", "2026-10-22T15:49:00Z", "62400"), row("VISTRA", "2026-10-22T15:49:30Z", "62400")]
    four = [row(f"FOUR{i}", "2026-10-22T14:00:00Z", "100") for i in range(4)]
    dup = [row("SAME", "2026-10-22T16:00:00Z", "5")] * 6
    b = batch_keys(lst + solo + four + dup)
    checks = [
        ("5 names, same minute+upfront -> BATCH", batch_key(lst[0]) in b),
        ("2 names sharing a price -> not batch", batch_key(solo[0]) not in b),
        ("4 names (< BATCH_MIN) -> not batch", batch_key(four[0]) not in b),
        ("one name repeated 6x -> not batch (distinct names counted)", batch_key(dup[0]) not in b),
    ]
    # WQ-817 item 2 (B1-B3): cancels, corrections, short-dated
    def tr(i, act, orig="", nm="ORACLE CORP", up="10000", ev="2026-11-06T15:00:00Z", f="2026-11-06", exp="2031-12-20"):
        return {"Dissemination Identifier": i, "Original Dissemination Identifier": orig, "Action type": act,
                "Underlying Asset Name": nm, "Event timestamp": ev, "Execution Timestamp": ev, "_file": f,
                "Other payment type": "UFRO", "Other payment amount": up, "Fixed rate-Leg 1": "0.01",
                "Notional amount-Leg 1": "5,000,000", "Effective Date": "2026-11-06", "Expiration Date": exp}
    lt = lambda rs: sorted(i for i, _ in live_trades(rs, "ORACLE")[0])
    corr = live_trades([tr("1", "NEWT"), tr("2", "CORR", "1", up="20000", ev="2026-11-06T16:00:00Z")], "ORACLE")[0]
    checks += [
        ("a name-less cancel kills a named trade", lt([tr("1", "NEWT"), tr("9", "CANC", "1", nm="")]) == []),
        ("a correction replaces its trade", len(corr) == 1 and corr[0][1]["Other payment amount"] == "20000"),
        ("a cancel in a later file kills an earlier trade",
         lt([tr("1", "NEWT"), tr("9", "CANC", "1", nm="", ev="2026-11-09T14:00:00Z", f="2026-11-09")]) == []),
        ("a cancel naming the correction kills the root, any timestamp order",
         lt([tr("1", "NEWT"), tr("2", "CORR", "1", ev="2026-11-06T16:00:00Z"), tr("9", "CANC", "2", nm="", ev="2026-11-06T15:30:00Z")]) == []),
        ("an untouched trade survives", lt([tr("1", "NEWT"), tr("3", "NEWT")]) == ["1", "3"]),
        ("T < 0.125 prints SHORT-DATED, not a number", level(tr("1", "NEWT", exp="2026-12-20")).startswith("SHORT-DATED")),
        ("a matured contract prints MATURED", level(tr("1", "NEWT", exp="2026-11-01")).startswith("MATURED")),
        ("read adv 4: back-dated effective date, 2 weeks left from execution -> SHORT-DATED",
         level(dict(tr("1", "NEWT", exp="2026-11-20"), **{"Effective Date": "2026-01-01"})).startswith("SHORT-DATED")),
        ("a bad row is labelled, never raises", level(dict(tr("1", "NEWT"), **{"Notional amount-Leg 1": "x"})).startswith("NOT CONVERTED")),
    ]
    for t, ok in checks:
        print(f"  {'✓' if ok else '✗'} {t}")
    bad = sum(not ok for _, ok in checks)
    print(f"SELFTEST: {'PASS' if not bad else f'FAIL ({bad})'}")
    return 1 if bad else 0

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    show = "--show-batch" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--show-batch"]
    if len(args) < 2:
        print(__doc__); sys.exit(2)
    main(args[0], args[1:], show_batch=show)
