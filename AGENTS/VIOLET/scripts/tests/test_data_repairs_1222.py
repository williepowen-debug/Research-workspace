#!/usr/bin/env python3
"""Offline checks for the 2026-12-22 data-tool repairs: yen dating, CFTC parsing, what settle_ledgers owes."""
import sys
from datetime import date
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import cftc_cot as c, jpy_vol as j, move as m, settle_ledgers as s

n = 0
def check(ok, label):
    global n
    if not ok:
        print("FAIL", label); sys.exit(1)
    n += 1

# yen: the vendor's daily bar dated D holds D-1's close; hourly wins; the newest session is supplied
d = pd.Series([1., 2., 3., 4.], index=pd.DatetimeIndex(["2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18"]))
h = pd.Series([30., 99., 40.], index=pd.DatetimeIndex(["2026-12-17 16:00", "2026-12-17 18:00", "2026-12-18 16:00"]).tz_localize("America/New_York"))
got = {str(k.date()): v for k, v in j.ny_closes(d, h, date(2026, 12, 18)).items()}
check(got == {"2026-12-15": 2., "2026-12-16": 3., "2026-12-17": 30., "2026-12-18": 40.}, f"yen session dates {got}")
check(max(j.ny_closes(d, h, date(2026, 12, 17)).index) == pd.Timestamp("2026-12-17"), "yen as-of cut")

# CFTC: a missing field raises, never a silent zero
rec = {"report_date_as_yyyy_mm_dd": "2026-12-16T00:00:00.000", "open_interest_all": "10"}
rec |= {f: str(i) for i, pair in enumerate(c.API_FIELDS.values()) for f in pair}
check(c.parse_api(rec)["report_date"] == "2026-12-16" and c.parse_api(rec)["lev_money_net"] == 0, "CFTC record")
del rec["lev_money_positions_long"]
try:
    c.parse_api(rec); check(False, "missing CFTC field must raise")
except KeyError:
    check(True, "")

# settle: provisional rows are owed, settled ones are not, a ledger is never extended backwards
ok = {"basis": "SETTLE", "m1m2_settle_date": "2026-12-21"}
books = {"VX_DAILY": {"2026-12-18": {}, "2026-12-21": ok}, "IMPLIED_CORR": {"2026-12-21": ok}, "CHEAP_TAIL": {"2026-12-21": {}},
         "OVX": {"2026-12-21": {}}, "JPY_VOL": {"2026-12-21": {}}}
check(s.owed("2026-12-21", books) == [], "settled session owes nothing")
check(s.owed("2026-12-18", books) == ["VX_DAILY"], "older session: only the ledger that had started")
books["OVX"]["2026-12-21"] = {"vix": "17.35"}; books["CHEAP_TAIL"]["2026-12-21"] = {"vix": "17.0"}; ok["vix"] = "17.0"
check(s.owed("2026-12-21", books, 17.0) == ["OVX"], "a vendor VIX in OVX is owed the official close")
books["IMPLIED_CORR"]["2026-12-21"] = {"basis": "TICK"}
check(s.owed("2026-12-21", books) == ["IMPLIED_CORR"], "provisional row is owed")
hist = {"vix": {"2026-12-24": 1, "2026-12-25": 1}, "skew": {"2026-12-24": 1}}
check(s.posted_sessions(hist, 5) == ["2026-12-24"], "holiday VIX print is not a session")

# MOVE: a refusal today blocks a second try; an unreadable record blocks too
import tempfile
with tempfile.TemporaryDirectory() as td:
    m.STOP_FILE = Path(td) / "s"; calls = []
    m.urllib.request.urlopen = lambda *a, **k: calls.append(1) or (_ for _ in ()).throw(RuntimeError("net"))
    for txt in (f"STOPPED {date.today().isoformat()}T09:00: x", "garbled"):
        m.STOP_FILE.write_text(txt)
        try:
            m.fetch_primary(); check(False, "must stop")
        except m.SourceStop:
            check(not calls, "no request while stopped")
print(f"ALL {n} CHECKS PASSED")
