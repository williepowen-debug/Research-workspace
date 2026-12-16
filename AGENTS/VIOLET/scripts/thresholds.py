#!/usr/bin/env python3
"""VIOLET Thresholds — live vol dashboard + daily log append.

Fetches the spot complex from Cboe (yfinance fallback), pulls M1/M2 futures
steepness from the shared vix_futures CLI, classifies against VIOLET thresholds,
and appends one row to AGENTS/VIOLET/workbook/VX_DAILY.tsv.

Classifications come from VIOLET/STATUS.md Signal Dashboard and KB-VIO-025
(M1:M2 contango bands).

Usage:
  .venv/bin/python3 AGENTS/VIOLET/scripts/thresholds.py
  .venv/bin/python3 AGENTS/VIOLET/scripts/thresholds.py --json
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ET = ZoneInfo("America/New_York")

SCRIPT_DIR = Path(__file__).resolve().parent
VIOLET_DIR = SCRIPT_DIR.parent
WORKSPACE = VIOLET_DIR.parent.parent
DAILY_LOG = VIOLET_DIR / "workbook" / "VX_DAILY.tsv"
VIX_FUTURES_CLI = WORKSPACE / "FORGE" / "tools" / "market-data" / "vix_futures.py"
VENV_PY = WORKSPACE / ".venv" / "bin" / "python3"

# Publisher of record for the spot complex. yfinance is the FALLBACK only
# (KB-VIO-283) — see cboe_quote().
CBOE_QUOTE_URL = "https://cdn.cboe.com/api/global/delayed_quotes/quotes/{sym}.json"
CBOE_DELAYED_QUOTES_DISABLED = True  # refused since 2026-11-20; see cboe_quote()

TICKERS = {
    "vix": "^VIX",
    "vix9d": "^VIX9D",
    "vix3m": "^VIX3M",
    "vix6m": "^VIX6M",
    "vvix": "^VVIX",
    "skew": "^SKEW",
}

# (label, getter, bands) — bands are (green_upper, yellow_upper, orange_upper); >orange = red
# Direction: higher = worse for most vol metrics, except VIX3M/VIX (lower = worse).
BANDS = {
    "vix":            {"green": 15,  "yellow": 20,  "orange": 30,  "red_above": True,  "fmt": "{:.2f}"},
    "vvix":           {"green": 80,  "yellow": 120, "orange": 150, "red_above": True,  "fmt": "{:.2f}"},
    "skew":           {"green": 120, "yellow": 140, "orange": 150, "red_above": True,  "fmt": "{:.2f}"},
    "vix3m_vix_ratio": {"green": 1.15, "yellow": 1.0, "orange": 0.9, "red_above": False, "fmt": "{:.3f}"},
    # vix9d/vix ratio: mode <1 (9d cheaper than 30d, normal). Ratio ≥1 is
    # front-end bid — near-term fear priced richer than 30d. Direction:
    # HIGHER = worse (front-end panic pricing).
    "vix9d_vix_ratio": {"green": 0.95, "yellow": 1.00, "orange": 1.05, "red_above": True, "fmt": "{:.3f}"},
    # m1m2 green edge 5.6 = the M1:M2 "historical average" (KB-VIO-025). DECLARED
    # 2026-09-24 (PROME L441): re-measured on VX_TERM_HISTORY.tsv, 3,324 sessions
    # 2013-05-20->2026-08-03, roll-adjusted monthlies: mean 5.41 / median 5.84.
    # Re-checked 2026-12-16: 3,418 sessions to 2026-12-15, mean 5.36 / median 5.77; kept (KB-VIO-440).
    # Re-check at each quarterly VIX expiry (next 2027-03-17); rule in KB-VIO-310.
    # 8.99 / 12.0 are ratified lines, not this class.
    "m1m2_adj_pct":   {"green": 5.6, "yellow": 8.99, "orange": 12.0, "red_above": True,  "fmt": "{:+.2f}%"},
}


def classify(key: str, value: float) -> str:
    if value is None:
        return "⚪"
    b = BANDS.get(key)
    if not b:
        return "⚪"
    if b["red_above"]:
        if value < b["green"]: return "🟢"
        if value < b["yellow"]: return "🟡"
        if value < b["orange"]: return "🟠"
        return "🔴"
    else:
        if value > b["green"]: return "🟢"
        if value > b["yellow"]: return "🟡"
        if value > b["orange"]: return "🟠"
        return "🔴"


def last_bar_et_date(sym: str) -> date | None:
    """ET calendar date of the most recent intraday bar for `sym`, or None if it
    cannot be established. Used to answer "does this quote belong to TODAY?" —
    `fast_info['lastPrice']` cannot, because it returns the last price that
    EXISTS with no indication of when it was struck.

    None means UNVERIFIABLE, never "stale" — the caller must not delete data on
    a None (auto-memory finding_single_witness_guard_deletes_real_data).
    """
    import yfinance as yf
    try:
        h = yf.Ticker(sym).history(period="5d", interval="5m", prepost=True)
        if h is None or len(h) == 0:
            return None
        ts = h.index[-1]
        try:
            ts = ts.tz_convert(ET)
        except (TypeError, AttributeError):
            pass
        return ts.date()
    except Exception:
        return None


def cboe_quote(sym: str, timeout: float = 12.0) -> dict | None:
    """Publisher-of-record quote for a CBOE index: the value AND the ET timestamp
    it was struck at, fetched TOGETHER in ONE call.

    `sym` is the yfinance spelling ('^SKEW'); CBOE's is '_SKEW'.

    Returns {'value': float, 'et_date': date, 'prev_close': float|None}, or None
    if the endpoint, the payload or any required field is unusable. **None means
    UNUSABLE, never "stale"** — the caller falls back to yfinance; it must not
    delete data on a None (auto-memory finding_single_witness_guard_deletes_real_data).

    WHY THIS EXISTS (KB-VIO-283, built 2026-09-11):
    `last_bar_et_date()` below answered "does this quote belong to TODAY?" from a
    5-MINUTE INTRADAY bar feed. ^SKEW publishes EOD ONLY and therefore has no
    same-day intraday bar AT ANY HOUR, so the witness returned T-1 for ^SKEW on
    every post-close run while returning T correctly for the five series that do
    quote intraday. The guard then suppressed a REAL, publisher-confirmed close
    and printed "the quote belonged to a PRIOR session" — which was false: the
    9/11 value 154.49 differed from the 9/10 close 147.02, so it was neither a
    forward-fill nor a prior quote. It was a genuine print the witness could not
    see. This is the OMISSION mode (mode 1 of the KB-VIO-281 census) arriving
    from my own instrument rather than from the mirror.

    🔑 `last_trade_time` is the publisher's OWN staleness signal — precisely the
    thing `fast_info['lastPrice']` lacks and that the docstring below complains
    about. It is correct in BOTH windows and for BOTH publication modes:
    pre-open it reports T-1 for the EOD-only and the non-pre-open series (so the
    original KB-VIO-139 defect is still caught) and T for ^VIX, which does quote
    pre-open; post-close it reports T for everything that has printed.

    Taking the VALUE from the same call closes the second half of the defect.
    Validating a yfinance value with a CBOE timestamp is a wrong-reference pair
    of exactly the class this desk keeps finding
    ([[finding_instrument_reports_clean_against_the_wrong_reference]]), and it
    also retires the standing "thresholds.py writes the leading-edge row from
    yfinance" item — the window in which an FT-10 bar is graded.
    """
    # ⛔ DISABLED 2026-12-01 (PROME packet 2026-11-29, DOCKET L1324): this endpoint
    # has served a block page to this machine since 2026-11-20 11:34 ET. Root
    # CLAUDE.md § Data Hygiene, Blocked sites: unusable by automation; never retried
    # under another client name. Returning None sends every caller to its labelled
    # yfinance fallback; graded closes come from Cboe History (backfill.py), which
    # answers an honest request. Re-enable only on Will's 12/07 source list (D:L1237).
    if CBOE_DELAYED_QUOTES_DISABLED:
        return None
    import urllib.request

    url = CBOE_QUOTE_URL.format(sym="_" + sym.lstrip("^"))
    try:
        with urllib.request.urlopen(url, timeout=timeout) as fh:
            payload = json.loads(fh.read().decode())
    except Exception:
        return None
    d = (payload or {}).get("data") or {}
    ts = d.get("last_trade_time")
    if not ts:
        return None
    try:
        et_day = datetime.fromisoformat(str(ts)).date()
    except (TypeError, ValueError):
        return None
    try:
        value = float(d.get("close"))
    except (TypeError, ValueError):
        return None
    if not math.isfinite(value) or not value > 0:  # CBOE serves 0.0 for an index that has not printed
        return None
    try:
        prev = float(d.get("prev_day_close"))
    except (TypeError, ValueError):
        prev = None
    return {"value": round(value, 4), "et_date": et_day, "prev_close": prev,
            "last_trade_time": str(ts)}


def fetch_spot(verify_dates: bool = True) -> dict:
    """Fetch spot levels for the vol complex.

    SOURCE ORDER (changed 2026-09-11, KB-VIO-283): CBOE's delayed-quotes API is
    the PUBLISHER OF RECORD and is tried first — it returns the value and the
    timestamp it was struck at in one call. yfinance + `last_bar_et_date()` is
    the FALLBACK, used only when CBOE is unreachable or serves an unusable
    payload. Each column records which source answered in `<key>_src`.

    ⚠️ THE DEFECT THIS GUARDS (KB-VIO-139/145, built 2026-07-30 after it fired
    three consecutive sessions and nearly false-tripped a live exit guard):
    ^VIX quotes during CBOE global trading hours, but ^VIX3M / ^VIX6M / ^VVIX /
    ^SKEW DO NOT publish pre-open. `fast_info['lastPrice']` serves each one's
    PRIOR SESSION close with no staleness signal, so a pre-open TICK row silently
    fill-forwards four columns from yesterday and the derived VIX3M/VIX ratio
    becomes a CROSS-DATE artifact (a 7/29 numerator over a 7/30 denominator).

    The direction is the dangerous one: a fill-forward prior makes any 1-day
    change computed against it OVERSTATED, so the defect MANUFACTURES
    peak-markers on exactly the guards whose job is timing an exit. Graded off
    the contaminated 7/28 row, stand-down (iv) would have read −7.05pt =
    TRIPPED against a >5pt line; the true reading was −3.43pt = not tripped.

    ⚠️ AND THE DEFECT THE GUARD ITSELF CARRIED (KB-VIO-283, fixed 2026-09-11):
    the witness must be able to SEE an EOD-only series' same-day print. A
    5-minute intraday feed structurally cannot, so it suppressed real ^SKEW
    closes on every post-close run — a guaranteed miss, not an occasional one.
    Blast radius was bounded (backfill.py refills the cell from CBOE the next
    session, so exactly one blank existed across 420 rows) but the delayed
    session is the one a closeout reads. See `cboe_quote()` above.

    Per KB-VIO-139's own spec: a TICK row writes NULL for a column it cannot
    source — it never carries the prior day's. Returns values with
    `<key>_stale = True` marked and the value set to None for confirmed-stale
    columns; `<key>_unverified = True` KEEPS the value (fail-safe: a network
    hiccup must not erase a real print).
    """
    import yfinance as yf
    out = {}
    today_et = datetime.now(timezone.utc).astimezone(ET).date()
    for key, sym in TICKERS.items():
        q = cboe_quote(sym)
        if q is not None:
            val, bar_date, src = q["value"], q["et_date"], "CBOE"
            out[f"{key}_prev_close"] = q["prev_close"]
            out[f"{key}_last_trade_time"] = q.get("last_trade_time")
        else:
            try:
                tk = yf.Ticker(sym)
                val = round(float(tk.fast_info["lastPrice"]), 4)
            except Exception as e:
                out[key] = None
                out[f"{key}_error"] = str(e)
                continue
            bar_date = last_bar_et_date(sym) if verify_dates else None
            src = "yfinance"
        out[f"{key}_src"] = src
        if not verify_dates:
            out[key] = val
            continue
        if bar_date is None:
            # Could not establish a data-date. KEEP the value, flag it.
            out[key] = val
            out[f"{key}_unverified"] = True
        elif bar_date < today_et:
            # Confirmed stale: this quote belongs to a PRIOR session.
            out[key] = None
            out[f"{key}_stale"] = True
            out[f"{key}_stale_date"] = bar_date.isoformat()
            out[f"{key}_suppressed_value"] = val
        else:
            out[key] = val
            out[f"{key}_bar_date"] = bar_date.isoformat()
    return out


def fetch_m1m2(start: date | None = None, max_lookback: int = 5) -> dict:
    """Invoke vix_futures.py --json, return its dict (or {"_error": ...}).

    The CLI defaults to today-minus-one-CALENDAR-day, which lands on a day with
    no VX settlements every Monday (Sunday) and after every holiday. That
    silently blanked the m1m2 columns on 8 of 12 Mondays since 2026-05-01 (vs
    2 of 11 Fridays) — the last 8 consecutive Mondays were empty, so the
    front-curve vector went dark on exactly the session that digests the
    weekend's news flow (KB-VIO-130, found 7/27).

    Fix: walk backwards from `start` (ET today) to the most recent date that
    actually HAS settlements. An intraday run before the ~16:15 ET settle post
    simply fails on today and falls through to the prior business day, which is
    the correct answer for a TICK-basis row. The settlement's own date still
    rides out via `as_of`, so the row stays honestly stamped (KB-VIO-092).
    """
    if start is None:
        start = datetime.now(ET).date()
    last_err = "no settlement found in lookback window"
    for back in range(max_lookback + 1):
        query = start - timedelta(days=back)
        try:
            result = subprocess.run(
                [str(VENV_PY), str(VIX_FUTURES_CLI), "--json", "--date", query.isoformat()],
                capture_output=True, text=True, timeout=30, cwd=str(WORKSPACE),
            )
            if result.returncode != 0:
                last_err = result.stderr[:200]
                continue
            payload = json.loads(result.stdout)
            if payload and "_error" not in payload:
                return payload
            last_err = str(payload.get("_error", last_err))[:200]
        except Exception as e:
            last_err = str(e)
    return {"_error": last_err}


def determine_regime(vix: float | None) -> str:
    if vix is None: return "UNKNOWN"
    if vix < 15: return "COMPLACENCY"
    if vix < 20: return "LOW_VOL"
    if vix < 30: return "RISING_VOL"
    if vix < 40: return "HIGH_VOL"
    return "CRASH"


def append_daily_log(row: dict, supersede: bool = False) -> str:
    """Append one row keyed by date. Returns a STATUS CODE (not a bare bool) so
    callers can state the real reason a write was skipped — the old bool made
    every skip print the same misleading "already has a row" line (VIOLET 6/13).

    Status codes:
      'appended'             new row written
      'updated'              existing row superseded (EOD SETTLE replacing a TICK)
      'skip-no-file'         VX_DAILY.tsv missing
      'skip-weekend'         Sat/Sun — markets closed, would just dup Friday (6/6 phantom)
      'skip-exists'          row present, --supersede not set
      'skip-tick-vs-settle'  existing row is SETTLE, incoming is TICK — never downgrade
      'skip-orphan-vix'      VIX present, VIX9D/VIX3M/VIX6M/VVIX all empty — a
                             weekday NYSE holiday (Cboe publishes a VIX bar on
                             closures, D:L342) or a pre-open quote; not a session

    NOTE: this only ever targets the row whose date == row['date'] (always
    "today" from build_report). It CANNOT repair a stale PRIOR-date row — use
    backfill.py (dated-row repair) for that (VIOLET 6/13, Orc).

    ORPHAN RULE (D:L342, 2026-11-10): the weekend check above misses weekday
    closures (Thanksgiving 11/26, Labor Day 9/7 = VIX 15.30 on Cboe History).
    Same discriminator backfill.py already uses: a real session publishes the
    companions, a phantom publishes VIX alone. Refusing is recoverable
    (backfill.py creates any real session's row from History); a written
    phantom row would advance every count read from this ledger.
    """
    if not DAILY_LOG.exists():
        return "skip-no-file"
    try:
        d = datetime.fromisoformat(row["date"]).date()
        if d.weekday() >= 5:  # Sat=5, Sun=6
            return "skip-weekend"
    except (KeyError, ValueError):
        pass
    if str(row.get("vix", "")).strip() and not any(
            str(row.get(c, "")).strip() for c in ("vix9d", "vix3m", "vix6m", "vvix")):
        return "skip-orphan-vix"
    with open(DAILY_LOG) as f:
        header = f.readline().strip().split("\t")
        lines = f.readlines()
    existing_idx = None
    for i, line in enumerate(lines):
        parts = line.strip().split("\t")
        if parts and parts[0] == row["date"]:
            existing_idx = i
            break
    new_line = "\t".join(str(row.get(col, "")) for col in header) + "\n"
    if existing_idx is not None:
        old_basis = lines[existing_idx].strip().split("\t")
        old_basis = old_basis[header.index("basis")] if "basis" in header and len(old_basis) > header.index("basis") else ""
        if not supersede:
            return "skip-exists"
        if old_basis == "SETTLE" and row.get("basis") != "SETTLE":
            return "skip-tick-vs-settle"  # a TICK never overwrites a SETTLE
        lines[existing_idx] = new_line
        with open(DAILY_LOG, "w") as f:
            f.write("\t".join(header) + "\n")
            f.writelines(lines)
        return "updated"
    with open(DAILY_LOG, "a") as f:
        f.write(new_line)
    return "appended"


def check_stale_tick() -> str | None:
    """Boot-time guard: if the LATEST VX_DAILY row is a TICK dated BEFORE today,
    the EOD settle run was missed and the row is stale. This is the Friday-6/13
    failure mode — no session was alive at 16:15 ET to run --supersede, so the
    row stayed a morning TICK. A closeout checklist can't catch that (nothing
    running at close); the next BOOT can. Returns a warning string or None.
    Repair with backfill.py --spot-only — --supersede only ever targets today.
    """
    if not DAILY_LOG.exists():
        return None
    try:
        with open(DAILY_LOG) as f:
            header = f.readline().rstrip("\n").split("\t")
            last = None
            for line in f:
                if line.strip():
                    last = line.rstrip("\n").split("\t")
        if not last:
            return None
        idx = {c: i for i, c in enumerate(header)}
        if "date" not in idx or "basis" not in idx:
            return None
        d_str = last[idx["date"]]
        basis = last[idx["basis"]] if len(last) > idx["basis"] else ""
        row_date = datetime.fromisoformat(d_str).date()
        today = datetime.now(timezone.utc).astimezone(ET).date()
        if basis == "TICK" and row_date < today:
            return (f"STALE TICK: latest VX_DAILY row {d_str} is TICK basis "
                    f"(EOD settle never logged) — repair: backfill.py --spot-only")
    except (ValueError, KeyError, IndexError):
        return None
    return None


FFWD_COLS = ("vix9d", "vix3m", "vix6m", "vvix", "skew")

# (path relative to VIOLET_DIR, soft cap) — capped docs whose overflow rule is
# "archive to archive/". A note asking a future session to remember the cap is
# not a mechanism; this is (auto-memory finding_mechanize_the_cap_not_the_ritual).
CAPPED_DOCS = (("MAINTENANCE.md", 300), ("STATUS.md", 250))


def check_capped_docs() -> list[str]:
    """Boot-time line-count check on VIOLET's self-capped documents. MAINTENANCE.md
    carried a hand-written 'CAP REACHED — next session must archive first' banner
    for two sessions and still breached to 315 lines; STATUS.md has its own
    250-line cap in CLAUDE.md that nothing enforced either."""
    out = []
    for name, cap in CAPPED_DOCS:
        f = VIOLET_DIR / name
        if not f.exists():
            continue
        try:
            n = sum(1 for _ in f.open())
        except OSError:
            continue
        if n > cap:
            out.append(f"CAP BREACH: {name} is {n} lines (cap ~{cap}) — "
                       f"archive oldest entries to archive/ BEFORE appending")
    return out


def check_fillforward_contamination(scan_rows: int = 30) -> list[str]:
    """DETECTIVE half of the KB-VIO-139 guard (the preventive half lives in
    fetch_spot). Flags rows ALREADY in VX_DAILY.tsv whose companion columns are
    byte-identical to the preceding row's while basis=TICK — the fill-forward
    signature.

    Why a positive check and not a staleness check: the contaminated rows are
    FRESH (written the morning of their own date) and internally plausible, so
    every age-based guard passes them. Only comparison against a source of truth
    — here, the neighbouring row — can see it
    (auto-memory finding_freshness_check_cannot_catch_a_fresh_lie).

    Returns a list of human-readable warnings (empty = clean).
    """
    if not DAILY_LOG.exists():
        return []
    try:
        with open(DAILY_LOG) as f:
            header = f.readline().rstrip("\n").split("\t")
            rows = [ln.rstrip("\n").split("\t") for ln in f if ln.strip()]
    except OSError:
        return []
    idx = {c: i for i, c in enumerate(header)}
    if "basis" not in idx or "date" not in idx:
        return []

    def get(r, col):
        i = idx.get(col)
        return r[i] if i is not None and len(r) > i else ""

    warnings = []
    for r_i in range(max(1, len(rows) - scan_rows), len(rows)):
        cur, prev = rows[r_i], rows[r_i - 1]
        if get(cur, "basis") != "TICK":
            continue
        dup = [c for c in FFWD_COLS
               if get(cur, c) != "" and get(cur, c) == get(prev, c)]
        if len(dup) >= 2:  # 2+ identical companions is the signature, not coincidence
            warnings.append(
                f"FILL-FORWARD CONTAMINATION: {get(cur,'date')} (TICK) carries "
                f"{len(dup)}/{len(FFWD_COLS)} companion columns byte-identical to "
                f"{get(prev,'date')} — {', '.join(dup)}. These indices do not publish "
                f"pre-open; the values are NOT that date's. Any 1-day change computed "
                f"against this row is OVERSTATED. Repair: backfill.py"
            )
    return warnings


def fetch_official_spot(day: date) -> dict:
    """Read exact-date publisher daily closes; never infer publication by hour.

    Partial publication or a failed/unusable series cannot certify the complete
    row. The caller keeps its delayed quotes as TICK until all six closes exist.
    Futures have their own independently dated settlement fields.
    """
    import urllib.request
    from backfill import CBOE_HISTORY_URL

    def one(item):
        key, ticker = item
        sym = ticker.lstrip("^")
        try:
            req = urllib.request.Request(CBOE_HISTORY_URL.format(sym=sym),
                                         headers={"User-Agent": "research-bot/1.0"})
            with urllib.request.urlopen(req, timeout=12) as fh:
                reader = csv.DictReader(io.StringIO(fh.read().decode("utf-8-sig")))
                fields = reader.fieldnames or []
                if not ({"DATE", "Date"} & set(fields)) or not ({"CLOSE", sym} & set(fields)):
                    return key, None
                for r in reader:
                    raw_day = r.get("DATE") or r.get("Date")
                    if not raw_day:
                        continue
                    fmt = "%m/%d/%Y" if "/" in raw_day else "%Y-%m-%d"
                    if datetime.strptime(raw_day, fmt).date() != day:
                        continue
                    value = float(r.get("CLOSE") or r.get(sym))
                    return key, round(value, 4) if math.isfinite(value) and value > 0 else None
        except (OSError, ValueError, TypeError, UnicodeError, csv.Error):
            pass
        return key, None

    with ThreadPoolExecutor(max_workers=len(TICKERS)) as pool:
        return {k: v for k, v in pool.map(one, TICKERS.items()) if v is not None}


def build_report(supersede: bool = False) -> dict:
    now = datetime.now(timezone.utc)
    et_now = now.astimezone(ET)
    spot = fetch_spot()
    m1m2 = fetch_m1m2()

    # SETTLE describes source evidence, not wall-clock time. After the regular
    # close, replace delayed values with the actual dated daily record only
    # when every spot series has published. Yahoo never certifies this basis.
    official = fetch_official_spot(et_now.date()) if (et_now.hour, et_now.minute) >= (16, 15) else {}
    basis = "TICK"
    if set(official) == set(TICKERS):
        basis = "SETTLE"
        for key, value in official.items():
            for suffix in ("stale", "stale_date", "suppressed_value", "unverified", "error"):
                spot.pop(f"{key}_{suffix}", None)
            spot[key] = value
            spot[f"{key}_src"] = "CBOE_HISTORY"
            spot[f"{key}_bar_date"] = et_now.date().isoformat()
            spot.pop(f"{key}_last_trade_time", None)

    # The ratio is only meaningful if BOTH legs are same-session. When ^VIX3M is
    # suppressed as stale (pre-open), this correctly yields None rather than a
    # cross-date artifact — the 7/30 TICK row printed 1.1268 from a 7/29 VIX3M
    # over a 7/30 VIX, and stand-down (ii) reads off this column (KB-VIO-139).
    ratio = None
    if spot.get("vix") and spot.get("vix3m"):
        ratio = round(spot["vix3m"] / spot["vix"], 4)
    # vix9d/vix ratio — same cross-date rule as vix3m/vix: if either leg is stale
    # or nulled, the ratio is unsafe (a 9d bid computed from a T-1 9d over today's
    # spot is a cross-date artifact, KB-VIO-139).
    ratio_9d = None
    if spot.get("vix") and spot.get("vix9d"):
        ratio_9d = round(spot["vix9d"] / spot["vix"], 4)

    stale = {k: spot[f"{k}_suppressed_value"] for k in TICKERS if spot.get(f"{k}_stale")}
    unverified = [k for k in TICKERS if spot.get(f"{k}_unverified")]

    m1m2_strict = None
    m1m2_adj = None
    m1_sym = ""
    m2_sym = ""
    m1m2_settle_date = ""
    if "_error" not in m1m2 and m1m2:
        m1m2_strict = m1m2["strict"]["steepness_pct"]
        m1m2_adj = m1m2["adjusted"]["steepness_pct"]
        m1_sym = m1m2["adjusted"]["front"]["symbol"]
        m2_sym = m1m2["adjusted"]["back"]["symbol"]
        # The m1m2 columns may be T-1 (or older, after a weekend/holiday) vs
        # the row date — fetch_m1m2 walks back to the most recent settlement.
        # Carry the settlement's own date so no reader mistakes it for a
        # same-day value (CHG-RED-037b; the 6/10 "+7.98% re-armed" misread was
        # this class). Post-16:15 ET this now resolves to the SAME day.
        m1m2_settle_date = m1m2.get("as_of", "")

    row = {
        # ET date, not UTC — an evening run after 8pm ET would otherwise
        # stamp tomorrow's date (caught 2026-06-09 20:29 ET → "2026-06-10" row)
        "date": et_now.strftime("%Y-%m-%d"),
        "vix": spot.get("vix") or "",
        "vix9d": spot.get("vix9d") or "",
        "vix3m": spot.get("vix3m") or "",
        "vix6m": spot.get("vix6m") or "",
        "vvix": spot.get("vvix") or "",
        "skew": spot.get("skew") or "",
        "vix3m_vix_ratio": ratio if ratio is not None else "",
        "vix9d_vix_ratio": ratio_9d if ratio_9d is not None else "",
        "m1m2_strict_pct": m1m2_strict if m1m2_strict is not None else "",
        "m1m2_adj_pct": m1m2_adj if m1m2_adj is not None else "",
        "m1_symbol": m1_sym,
        "m2_symbol": m2_sym,
        "regime": determine_regime(spot.get("vix")),
        "source_ts": now.isoformat(timespec="seconds"),
        "basis": basis,
        "m1m2_settle_date": m1m2_settle_date,
    }

    classifications = {
        "vix": classify("vix", spot.get("vix")),
        "vvix": classify("vvix", spot.get("vvix")),
        "skew": classify("skew", spot.get("skew")),
        "vix3m_vix_ratio": classify("vix3m_vix_ratio", ratio),
        "vix9d_vix_ratio": classify("vix9d_vix_ratio", ratio_9d),
        "m1m2_adj": classify("m1m2_adj_pct", m1m2_adj),
    }

    log_status = append_daily_log(row, supersede=supersede)

    return {
        "row": row,
        "classifications": classifications,
        "appended_to_daily_log": log_status in ("appended", "updated"),  # bool back-compat
        "daily_log_status": log_status,
        "m1m2_raw": m1m2,
        "stale_suppressed": stale,
        "stale_dates": {k: spot[f"{k}_stale_date"] for k in TICKERS if spot.get(f"{k}_stale")},
        "spot_sources": {k: spot.get(f"{k}_src") for k in TICKERS if spot.get(f"{k}_src")},
        "spot_last_trade_times": {k: spot[f"{k}_last_trade_time"] for k in TICKERS if spot.get(f"{k}_last_trade_time")},
        "official_spot_columns": sorted(official),
        "unverified": unverified,
        "ratio_suppressed": bool(stale.get("vix3m") or stale.get("vix")),
    }


def print_report(rep: dict):
    row = rep["row"]
    cls = rep["classifications"]
    print(f"VIOLET THRESHOLDS  {row['date']}  UTC {row['source_ts'][-8:]}")
    print(f"  Regime: {row['regime']}")
    if row.get("basis") == "TICK":
        print("  ⚠️  BASIS: TICK — complete dated Cboe daily closes not confirmed; delayed/fallback quotes are not the daily record")
    # Fail LOUD, not silent-blank: a nulled column must announce itself, or the
    # guard just trades a wrong value for an unreviewed hole
    # (auto-memory finding_silent_blank_evades_review).
    stale = rep.get("stale_suppressed") or {}
    if stale:
        dates = rep.get("stale_dates") or {}
        cols = ", ".join(
            f"{k}(would have written {v}" + (f", last printed {dates[k]}" if dates.get(k) else "") + ")"
            for k, v in sorted(stale.items())
        )
        print(f"  🛡️  STALE-COLUMN GUARD FIRED — wrote NULL for: {cols}")
        # State the WITNESSED fact, never a blanket cause. The old text asserted
        # "these indices do not publish pre-open" unconditionally and was FALSE on
        # every post-close run (KB-VIO-283): a guard that prints a fixed reason
        # eventually prints it for a case it does not fit, and the wrong reason is
        # what a reader acts on.
        print(f"      The publisher's last-print timestamp PREDATES today's session, "
              f"so the quote is a prior session's close.")
        if rep.get("ratio_suppressed"):
            print(f"      ↳ vix3m_vix_ratio SUPPRESSED too (a cross-date ratio is not a ratio) — "
                  f"stand-down (ii) is UNGRADEABLE off this row, by design.")
    if rep.get("unverified"):
        print(f"  ⚠️  UNVERIFIED data-date (value KEPT, not nulled): {', '.join(rep['unverified'])}")
    print(f"")
    print(f"  {cls['vix']} VIX        {row['vix']:>7}")
    print(f"     VIX9D      {row['vix9d']:>7}")
    print(f"     VIX3M      {row['vix3m']:>7}")
    print(f"     VIX6M      {row['vix6m']:>7}")
    print(f"  {cls['vvix']} VVIX       {row['vvix']:>7}")
    print(f"  {cls['skew']} SKEW       {row['skew']:>7}")
    print(f"  {cls['vix9d_vix_ratio']} VIX9D/VIX  {row['vix9d_vix_ratio']:>7}")
    print(f"  {cls['vix3m_vix_ratio']} VIX3M/VIX  {row['vix3m_vix_ratio']:>7}")
    if row['m1m2_adj_pct'] != "":
        adj = rep['m1m2_raw']['adjusted']
        strict = rep['m1m2_raw']['strict']
        # State the ACTUAL lag, don't assert a fixed "T-1" — post-settle runs
        # now resolve same-day, and a hardcoded staleness label is exactly the
        # kind of false provenance the settle_date column exists to prevent.
        sd = row.get('m1m2_settle_date') or ""
        if sd:
            lag = (date.fromisoformat(row['date']) - date.fromisoformat(sd)).days
            settle_note = f"settle {sd} — " + (
                "SAME DAY as row" if lag == 0 else f"T-{lag} vs row date"
            )
        else:
            settle_note = "settle date unknown"
        print(f"  {cls['m1m2_adj']} M1:M2 adj  {row['m1m2_adj_pct']:>+7.2f}%  ({row['m1_symbol']}/{row['m2_symbol']})  [{adj['classification']}]  [{settle_note}]")
        if strict['steepness_pct'] != adj['steepness_pct']:
            print(f"     M1:M2 strict {strict['steepness_pct']:+.2f}%  ({strict['m1_days_to_expiry']}d to M1 expiry, roll-contaminated)")
    else:
        err = rep['m1m2_raw'].get('_error', 'unknown')
        print(f"  ⚪ M1:M2 adj  UNAVAILABLE  ({err[:60]})")
    print()
    status = rep.get("daily_log_status", "")
    if status == "appended":
        print(f"  ✓ appended new row to VX_DAILY.tsv")
    elif status == "updated":
        print(f"  ✓ superseded existing {row['date']} row in VX_DAILY.tsv")
    else:
        reason = {
            "skip-weekend": "weekend — markets closed, no settle to log",
            "skip-exists": f"row for {row['date']} already present — pass --supersede to replace a TICK with the SETTLE",
            "skip-tick-vs-settle": f"row for {row['date']} is already SETTLE — a TICK never overwrites it",
            "skip-no-file": "VX_DAILY.tsv not found",
            "skip-orphan-vix": "VIX printed with no companion index — NYSE-closed day or pre-open, not a session (D:L342)",
        }.get(status, f"not written ({status})")
        print(f"  · skip ({status}): {reason}")
        if status in ("skip-weekend", "skip-exists", "skip-tick-vs-settle"):
            print(f"     ↳ to repair a stale PRIOR-date row, use backfill.py (--supersede only ever targets today)")

    # Boot-time staleness guard (surfaced via boot.py ⚠️ collapse)
    stale = check_stale_tick()
    if stale:
        print(f"  ⚠️  {stale}")

    # Boot-time fill-forward guard — the DETECTIVE half of KB-VIO-139. Wired
    # here, next to check_stale_tick, because detection was never the gap:
    # this defect was FILED 7/28 and recurred 7/29 and 7/30 unfixed. An
    # un-invoked check is not a mechanism.
    for w in check_fillforward_contamination():
        print(f"  ⚠️  {w}")

    for w in check_capped_docs():
        print(f"  ⚠️  {w}")

    # Emit KEY_MARKERS lines for boot.py collapse mode
    hottest = [f"{k}={cls[k]}" for k in cls if cls[k] in ("🟠", "🔴")]
    if hottest:
        print(f"  ⚠️  ALERT  {' '.join(hottest)}")
    else:
        print(f"  ✓ no threshold breaches")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of text")
    parser.add_argument("--supersede", action="store_true",
                        help="Replace today's existing row (EOD SETTLE run replacing an intraday TICK row; TICK never overwrites SETTLE)")
    args = parser.parse_args(argv)

    rep = build_report(supersede=args.supersede)

    if args.json:
        print(json.dumps(rep, indent=2, default=str))
    else:
        print_report(rep)
    return 0


if __name__ == "__main__":
    sys.exit(main())
