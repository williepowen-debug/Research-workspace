#!/usr/bin/env python3
"""cftc_cot.py source-stop guard (WQ-897 A). Offline: requests.get is replaced; no network.

Acceptance, in the defect's terms: an OLD stop must not block the desk for good, and a refusal
must never be followed by a second request the same ET day.
Neighbours: ordinary (no file) - overlap (stop written by another session today) - missing
information (unreadable record) - wrong owner: N/A, one desk owns this file - concurrent: covered
by the overlap case, the file is re-read before every request.
"""
import sys, tempfile
from datetime import timedelta
from pathlib import Path
from types import SimpleNamespace
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cftc_cot as c

n = 0
calls = []
def check(cond, label):
    global n
    if not cond:
        print("FAIL", label); sys.exit(1)
    n += 1
def serve(status, body):
    def get(url, timeout=None, headers=None):
        calls.append(url)
        check(headers == {"User-Agent": "research-bot/1.0"}, "client name unchanged")
        def rfs():
            if status >= 400:
                raise c.requests.HTTPError(str(status))
        return SimpleNamespace(status_code=status, content=body, text=body.decode(), raise_for_status=rfs)
    c.requests.get = get
def stopped(fn):
    try:
        fn()
    except c.SourceStop:
        return True
    return False

with tempfile.TemporaryDirectory() as td:
    c.STOP_FILE = Path(td) / "stop.txt"
    today = c.now_et(); old = today - timedelta(days=1)
    ok, chal = b'"X",261215,2026-12-15', b"<!DOCTYPE html><title>Just a moment...</title>"
    serve(200, ok); c.cftc_get("u", 1)
    check(len(calls) == 1 and not c.STOP_FILE.exists(), "ordinary: one request, no record written")
    c.STOP_FILE.write_text(f"STOPPED {old.isoformat()}: old\n"); c.cftc_get("u", 1)
    check(len(calls) == 2 and c.stop_state() == "OPEN", "old stop: one try, answered, open again")
    for status, body, label in ((403, chal, "challenge"), (200, chal, "challenge page on 200"), (429, b"", "rate refusal")):
        c.STOP_FILE.write_text(f"STOPPED {old.isoformat()}: old\n"); k = len(calls); serve(status, body)
        check(stopped(lambda: c.cftc_get("u", 1)), label + " raises")
        serve(200, ok)
        check(stopped(lambda: c.cftc_get("u", 1)) and len(calls) == k + 1, label + ": no second request today")
    c.STOP_FILE.write_text("garbled\n"); k = len(calls)
    check(stopped(lambda: c.cftc_get("u", 1)) and len(calls) == k, "unreadable record: no request")
    c.STOP_FILE.unlink(); serve(500, b"err")
    try:
        c.cftc_get("u", 1); check(False, "500 must raise")
    except c.requests.HTTPError:
        check(not c.STOP_FILE.exists(), "server error is not a stop")
print(f"ALL {n} CHECKS PASSED")
