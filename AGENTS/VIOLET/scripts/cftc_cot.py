#!/usr/bin/env python3
"""VIOLET CFTC COT — VIX futures positioning from the TFF report.

Source: CFTC Traders in Financial Futures (TFF), futures only, from the CFTC's public reporting
service (publicreporting.cftc.gov, dataset gpe5-46if), since 2026-12-22. www.cftc.gov, used before,
is on and off the fleet stop list. VIX futures contract code 1170E1. Every fetch is one request; no
release calendar is assumed (KB-VIO-243): we ask, and take what is newer than the ledger.

Output: workbook/COT_VIX.tsv — one row per report date with
positions, NETs, 3yr rolling percentiles for the three speculator categories
(lev_money, dealer, asset_mgr), and a flag derived from lev_money_net_pct3y.

Usage:
  .venv/bin/python3 AGENTS/VIOLET/scripts/cftc_cot.py             # fetch latest, append if new
  .venv/bin/python3 AGENTS/VIOLET/scripts/cftc_cot.py --backfill  # re-read everything from 2023
  .venv/bin/python3 AGENTS/VIOLET/scripts/cftc_cot.py --summary   # print latest reading, no fetch
  .venv/bin/python3 AGENTS/VIOLET/scripts/cftc_cot.py --boot      # same as no flag (boot.py calls it so)
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import urllib.parse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

SCRIPT_DIR = Path(__file__).resolve().parent
VIOLET_DIR = SCRIPT_DIR.parent
COT_TSV = VIOLET_DIR / "workbook" / "COT_VIX.tsv"
# Blocked sites (root CLAUDE.md § Data Hygiene, WQ-847 B + WQ-897 A, Will 2026-12-11): a stopped
# site may be tried with ONE ordinary request in a session; if it answers it is open again; a
# challenge or refusal is a stop again, with no second try that session. This file is the record:
#   first line "STOPPED <iso ET>"  same ET day -> no request · an earlier day -> one ordinary try
#   first line "OPEN <iso ET>"     the host answered; used like any other site
# The ET day stands in for the session (stricter when two sessions share a day).
# This record is for publicreporting.cftc.gov. CFTC_SOURCE_STOP.txt beside it is the old record for
# www.cftc.gov, which this script no longer contacts (2026-12-22).
STOP_FILE = VIOLET_DIR / "workbook" / "CFTC_API_STOP.txt"

API_URL = "https://publicreporting.cftc.gov/resource/gpe5-46if.json"   # TFF, futures only

VIX_CONTRACT_CODE = "1170E1"

API_FIELDS = {   # category -> (long field, short field); the service's own names, irregular as they are
    "dealer": ("dealer_positions_long_all", "dealer_positions_short_all"),
    "asset_mgr": ("asset_mgr_positions_long", "asset_mgr_positions_short"),
    "lev_money": ("lev_money_positions_long", "lev_money_positions_short"),
    "other": ("other_rept_positions_long", "other_rept_positions_short"),
    "nonrept": ("nonrept_positions_long_all", "nonrept_positions_short_all"),
}

OUTPUT_HEADER = [
    "report_date",
    "open_interest",
    "dealer_long", "dealer_short", "dealer_net",
    "asset_mgr_long", "asset_mgr_short", "asset_mgr_net",
    "lev_money_long", "lev_money_short", "lev_money_net",
    "other_long", "other_short", "other_net",
    "nonrept_long", "nonrept_short", "nonrept_net",
    "lev_money_net_pct3y",
    "dealer_net_pct3y",
    "asset_mgr_net_pct3y",
    "flag",
]

ROLLING_WEEKS = 156   # 3yr × 52 weeks
MIN_WEEKS_FOR_PCT = 26  # 6 months minimum before computing pct


def parse_api(a: dict) -> dict:
    """One service record -> ledger row. A missing field raises: never a silent zero."""
    out = {"report_date": a["report_date_as_yyyy_mm_dd"][:10], "open_interest": int(a["open_interest_all"])}
    for cat, (lo, sh) in API_FIELDS.items():
        out[f"{cat}_long"], out[f"{cat}_short"] = int(a[lo]), int(a[sh])
        out[f"{cat}_net"] = out[f"{cat}_long"] - out[f"{cat}_short"]
    return out


class SourceStop(RuntimeError):
    """The CFTC service challenged or refused; no further request this ET day."""


def now_et() -> datetime:
    return datetime.now(ZoneInfo("America/New_York"))


def stop_state() -> str:
    """OPEN | STOPPED_TODAY | STOPPED_EARLIER. An unreadable record counts as STOPPED_TODAY."""
    if not STOP_FILE.exists():
        return "OPEN"
    head = (STOP_FILE.read_text().splitlines() or [""])[0]
    if head.startswith("OPEN "):
        return "OPEN"
    m = re.match(r"STOPPED (\d{4}-\d{2}-\d{2})", head)
    if not m or m.group(1) >= now_et().date().isoformat():
        return "STOPPED_TODAY"
    return "STOPPED_EARLIER"


def cftc_get(url: str, timeout: int):
    """The only door to the CFTC. One request, honest client name, never a retry."""
    if stop_state() == "STOPPED_TODAY":
        raise SourceStop("stopped today; no request sent")
    r = requests.get(url, timeout=timeout, headers={"User-Agent": "research-bot/1.0"})
    head = r.content[:4000].lower()
    page = head.lstrip().startswith((b"<!doctype", b"<html"))
    if r.status_code in (401, 403, 429) or page:
        why = f"HTTP {r.status_code}" + (", an HTML page in place of data" if page else "")
        STOP_FILE.write_text(f"STOPPED {now_et().isoformat(timespec='seconds')}: {why} from {url}. "
                             "Written by cftc_cot.py. Tell PROME (SITE_STOPS.md).\n")
        raise SourceStop(why)
    r.raise_for_status()
    if stop_state() != "OPEN":
        STOP_FILE.write_text(f"OPEN {now_et().isoformat(timespec='seconds')}: answered HTTP "
                             f"{r.status_code} to one ordinary request (WQ-897 A). Written by cftc_cot.py.\n")
    return r


def fetch_rows(since: str) -> list[dict]:
    """VIX rows with report_date >= since, oldest first. ONE request whatever the span."""
    q = urllib.parse.urlencode({
        "$where": f"cftc_contract_market_code='{VIX_CONTRACT_CODE}' AND report_date_as_yyyy_mm_dd >= '{since}'",
        "$order": "report_date_as_yyyy_mm_dd", "$limit": 2000})
    return [parse_api(a) for a in cftc_get(f"{API_URL}?{q}", 60).json()]


def percentile_rank(value: float, window: list[float]) -> float | None:
    """Percentile rank of value within window (inclusive). 0-100 scale."""
    if len(window) < MIN_WEEKS_FOR_PCT:
        return None
    below = sum(1 for x in window if x < value)
    equal = sum(1 for x in window if x == value)
    return round((below + 0.5 * equal) / len(window) * 100, 1)


def flag_from_pct(pct: float | None) -> str:
    """Categorical flag based on lev_money_net_pct3y."""
    if pct is None:
        return ""
    if pct >= 90:
        return "EXTREME_LONG"
    if pct >= 75:
        return "ELEVATED_LONG"
    if pct <= 10:
        return "EXTREME_SHORT"
    if pct <= 25:
        return "ELEVATED_SHORT"
    return "NORMAL"


def compute_all_percentiles(rows: list[dict]) -> None:
    """Mutate rows in place — add pct3y columns + flag."""
    rows.sort(key=lambda r: r["report_date"])
    for i, row in enumerate(rows):
        # Trailing window: prior ROLLING_WEEKS rows (exclusive of current)
        start = max(0, i - ROLLING_WEEKS)
        for cat in ("lev_money", "dealer", "asset_mgr"):
            key = f"{cat}_net"
            window = [r[key] for r in rows[start:i]]
            row[f"{key}_pct3y"] = percentile_rank(row[key], window)
        row["flag"] = flag_from_pct(row["lev_money_net_pct3y"])


def load_existing() -> dict[str, dict]:
    """Return {report_date: row}."""
    if not COT_TSV.exists():
        return {}
    with open(COT_TSV) as f:
        reader = csv.DictReader(f, delimiter="\t")
        return {r["report_date"]: r for r in reader if r.get("report_date")}


def write_tsv(rows: list[dict]) -> None:
    rows.sort(key=lambda r: r["report_date"])
    with open(COT_TSV, "w") as f:
        f.write("\t".join(OUTPUT_HEADER) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(c, "") if r.get(c) is not None else "") for c in OUTPUT_HEADER) + "\n")


def print_summary(rows: list[dict]) -> None:
    if not rows:
        print("No data.")
        return
    last = rows[-1]
    print(f"\nLatest COT VIX positioning ({last['report_date']}):")
    print(f"  Open Interest: {last['open_interest']:,}")
    print(f"  {'Category':<14}{'Long':>10}{'Short':>10}{'Net':>10}{'pct3y':>8}")
    for cat, label in [("dealer", "Dealer"), ("asset_mgr", "Asset Mgr"), ("lev_money", "Lev Money"), ("other", "Other"), ("nonrept", "NonRept")]:
        pct = last.get(f"{cat}_net_pct3y", "")
        pct_str = f"{pct}" if pct != "" and pct is not None else ""
        print(f"  {label:<14}{last[f'{cat}_long']:>10,}{last[f'{cat}_short']:>10,}{last[f'{cat}_net']:>+10,}{pct_str:>8}")
    flag = last.get("flag", "")
    if flag and flag != "NORMAL":
        print(f"  FLAG: {flag} (lev_money pct3y={last.get('lev_money_net_pct3y')})")
    else:
        print(f"  flag: {flag or 'NORMAL'}")


def coerce_int(v):
    if v in ("", None):
        return None
    try:
        return int(v)
    except (ValueError, TypeError):
        try:
            return int(float(v))
        except (ValueError, TypeError):
            return None


def normalize_loaded(rows: dict[str, dict]) -> list[dict]:
    """Coerce TSV string values back to int for percentile math."""
    out = []
    for d, r in rows.items():
        nr = {"report_date": d}
        for col in OUTPUT_HEADER:
            if col == "report_date":
                continue
            if col == "flag":
                nr[col] = r.get(col, "")
            elif col.endswith("_pct3y"):
                try:
                    nr[col] = float(r.get(col)) if r.get(col) not in ("", None) else None
                except ValueError:
                    nr[col] = None
            else:
                nr[col] = coerce_int(r.get(col))
        out.append(nr)
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--backfill", action="store_true", help="Re-read every report from 2023")
    p.add_argument("--summary", action="store_true", help="Print latest, no fetch")
    p.add_argument("--boot", action="store_true", help="Same as no flag")
    args = p.parse_args(argv)

    if args.summary:
        existing = load_existing()
        if not existing:
            print(f"No existing data at {COT_TSV}. Run --backfill first.")
            return 1
        rows = normalize_loaded(existing)
        print_summary(rows)
        return 0

    if stop_state() == "STOPPED_TODAY":
        print("COT VIX: CFTC service STOPPED this session (" + STOP_FILE.read_text()[:120].strip() + "); no fetch.")
        existing = load_existing()
        if existing:
            print_summary(normalize_loaded(existing))
        return 2

    existing = load_existing()
    if not existing and not args.backfill:
        print("COT VIX: no local data. Run --backfill first.")
        return 1
    since = "2023-01-01" if args.backfill else max(existing)
    try:
        got = fetch_rows(since)
    except SourceStop as e:
        print(f"  ⛔ publicreporting.cftc.gov STOPPED ({e}); stored data only, tell PROME.")
        if existing:
            print_summary(normalize_loaded(existing))
        return 2
    if not got:   # `since` is itself a stored report, so an empty answer is a fault, never "nothing new"
        print(f"  ✗ the service returned no VIX row from {since}; ledger not touched")
        return 1
    rows = {r["report_date"]: r for r in normalize_loaded(existing)}
    new = [r["report_date"] for r in got if r["report_date"] not in rows]
    revised = [r["report_date"] for r in got if r["report_date"] in rows
               and any(rows[r["report_date"]].get(k) != v for k, v in r.items())]
    if new or revised:
        for r in got:
            rows[r["report_date"]] = r
        out = list(rows.values())
        compute_all_percentiles(out)
        write_tsv(out)
    if revised:
        print(f"  ⚠️ stored report(s) differed from the CFTC and were replaced: {', '.join(revised)}")
    print(f"  {'+ added ' + ', '.join(new) if new else 'no newer report than ' + max(rows)} (CFTC public reporting service)")
    print_summary(sorted(rows.values(), key=lambda r: r["report_date"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
