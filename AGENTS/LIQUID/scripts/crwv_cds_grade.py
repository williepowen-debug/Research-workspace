#!/usr/bin/env python3
"""crwv_cds_grade.py — GATE-LIQ-069 leg 2 grading input: CoreWeave single-name CDS prints from the
DTCC Public Price Dissemination SEC-regime cumulative credit files ($0, no login), converted from
upfront on the 500bp fixed coupon to a CONVENTIONAL SPREAD. Born 2026-09-26 (LIQUID, first leg-2 grade).

    python3 crwv_cds_grade.py CACHE_DIR YYYY-MM-DD [YYYY-MM-DD ...]
    (downloads any missing daily ZIP into CACHE_DIR; reads ALL the files as one set; prints every live
    CoreWeave print grouped by EXECUTION date; every date PROVISIONAL, no FINAL label (dropped 11/30))
    python3 crwv_cds_grade.py --selftest
    2026-11-29 repair (KB-LIQ-168): rows matched by name OR RED 239FAV* OR ISIN US21873S*; cancels and
    corrections applied across every file read. Give the trade date AND the following daily files (weekend
    files included) so late cancels are seen. IMPLEMENTED + TESTED 11/29; independent read owed (gate input).
    2026-11-30 (second independent read, DEFECT): the FINAL label is DROPPED; each print shows its first file.
    Earlier 11/30 repair (PROME independent read 11/30): finality counts business days (SIFMA holidays excluded),
    needs every calendar file in the span read, and a cancel naming a correction is order-proof. IMPLEMENTED +
    TESTED 11/30; NOT independently verified.

WARNING: NOT the ISDA CDS Standard Model. It approximates it: flat hazard; FLAT discount rate r
(default 4%; the ISDA model uses the USD SOFR swap curve); R = 40% (the conventional-spread
convention); quarterly ACT/360 premium accruing from the previous IMM coupon date; step-in T+1;
accrual-on-default at mid-period; weekly protection-leg integration. Conventional spread = the par
spread on the flat-hazard curve that reprices the clean upfront.
'Other payment amount' (type UFRO) is read as the CLEAN upfront; the 'dirty' column treats it as
cash net of accrued premium and is the clean/dirty half of the error band.
Band measured 2026-09-26: r 3.5-4.5% moves the 9/23-24 prints about +/-5bp; clean-vs-dirty is
+1-2bp there (accrual only since 9/21), +6bp at 7/06, +42bp at 12/17.
MEASURED 2026-09-28 (L510, analysis/2026-09-28_L510-isda-benchmark.md) against QuantLib IsdaCdsEngine:
model conventions agree <=0.4bp on identical curves; vs ISDA on a Treasury-proxy curve this script is
LOW 7-8bp at 9/23-24, ~0 at 7/06, HIGH 4bp at 12/17 (discount curve only). The UFRO field is the CASH
amount NET OF ACCRUED (majority convention, measured) -> the 'dirty' column is the right reading.
The field is UNSIGNED: a print with |upfront| < ~1.5pt (spread within ~35bp of the coupon) has an
unknowable sign and must not be graded alone; this script always assumes the buyer pays.
Rows: NEWT, replaced by any CORR/MODI naming it, dropped if CANC/ERRO/EROR/TERM names it (searched across
ALL rows by ID, since cancel rows often carry no name; the name is matched in both name fields; fixed 2026-11-25).
Flags: CAPPED (notional '5,000,000+' — upfront scaled to the capped notional; spreads agree with
uncapped neighbours), NONSTD (non-standardized term indicator), PKG (package), NONIMM (maturity not
on the 20th). Named grading quotes should be unflagged.
"""
import csv, io, math, os, sys, zipfile, subprocess, datetime as dt
D = dt.date
URL = "https://pddata.dtcc.com/ppd/api/report/cumulative/sec/SEC_CUMULATIVE_CREDITS_{d}.zip"


def imm_prev(d):
    c = []
    for y in (d.year - 1, d.year):
        for m in (3, 6, 9, 12):
            x = D(y, m, 20)
            while x.weekday() >= 5:
                x += dt.timedelta(1)
            c.append(x)
    return max(x for x in c if x <= d)


def schedule(acc_start, mat):
    ps, s = [], acc_start
    y = s.year
    nxt = [(y, mm) for mm in (3, 6, 9, 12) if D(y, mm, 20) > s] + [(y + 1, 3)]
    y, m = nxt[0]
    while True:
        e = D(y, m, 20)
        ea = e
        while ea.weekday() >= 5:
            ea += dt.timedelta(1)
        if e >= mat:
            ps.append((s, mat + dt.timedelta(1), mat))
            break
        ps.append((s, ea, ea))
        s = ea
        m += 3
        if m > 12:
            m -= 12
            y += 1
    return ps


def legs(h, c, trade, mat, r, R=0.4):
    step = trade + dt.timedelta(1)
    acc0 = imm_prev(trade)
    t = lambda d: (d - trade).days / 365.0
    df = lambda d: math.exp(-r * t(d))
    sv = lambda d: math.exp(-h * max(0, (d - step).days) / 365.0)
    rpv = 0.0
    for (s, e, pay) in schedule(acc0, mat):
        rpv += (e - s).days / 360.0 * df(pay) * sv(min(pay, mat))
        a = max(s, step)
        if e > a:
            end = min(e, mat)
            mid = a + (end - a) / 2
            rpv += (sv(a) - sv(end)) * ((mid - s).days / 360.0) * df(mid)
    prot, d = 0.0, step
    while d < mat:
        n = min(d + dt.timedelta(7), mat)
        prot += (1 - R) * (sv(d) - sv(n)) * df(d + (n - d) / 2)
        d = n
    accrued_frac = (trade + dt.timedelta(1) - acc0).days / 360.0
    return prot, rpv, accrued_frac


def conv_spread(U, c, trade, mat, r=0.04, dirty=False):
    lo, hi = 1e-5, 3.0
    for _ in range(80):
        h = (lo + hi) / 2
        p, rp, af = legs(h, c, trade, mat, r)
        clean = U + c * af if dirty else U
        if p - c * (rp - af) > clean:
            hi = h
        else:
            lo = h
    p, rp, af = legs(h, c, trade, mat, r)
    return p / (rp - af)


def load(cache, day):
    f = os.path.join(cache, f"sec_{day.replace('-', '_')}.zip")
    if not (os.path.exists(f) and os.path.getsize(f) > 1000):
        subprocess.run(["curl", "-s", "-A", "research-bot/1.0", "-o", f, URL.format(d=day.replace("-", "_"))], check=False)
    z = zipfile.ZipFile(f)
    return list(csv.DictReader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8", errors="replace")))


MARKS = ("COREWEAVE", "239FAV", "US21873S")   # name, RED entity code, ISIN issuer prefix (KB-LIQ-168)
KILL = ("CANC", "ERRO", "EROR", "TERM")
FIX = ("CORR", "MODI")


def is_crwv(x):
    s = "|".join([x.get("Underlying Asset Name") or "", x.get("UPI Underlier Name") or "",
                  x.get("Underlier ID-Leg 1") or ""]).upper()
    return any(m in s for m in MARKS)


def crwv_rows(rs):
    # 2026-11-25: name in EITHER field; cancels searched across ALL rows by ID (90 of 114 cancel rows on 11/25
    # had no name). 2026-11-29 (KB-LIQ-168): also match by RED 239FAV* and ISIN US21873S*, and pass the rows of
    # EVERY file read as one list, so a cancel or correction in a later day's file reaches the trade it names.
    # A correction id maps back to its root trade, so a cancel naming the correction kills the root.
    # 2026-11-30 repair (PROME independent read, finding 3): the id->root map is built to a fixpoint BEFORE any
    # cancel is applied, so a cancel whose timestamp sorts before the correction it names still kills the root.
    rs = sorted(rs, key=lambda x: (x.get("Event timestamp") or "", x["Dissemination Identifier"]))
    live = {x["Dissemination Identifier"]: dict(x, _first=x.get("_file")) for x in rs if is_crwv(x) and x["Action type"] == "NEWT"}
    root = {i: i for i in live}
    fixes = [x for x in rs if x["Action type"] in FIX]
    grew = True
    while grew:                                   # chains of corrections, in any timestamp order
        grew = False
        for x in fixes:
            o, i = x["Original Dissemination Identifier"], x["Dissemination Identifier"]
            if o in root and i not in root:
                root[i] = root[o]
                grew = True
    for x in fixes:                               # latest correction (event time, then id) replaces the trade
        r = root.get(x["Original Dissemination Identifier"])
        if r is not None:
            live[r] = dict(x, _corr=x["Action type"], _file=x.get("_file", live[r].get("_file")),
                           _first=live[r].get("_first"))
    dead = {root[x["Original Dissemination Identifier"]] for x in rs
            if x["Action type"] in KILL and x["Original Dissemination Identifier"] in root}
    return [(i, x) for i, x in live.items() if i not in dead]


# 2026-11-30 (PROME independent read of e62562b91e: DEFECT, 3 blocking): the FINAL label is DROPPED. The cached
# files show cancels arriving three business days after the trade, a print can first publish days after its
# execution date, and the trade date's own file can be missing; no file count settles finality. Every date prints
# PROVISIONAL with the last file read; every print shows the file it first appeared in and the file of its
# latest version. Finality, if ever needed, is a hand statement of which files were read.
LATE_NOTE = "cancels have arrived 3 business days after the trade in these files; no date is labelled final"


def main(cache, days):
    os.makedirs(cache, exist_ok=True)
    rs, read, unavailable = [], [], []
    for day in days:
        try:
            part = load(cache, day)
        except Exception as e:
            print(f"{day} UNAVAILABLE ({e}): cancels or corrections it carries are NOT applied")
            unavailable.append(day)
            continue
        for x in part:
            x["_file"] = day
        rs += part
        read.append(day)
        last_ev = max((x.get("Event timestamp") or "" for x in part), default="")
        if D.fromisoformat(day).weekday() < 5 and (not part or last_ev < f"{day}T21:00"):
            print(f"  WARN {day}: weekday file with {len(part)} rows, latest event {last_ev or 'none'} "
                  f"(empty, partial or stale copy? a cached file over 1,000 bytes is never re-fetched)")
        print(f"file {day}: {len(part)} SEC credit rows")
    out = crwv_rows(rs)
    print(f"{len(read)} files read as one set; {len(out)} live CoreWeave prints (cancels/corrections applied "
          f"across all files; grouped by EXECUTION date)")
    by_day = {}
    for i, x in out:
        ex = (x.get("Execution Timestamp") or "")[:10]
        try:
            D.fromisoformat(ex)
        except ValueError:
            ex = "no-execution-date"
        by_day.setdefault(ex, []).append((i, x))
    for day in sorted(set(read) | set(by_day) | set(unavailable)):
        prints = by_day.get(day, [])
        tag = f"  PROVISIONAL (last file read {max(read) if read else 'none'}; {LATE_NOTE})"
        scope = ("" if day in read else "  (trade date's own file requested but UNAVAILABLE: prints from it are missing)"
                 if day in unavailable else "  (trade date outside the files requested; reported late)")
        print(f"{day} executed: {len(prints)} live CoreWeave prints{tag}{scope}")
        for i, x in sorted(prints, key=lambda p: p[1]["Execution Timestamp"]):
            n = x["Notional amount-Leg 1"]
            flags = []
            if "+" in n: flags.append("CAPPED")
            if x["Non-standardized term indicator"] != "FALSE": flags.append("NONSTD")
            if x["Package indicator"] not in ("FALSE", "false", ""): flags.append("PKG")
            try:
                mat = D.fromisoformat(x["Expiration Date"])
            except ValueError:
                print(f"  {x['Execution Timestamp'][:16]}Z id {i} — no readable maturity, skipped")
                continue
            if mat.day != 20: flags.append("NONIMM")
            if day == "no-execution-date":
                print(f"  id {i} — no readable execution date, not converted {flags}")
                continue
            trade = D.fromisoformat(day)
            try:
                notl = float(n.replace(",", "").replace("+", ""))
                c = float(x["Fixed rate-Leg 1"])
                U = float(x["Other payment amount"]) / notl
                assert x["Other payment type"] == "UFRO"
            except Exception:
                print(f"  {x['Execution Timestamp'][:16]}Z id {i} mat {mat} — no upfront/coupon, skipped {flags}")
                continue
            s = conv_spread(U, c, trade, mat) * 1e4
            sd = conv_spread(U, c, trade, mat, dirty=True) * 1e4
            print(f"  {x['Execution Timestamp'][:16]}Z id {i} mat {mat} {n:>11} cpn {c*1e4:.0f} "
                  f"upfront {U*100:6.2f}pt -> {s:5.0f}bp (dirty {sd:5.0f}) {','.join(flags)} {x.get('_corr','')}"
                  f" [first file {x.get('_first','?')}; latest version file {x.get('_file','?')}]")


def tempfile_dir():
    import tempfile
    return tempfile.TemporaryDirectory()


def selftest():
    """Synthetic rows for the KB-LIQ-168 repair. Each case names its category."""
    def row(act, i, o="", name="", upi="", und="", ev="2026-11-24T15:00:00Z", ex="2026-11-24T15:00:00Z", f="2026-11-24"):
        return {"Action type": act, "Dissemination Identifier": i, "Original Dissemination Identifier": o,
                "Underlying Asset Name": name, "UPI Underlier Name": upi, "Underlier ID-Leg 1": und,
                "Event timestamp": ev, "Execution Timestamp": ex, "_file": f}
    ok = True
    def check(label, cond):
        nonlocal ok
        ok &= bool(cond)
        print(f"  {'PASS' if cond else 'FAIL'} {label}")
    rs = [
        row("NEWT", "A", name="COREWEAVE;INC."),                                   # ordinary: name
        row("NEWT", "B", name="US21873SAC26", und="US21873SAC26"),                  # ISIN only
        row("NEWT", "C", name="239FAVAA8", und="239FAVAA8"),                        # RED only
        row("NEWT", "D", name="CoreWeave;Inc.", und="239FAV"),                      # killed in a LATER file, no name
        row("EROR", "D-x", o="D", ev="2026-11-27T14:00:00Z", f="2026-11-27"),
        row("NEWT", "E", name="CoreWeave;Inc."),                                    # corrected, then the CORR id cancelled
        row("CORR", "E-c", o="E", name="CoreWeave;Inc.", ev="2026-11-24T16:00:00Z"),
        row("CANC", "E-x", o="E-c", ev="2026-11-25T10:00:00Z", f="2026-11-25"),
        row("NEWT", "F", name="CoreWeave;Inc."),                                    # corrected only: stays, carries CORR
        row("CORR", "F-c", o="F", ev="2026-11-24T17:00:00Z"),
        row("NEWT", "G", name="CORE SCIENTIFIC", und="21873Q"),                     # wrong owner: similar code, not CRWV
        row("NEWT", "H", name="US21873SAC26", ex="2026-11-24T21:07:00Z", ev="2026-11-27T14:31:00Z", f="2026-11-27"),  # late re-report
        row("EROR", "Z", o="NOT-CRWV"),                                             # unrelated cancel
    ]
    live = dict(crwv_rows(rs))
    check("ordinary: name-matched trade is live", "A" in live)
    check("ISIN-only row (US21873S*) matched", "B" in live)
    check("RED-only row (239FAV*) matched", "C" in live)
    check("cancel with no name, in a later file, kills the trade", "D" not in live)
    check("overlap: cancel naming the CORRECTION id kills the root trade", "E" not in live)
    check("correction replaces the trade and is tagged", live.get("F", {}).get("_corr") == "CORR")
    check("wrong owner: Core Scientific with a 21873Q code is not matched", "G" not in live)
    check("late re-report keeps its execution date 11/24", live.get("H", {}).get("Execution Timestamp", "")[:10] == "2026-11-24")
    # 2026-11-30: the old "order-proof" check proved nothing (the function sorts first). This one breaks if the
    # id->root map is built in timestamp order: the cancel sorts BEFORE the correction it names.
    rs2 = [row("NEWT", "K", name="CoreWeave;Inc.", ev="2026-11-24T15:00:00Z"),
           row("CANC", "K-x", o="K-c", ev="2026-11-24T15:30:00Z"),
           row("CORR", "K-c", o="K", ev="2026-11-24T16:00:00Z")]
    check("overlap: cancel timestamped before the correction it names still kills the root", "K" not in dict(crwv_rows(rs2)))
    rs3 = [row("NEWT", "L", name="CoreWeave;Inc."),
           row("CORR", "L-c2", o="L-c1", ev="2026-11-24T18:00:00Z"),
           row("CORR", "L-c1", o="L", ev="2026-11-24T17:00:00Z")]
    check("chain: a correction of a correction maps to the root and the later one wins",
          dict(crwv_rows(rs3)).get("L", {}).get("Dissemination Identifier") == "L-c2")
    lv = dict(crwv_rows(rs))
    check("provenance: a late re-report shows its first file (11/27), not the execution date", lv.get("H", {}).get("_first") == "2026-11-27")
    check("provenance: a corrected trade keeps the NEWT's first file", lv.get("F", {}).get("_first") == "2026-11-24")
    import contextlib
    buf = io.StringIO()
    cols = ["Action type", "Dissemination Identifier", "Original Dissemination Identifier", "Underlying Asset Name",
            "UPI Underlier Name", "Underlier ID-Leg 1", "Event timestamp", "Execution Timestamp", "Notional amount-Leg 1",
            "Non-standardized term indicator", "Package indicator", "Expiration Date", "Fixed rate-Leg 1",
            "Other payment amount", "Other payment type"]
    fx = {"2026-11-24": ["NEWT", "P1", "", "CoreWeave;Inc.", "", "", "2026-11-24T21:07:00Z", "2026-11-24T21:07:00Z",
                         "2,000,000", "FALSE", "FALSE", "2031-12-20", "0.05", "467000", "UFRO"],
          "2026-11-25": ["NEWT", "Q1", "", "COREWEAVE;INC.", "", "", "2026-11-25T15:00:00Z", "2026-11-25T15:00:00Z",
                         "1,000,000", "FALSE", "FALSE", "2031-12-20", "0.05", "230000", "UFRO"]}
    days = ["2026-11-24", "2026-11-25"] + [f"2026-11-{d}" for d in (26, 27, 28, 29, 30)] + ["2026-12-01", "2026-12-02"]
    with tempfile_dir() as td:
        for day in days:                          # a fixture file for EVERY day read: no network in the selftest
            sio = io.StringIO()
            w = csv.writer(sio); w.writerow(cols)
            if day in fx: w.writerow(fx[day])
            with zipfile.ZipFile(os.path.join(td, f"sec_{day.replace('-', '_')}.zip"), "w") as z:
                z.writestr("x.csv", sio.getvalue() + " " * 1200)
        with contextlib.redirect_stdout(buf):
            main(td, days)
    out = buf.getvalue()
    check("label: with a week of later files read, no line says FINAL and the prints are PROVISIONAL",
          "FINAL" not in out and out.count("PROVISIONAL") >= 2 and "id P1" in out and "first file 2026-11-24" in out)
    check("missing information: an empty weekday file is WARNed (11/30 fixture has 0 rows)", "WARN 2026-11-30" in out)
    buf2 = io.StringIO()
    with tempfile_dir() as td:                    # the trade date's own file unreadable (reader's M2)
        for day in days:
            sio = io.StringIO(); w = csv.writer(sio); w.writerow(cols)
            if day in fx: w.writerow(fx[day])
            path = os.path.join(td, f"sec_{day.replace('-', '_')}.zip")
            if day == "2026-11-24":
                open(path, "wb").write(b"<html>not a zip</html>" * 100)
                continue
            with zipfile.ZipFile(path, "w") as z:
                z.writestr("x.csv", sio.getvalue() + " " * 1200)
        with contextlib.redirect_stdout(buf2):
            main(td, days)
    check("missing information: an unreadable trade-date file is named UNAVAILABLE, not 'outside the files requested'",
          "2026-11-24 executed: 0 live CoreWeave prints" in buf2.getvalue()
          and "requested but UNAVAILABLE" in buf2.getvalue() and "outside the files requested" not in buf2.getvalue())
    import tempfile
    with tempfile.TemporaryDirectory() as td:          # no network: a cached non-zip file of >1000 bytes
        with open(os.path.join(td, "sec_1999_01_01.zip"), "wb") as fh:
            fh.write(b"<html>not a zip</html>" * 100)
        try:
            load(td, "1999-01-01")
            check("missing information: an unreadable file raises (main prints UNAVAILABLE)", False)
        except Exception:
            check("missing information: an unreadable file raises (main prints UNAVAILABLE)", True)
    print("SELFTEST", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(selftest())
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    main(sys.argv[1], sys.argv[2:])
