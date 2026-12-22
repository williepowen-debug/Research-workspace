#!/usr/bin/env python3
"""Offline tests for AGENTS/WATT/tape_scan.py against saved DM2 / EIA-930 payloads.

Run from anywhere:  .venv/bin/python3 AGENTS/WATT/tests/test_tape_scan.py
Each case names the acceptance condition it shows
(proposals/2026-11-16_TAPE_SCAN_ACCEPTANCE.md). No network call is made.
"""
import io
import json
import sys
import tempfile
import urllib.error
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import tape_scan as ts  # noqa: E402

SRC = HERE / "sources"
UNV = SRC / "2026-10-29" / "dm2-fivemin-1023-1029.json"
VER = SRC / "2026-11-05" / "dm2-fivemin-verified-1023-1027.json"
DEM = SRC / "2026-10-29" / "eia930-pjm-demand-0901-1028-2026.json"
UTC = timezone.utc


def t(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M").replace(tzinfo=ts.EPT).astimezone(UTC)


class Args:
    def __init__(self, unv=UNV, ver=VER, dem=DEM, retention=15.0):
        self.replay_unverified, self.replay_verified = str(unv), (str(ver) if ver else None)
        self.replay_demand, self.retention_days = (str(dem) if dem else None), retention


def run(cutoff, now, **kw):
    fetch_fn, demand_fn = ts.replay_fetchers(Args(**kw), t(now))
    calls = []

    def counted(feed, s, e):
        calls.append(feed)
        return fetch_fn(feed, s, e)
    rc, lines = ts.scan(t(cutoff), t(now), counted, demand_fn)
    return rc, "\n".join(lines), calls


RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond)))
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if not cond and detail else ""))


# A1/A2 — the replay the brief asks for
rc, out, calls = run("2026-10-24T00:00", "2026-10-28T23:59")
check("A1/A2 replay 10/24-10/28 finds the 10/27 18:50-19:00 run",
      rc == 1 and "RUN 2026-10-27 18:50 to 19:00 EPT, 3 prints" in out
      and "$2,026.73 / $1,970.77 / $2,297.21" in out, out)
check("A2 demand limb matches the 10/29 grade (97.9 / 99.8 / 100.3, MET both)",
      "10-27T22Z 97.9%" in out and "10-27T23Z 99.8%" in out and "10-28T00Z 100.3%" in out
      and "FIRED-ON-LETTER pre-grade" in out, out)
check("A4 at most 2 DM2 calls", len(calls) <= 2, str(calls))

# A1 ordinary quiet window: one call, rc 0
rc, out, calls = run("2026-10-28T01:00", "2026-10-28T23:59")
check("A1 ordinary quiet day: rc 0, one call, null meaning printed",
      rc == 0 and calls == [ts.UNVERIFIED] and "says nothing" in out, f"rc={rc} calls={calls}")

# A4 gap longer than both feeds hold here
rc, out, calls = run("2026-10-10T00:00", "2026-10-28T23:59")
check("A4 long gap: head span UNKNOWN, rc 2, run still reported",
      rc == 2 and "UNKNOWN span 2026-10-09 23:00" in out and "RUN 2026-10-27 18:50" in out
      and calls == [ts.UNVERIFIED, ts.VERIFIED], f"rc={rc} calls={calls}\n{out}")

# A5 cutoff unreadable: no API call, rc 2
now = t("2026-11-16T14:00")
for label, text in [("missing", "no line here"),
                    ("duplicated", "**Tape cutoff (machine-read):** 2026-11-14T11:00 EPT\n"
                                   "**Tape cutoff (machine-read):** 2026-11-13T11:00 EPT"),
                    ("garbage", "**Tape cutoff (machine-read):** November 14 11:00 EPT"),
                    ("future", "**Tape cutoff (machine-read):** 2026-11-17T11:00 EPT")]:
    try:
        ts.read_cutoff(text, now)
        check(f"A5 cutoff {label} raises", False)
    except ts.CutoffError:
        check(f"A5 cutoff {label} raises", True)
with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
    f.write("STATUS without the line\n")
buf = io.StringIO()
with redirect_stdout(buf):
    rc = ts.main(["--status", f.name])
check("A5 main(): unreadable cutoff => rc 2, 'No API call made'",
      rc == 2 and "No API call made" in buf.getvalue(), buf.getvalue())
Path(f.name).unlink()
cut, raw = ts.read_cutoff("x\n**Tape cutoff (machine-read):** 2026-11-14T11:00 EPT (unverified 5-min)\n", now)
check("A5 well-formed cutoff parses to 16:00Z", cut == datetime(2026, 11, 14, 16, 0, tzinfo=UTC), str(cut))

# A6 refusal / rate limit / truncation
for code in (401, 429):
    def refuse(feed, s, e, code=code):
        raise urllib.error.HTTPError("u", code, "refused", {}, None)
    rc, lines = ts.scan(t("2026-10-27T00:00"), t("2026-10-28T00:00"), refuse, lambda h: [])
    out = "\n".join(lines)
    check(f"A6 HTTP {code} => rc 2 UNKNOWN, never clean",
          rc == 2 and "UNKNOWN span" in out and "0 price-limb runs" not in out, out)
rc, lines = ts.scan(t("2026-10-27T00:00"), t("2026-10-28T00:00"),
                    lambda f, s, e: {"items": [], "totalRows": 288}, lambda h: [])
check("A6 silent truncation (totalRows > rows) => rc 2", rc == 2 and "truncation" in "\n".join(lines))

# A7 fire straddling the cutoff, beginning before the scan start, and still running
rc, out, _ = run("2026-10-27T18:55", "2026-10-27T23:59")
check("A7 run straddling the cutoff is found whole and labelled",
      rc == 1 and "RUN 2026-10-27 18:50 to 19:00" in out and "STRADDLES THE CUTOFF" in out, out)
rc, out, _ = run("2026-10-27T19:55", "2026-10-27T23:59")
check("A7 run already under way at the scan start is labelled",
      "BEGAN AT OR BEFORE SCAN START" in out and "RUN 2026-10-27 18:55 to 19:00" in out, out)
rc, out, _ = run("2026-10-27T12:00", "2026-10-27T19:02")
check("A7 run including the latest print is labelled RUNNING",
      rc == 1 and "RUNNING AT LATEST PRINT" in out, out)

# A8 a missing stamp inside the run
d = json.load(open(UNV))
d["items"] = [r for r in d["items"] if r["datetime_beginning_ept"] != "2026-10-27T18:55:00"]
holed = Path(tempfile.mkstemp(suffix=".json")[1])
holed.write_text(json.dumps(d))
rc, out, calls = run("2026-10-27T12:00", "2026-10-27T23:59", unv=holed)
check("A8 hole beside $1,000 prints is filled from the verified feed (call 2)",
      rc == 1 and calls == [ts.UNVERIFIED, ts.VERIFIED] and "RUN 2026-10-27 18:50 to 19:00" in out
      and "unverified/verified" in out, out)
rc, out, calls = run("2026-10-27T12:00", "2026-10-27T23:59", unv=holed, ver=None)
check("A8 same hole with the verified call failing => edge prints REVIEW + UNKNOWN span, rc 2",
      rc == 2 and "NEIGHBOUR INTERVAL MISSING" in out and "UNKNOWN span 2026-10-27 18:55" in out
      and "ALSO REVIEW" in out, out)
holed.unlink()

# A8 stale tail
rc, out, _ = run("2026-10-29T00:00", "2026-10-29T23:59")
check("A8 tape ending >60 min before now => tail UNKNOWN, rc 2",
      rc == 2 and "UNKNOWN span 2026-10-29 13:30" in out, out)

# demand source failing does not hide the run
rc, out, _ = run("2026-10-27T12:00", "2026-10-27T23:59", dem=None)
check("A2 demand fetch failing => run still REVIEW, demand limb UNKNOWN",
      rc == 1 and "demand limb UNKNOWN" in out and "PRICE LIMB ONLY (demand UNKNOWN)" in out, out)

# A3 levels are imported, not retyped
src = (HERE / "tape_scan.py").read_text()
check("A3 no $1,000 / $500 literal in tape_scan.py logic",
      "1000.0" not in src and "500.0" not in src and "from power_watch import LMP_ORANGE, LMP_RED" in src)

# ---- Repair of 2026-12-18 (proposals/2026-12-18_TAPE_SCAN_REPAIR_ACCEPTANCE.md, R1-R10) ----
# These drive scan() with raw listings, so the order and the raw prices are what a live call returns.
NOV1_UNV = SRC / "2026-11-05" / "dm2-fivemin-1029-1105.json"            # newest first
NOV1_VER = SRC / "2026-11-05" / "dm2-fivemin-verified-1028-1105.json"   # oldest first
S = "datetime_beginning_ept"


def raw_scan(items, cutoff, now, verified=None, total="len"):
    calls = []

    def fetch(feed, s, e):
        calls.append(feed)
        rows = items if feed == ts.UNVERIFIED else verified
        if rows is None:
            raise ValueError("no verified payload")
        pay = {"items": rows}
        if total is not None:
            pay["totalRows"] = len(rows) if total == "len" else total
        return pay
    rc, lines = ts.scan(t(cutoff), t(now), fetch, lambda h: [])
    return rc, "\n".join(lines), calls


def quiet(day="2026-12-10", over=None, drop=(), reverse=False):
    """$40 tape 11:00 to 23:55, `over` = {HH:MM: price}."""
    rows = []
    for k in range(11 * 12, 24 * 12):
        hm = f"{k // 12:02d}:{k % 12 * 5:02d}"
        if hm not in drop:
            rows.append({S: f"{day}T{hm}:00", "total_lmp_rt": (over or {}).get(hm, 40.0)})
    return rows[::-1] if reverse else rows


def q(items, **kw):
    return raw_scan(items, "2026-12-10T12:00", "2026-12-10T23:58", **kw)


def row(hm, price, **kw):
    return {S: f"2026-12-10T{hm}:00", "total_lmp_rt": price, **kw}


# R1 — two UTC-adjacent $1,500 prints at each edge of the repeated hour, both listing orders
def nov1(path, marks):
    items = [dict(r) for r in json.load(open(path))["items"] if "2026-10-31T22" <= r[S] <= "2026-11-01T12"]
    asc = items if items[0][S] < items[-1][S] else items[::-1]
    for r in asc:
        r["total_lmp_rt"] = min(r["total_lmp_rt"], 900.0)   # silence the real 00:25 spike
    for stamp, copy in marks:                               # copy 0 = EDT, 1 = EST
        [r for r in asc if r[S][:16] == stamp][copy]["total_lmp_rt"] = 1500.0
    return items


EDGES = {"EDT 00:55 + EDT 01:00": [("2026-11-01T00:55", 0), ("2026-11-01T01:00", 0)],
         "EDT 01:55 + EST 01:00": [("2026-11-01T01:55", 0), ("2026-11-01T01:00", 1)],
         "EST 01:55 + EST 02:00": [("2026-11-01T01:55", 1), ("2026-11-01T02:00", 0)]}
for feed, path in (("newest first", NOV1_UNV), ("oldest first", NOV1_VER)):
    for label, marks in EDGES.items():
        rc, out, _ = raw_scan(nov1(path, marks), "2026-11-01T00:00", "2026-11-01T12:05")
        check(f"R1 {feed}: run at {label} => rc 1", rc == 1 and "2 prints" in out, out)
    rc, out, _ = raw_scan(nov1(path, []), "2026-11-01T00:00", "2026-11-01T12:05")
    check(f"R1 {feed}: quiet fall-back night => rc 0, nothing unreadable", rc == 0 and "UNREADABLE" not in out, out)
rc, out, _ = raw_scan(nov1(NOV1_UNV, [("2026-11-01T01:55", 0), ("2026-11-01T01:55", 1)]),
                      "2026-11-01T00:00", "2026-11-01T12:05")
check("R1 two lone prints one hour apart are not joined into a run", rc == 0 and "2 prints" not in out, out)
tied = sorted(nov1(NOV1_UNV, EDGES["EDT 01:55 + EST 01:00"]), key=lambda r: r[S])
rc, out, _ = raw_scan(tied, "2026-11-01T00:00", "2026-11-01T12:05")
check("R1 copies listed side by side (order forces nothing) => rc 2", rc == 2 and "listing order" in out, out)
one = [r for i, r in enumerate(nov1(NOV1_VER, [])) if not (r[S][:16] == "2026-11-01T01:30" and r["total_lmp_rt"] < 50)]
rc, out, _ = raw_scan(one, "2026-11-01T00:00", "2026-11-01T12:05")
check("R1 one copy absent: the other is still placed by its neighbours", "UNREADABLE" not in out and rc == 0, out)
rc, out, _ = raw_scan(tied, "2026-11-01T00:00", "2026-11-01T12:05",
                      verified=nov1(NOV1_VER, EDGES["EDT 01:55 + EST 01:00"]))
check("R1/R4 unplaced hour is filled from the verified feed and the run found", rc == 1 and "2 prints" in out, out)

# R2 — repeated stamps
RUN = {"14:00": 1500.0, "14:05": 1500.0}
base = quiet(over=RUN)
for where, items in (("after", base + [row("14:05", 900.0)]), ("before", [row("14:05", 900.0)] + base)):
    rc, out, _ = q(items)
    check(f"R2 disagreeing copy listed {where} => rc 2, named", rc == 2 and "two prices for one interval" in out, out)
rc, out, _ = q(base + [row("14:05", 1500.0)])
check("R2 identical copy => still the same run, rc 1", rc == 1 and "2 prints" in out, out)
rc, out, _ = q(base + [row("14:05", 55.0, pnode_id=99)])
check("R2 row for another node => call fails, rc 2", rc == 2 and "other pricing node" in out, out)
rc, out, _ = q([dict(r, pnode_id=1) for r in base])
check("R2 rows naming our own node are accepted", rc == 1, out)
rc, out, _ = q(quiet(over={**RUN, "18:00": 45.0}) + [row("18:00", 46.0)])
check("R4 conflict elsewhere does not hide a real run", rc == 2 and "2 prints" in out and "ALSO REVIEW" in out, out)
rc, out, calls = q(base + [row("14:05", 900.0)], verified=quiet(over=RUN))
check("R4 conflict settled by the verified feed => rc 1", rc == 1 and ts.VERIFIED in calls, out)

# R3 — prices that are not finite numbers
for bad in (float("nan"), "NaN", float("inf"), None, "abc", ""):
    rc, out, _ = q(quiet(over={"14:00": 1500.0, "14:05": bad, "14:10": 1500.0}))
    check(f"R3 {bad!r} between two $1,500 prints => rc 2", rc == 2 and "not a finite number" in out, out)
rc, out, _ = q(quiet(over={"14:05": float("nan")}))
check("R4 lone NaN between two $40 prints => rc 2", rc == 2, out)
for hm in ("11:00", "23:55"):
    rc, out, _ = q(quiet(over={hm: float("nan")}))
    check(f"R4 NaN at the {'first' if hm == '11:00' else 'last'} interval => rc 2", rc == 2, out)
rc, out, _ = q(quiet(over={"14:05": float("nan")}) + [row("14:05", 40.0)])
check("R2+R3 copy pair, one NaN => rc 2", rc == 2, out)
rc, out, _ = q(quiet(over={k: float("nan") for k in (r[S][11:16] for r in quiet())}))
check("R3 every price NaN => rc 2, no crash", rc == 2, out)
rc, out, _ = q(quiet(drop=("14:05",)))
check("neighbour: one interval simply not sent between two $40 prints => rc 0 as before", rc == 0, out)

# R5 — the unread tail and the feed are stated
rc, out, _ = q(quiet(drop=tuple(f"23:{m:02d}" for m in range(5, 60, 5))))
check("R5 rc 0 with a 58-minute tail says so", rc == 0 and "the 58 min after that last print, up to the scan, are NOT read" in out
      and "UNVERIFIED FEED ONLY" in out.splitlines()[-1]
      and "unverified feed alone" in out and "whole span" not in out, out)

# R7 — totalRows
for tot in ("9999", 9999.0, None, "many"):
    rc, out, _ = q(quiet(), total=tot)
    check(f"R7 totalRows {tot!r} => rc 2", rc == 2, out)
rc, out, _ = q(quiet(), total=str(len(quiet())))
check("R7 totalRows as a correct string => rc 0", rc == 0, out)

# R6 — no silent live call
real = ts.dm2_live_fetcher
for argv in (["--replay-verified", str(VER)], ["--replay-demand", str(DEM)], ["--now", "2026-12-15T16:05"]):
    live = []
    ts.dm2_live_fetcher = lambda key: (lambda *x: live.append(x) or {"items": [], "totalRows": 0})
    err = io.StringIO()
    try:
        with redirect_stdout(io.StringIO()), redirect_stderr(err):
            code = ts.main(["--cutoff", "2026-12-15T16:05", *argv])
    except SystemExit as e:
        code = e.code
    check(f"R6 {argv[0]} alone => exit 2, no request", code == 2 and not live and "need --replay" in err.getvalue())
ts.dm2_live_fetcher = real

# R9 — cutoff marker variants
GOOD = "**Tape cutoff (machine-read):** 2026-11-14T11:00 EPT\n"
for label, extra in (("indented", "  " + GOOD), ("bulleted", "- " + GOOD), ("mid-line", "see " + GOOD)):
    try:
        ts.read_cutoff(GOOD + extra, now)
        check(f"R9 second marker, {label} => refused", False)
    except ts.CutoffError:
        check(f"R9 second marker, {label} => refused", True)
for mins, ok in ((9, True), (11, False)):
    stamp = (now + timedelta(minutes=mins)).astimezone(ts.EPT).strftime("%Y-%m-%dT%H:%M")
    try:
        ts.read_cutoff(f"**Tape cutoff (machine-read):** {stamp} EPT", now)
        got = True
    except ts.CutoffError:
        got = False
    check(f"R9 cutoff {mins} min ahead => {'accepted' if ok else 'refused'}", got == ok)

# R8/R10 — replay keeps the saved order; the 12/15 gap grade; spring forward
rc, out, _ = run("2026-10-31T23:00", "2026-11-01T12:00", unv=NOV1_UNV, ver=NOV1_VER)
check("R8 replay of the newest-first file across the fall-back hour reads clean", "UNREADABLE" not in out and
      "UNKNOWN span" not in out, out)
D15 = SRC / "2026-12-15"
rc, out, _ = run("2026-11-14T11:00", "2026-12-15T16:05", unv=D15 / "dm2-fivemin-unverified-1130-1215.json",
                 ver=D15 / "dm2-fivemin-verified-1113-1215.json",
                 dem=SRC / "2026-11-19" / "eia930-pjm-demand-1021-1119-2026.json")
check("R10 12/15 gap grade unchanged: one run, 11/17 07:00 to 07:30, 7 prints", rc == 1 and "2+ consecutive 5-min prints): 1" in out
      and "RUN 2026-11-17 07:00 to 07:30 EPT, 7 prints" in out and "max $2,121.83" in out, out)
spring = []
for k in range(0, 12 * 12):
    if not 24 <= k < 36:                                    # 02:00 to 02:55 does not exist
        spring.append({S: f"2027-03-14T{k // 12:02d}:{k % 12 * 5:02d}:00",
                       "total_lmp_rt": 1500.0 if k in (23, 36) else 40.0})
rc, out, _ = raw_scan(spring, "2027-03-14T01:00", "2027-03-14T11:58")
check("spring forward: 01:55 and 03:00 are neighbours => run found, no hole", rc == 1 and "UNKNOWN span" not in out, out)

n_fail = sum(1 for _, ok in RESULTS if not ok)
print(f"\n{len(RESULTS) - n_fail} of {len(RESULTS)} checks passed")
sys.exit(1 if n_fail else 0)
