#!/usr/bin/env python3
"""
MIDAS — CFTC COT gold puller (LEGACY futures-only), release-day safe.

Closes the long-standing "COT weekly-cadence leg" open item (SCRATCH carryover
since 2026-07-12).

WHY A RAW-FILE PULLER AND NOT SOCRATA (auto-memory
`finding_cftc_cot_raw_file_beats_socrata_lag`):
  - The Socrata dataset lags the 15:30 ET website post by ~15-60+ min. Worse,
    the RAW file itself lagged ~20 min on 2026-08-07. Both serve a clean 200
    carrying LAST week's vintage — the
    `finding_partitioned_source_returns_stale_window_at_200` shape, on a schedule.
  - => NEVER grade the first response after 15:30. Poll until the as-of date
    IN-ROW equals the expected Tuesday. `--expect YYYY-MM-DD` exits 3 (WAIT) on
    a stale vintage rather than returning a number.

GUARDS (each one bought by a real defect):
  1. CODE-KEYED extraction (088691), not name-keyed. Contract names get relabeled
     (the WTI "CRUDE OIL, LIGHT SWEET" -> "WTI-PHYSICAL" precedent).
  2. csv module, NOT naive comma-split — quoted market names contain commas and
     shift every field by +1.
  3. EXACT full-size contract only. A `like '%GOLD%'` filter mixes in MICRO GOLD
     and corrupted 6 of 15 weeks on MIDAS's first pull (2026-08-07, KB-036).
  4. TOTALS RECONCILIATION before any position number is read:
     OI == TotRept_long + NonRept_long, and == TotRept_short + NonRept_short.
     Fails loud (`finding_fail_loud_on_incomplete_data`).
  5. In-row report-date verification (`--expect`).

Usage:
  python3 cot_gold.py                      # latest vintage, whatever it is
  python3 cot_gold.py --expect 2026-08-11  # exit 3 (WAIT) unless in-row date matches
  python3 cot_gold.py --expect 2026-08-11 --poll 60 --max-wait 3600
"""
import argparse
import csv
from datetime import date, datetime
import io
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

URL = "https://www.cftc.gov/dea/newcot/deafut.txt"
GOLD_CODE = "088691"          # COMEX full-size gold. Micro gold is a DIFFERENT code.
GOLD_NAME_EXPECT = "GOLD - COMMODITY EXCHANGE INC."
UA = "research-bot/1.0"  # honest client name, WQ-735 (Will 2026-11-23); CFTC passed it 11/25. 403 w/o a UA

# Legacy futures-only short-format field indices.
F_NAME, F_DATE_YMD, F_CODE = 0, 2, 3
F_OI = 7
F_NC_LONG, F_NC_SHORT, F_NC_SPREAD = 8, 9, 10
F_COM_LONG, F_COM_SHORT = 11, 12
F_TOT_LONG, F_TOT_SHORT = 13, 14
F_NONREPT_LONG, F_NONREPT_SHORT = 15, 16


# Source order (12/11, session midas-5b). www.cftc.gov was on the fleet stop list from 12/09
# and this desk's boot contacted it at 16:03 ET 12/11 unaware; Will reopened the host the same
# day, 16:16 ET (WQ-897, PROME/proposals/2026-12-11_wq897-RULED.md: "If we are able to access
# the sites I want them to keep using them if it is useful to us"). So: fetch() reads the flat
# file first (it posts ahead of Socrata, finding_cftc_cot_raw_file_beats_socrata_lag). The guard
# stops on a CHALLENGE, never on the host name (root CLAUDE.md § Data Hygiene, Blocked sites,
# WQ-897 A): a 403/429/503, or an HTML body where the CSV should be, ends that request with no
# retry and appends a "stop" row to STOP_FILE (the log); for the rest of that day (this desk's
# session unit) the flat file is not contacted again, and on a later day it gets ONE ordinary
# logged try ("try" row; "answered" on success). The same call falls back to
# publicreporting.cftc.gov (dataset 6dca-aqww,
# legacy futures-only, a separate host). Each Socrata row is rebuilt into the flat file's
# short-format layout, so every guard below (code-keyed, exact name, totals reconciliation,
# reportable identity, --expect) runs unchanged on either source. The 12/01 and 12/08 rows
# agree exactly across the two. Socrata can lag the 15:30 ET release: a stale vintage is
# caught by --expect (exit 3) and by boot's consumed-ledger comparison, never graded as new.
STOP_FILE = __import__("pathlib").Path(__file__).resolve().parent / "sources" / "CFTC_FLATFILE_STOP.txt"
CHALLENGE_STATUS = {403, 429, 503}
SOCRATA_URL = "https://publicreporting.cftc.gov/resource/6dca-aqww.json"
# Socrata field -> legacy short-format index (field names as served 2026-12-11).
SOCRATA_FIELDS = {
    "market_and_exchange_names": F_NAME, "report_date_as_yyyy_mm_dd": F_DATE_YMD,
    "cftc_contract_market_code": F_CODE, "open_interest_all": F_OI,
    "noncomm_positions_long_all": F_NC_LONG, "noncomm_positions_short_all": F_NC_SHORT,
    "noncomm_postions_spread_all": F_NC_SPREAD,  # sic: the dataset's own spelling
    "comm_positions_long_all": F_COM_LONG, "comm_positions_short_all": F_COM_SHORT,
    "tot_rept_positions_long_all": F_TOT_LONG, "tot_rept_positions_short": F_TOT_SHORT,
    "nonrept_positions_long_all": F_NONREPT_LONG, "nonrept_positions_short_all": F_NONREPT_SHORT,
}


def socrata_to_legacy_text(records, codes):
    """Keep the newest row per requested code; rebuild each in the flat-file layout.
    A missing field raises: a renamed column must fail loud, never read as zero."""
    newest = {}
    for rec in records:
        code = str(rec.get("cftc_contract_market_code", "")).strip()
        if code in codes and (code not in newest or rec["report_date_as_yyyy_mm_dd"]
                              > newest[code]["report_date_as_yyyy_mm_dd"]):
            newest[code] = rec
    out = io.StringIO()
    w = csv.writer(out)
    for code in codes:
        if code not in newest:
            continue  # extraction's exactly-one-row guard reports the absence
        rec, row = newest[code], [""] * (F_NONREPT_SHORT + 1)
        for field, idx in SOCRATA_FIELDS.items():
            if field not in rec:
                raise RuntimeError(f"Public Reporting row for {code} lacks field {field!r}")
            row[idx] = str(rec[field]).strip()
        row[F_DATE_YMD] = row[F_DATE_YMD][:10]
        w.writerow(row)
    return out.getvalue()


def fetch_socrata(codes, url=SOCRATA_URL):
    q = urllib.parse.urlencode({
        "$where": "cftc_contract_market_code in(%s)" % ",".join(f"'{c}'" for c in codes),
        "$order": "report_date_as_yyyy_mm_dd DESC", "$limit": str(4 * len(codes))})
    text = fetch(f"{url}?{q}")
    return socrata_to_legacy_text(json.loads(text), tuple(codes))


class Challenge(RuntimeError):
    """The site refused or challenged this request: a stop, never a retry."""


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            status, body = r.status, r.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        if e.code in CHALLENGE_STATUS:
            raise Challenge(f"HTTP {e.code} from {url}") from e
        raise
    if status != 200:
        raise RuntimeError(f"HTTP {status} from {url}")
    if body.lstrip()[:1] == "<" and not url.endswith(".json"):
        raise Challenge(f"HTML where data was expected from {url}")
    return body


def _log(event, detail):
    with open(STOP_FILE, "a", encoding="utf-8") as fh:
        fh.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')}\t{event}\t"
                 f"{detail}\tclient {UA}\n")


def _stop_state():
    """none | stopped-today | stopped-earlier | open, from the LAST row of STOP_FILE."""
    if not STOP_FILE.exists():
        return "none"
    rows = [r.split("\t") for r in STOP_FILE.read_text(encoding="utf-8").splitlines() if r.strip()]
    if not rows:
        return "none"
    stamp, event = rows[-1][0], rows[-1][1]
    if event == "answered":
        return "open"
    if event in ("stop", "try") and stamp[:10] == datetime.now().astimezone().date().isoformat():
        return "stopped-today"
    return "stopped-earlier"


def fetch_flat_or_socrata(codes, url=URL):
    """One flat-file request unless STOP_FILE exists; on a challenge, record the stop and
    read Public Reporting instead. A plain network failure also falls back, without a stop."""
    state = _stop_state()
    if state != "stopped-today":
        if state == "stopped-earlier":
            _log("try", "one ordinary logged try after an earlier stop")
        try:
            body = _get(url)
            if state == "stopped-earlier":
                _log("answered", "open again (WQ-897 A)")
            return body
        except Challenge as e:
            _log("stop", f"{e}; no retry; tell PROME/Will (SITE_STOPS)")
            print(f"  ⚠️ CFTC flat file challenged ({e}); stop logged in {STOP_FILE.name}; "
                  "reading Public Reporting instead. Report it to PROME.", file=sys.stderr)
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            print(f"  CFTC flat file unreachable ({e}); reading Public Reporting instead.",
                  file=sys.stderr)
    return fetch_socrata(codes)


def fetch(url=None):
    if url is None:
        return fetch_flat_or_socrata((GOLD_CODE,))
    return _get(url)


def extract_gold(text):
    """Code-keyed extraction + totals reconciliation. Returns dict or raises."""
    rows = list(csv.reader(io.StringIO(text)))
    hits = [r for r in rows if len(r) > F_NONREPT_SHORT and r[F_CODE].strip() == GOLD_CODE]
    if len(hits) != 1:
        raise RuntimeError(
            f"expected exactly 1 row for contract code {GOLD_CODE}, got {len(hits)} "
            "(guard 1/3: code-keyed, full-size only)"
        )
    r = hits[0]
    name = r[F_NAME].strip()
    if GOLD_NAME_EXPECT not in name.upper():
        raise RuntimeError(f"code {GOLD_CODE} resolved to unexpected name {name!r}")

    def n(i):
        return int(float(r[i].strip()))

    d = {
        "report_date": r[F_DATE_YMD].strip(),
        "market": name,
        "oi": n(F_OI),
        "nc_long": n(F_NC_LONG),
        "nc_short": n(F_NC_SHORT),
        "nc_spread": n(F_NC_SPREAD),
        "com_long": n(F_COM_LONG),
        "com_short": n(F_COM_SHORT),
        "tot_long": n(F_TOT_LONG),
        "tot_short": n(F_TOT_SHORT),
        "nonrept_long": n(F_NONREPT_LONG),
        "nonrept_short": n(F_NONREPT_SHORT),
    }

    # GUARD 4 — totals reconciliation. Catches a field shift before any read.
    lhs = d["tot_long"] + d["nonrept_long"]
    rhs = d["tot_short"] + d["nonrept_short"]
    if lhs != d["oi"] or rhs != d["oi"]:
        raise RuntimeError(
            "TOTALS RECONCILIATION FAILED (field mapping suspect — do NOT read positions): "
            f"OI={d['oi']} totlong+nonrept={lhs} totshort+nonrept={rhs}"
        )
    # Legacy reportable identity: TotRept long = NC long + NC spread + Comm long
    if d["nc_long"] + d["nc_spread"] + d["com_long"] != d["tot_long"]:
        raise RuntimeError("reportable-long identity failed — field mapping suspect")

    d["net_nc"] = d["nc_long"] - d["nc_short"]
    d["net_over_oi"] = 100.0 * d["net_nc"] / d["oi"]
    return d


def report(d, verified=False):
    """verified=True ONLY when --expect actually ran and MATCHED. Without it the
    in-row date is reported but NOT checked against anything, so the line must
    not say 'verified' — green words certifying a check that never ran are the
    PAT-074 shape (DAEDALUS SFG sweep 2026-08-17, ACTION 1; built 2026-08-23).
    The reconciliation line below is unconditional and that is CORRECT: those
    guards raise on failure, so reaching this point IS the pass."""
    print(f"  market       : {d['market']}  (code {GOLD_CODE}, FULL-SIZE)")
    if verified:
        stamp = "as-of Tuesday, in-row verified"
    else:
        stamp = "as-of Tuesday, UNVERIFIED — pass --expect YYYY-MM-DD to check"
    print(f"  report date  : {d['report_date']}  ({stamp})")
    # Factual age, no release-calendar inference: a stale file serves a clean
    # 200 and looks identical to a fresh one. Days-old is the cheapest tell that
    # survives holiday-shifted release weeks, which a hardcoded cadence would not.
    try:
        age = (date.today() - datetime.strptime(d["report_date"], "%Y-%m-%d").date()).days
        flag = "  ⚠️ OLDER THAN A NORMAL WEEKLY CYCLE" if age > 10 else ""
        print(f"  in-row age   : {age}d before today{flag}")
    except Exception:  # noqa: BLE001
        print("  in-row age   : UNCOMPUTABLE (report_date unparseable)")
    print(f"  open interest: {d['oi']:,}")
    print(f"  NC long      : {d['nc_long']:,}")
    print(f"  NC short     : {d['nc_short']:,}")
    print(f"  NC spreading : {d['nc_spread']:,}")
    print(f"  NET NC long  : {d['net_nc']:,}")
    print(f"  net / OI     : {d['net_over_oi']:.2f}%")
    print(f"  nonreportable: long {d['nonrept_long']:,} / short {d['nonrept_short']:,}")
    print("  [reconciled: OI == TotRept + NonRept on BOTH sides; reportable-long identity OK]")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--expect", help="required in-row report date YYYY-MM-DD; exit 3 if stale")
    ap.add_argument("--poll", type=int, default=0, help="seconds between retries (0 = single shot)")
    ap.add_argument("--max-wait", type=int, default=3600)
    a = ap.parse_args()

    waited = 0
    while True:
        try:
            d = extract_gold(fetch())
        except Exception as e:
            print(f"  PULL/PARSE FAILED: {e}", file=sys.stderr)
            if a.poll and waited < a.max_wait:
                time.sleep(a.poll)
                waited += a.poll
                continue
            return 2

        if a.expect and d["report_date"] != a.expect:
            msg = (f"  WAIT — in-row vintage {d['report_date']} != expected {a.expect} "
                   "(stale file served as a clean 200; do NOT grade this)")
            if a.poll and waited < a.max_wait:
                print(f"{msg}  [waited {waited}s]", flush=True)
                time.sleep(a.poll)
                waited += a.poll
                continue
            print(msg, file=sys.stderr)
            report(d, verified=False)  # mismatch: the check ran and FAILED
            return 3

        print("=" * 72)
        print("  CFTC COT — LEGACY FUTURES-ONLY — COMEX GOLD (flat file, or Public Reporting on a challenge)")
        print("=" * 72)
        report(d, verified=bool(a.expect))  # True only if --expect ran and matched
        return 0


if __name__ == "__main__":
    sys.exit(main())
