#!/usr/bin/env python3
"""ORACLE routine ran-check (WQ-527 C, DOCKET L847) — run at boot.

For each US weekday (ET) from the routine's install date through today, says plainly whether a
read exists (any ODDS_LOG row stamped on that ET date, routine or live session) and whether the
routine itself ran (a ROUTINE_RUNS.tsv row). A weekday with no read prints `NOT READ` — the usual
cause is a machine switch or a powered-off/idle box (cron runs only while WSL is up).

rc 0 = every weekday read · rc 1 = at least one weekday NOT READ · rc 2 = cannot evaluate.
Market holidays are listed like any weekday; O3 treats a holiday pull as context, not a read.
"""
import csv, datetime as dt, os, socket, sys
import math
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")
HERE = os.path.dirname(os.path.abspath(__file__))
WB = os.path.join(HERE, "..", "workbook")
ODDS = os.path.join(WB, "ODDS_LOG.tsv")
RUNS = os.path.join(WB, "ROUTINE_RUNS.tsv")
INSTALLED = dt.date(2026, 10, 29)  # first weekday the routine could run


def et_date(stamp):
    t = dt.datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
    return t.astimezone(ET).date()


def attempts_text(rows):
    """Every routine receipt of the day, in file order. READ / NOT READ beside it says whether data exist, so a
    FAIL next to READ is a failed attempt on a day that was read (12/14: two boxes and a live session)."""
    if not rows:
        return "live session (no routine row)"
    return "routine " + " · ".join(f"{r['status']} on {r['host']}" for r in rows)


def main():
    if not os.path.exists(ODDS):
        print("ROUTINE-CHECK CANNOT-EVALUATE: no ODDS_LOG"); return 2
    read_days = set()
    with open(ODDS) as fh:
        for line in fh:
            if line[:2] == "20":
                read_days.add(et_date(line.split("\t", 1)[0]))
    runs = {}
    if os.path.exists(RUNS):
        with open(RUNS, newline="") as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                runs.setdefault(dt.date.fromisoformat(r["et_date"]), []).append(r)
    today = dt.datetime.now(ET).date()
    day, missed = INSTALLED, []
    print(f"ORACLE routine ran-check — today {today} ET, this box {socket.gethostname()}")
    while day <= today:
        if day.weekday() < 5:
            src = attempts_text(runs.get(day))
            if day in read_days:
                print(f"  {day} {day:%a}  READ      {src}")
            elif day == today:
                print(f"  {day} {day:%a}  PENDING   no read yet today")
            else:
                print(f"  {day} {day:%a}  NOT READ  {src if day in runs else 'routine did not run and no session pulled'}")
                missed.append(day)
        day += dt.timedelta(days=1)
    if missed:
        print(f"ROUTINE-CHECK MISSED {len(missed)}: " + ", ".join(map(str, missed))
              + " — check the box was on and `crontab -l` holds the ORACLE line (SCHEDULED_RUNS.md)")
        return 1
    print("ROUTINE-CHECK OK"); return 0


# ---------------------------------------------------------------------------------------------
# Band-touch scan (added 2026-11-26, PROME prome-80 ask; extends this boot check, adds no job,
# changes no ruling: the routine still pulls and never grades, WQ-527 C). READ-ONLY: it prints
# what a grader would look at since the last graded read; ORACLE still grades and records.
# Letters are the VX.tsv rows; if a row's letter changes, change it here in the same edit.
#   VX-ORC-04  WTI $110 month leg, read >= 40.0 (Alert arming) / >= 60.0 (Critical arming)
#   VX-ORC-06  AI bubble burst, read > 30 (Watch) / > 40 (Alert)
#   VX-ORC-12  Dec FOMC +25 leg, read < 50.0 (de-alert leg; Alert is the held state)
#   VX-ORC-07  any tracked market, two log rows <= 48h apart, |move| > 10 (Alert) / > 20 (Critical)
# A read = the first ODDS_LOG row of an ET business day (NYSE calendar), both legs liq >= $5K.
# 48h pairs: overlapping SAME-SIGN pairs on one slug collapse to the largest (episodes, not sub-pairs);
# an opposite-sign pair inside a kept episode is printed too (DAEDALUS review 2026-11-29, finding 2).
# Perimeter: ODDS_LOG.tsv only. CLOB pairs (admitted by WQ-439 A) and any other evidence are outside it,
# so a 0 here never certifies a clean VX-ORC-07 state (finding 1). Read dates in a year with no NYSE_CLOSED
# calendar print CANNOT-EVALUATE, never a read (finding 3).
# Repair 2026-12-01 (PROME independent read 11/30, ledger PROME/reports/2026-11-30_overnight/reads/
# ORACLE_routine_check.md rows 4, 6-9; DAEDALUS re-read residue):
#   - a qualified log row whose previous qualified row on the same pin is > 48h back prints UNKNOWN (weekend,
#     missed day): the band has no log pair there, so the answer is UNKNOWN, not clean (grade from CLOB);
#   - `Updated` cells are UTC stamps: converted to their ET date before they set the window;
#   - pairs are formed inside one LEG: a new leg starts when `end` changes or the cumulative volume falls
#     (an event pin logs its top or current leg); a same-end leg switch to a higher-volume leg is NOT
#     detectable from the log, so event-pin pairs carry "event pin: confirm same leg";
#   - CANNOT-EVALUATE and UNKNOWN lines are counted apart from touches; Watch (>5) is not scanned.
# ---------------------------------------------------------------------------------------------
VX = os.path.join(WB, "VX.tsv")
LIQ_MIN = 5000.0
NYSE_CLOSED = {dt.date(2026, m, d) for m, d in
               [(1, 1), (1, 19), (2, 16), (4, 3), (5, 25), (6, 19), (7, 3), (9, 7), (11, 26), (12, 25)]}
# 2027: weekend holidays move to the Friday before (6/19 -> 6/18, 12/25 -> 12/24) or the Monday after (7/4 -> 7/5).
NYSE_CLOSED |= {dt.date(2027, m, d) for m, d in
                [(1, 1), (1, 18), (2, 15), (3, 26), (5, 31), (6, 18), (7, 5), (9, 6), (11, 25), (12, 24)]}
NYSE_YEARS = {d.year for d in NYSE_CLOSED}
PERIMETER = ("scope: ODDS_LOG.tsv rows only; CLOB pairs and any other evidence are OUTSIDE this scan, "
             "and VX-ORC-07 Watch (>5) is not scanned, so read the VX-ORC-07 row itself before calling a state clean")
WATCHLIST = os.path.join(HERE, "..", "watchlist.tsv")
READ_BANDS = [  # (row, slug test, [(test, label)])
    ("VX-ORC-04", lambda s: s.startswith("will-wti-reach-110-in-"),
     [(lambda p: p >= 60.0, "Critical-arming read >= 60.0"), (lambda p: p >= 40.0, "Alert-arming read >= 40.0")]),
    ("VX-ORC-06", lambda s: s == "ai-industry-downturn-by-december-31-2026-857",
     [(lambda p: p > 40.0, "Alert read > 40"), (lambda p: p > 30.0, "Watch read > 30")]),
    ("VX-ORC-12", lambda s: s.startswith("will-the-fed-increase-interest-rates-by-25-bps-after-the-december-2026"),
     [(lambda p: p < 50.0, "de-alert leg read < 50.0")]),
]
GRADED_ROWS = ("VX-ORC-04", "VX-ORC-06", "VX-ORC-07", "VX-ORC-12")


def _f(x):
    """A cell as a finite float, else None. 'nan'/'inf' are None (PROME read 12/11 residue 1: a 'nan' volume
    parsed as a number would let a leg change print untagged)."""
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def updated_et_date(cell):
    """A VX `Updated` cell is a UTC stamp ('2026-11-30T22:5xZ'; minutes may be fuzzed). Return its ET date.
    A bare date (no hour) is taken as written."""
    cell = cell.strip()
    if len(cell) >= 13 and cell[10] == "T" and cell[11:13].isdigit():
        t = dt.datetime.strptime(cell[:13], "%Y-%m-%dT%H").replace(tzinfo=dt.timezone.utc)
        return t.astimezone(ET).date()
    return dt.date.fromisoformat(cell[:10])


def last_graded_date():
    """Oldest `Updated` ET date among the graded rows = the earliest point not yet graded by ORACLE."""
    dates = []
    with open(VX, newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["ID"] in GRADED_ROWS and not r["Current"].startswith("RETIRED"):  # a retired row is never bumped again
                dates.append(updated_et_date(r["Updated"]))
    return min(dates) if dates else None


def event_slugs():
    """Slugs pinned as type `event` in watchlist.tsv (their logged row is a chosen leg, not one market)."""
    out = set()
    if os.path.exists(WATCHLIST):
        with open(WATCHLIST) as fh:
            for line in fh:
                c = line.rstrip("\n").split("\t")
                if len(c) >= 3 and not line.startswith("#") and c[1].strip() == "event":
                    out.add(c[2].strip())
    return out


def band_scan(since):
    """Returns sorted (t, kind, line); kind = TOUCH (grade it) | CANNOT (no calendar) | UNKNOWN (no 48h pair)."""
    rows = []
    with open(ODDS, newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            p, liq = _f(r["yes_prob"]), _f(r["liquidity"])
            if p is None:
                continue
            t = dt.datetime.strptime(r["ts"], "%Y-%m-%dT%H:%MZ").replace(tzinfo=dt.timezone.utc)
            rows.append((t, r["slug"], r["label"], p * 100, liq, r.get("end", ""), _f(r.get("volume"))))
    start = dt.datetime.combine(since, dt.time(), ET)
    touches = []
    # Read bands: first row per slug per ET business day.
    seen, no_calendar = set(), set()
    for t, slug, label, p, liq, _end, _vol in sorted(rows):
        d = t.astimezone(ET).date()
        if (slug, d) in seen:
            continue
        seen.add((slug, d))
        if t < start or d.weekday() >= 5:
            continue
        if d.year not in NYSE_YEARS:
            if d not in no_calendar:
                no_calendar.add(d)
                touches.append((t, "CANNOT", f"CANNOT-EVALUATE  {d}: no NYSE holiday calendar for {d.year} in NYSE_CLOSED; "
                                   "reads on this date are not scored (add the year's holidays)"))
            continue
        if d in NYSE_CLOSED:
            continue
        for row, test, bands in READ_BANDS:
            if test(slug):
                for hit, name in bands:
                    if hit(p):
                        thin = "" if (liq or 0) >= LIQ_MIN else f" ⚠️ THIN liq ${liq or 0:,.0f}: not a qualified read"
                        touches.append((t, "TOUCH", f"{row}  {d} read {p:.2f} ({slug[:48]}) — {name}{thin}"))
                        break
    # 48h pairs (VX-ORC-07), both rows liq >= $5K, same leg, ending inside the window.
    ev = event_slugs()
    by = {}
    for t, slug, label, p, liq, end, vol in sorted(rows):
        if liq is not None and liq >= LIQ_MIN:
            by.setdefault(slug, []).append((t, p, liq, label, end, vol))
    segs = []  # (slug, leg rows)
    for slug, L in by.items():
        cur = [L[0]]
        for prev, x in zip(L, L[1:]):
            new_leg = x[4] != prev[4] or (x[5] is not None and prev[5] is not None and x[5] < prev[5] - 1.0)
            if new_leg:
                segs.append((slug, cur)); cur = []
            cur.append(x)
        segs.append((slug, cur))
    gaps = {}
    for slug, L in segs:
        for a, b in zip(L, L[1:]):
            if b[0] >= start and b[0] - a[0] > dt.timedelta(hours=48):
                gaps.setdefault((a[0], b[0]), []).append((b[1] - a[1], a[3]))
    for i in range(1, len(segs)):  # consecutive segments of one slug = a leg switch
        (s0, L0), (s1, L1) = segs[i - 1], segs[i]
        if s0 == s1 and L1[0][0] >= start:
            touches.append((L1[0][0], "UNKNOWN", f"UNKNOWN  VX-ORC-07  {L0[-1][0]:%m-%dT%H:%MZ} -> {L1[0][0]:%m-%dT%H:%MZ}  leg or end-date change "
                                                f"on {L1[0][3][:40]} (end {L0[-1][4]} -> {L1[0][4]}): not differenced; "
                                                "grade the new leg from CLOB if it matters"))
    for (ta, tb), mv in gaps.items():
        big = max(mv, key=lambda m: abs(m[0]))
        touches.append((tb, "UNKNOWN", f"UNKNOWN  VX-ORC-07  {ta:%m-%dT%H:%MZ} -> {tb:%m-%dT%H:%MZ}  {len(mv)} pin(s) with no "
                                       f"log pair inside 48h (largest move across the gap {big[0]:+.1f}pp {big[1][:40]}): "
                                       "grade this span from CLOB prices-history, not from this scan"))
    for slug, L in segs:
        cands = []
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if L[j][0] - L[i][0] > dt.timedelta(hours=48):
                    break
                mv = round(L[j][1] - L[i][1], 6)  # 56.0 -> 46.0 is exactly 10.0, not > 10 (float residue, 2026-12-19)
                if abs(mv) > 10.0 and L[j][0] >= start:
                    cands.append((abs(mv), L[i], L[j], mv))
        kept = []
        for c in sorted(cands, key=lambda c: -c[0]):
            if all(not (c[1][0] < k[2][0] and k[1][0] < c[2][0]) or (c[3] > 0) != (k[3] > 0) for k in kept):
                kept.append(c)
        for _, a, b, mv in kept:
            band = "Critical >20" if abs(mv) > 20 else "Alert >10"
            note = "  (event pin: confirm same leg)" if slug in ev else ""
            if not note and any(x[5] is None for x in L if a[0] <= x[0] <= b[0]):
                # Repair 2026-12-05 (PROME packet 12/04, reader ledger PROME/reports/2026-12-04_repairs-check/):
                # a blank volume disables the falling-volume leg test, so a market-pin pair across it is tagged too.
                note = "  (volume blank: leg change not testable, confirm same leg)"
            touches.append((b[0], "TOUCH", f"VX-ORC-07  {a[0]:%m-%dT%H:%MZ} -> {b[0]:%m-%dT%H:%MZ}  {mv:+.1f}pp  "
                                  f"{a[1]:.1f} -> {b[1]:.1f}  min liq ${min(a[2], b[2]):,.0f}  {a[3][:40]} — {band}{note}"))
    return sorted(touches)


def bands_main(argv):
    since = None
    if "--since" in argv:
        since = dt.date.fromisoformat(argv[argv.index("--since") + 1])
    elif os.path.exists(VX):
        since = last_graded_date()
    if since is None:
        print("BAND-SCAN CANNOT-EVALUATE: no --since and no VX.tsv Updated dates"); return
    lines = band_scan(since)
    print(f"\nORACLE band-touch scan (read-only) — since {since} ET (oldest Updated on the live rows of "
          f"{', '.join(GRADED_ROWS)}, read as ET dates{'; --since given' if '--since' in argv else ''})")
    for _, _, line in lines:
        print("  " + line)
    n = {k: sum(1 for _, kind, _ in lines if kind == k) for k in ("TOUCH", "CANNOT", "UNKNOWN")}
    extra = (f"; {n['UNKNOWN']} UNKNOWN span(s) with no 48h log pair" if n["UNKNOWN"] else "") + \
            (f"; {n['CANNOT']} CANNOT-EVALUATE date(s)" if n["CANNOT"] else "")
    if n["TOUCH"]:
        print(f"BAND-SCAN {n['TOUCH']} TOUCH(ES) since {since}{extra}: grade each touch on its VX row, route per the "
              f"signal table (48h >10pp -> PROME triage), then bump the row's Updated. ({PERIMETER})")
    else:
        print(f"BAND-SCAN 0 touches since {since}{extra}" + (" (0 is NOT clean across an UNKNOWN span)" if extra else "")
              + f" ({PERIMETER}).")


if __name__ == "__main__":
    rc = main()
    if "--no-bands" not in sys.argv:
        try:
            bands_main(sys.argv)
        except Exception as e:  # the ran-check's rc must not depend on the scan
            print(f"BAND-SCAN ERROR {type(e).__name__}: {e} — the ran-check result above stands")
    sys.exit(rc)
