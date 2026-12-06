#!/usr/bin/env python3
"""
LIQUID — GATE-LIQ-069 (AI-HY cohort re-arm) leg instrumentation.

Registry letter: "ANY ONE of 5 legs: BB>220-while-CCC-flat · CoreWeave 5Y CDS re-widen
>100bp · AI-infra HY new-issue concessions widening · cohort equity (CRWV,IREN,APLD,NBIS)
-15%/session w/ credit underperforming · ORCL fallen-angel ladder."

This tool grades L1 and L4. L2 is graded by `scripts/crwv_cds_grade.py` (DTCC PPD converted
quotes; FIRED 2026-09-26). L3 is NO_INSTRUMENT. L5 is ratings, SECONDARY-SOURCED: its primary
re-verification was re-registered NO_INSTRUMENT by DOCKET L345 on 2026-09-29.

L1/L4 sub-thresholds are ADOPTED LETTER (WQ-114, Will-ruled 2026-09-01, prospective from 9/1):
"CCC flat" = |5-session CCC OAS change| <= 15bp · "credit underperforming" = HY OAS >= +5bp on
the session. (Until 2026-09-29 this file still called them "PROPOSED, not adopted": CATO 9/29.)

⛔ SESSION SELECTION, 2026-09-29 (CATO 9/29 counterexample, runs/2026-09-29_0853_liquid-gate069-probe.py):
the previous version took BOTH the L4 equity session and the HY session change from the dates
COMMON to BB, CCC and HY. One missing CCC observation (a series L4 never reads) therefore dropped
a date from the intersection and silently stretched the "session" across TWO days: two -10% / +3bp
days became one -19% / +6bp "session" and L4 printed FIRED. Each leg now reads ITS OWN series:
L4's session is fixed by the NYSE CALENDAR (prev_session): HY and every stock must have observations on
exactly that session and the one before it, or the leg fails CLOSED. (Round 2, CATO 9/29: "own previous bar"
still stretched when HY and all four names omitted the same day.)
Run `--selftest` (offline) before trusting a change here.

--since REPAIR 2026-12-02 (independent reads 1 [11/27] and 2 [11/30], both STILL UNRESOLVED on 60a6b6b83c):
sessions now come from the NYSE + bond-market calendar, every row carries a verdict (never None or a dash),
sessions outside the fetched window or after the newest cell are named, --since is validated, an empty or
failed window is said in words, and the block reads FIRST-PUBLISHED cells. Acceptance A1 to A8:
research/2026-12-02_gate069-since-repair/ACCEPTANCE.md. IMPLEMENTED + TESTED; read 3 of 3 owed (PROME).
The default run (no --since) is byte-identical to 60a6b6b83c on stubbed data.
"""
import sys, argparse
from decimal import Decimal

CCC_FLAT_BP = 15      # WQ-114 letter: |CCC 5-session change| <= 15bp == "flat"
CRED_UNDER_BP = 5     # WQ-114 letter: HY OAS widened >= 5bp on the session == "credit underperforming"
BB_LINE = 220
EQ_LINE = -15.0
TICK = ["CRWV", "IREN", "APLD", "NBIS"]

# NYSE full-day closures (the L4 SESSION calendar; CATO 9/29 round 2). The previous session is fixed by
# THIS calendar, never by what the data happens to contain: if HY and all four names omit the same day,
# matching their dates would still stretch the "session" across two days. Outside the covered range
# the leg is UNGRADEABLE — extend the list before 2027-12-31.
NYSE_CLOSED = {
    "2025-01-01", "2025-01-09", "2025-01-20", "2025-02-17", "2025-04-18", "2025-05-26", "2025-06-19",
    "2025-07-04", "2025-09-01", "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-04-03", "2026-05-25", "2026-06-19", "2026-07-03",
    "2026-09-07", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05",
    "2027-09-06", "2027-11-25", "2027-12-24"}
CAL_FIRST, CAL_LAST = "2025-01-02", "2027-12-31"

# US BOND-MARKET full closes (SIFMA calendar) — D:L342, LIQUID 2026-11-10. ICE does not price its
# indices on these days, yet FRED prints a row for most of them that REPEATS the prior value
# (first-published, verified 11/10: 21 of 28 such days 2023-11 to 2026-10 carry exactly; e.g. Veterans
# Day 11/11/2025 3.02=3.02, Columbus Day 10/12/2026 3.11=3.11, Thanksgiving 11/27/2025 3.00=3.00).
# FRED also prints month-end WEEKEND rows (e.g. Sun 2025-11-30). Neither is a session. Every registered
# HY count letter already says so (GATE-HY-REKILL: weekends/holidays are non-publication days that do
# not break consecutiveness; WQ-444: non-session rows bridge) — this list makes the readers obey it.
# NOT the NYSE list: Columbus and Veterans Day are bond-closed with NYSE open; early-close days
# (Good Friday 2026-04-03, 2025-01-09) are priced and stay sessions. Extend before 2027-12-31.
BOND_CLOSED = {
    "2023-11-23", "2023-12-25",
    "2024-01-01", "2024-01-15", "2024-02-19", "2024-03-29", "2024-05-27", "2024-06-19", "2024-07-04",
    "2024-09-02", "2024-10-14", "2024-11-11", "2024-11-28", "2024-12-25",
    "2025-01-01", "2025-01-20", "2025-02-17", "2025-04-18", "2025-05-26", "2025-06-19", "2025-07-04",
    "2025-09-01", "2025-10-13", "2025-11-11", "2025-11-27", "2025-12-25",
    "2026-01-01", "2026-01-19", "2026-02-16", "2026-05-25", "2026-06-19", "2026-07-03", "2026-09-07",
    "2026-10-12", "2026-11-11", "2026-11-26", "2026-12-25",
    "2027-01-01", "2027-01-18", "2027-02-15", "2027-03-26", "2027-05-31", "2027-06-18", "2027-07-05",
    "2027-09-06", "2027-10-11", "2027-11-11", "2027-11-25", "2027-12-24"}
BOND_CAL_LAST = "2027-12-31"


def hy_session(d):
    """True if FRED ICE row date `d` is a bond-market session (weekday, not a SIFMA full close).
    A row on any other day is a carry or a month-end weekend valuation: never a counted observation."""
    from datetime import date as _d
    return _d.fromisoformat(d).weekday() < 5 and d not in BOND_CLOSED


def drop_nonsession(series):
    """{date: value} -> the same without non-session rows (see BOND_CLOSED)."""
    return {d: v for d, v in series.items() if hy_session(d)}


def is_session(d):
    from datetime import date as _d
    x = _d.fromisoformat(d)
    return x.weekday() < 5 and d not in NYSE_CLOSED


def prev_session(d):
    """Previous NYSE trading day before d, or None outside the covered calendar."""
    from datetime import date as _d, timedelta as _td
    if not (CAL_FIRST <= d <= CAL_LAST):
        return None
    x = _d.fromisoformat(d) - _td(days=1)
    while not is_session(x.isoformat()):
        x -= _td(days=1)
    return x.isoformat() if x.isoformat() >= CAL_FIRST else None


def grade_l1(bb, ccc):
    """PURE. bb/ccc = {date: bp}. L1 = BB > 220 while CCC flat, on ONE observation date.
    CCC's 5-session change is taken on CCC's OWN published observations."""
    if not bb or not ccc:
        return {"state": "INSTRUMENT-FAULT", "why": "BB or CCC series empty"}
    lb, lc = max(bb), max(ccc)
    if lb != lc:
        return {"state": "INSTRUMENT-FAULT", "why": f"latest BB {lb} != latest CCC {lc}; not one observation"}
    cd = sorted(ccc)
    if len(cd) < 6:
        return {"state": "INSTRUMENT-FAULT", "why": "fewer than 6 CCC observations"}
    chg = ccc[cd[-1]] - ccc[cd[-6]]
    bb_hit, flat = bb[lb] > BB_LINE, abs(chg) <= CCC_FLAT_BP
    return {"state": "FIRED" if (bb_hit and flat) else "NOT FIRED", "obs": lb, "bb": bb[lb],
            "ccc": ccc[lc], "ccc_chg": chg, "ccc_from": cd[-6], "bb_hit": bb_hit, "flat": flat}


def vendor_close(v):
    """Vendor float storage -> the vendor's decimal close. Removes storage noise ONLY.
    Four decimals, never two: half-cent closes are real (6 of 184 on 2026-11-04), and two
    decimals moves them both ways by storage accident (DAEDALUS read, 2026-11-04). Float32
    storage error is under 0.00005 below $1,024, so cents and half-cents survive exactly."""
    return round(float(v), 4)


def vendor_closes(series):
    """The CLI's one read path from a vendor Close column to {date: close}."""
    return {d: vendor_close(v) for d, v in series.dropna().items()}


def grade_l4(hy, eq):
    """PURE. hy = {date: bp}; eq = {ticker: {date: raw close}}. L4 = ANY ONE cohort name <= -15% on
    the session AND HY OAS >= +5bp on the SAME session. The session is HY's latest published obs
    and its OWN previous obs; every stock must have bars on exactly those two dates as ITS latest
    bar at-or-before the session and ITS previous bar. Any HY mismatch => INSTRUMENT-FAULT, never a grade.
    A cohort name without both bars (WQ-834 A, Will 2026-12-05, prospective): a fire on an observed name
    stands; a missing name can only turn NOT FIRED into UNGRADEABLE (token INSTRUMENT-FAULT)."""
    hd = sorted(hy)
    if not hd:
        return {"state": "INSTRUMENT-FAULT", "faults": ["no HY observations"], "rows": []}
    last = hd[-1]
    hprev = prev_session(last)
    base = {"state": "INSTRUMENT-FAULT", "rows": [], "last": last, "hprev": hprev}
    if not is_session(last) or hprev is None:
        return {**base, "faults": [f"{last} is not a covered NYSE session (calendar {CAL_FIRST}..{CAL_LAST})"]}
    if not hy_session(last):   # D:L342: a carried FRED row is not an HY observation
        return {**base, "faults": [f"{last} is a bond-market closure: the HY row is a carry, not a session"]}
    if hprev in BOND_CLOSED:   # D:L342: NYSE traded, ICE did not price — the HY change would span two sessions
        return {**base, "faults": [f"bond market closed on {hprev} (NYSE session): HY has no observation for it, "
                                   f"so a {last} HY change would span two equity sessions"]}
    if hprev not in hy:
        return {**base, "faults": [f"HY obs missing for the required previous session {hprev}"]}
    hy_chg = hy[last] - hy[hprev]
    faults, rows, worst, equity_hit = [], [], None, False
    for t in TICK:
        c = eq.get(t)
        if not c:
            faults.append(f"{t} no series"); continue
        miss = [d for d in (hprev, last) if d not in c]
        if miss:
            faults.append(f"{t} bar missing for {', '.join(miss)}"); continue
        ep = hprev
        chg = (c[last] / c[ep] - 1) * 100
        # Compare the decimal price ratio by cross multiplication: binary division
        # misses e.g. 2.40 -> 2.04 exactly -15%. Closes arrive via vendor_closes().
        equity_hit |= (Decimal(str(c[last])) * 100 <=
                       Decimal(str(c[ep])) * (100 + Decimal(str(EQ_LINE))))
        rows.append((t, c[last], chg, ep))
        if worst is None or chg < worst[1]:
            worst = (t, chg)
    newer = sorted({d for c in eq.values() if c for d in c if d > last})
    out = {"last": last, "hprev": hprev, "hy_chg": hy_chg, "rows": rows, "faults": faults,
           "worst": worst, "newer": newer, "cr": hy_chg >= CRED_UNDER_BP,
           "eq_hit": equity_hit}
    if equity_hit and out["cr"]:
        out["state"] = "FIRED"          # WQ-834 A: a fire on an OBSERVED name stands, even if another name is missing
    elif faults:
        out["state"] = "INSTRUMENT-FAULT"   # a missing name turns NOT FIRED into UNGRADEABLE, never the reverse
    else:
        out["state"] = "NOT FIRED"
    return out


def last_completed_session(today):
    """Latest NYSE session strictly before `today` (a session in progress is not complete)."""
    from datetime import date as _d, timedelta as _td
    x = _d.fromisoformat(today) - _td(days=1)
    while not is_session(x.isoformat()):
        x -= _td(days=1)
    return x.isoformat()


def _fault(state, why):
    return {"state": state, "faults": [why], "why": why}


def grade_since(bb, ccc, hy, eq, since, end=None, faulted=()):
    """PURE. KB-LIQ-164 fix (2026-11-27), repaired 2026-12-02 after independent reads 1 and 2.
    Lists EVERY calendar session after `since` (an NYSE session OR a bond-market session) up to
    E = the latest of every fetched date and `end`, whichever series carry data (A1). Each session is
    graded on the series as they stood at that date (every series truncated to dates <= d). Every row
    carries an L1 and an L4 verdict, never None (A2): INSTRUMENT-FAULT for a missing cell or a window the
    fetch did not reach (A3), UNGRADEABLE for a closure, UNGRADEABLE-PENDING-PUBLICATION for a date after
    the newest published cell. `faulted` = series names whose pull failed ("HY", "BB", "CCC", "EQ"):
    their legs fault on every row (A5). Returns [(d, g1, g4)] oldest first."""
    from datetime import date as _d, timedelta as _td
    cut = lambda s, d: {k: v for k, v in s.items() if k <= d}
    alld = set(hy) | set(bb) | set(ccc) | {d for c in eq.values() if c for d in c}
    if end:
        alld.add(end)
    if not alld:
        return []
    last = max(alld)
    days, x = [], _d.fromisoformat(since) + _td(days=1)
    while x.isoformat() <= last:
        s = x.isoformat()
        if is_session(s) or hy_session(s):
            days.append(s)
        x += _td(days=1)
    hy_first, hy_last = (min(hy), max(hy)) if hy else (None, None)
    bc_last = min(max(bb), max(ccc)) if bb and ccc else None
    ccc_first = min(ccc) if ccc else None
    out = []
    for d in days:
        # ---- L1 (an ICE cell date) ----
        if {"BB", "CCC"} & set(faulted):
            g1 = _fault("INSTRUMENT-FAULT", f"BB/CCC pull failed ({', '.join(sorted({'BB', 'CCC'} & set(faulted)))})")
        elif not hy_session(d):
            g1 = _fault("UNGRADEABLE", f"{d} is a bond-market closure: ICE does not price, no BB/CCC cell")
        elif bc_last is None or d > bc_last:
            g1 = _fault("UNGRADEABLE-PENDING-PUBLICATION", f"BB/CCC cell for {d} not yet published")
        elif d < min(min(bb), min(ccc)):
            g1 = _fault("INSTRUMENT-FAULT", f"{d} is before the fetched BB/CCC window (starts {max(min(bb), min(ccc))}): "
                                            f"outside the fetched window")
        elif d not in bb or d not in ccc:
            g1 = _fault("INSTRUMENT-FAULT", f"{'BB' if d not in bb else 'CCC'} cell missing for bond session {d}")
        else:
            g1 = grade_l1(cut(bb, d), cut(ccc, d))
            if g1["state"] == "INSTRUMENT-FAULT" and ccc_first and len(cut(ccc, d)) < 6:
                g1 = {**g1, "why": g1["why"] + f" (fetched CCC window starts {ccc_first}: outside the fetched window)"}
            if g1["state"] != "INSTRUMENT-FAULT":
                span = sum(1 for k in cut(ccc, d) if g1["ccc_from"] < k <= d)
                bsess = sum(1 for k in range((_d.fromisoformat(d) - _d.fromisoformat(g1["ccc_from"])).days)
                            if hy_session((_d.fromisoformat(g1["ccc_from"]) + _td(days=k + 1)).isoformat()))
                g1["stretch"] = bsess if bsess > span else None   # A8: disclosed, never re-graded
        # ---- L4 (an equity session paired with HY) ----
        if {"HY", "EQ"} & set(faulted):
            g4 = _fault("INSTRUMENT-FAULT", f"pull failed ({', '.join(sorted({'HY', 'EQ'} & set(faulted)))})")
        elif not is_session(d):
            g4 = _fault("UNGRADEABLE", f"{d} is not an NYSE session: no equity session to grade")
        elif not hy_session(d):
            g4 = _fault("UNGRADEABLE", f"{d} is a bond-market closure: ICE does not price, so no HY session change exists")
        elif hy_last is None or d > hy_last:
            g4 = _fault("UNGRADEABLE-PENDING-PUBLICATION", f"HY cell for {d} not yet published")
        elif d < hy_first:
            g4 = _fault("INSTRUMENT-FAULT", f"{d} is before the fetched HY window (starts {hy_first}): outside the fetched window")
        elif d not in hy:
            g4 = _fault("INSTRUMENT-FAULT", f"no HY obs for bond session {d}")
        elif prev_session(d) is None or prev_session(d) < hy_first:
            g4 = _fault("INSTRUMENT-FAULT", f"previous session {prev_session(d)} is before the fetched HY window "
                                            f"(starts {hy_first}): outside the fetched window")
        else:
            g4 = grade_l4(cut(hy, d), {t: cut(c, d) for t, c in eq.items()})
        out.append((d, g1, g4))
    return out


def since_arg(s):
    """argparse type for --since (A4): canonical YYYY-MM-DD only."""
    from datetime import date as _d
    try:
        ok = _d.fromisoformat(s).isoformat() == s
    except ValueError:
        ok = False
    if not ok:
        raise argparse.ArgumentTypeError(f"--since must be a date written YYYY-MM-DD, got {s!r}")
    return s


def _main_l4_stubbed(name, prior, close, hy_last):
    """Run main() with vendor and FRED stubbed; return the L4 verdict its output prints."""
    import contextlib, io, types
    import numpy as np, pandas as pd
    idx = pd.to_datetime(["2026-10-26", "2026-10-27", "2026-10-28", "2026-10-29", "2026-10-30",
                          "2026-11-02", "2026-11-03"])
    days = [d.strftime("%Y-%m-%d") for d in idx]
    cols = {t: [50.0] * 7 for t in TICK}
    cols[name] = [prior] * 6 + [close]
    frame = pd.DataFrame({t: np.array(v, dtype=np.float32).astype(np.float64) for t, v in cols.items()}, index=idx)
    hy = [300] * 6 + [hy_last]
    yf = types.ModuleType("yfinance"); yf.download = lambda *a, **k: {"Close": frame}
    ft = types.ModuleType("fetch")
    ft.fred_fetch = lambda sid, limit=30: ([{"date": d, "value": f"{v / 100:.2f}"} for d, v in zip(days, hy)]
                                           if sid == "BAMLH0A0HYM2" else [{"date": d, "value": "1.80"} for d in days])
    saved_mods = {k: sys.modules.get(k) for k in ("yfinance", "fetch")}
    saved_argv, saved_path = sys.argv, list(sys.path)
    sys.modules["yfinance"], sys.modules["fetch"] = yf, ft
    sys.argv = ["gate069_legs.py"]
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            main()
    finally:
        sys.argv, sys.path[:] = saved_argv, saved_path
        for k, v in saved_mods.items():
            if v is None: sys.modules.pop(k, None)
            else: sys.modules[k] = v
    text = out.getvalue()
    return "NOT FIRED" if "L4 🟢 NOT FIRED" in text else "FIRED" if "L4 🔴 FIRED" in text else "OTHER"


def since_repair_checks(check, bbL, cccL, hyS, eqS, S):
    """Offline cases for the 2026-12-02 --since repair (ACCEPTANCE.md, research/2026-12-02_gate069-since-repair).
    `check` records failures itself; returns True."""
    import contextlib, io, types
    rows_ok = lambda gs: all(g1 and g4 and g1.get("state") and g4.get("state") for _, g1, g4 in gs)
    drop = lambda s, ds: {k: v for k, v in s.items() if k not in ds}
    # A1/A2 read 1 #1: HY, BB and CCC all missing 11/20; IREN -17.97% that day
    gs = grade_since(drop(bbL, {"2026-11-20"}), drop(cccL, {"2026-11-20"}), drop(hyS, {"2026-11-20"}), eqS, "2026-11-19")
    r = {d: (g1["state"], g4["state"]) for d, g1, g4 in gs}
    check("A1 common gap: 11/20 is listed, L1 and L4 INSTRUMENT-FAULT", r.get("2026-11-20"),
          ("INSTRUMENT-FAULT", "INSTRUMENT-FAULT"))
    check("A2 common gap: no row carries None", rows_ok(gs), True)
    # A2 read 1 #2: only HY missing
    gs = grade_since(bbL, cccL, drop(hyS, {"2026-11-20"}), eqS, "2026-11-19")
    g4 = dict((d, g4) for d, _, g4 in gs)["2026-11-20"]
    check("A2 HY-only gap: L4 is INSTRUMENT-FAULT naming the session, never None",
          (g4["state"], "2026-11-20" in g4["faults"][0]), ("INSTRUMENT-FAULT", True))
    # A2 read 1 #4: Veterans Day (NYSE open, bonds shut) gets its own row
    V = ["2026-11-04", "2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12"]
    hyV = drop_nonsession({d: 330 for d in V}); bbV = dict(hyV); cccV = dict(hyV)
    eqV = {t: {d: (80.0 if (t == "IREN" and d == "2026-11-11") else 100.0) for d in V} for t in TICK}
    gs = grade_since(bbV, cccV, hyV, eqV, "2026-11-10")
    r = {d: (g1["state"], g4["state"], g4["faults"][0][:40]) for d, g1, g4 in gs}
    check("A2 Veterans Day 11/11 listed: L1 and L4 UNGRADEABLE, bond-market closure",
          r.get("2026-11-11"), ("UNGRADEABLE", "UNGRADEABLE", "2026-11-11 is a bond-market closure: ICE"))
    # A3 read 1 #3: since older than the fetched data
    gs = grade_since(bbL, cccL, hyS, eqS, "2026-11-04")
    listed = [d for d, _, _ in gs]
    check("A3 since 11/04 with data from 11/12: 11/05 to 11/11 listed, none absent",
          [d for d in ("2026-11-05", "2026-11-06", "2026-11-09", "2026-11-10", "2026-11-11") if d not in listed], [])
    early = [g4 for d, _, g4 in gs if d < "2026-11-12" and d != "2026-11-11"]
    check("A3 sessions before the fetched window: L4 INSTRUMENT-FAULT, reason says outside the fetched window",
          {(g["state"], "outside the fetched window" in g["faults"][0]) for g in early}, {("INSTRUMENT-FAULT", True)})
    g4 = dict((d, g4) for d, _, g4 in gs)["2026-11-18"]
    check("A3 first fetched HY date 11/18: its previous session is outside the fetched window, faulted",
          (g4["state"], "outside the fetched window" in g4["faults"][0]), ("INSTRUMENT-FAULT", True))
    # A2 read 1 #5: equity session after the newest HY row; concurrent publication (HY before BB/CCC)
    eqP = {t: {**c, "2026-11-25": 50.0} for t, c in eqS.items()}
    gs = grade_since(bbL, cccL, hyS, eqP, "2026-11-23")
    r = {d: (g1["state"], g4["state"]) for d, g1, g4 in gs}
    check("A2 11/25 equity bar, HY through 11/24: listed, both legs PENDING-PUBLICATION",
          r.get("2026-11-25"), ("UNGRADEABLE-PENDING-PUBLICATION", "UNGRADEABLE-PENDING-PUBLICATION"))
    gs = grade_since(drop(bbL, {"2026-11-24"}), drop(cccL, {"2026-11-24"}), hyS, eqS, "2026-11-23")
    r = {d: (g1["state"], g4["state"]) for d, g1, g4 in gs}
    check("concurrent: HY posted for 11/24, BB/CCC not yet: L1 PENDING, L4 graded",
          r.get("2026-11-24"), ("UNGRADEABLE-PENDING-PUBLICATION", "NOT FIRED"))
    # A5: empty window, and end= extends the calendar to the last completed session
    check("A5 since on the newest date: empty list", grade_since(bbL, cccL, hyS, eqS, "2026-11-24"), [])
    gs = grade_since(bbL, cccL, hyS, eqS, "2026-11-24", end="2026-11-25")
    check("A1 end= lists 11/25 with no data as PENDING-PUBLICATION",
          [(d, g4["state"]) for d, _, g4 in gs], [("2026-11-25", "UNGRADEABLE-PENDING-PUBLICATION")])
    gs = grade_since(bbL, cccL, hyS, eqS, "2026-11-19", faulted={"HY"})
    check("A5 failed HY pull: every row's L4 INSTRUMENT-FAULT", {g4["state"] for _, _, g4 in gs}, {"INSTRUMENT-FAULT"})
    # A7: the hidden 11/20 fire is still found
    gs = grade_since(bbL, cccL, hyS, eqS, "2026-11-19")
    check("A7 hidden fire 11/20 still FIRED, no leak", (gs[0][0], gs[0][2]["state"], gs[0][2]["newer"]),
          ("2026-11-20", "FIRED", []))
    # A8: CCC gap on a bond session -> later lookback discloses the stretch, grade unchanged
    gs = grade_since(bbL, drop(cccL, {"2026-11-17"}), hyS, eqS, "2026-11-19")
    g1 = dict((d, g1) for d, g1, _ in gs)["2026-11-20"]
    check("A8 CCC gap 11/17: 11/20 L1 graded on CCC's own obs, stretch disclosed (6 bond sessions)",
          (g1["state"], g1["ccc_from"], g1["stretch"]), ("NOT FIRED", "2026-11-12", 6))
    g1 = dict((d, g1) for d, g1, _ in grade_since(bbL, cccL, hyS, eqS, "2026-11-19"))["2026-11-20"]
    check("A8 no gap: no stretch note", g1["stretch"], None)
    # A4: --since validation
    for s, want in (("2026-11-19", True), ("2026-11-1", False), ("11/19/2026", False),
                    ("2026-11-25T00:00", False), ("20261119", False), ("2026-02-30", False)):
        try:
            since_arg(s); got = True
        except argparse.ArgumentTypeError:
            got = False
        check(f"A4 --since {s!r} accepted={want}", got, want)
    # A5/A6 through since_block itself, fetch stubbed
    def run_block(vint, since, today="2026-11-25"):
        ft = types.ModuleType("fetch"); ft.fred_fetch_vintage = vint
        saved = sys.modules.get("fetch"); sys.modules["fetch"] = ft
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                since_block(since, eqS, [], today=today)
        finally:
            if saved is None: sys.modules.pop("fetch", None)
            else: sys.modules["fetch"] = saved
        return out.getvalue()
    src = {"BAMLH0A0HYM2": hyS, "BAMLH0A1HYBB": bbL, "BAMLH0A3HYC": cccL}
    good = lambda sid, limit=5, observation_start=None: {"rows": [{"date": d, "value": f"{v / 100:.2f}"}
                                                                  for d, v in sorted(src[sid].items(), reverse=True)]}
    txt = run_block(good, "2026-11-19")
    check("A6 header names FIRST-PUBLISHED", "FIRST-PUBLISHED FRED cells, output_type=4" in txt, True)
    check("A6 block finds the 11/20 fire on stubbed first-published cells", "2026-11-20: L1" in txt and
          "L4 FIRED (HY +24" in txt, True)
    bad = lambda sid, limit=5, observation_start=None: ({"error": "HTTP 500"} if sid == "BAMLH0A0HYM2" else good(sid))
    txt = run_block(bad, "2026-11-19")
    check("A5 failed HY pull: a named fault line and no row graded on L4",
          ("INSTRUMENT-FAULT — HY BAMLH0A0HYM2 first-published pull: HTTP 500" in txt,
           "L4 FIRED" in txt or "L4 NOT FIRED" in txt), (True, False))
    short = lambda sid, limit=5, observation_start=None: ({**good(sid), "short": True, "missing": ["2026-11-20"]}
                                                          if sid == "BAMLH0A3HYC" else good(sid))
    txt = run_block(short, "2026-11-19")
    check("A6 SHORT first-published CCC pull faults L1, never falls back",
          ("SHORT" in txt, "L1 FIRED" in txt or "L1 NOT FIRED" in txt), (True, False))
    txt = run_block(good, "2026-11-24", today="2026-11-25")
    check("A5 empty window printed in words", "NOTHING GRADED" in txt, True)
    return True


def selftest():
    """Offline. Includes CATO's 9/29 counterexample as a permanent regression case."""
    ok = True
    def check(label, got, want):
        nonlocal ok
        ok &= got == want
        print(f"  {'✓' if got == want else '✗'} {label}: got {got!r}, want {want!r}")
    D = ["2026-09-16", "2026-09-17", "2026-09-18", "2026-09-21", "2026-09-22", "2026-09-23", "2026-09-24", "2026-09-25"]
    hy = {d: {"2026-09-24": 273.0, "2026-09-25": 276.0}.get(d, 270.0) for d in D}
    px = {d: {"2026-09-24": 90.0, "2026-09-25": 81.0}.get(d, 100.0) for d in D}   # two consecutive -10% days
    eq = {t: dict(px) for t in TICK}
    r = grade_l4(hy, eq)
    check("complete data: -10%/+3bp → NOT FIRED", (r["state"], round(r["worst"][1], 2), r["hy_chg"]), ("NOT FIRED", -10.0, 3.0))
    # CATO counterexample: an unrelated CCC gap must not touch L4 at all (L4 never reads CCC)
    ccc_gap = {d: 800.0 for d in D if d != "2026-09-24"}
    r = grade_l4(hy, eq)
    check("CATO: CCC missing 9/24 cannot stretch the L4 session", (r["state"], r["hprev"]), ("NOT FIRED", "2026-09-24"))
    # missing HY 9/24 itself: the required previous session is fixed by the calendar -> fail closed
    hy_gap = {d: v for d, v in hy.items() if d != "2026-09-24"}
    r = grade_l4(hy_gap, eq)
    check("HY obs missing on the required prev session → INSTRUMENT-FAULT (never a stretched grade)",
          (r["state"], any("required previous session 2026-09-24" in f for f in r["faults"])), ("INSTRUMENT-FAULT", True))
    # CATO round 2: HY AND all four names omit the SAME day — matching dates must not stretch the session
    eq_all_gap = {t: {d: v for d, v in px.items() if d != "2026-09-24"} for t in TICK}
    r = grade_l4(hy_gap, eq_all_gap)
    check("CATO rd 2: HY + all equities omit 9/24 → INSTRUMENT-FAULT, not a -19%/+6bp fire", r["state"], "INSTRUMENT-FAULT")
    # ordinary weekend and holiday: the calendar, not the data, supplies the previous session
    check("weekend: prev session of Mon 2026-09-28 is Fri 2026-09-25", prev_session("2026-09-28"), "2026-09-25")
    check("holiday: prev session of Tue 2026-09-08 is Fri 2026-09-04 (Labor Day 9/7)", prev_session("2026-09-08"), "2026-09-04")
    check("Good Friday: prev session of Mon 2026-04-06 is Thu 2026-04-02", prev_session("2026-04-06"), "2026-04-02")
    wk = ["2026-09-24", "2026-09-25", "2026-09-28"]
    r = grade_l4({wk[1]: 270, wk[2]: 276}, {t: {wk[1]: 100.0, wk[2]: 90.0} for t in TICK})
    check("weekend pair graded normally (Fri→Mon, -10%/+6bp → NOT FIRED)", (r["state"], r["hprev"]), ("NOT FIRED", "2026-09-25"))
    check("outside the covered calendar → INSTRUMENT-FAULT", grade_l4({"2028-01-04": 270, "2028-01-03": 270}, eq)["state"], "INSTRUMENT-FAULT")
    # missing equity bar on the session
    eq_gap = {t: {d: v for d, v in px.items() if d != "2026-09-25"} for t in TICK}
    check("equity bar missing on the session → INSTRUMENT-FAULT", grade_l4(hy, eq_gap)["state"], "INSTRUMENT-FAULT")
    # a genuine fire: one name -16% and HY +5 on the same session
    eq_fire = {t: dict(px) for t in TICK}; eq_fire["CRWV"]["2026-09-25"] = 90.0 * 0.84
    hy_fire = dict(hy); hy_fire["2026-09-25"] = 278.0
    check("one name -16% with HY +5bp same session → FIRED", grade_l4(hy_fire, eq_fire)["state"], "FIRED")
    check("HY +4bp (under the ≥5 line) → NOT FIRED", grade_l4({**hy_fire, "2026-09-25": 277.0}, eq_fire)["state"], "NOT FIRED")
    check("exactly -15.00% is <= -15 → FIRED", grade_l4(hy_fire, {**eq_fire, "CRWV": {**px, "2026-09-25": 90.0 * 0.85}})["state"], "FIRED")
    # WQ-834 A (Will 2026-12-05): a fire on an observed name stands; a missing name only turns NOT FIRED into UNGRADEABLE
    halt = {d: v for d, v in px.items() if d != "2026-09-25"}          # IREN halted: no bar on the session
    r = grade_l4(hy_fire, {**eq_fire, "IREN": halt})
    check("WQ-834 A1: IREN missing, CRWV -16%, HY +5 → FIRED, the fault still listed",
          (r["state"], any("IREN" in f for f in r["faults"])), ("FIRED", True))
    r = grade_l4(hy_fire, {**{t: dict(px) for t in TICK}, "IREN": halt})
    check("WQ-834 A2: IREN missing, observed -10%, HY +5 → INSTRUMENT-FAULT, never NOT FIRED", r["state"], "INSTRUMENT-FAULT")
    r = grade_l4({**hy_fire, "2026-09-25": 277.0}, {**eq_fire, "IREN": halt})
    check("WQ-834 A3: IREN missing, CRWV -16% but HY +4 → INSTRUMENT-FAULT (literal letter, not widened)",
          r["state"], "INSTRUMENT-FAULT")
    r = grade_l4({d: v for d, v in hy_fire.items() if d != "2026-09-24"}, eq_fire)
    check("WQ-834 A4: HY prev-session obs missing, CRWV -16% → INSTRUMENT-FAULT (HY faults are outside the ruling)",
          r["state"], "INSTRUMENT-FAULT")
    r = grade_l4(hy_fire, {t: c for t, c in eq_fire.items() if t != "NBIS"})
    check("WQ-834 A5: NBIS no series at all, CRWV -16%, HY +5 → FIRED", (r["state"], any("NBIS" in f for f in r["faults"])),
          ("FIRED", True))
    # November4 bounded repair: exact equity and credit boundaries together.
    for close, expected in ((2.03, "FIRED"), (2.04, "FIRED"), (2.05, "NOT FIRED"),
                            (2.040000000001, "NOT FIRED")):
        boundary_eq = {t: {D[-2]: 2.40, D[-1]: close if t == "NBIS" else 2.40} for t in TICK}
        check(f"decimal boundary NBIS 2.40 -> {close}, HY +5", grade_l4(
            {D[-2]: 273, D[-1]: 278}, boundary_eq)["state"], expected)
    boundary_eq["NBIS"][D[-1]] = 2.04
    check("decimal equity boundary with HY +4 is NOT FIRED", grade_l4(
        {D[-2]: 273, D[-1]: 277}, boundary_eq)["state"], "NOT FIRED")
    # KB-LIQ-164 (2026-11-27): the 11/20 fire hidden behind a newer NOT FIRED session must be graded
    S = ["2026-11-18", "2026-11-19", "2026-11-20", "2026-11-23", "2026-11-24"]
    hyS = dict(zip(S, [347, 352, 376, 363, 372]))
    eqS = {t: dict(zip(S, [15.0, 14.41, 11.82, 14.64, 12.95])) if t == "IREN" else dict(zip(S, [50.0] * 5)) for t in TICK}
    bbS, cccS = dict(zip(S, [205, 210, 229, 219, 225])), dict(zip(S, [1353, 1361, 1402, 1387, 1405]))
    check("newest-only grade of the 11/24 session is NOT FIRED", grade_l4(hyS, eqS)["state"], "NOT FIRED")
    gs = grade_since(bbS, cccS, hyS, eqS, "2026-11-19")
    check("--since 11/19 grades 11/20, 11/23, 11/24 in order", [d for d, _, _ in gs], S[2:])
    check("--since: the 11/20 session (IREN -17.97%, HY +24) is FIRED",
          [(d, g4["state"]) for d, _, g4 in gs][0], ("2026-11-20", "FIRED"))
    check("--since: a later session's equity bar does not leak into the 11/20 grade",
          gs[0][2]["newer"], [])
    hy_hole = {k: v for k, v in hyS.items() if k != "2026-11-20"}
    gs = grade_since(bbS, cccS, hy_hole, eqS, "2026-11-19")
    check("--since with HY 11/20 missing: 11/23 is INSTRUMENT-FAULT, not graded across two sessions",
          [(d, g4 and g4["state"]) for d, _, g4 in gs if d == "2026-11-23"], [("2026-11-23", "INSTRUMENT-FAULT")])
    check("--since: L1 with fewer than 6 CCC obs at that date fails closed",
          [(d, g1["state"]) for d, g1, _ in grade_since(bbS, cccS, hyS, eqS, "2026-11-19")][0], ("2026-11-20", "INSTRUMENT-FAULT"))
    E = ["2026-11-12", "2026-11-13", "2026-11-16", "2026-11-17"]
    bbL, cccL = {**dict(zip(E, [183, 190, 196, 204])), **bbS}, {**dict(zip(E, [1314, 1320, 1330, 1329])), **cccS}
    l1 = {d: g1 for d, g1, _ in grade_since(bbL, cccL, hyS, eqS, "2026-11-19")}
    check("--since: L1 per date 11/20 (BB 229, CCC +82 vs 11/13, not flat) → NOT FIRED",
          (l1["2026-11-20"]["state"], l1["2026-11-20"]["ccc_from"], l1["2026-11-20"]["ccc_chg"]), ("NOT FIRED", "2026-11-13", 82))
    cccF = dict(cccL); cccF.update({"2026-11-20": 1320})
    l1 = {d: g1 for d, g1, _ in grade_since(bbL, cccF, hyS, eqS, "2026-11-19")}
    check("--since: an L1 fire on 11/20 (BB 229, CCC +6 over 5 sessions) is seen behind later dates",
          (l1["2026-11-20"]["state"], l1["2026-11-24"]["state"]), ("FIRED", "NOT FIRED"))
    # ---- 2026-12-02 repair: independent reads 1 (11/27) and 2 (11/30), acceptance A1 to A8 ----
    since_repair_checks(check, bbL, cccL, hyS, eqS, S)   # a statement: `ok &= f()` reads ok BEFORE f runs, so f's failures were overwritten
    # CLI input path: float32 vendor closes through vendor_closes(), then the grade.
    # Both cases are real half-cent priors; 2dp rounding here flips each (DAEDALUS 2026-11-04).
    import pandas as pd
    for name, prior, close, expected in (("CRWV", 54.235, 46.10, "NOT FIRED"),
                                         ("NBIS", 237.355, 201.75, "FIRED")):
        col = pd.Series([prior, close], index=D[-2:], dtype="float32")
        path_eq = {t: {D[-2]: 50.0, D[-1]: 50.0} for t in TICK}
        path_eq[name] = vendor_closes(col)
        check(f"CLI path float32 {name} {prior} -> {close}, HY +5", grade_l4(
            {D[-2]: 326, D[-1]: 331}, path_eq)["state"], expected)
    check("CLI path keeps a half-cent exactly", vendor_closes(pd.Series([54.235], index=D[:1], dtype="float32")),
          {D[0]: 54.235})
    # Stored tie: 128.40 -> 109.14 is exactly -15%; four decimals keeps it, five would not.
    stored = pd.Series([128.40, 109.14], index=D[-2:], dtype="float32")
    tie_eq = {t: {D[-2]: 50.0, D[-1]: 50.0} for t in TICK}
    tie_eq["NBIS"] = vendor_closes(stored)
    check("stored tie float32 128.40 -> 109.14, HY +5", grade_l4({D[-2]: 300, D[-1]: 305}, tie_eq)["state"], "FIRED")
    # main() itself, vendor and FRED stubbed: these reach the read-path line the checks above do not.
    for name, case_prior, case_close, hy_last, expected in (
            ("CRWV", 54.235, 46.10, 305, "NOT FIRED"), ("NBIS", 237.355, 201.75, 305, "FIRED"),
            ("APLD", 54.30, 46.155, 305, "FIRED"), ("APLD", 54.30, 46.155, 304, "NOT FIRED"),
            ("APLD", 54.30, 46.16, 305, "NOT FIRED"), ("APLD", 20.16, 17.135, 305, "FIRED")):
        check(f"main() {name} {case_prior} -> {case_close}, HY {hy_last - 300:+d}",
              _main_l4_stubbed(name, case_prior, case_close, hy_last), expected)
    # L1
    bb = {d: 230.0 for d in D}; ccc = {d: 800.0 for d in D}
    check("L1: BB 230 + CCC flat → FIRED", grade_l1(bb, ccc)["state"], "FIRED")
    check("L1: CCC +16 over 5 sessions → NOT FIRED", grade_l1(bb, {**ccc, "2026-09-25": 816.0})["state"], "NOT FIRED")
    check("L1: CCC latest date missing → FAULT, not a stale-date grade", grade_l1(bb, {d: v for d, v in ccc.items() if d != "2026-09-25"})["state"], "INSTRUMENT-FAULT")
    check("L1: CCC gap mid-window uses CCC's own 6th-latest obs",
          grade_l1(bb, ccc_gap)["ccc_from"], "2026-09-17")
    # DAEDALUS #2 ties, on values as FRED publishes them (percent strings) — through bp(), the read path
    check("tie: BB published 2.20 (=220bp) does NOT meet strict >220",
          grade_l1({d: bp("2.20") for d in D}, {d: bp("8.00") for d in D})["state"], "NOT FIRED")
    check("tie: BB published 2.21 meets >220",
          grade_l1({d: bp("2.21") for d in D}, {d: bp("8.00") for d in D})["state"], "FIRED")
    check("tie: CCC 5-session change of exactly 15bp IS flat (<=)",
          grade_l1({d: bp("2.30") for d in D}, {**{d: bp("8.00") for d in D}, D[-1]: bp("8.15")})["flat"], True)
    hy_tie = {d: bp("2.50") for d in D}; hy_tie[D[-1]] = bp("2.55")
    check("tie: HY 2.50 → 2.55 (+5bp exactly) IS credit underperforming (>=)", grade_l4(hy_tie, eq_fire)["cr"], True)
    # D:L342 (2026-11-10): FRED carries HY on bond-market closures; NYSE may be open (Veterans Day)
    vd = {"2026-11-09": 334, "2026-11-10": 340, "2026-11-11": 340, "2026-11-12": 346}
    check("hy_session: Veterans Day 2026-11-11 is not an HY session", hy_session("2026-11-11"), False)
    check("hy_session: Good Friday 2026-04-03 (early close, priced) IS", hy_session("2026-04-03"), True)
    check("hy_session: month-end Sunday 2025-11-30 is not", hy_session("2025-11-30"), False)
    check("drop_nonsession removes the carry row", sorted(drop_nonsession(vd)), ["2026-11-09", "2026-11-10", "2026-11-12"])
    v_eq = {t: {"2026-11-10": 100.0, "2026-11-11": 84.0, "2026-11-12": 84.0} for t in TICK}
    check("L4 on Veterans Day itself (carry row present) → INSTRUMENT-FAULT, never a 0bp NOT FIRED",
          grade_l4({k: v for k, v in vd.items() if k <= "2026-11-11"}, v_eq)["state"], "INSTRUMENT-FAULT")
    check("L4 the day after (HY change would span 11/10→11/12) → INSTRUMENT-FAULT",
          grade_l4(drop_nonsession(vd), v_eq)["state"], "INSTRUMENT-FAULT")
    check("L4 after Thanksgiving: NYSE and bonds both shut, prev session 11/25 → graded",
          grade_l4({"2026-11-25": 330, "2026-11-27": 336}, {t: {"2026-11-25": 100.0, "2026-11-27": 99.0} for t in TICK})["state"], "NOT FIRED")
    print(f"\n  SELFTEST: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def ser(sid, n=30):
    from fetch import fred_fetch
    out = {}
    for x in fred_fetch(sid, limit=n):
        v = x.get("value")
        if v in (".", "", None): continue
        # DAEDALUS #2 precision (2026-09-29): FRED publishes 0.01 pct, i.e. WHOLE bp. Round at read time, once.
        # Unrounded, 2.20*100 = 220.00000000000003 > 220 (a FALSE L1 fire at exactly the line) and
        # 2.55*100 - 2.50*100 = 4.999… < 5 (a MISSED L4 credit leg at exactly +5bp).
        out[x["date"]] = bp(v)
    return drop_nonsession(out)   # D:L342: carry and month-end weekend rows are not observations


def bp(pct):
    """FRED percent string/float → whole basis points (exact for 2-decimal published values)."""
    return round(float(pct) * 100)


def since_block(since, eq, fetch_faults, today=None):
    """The --since block (A1 to A6). Reads FIRST-PUBLISHED FRED cells (output_type=4), never the
    latest-revised `ser()` values the default block uses, from 45 days before `since` (room for the
    six CCC observations L1 needs and L4's previous session). A failed or short pull faults its legs."""
    from datetime import date as _d, timedelta as _td
    from fetch import fred_fetch_vintage
    ostart = (_d.fromisoformat(since) - _td(days=45)).isoformat()
    series, faulted, notes = {}, set(), []
    for name, sid in (("HY", "BAMLH0A0HYM2"), ("BB", "BAMLH0A1HYBB"), ("CCC", "BAMLH0A3HYC")):
        try:
            r = fred_fetch_vintage(sid, limit=500, observation_start=ostart)
        except Exception as e:
            r = {"error": f"{type(e).__name__}"}
        if r.get("error") or r.get("short") or not r.get("rows"):
            faulted.add(name)
            why = r.get("error") or (f"SHORT: first-published lacks {r.get('missing')}" if r.get("short") else "no rows")
            notes.append(f"{name} {sid} first-published pull: {why}")
            series[name] = {}
        else:
            series[name] = drop_nonsession({x["date"]: bp(x["value"]) for x in r["rows"]})
    if fetch_faults:
        faulted.add("EQ")
        notes.extend(fetch_faults)
    end = last_completed_session(today or _d.today().isoformat())
    rows = grade_since(series["BB"], series["CCC"], series["HY"], eq, since, end=end, faulted=faulted)
    print(f"\n  EVERY SESSION after {since} through {rows[-1][0] if rows else end} (KB-LIQ-164; NYSE and bond-market "
          f"calendar; FIRST-PUBLISHED FRED cells, output_type=4, observations from {ostart}; each session graded "
          f"on the series truncated at that date)")
    for n in notes:
        print(f"      🔴 INSTRUMENT-FAULT — {n}")
    if not rows:
        print(f"      no session after {since} up to {end} is available to grade: NOTHING GRADED")
    for d, s1, s4 in rows:
        if s1["state"] in ("FIRED", "NOT FIRED"):
            st = (f"; lookback spans {s1['stretch']} bond sessions (a CCC gap; the letter counts CCC's own "
                  f"observations)") if s1.get("stretch") else ""
            l1 = f"{s1['state']} (BB {s1['bb']}, CCC 5-sess {s1['ccc_chg']:+d} vs {s1['ccc_from']}{st})"
        else:
            l1 = f"{s1['state']}: {s1['why']}"
        if s4["state"] in ("FIRED", "NOT FIRED"):
            l4 = f"{s4['state']} (HY {s4['hy_chg']:+d} vs {s4['hprev']}; worst {s4['worst'][0]} {s4['worst'][1]:+.2f}%)"
            if s4.get("faults"):   # WQ-834 A: a fire on an observed name stands; name what was not observed
                l4 += f" [unobserved: {'; '.join(s4['faults'])}]"
        else:
            l4 = f"{s4['state']}: {'; '.join(s4['faults'])}"
        print(f"      {d}: L1 {l1} · L4 {l4}")


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--since", metavar="YYYY-MM-DD", type=since_arg, help="also grade EVERY session after this "
                    "date (the last graded one), not only the newest (KB-LIQ-164); first-published cells"); a = ap.parse_args()
    if a.selftest:
        return selftest()
    sys.path.insert(0, "FORGE/tools/market-data")
    print("=" * 96)
    print("  GATE-LIQ-069 — L1 / L4 graded here · L2 → scripts/crwv_cds_grade.py · L3 NO_INSTRUMENT · L5 secondary-sourced")
    print(f"  ADOPTED letter (WQ-114, 9/1): 'CCC flat' = |5-sess CCC delta| <= {CCC_FLAT_BP}bp · "
          f"'credit underperforming' = HY OAS +{CRED_UNDER_BP}bp or more on the session")
    print("=" * 96)

    bb, ccc, hy = ser("BAMLH0A1HYBB"), ser("BAMLH0A3HYC"), ser("BAMLH0A0HYM2")
    g1 = grade_l1(bb, ccc)
    print(f"\n  L1  BB>220 while CCC flat")
    if g1["state"] == "INSTRUMENT-FAULT":
        print(f"      => L1 🔴 INSTRUMENT-FAULT — {g1['why']}. NOT graded.")
    else:
        print(f"      BB {g1['bb']:.0f}bps [obs {g1['obs']}] -> BB>220? {'YES' if g1['bb_hit'] else 'NO'}   ({BB_LINE - g1['bb']:+.0f}bp to the line)")
        print(f"      CCC {g1['ccc']:.0f}bps, 5-sess change {g1['ccc_chg']:+.0f}bp (vs {g1['ccc_from']}, CCC's own obs) -> flat? {'YES' if g1['flat'] else 'NO'}")
        print(f"      => L1 {'🔴 FIRED' if g1['state'] == 'FIRED' else '🟢 NOT FIRED'}   (conjunctive; BB is the binding half)")

    print(f"\n  L4  cohort equity -15%/session with credit underperforming (ANY ONE name, WQ-170)")
    # ⚠️ F1 IDENTITY GUARD (KB-LIQ-117): pass a LIST of tickers and verify the returned keys.
    eq, fetch_faults = {}, []
    hd = sorted(hy)
    start = hd[-6] if len(hd) >= 6 else None
    if a.since and prev_session(a.since) and (start is None or prev_session(a.since) < start):
        start = prev_session(a.since)
    try:
        import yfinance as yf, warnings; warnings.filterwarnings("ignore")
        px = yf.download(TICK, start=start, end=None, auto_adjust=False, progress=False)["Close"]
        px.index = [i.strftime("%Y-%m-%d") for i in px.index]
        extra = [k for k in px.columns if k not in TICK]
        if extra: fetch_faults.append(f"UNREQUESTED tickers returned {extra} — identity mismatch")
        for t in TICK:
            if t in px.columns:
                eq[t] = vendor_closes(px[t])
    except Exception as e:
        fetch_faults.append(f"fetch failed: {type(e).__name__}")
    g4 = grade_l4(hy, eq)
    faults = fetch_faults + g4["faults"]
    for t, close, chg, ep in g4["rows"]:
        print(f"      {t:<6} {close:>10.2f}  {chg:+.2f}%   [session {g4['last']} vs {ep}, raw close]")
    if g4.get("newer"):
        shut = [d for d in g4["newer"] if d in BOND_CLOSED]
        wait = [d for d in g4["newer"] if d not in BOND_CLOSED]
        if wait:
            print(f"      ⏳ equity sessions after the latest HY obs {wait}: UNGRADEABLE-PENDING-PUBLICATION (not graded)")
        if shut:
            print(f"      ⛔ equity sessions on a bond-market closure {shut}: UNGRADEABLE — ICE does not price, "
                  f"so no HY session change exists (D:L342); the next session is UNGRADEABLE too")
    if "hy_chg" in g4:
        print(f"      HY OAS session change {g4['hy_chg']:+.0f}bp [obs {g4['last']} vs {g4['hprev']}, prev NYSE session] "
              f"-> credit underperforming? {'YES' if g4['cr'] else 'NO'}")
    if g4["state"] == "FIRED" and not fetch_faults:
        # WQ-834 A (Will 2026-12-05): a fire on an observed name stands; a missing name is named, not grading.
        w = g4["worst"]
        print(f"      worst name: {w[0]} {w[1]:+.2f}%  -> <=-15%? YES")
        if g4["faults"]:
            print(f"      unobserved: {'; '.join(g4['faults'])} (a fire on an observed name stands, WQ-834 A)")
        print(f"      => L4 🔴 FIRED   (conjunctive)")
    elif faults:
        # ⛔ NEVER report NOT FIRED off an unmeasured leg — that is the dead-quiet failure.
        print(f"      => L4 🔴 INSTRUMENT-FAULT — {'; '.join(faults)}")
        print(f"         NOT graded. An unmeasured leg is UNMEASURED, never NOT FIRED.")
    else:
        w = g4["worst"]
        print(f"      worst name: {w[0]} {w[1]:+.2f}%  -> <=-15%? {'YES' if g4['eq_hit'] else 'NO'}")
        print(f"      => L4 {'🔴 FIRED' if g4['state'] == 'FIRED' else '🟢 NOT FIRED'}   (conjunctive)")
    if a.since:
        since_block(a.since, eq, fetch_faults)
    print(f"\n  ↪ L2 CoreWeave 5Y CDS  — graded by scripts/crwv_cds_grade.py (DTCC PPD converted quotes; FIRED 9/26)")
    print(f"  ⛔ L3 AI-infra new-issue concessions — NO_INSTRUMENT (dealer/terminal primary)")
    print(f"  ⚠️  L5 ORCL fallen-angel ladder — SECONDARY-SOURCED (≥2 independent outlets); primary re-verification NO_INSTRUMENT (L345, 9/29)")
    print("=" * 96)
    return 0


if __name__ == "__main__":
    # Exit ONLY on a non-zero code: an unconditional sys.exit() ends any harness that runs this file
    # via runpy (CATO's probe) after the first scenario, and the harness then reports rc 0 on
    # nothing — a silent false-clean, caught 2026-09-29.
    _rc = main()
    if _rc:
        sys.exit(_rc)
