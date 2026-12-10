#!/usr/bin/env python3
"""Tests for walter_doctor.check_intake_liveness feed rating (WALTER 2026-12-10).

A feed marked degraded is LOW when a leg lost a few requests, MED when a leg failed outright
(nothing succeeded, or half or more failed), and MED when no per-leg counts exist (fail closed).
Run: python3 AGENTS/WALTER/tools/test_doctor_feed_degraded.py
"""
import datetime as dt
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import walter_doctor as w  # noqa: E402

LANE = "/home/willi/Research-Intake"
FAILS = 0


def run(job):
    global FAILS
    tmp = Path(tempfile.mkdtemp())
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (tmp / "liveness.json").write_text(json.dumps({"last_run_utc": now, "status": "ok",
                                                   "jobs": {"newsweep": job}}))
    real = w.Path
    w.Path = lambda p, *a: real(str(tmp)) if str(p) == LANE else real(p, *a)
    try:
        return [(lvl, msg) for lvl, msg in w.check_intake_liveness() if msg.startswith("feed ")]
    finally:
        w.Path = real


def leg(att, ok, fail):
    return {"requests": {"attempted": att, "succeeded": ok, "failed": fail}}


def check(name, got, level, fragment):
    global FAILS
    good = len(got) == 1 and got[0][0] == level and fragment in got[0][1]
    print(("PASS " if good else "FAIL ") + name, got)
    FAILS += not good


check("total failure is MED", run({"status": "degraded", "legs": {"google_news": leg(68, 0, 68)}}),
      w.MED, "0 of 68")
check("a few failures are LOW", run({"status": "degraded", "legs": {"google_news": leg(68, 64, 4),
                                                                      "rss": leg(4, 4, 0)}}),
      w.LOW, "64 of 68")
check("half failed is MED", run({"status": "degraded", "legs": {"google_news": leg(68, 34, 34)}}),
      w.MED, "34 of 68")
check("no counts stays MED", run({"status": "degraded"}), w.MED, "no per-leg request counts")
ok_feed = run({"status": "ok", "legs": {"google_news": leg(68, 68, 0)}})
print(("PASS " if not ok_feed else "FAIL ") + "ok feed is silent", ok_feed)
FAILS += bool(ok_feed)
sys.exit(1 if FAILS else 0)
