#!/usr/bin/env python3
"""VIOLET MOVE (rates-vol) fetch: yfinance ^MOVE, one vendor, every row UNCORROBORATED.

investing.com was the primary from 2026-08-04 because yfinance once froze for 17 sessions with no
staleness signal (KB-VIO-177). investing.com is on the fleet stop list (403 on 12/08 and 12/17), so a
normal run no longer contacts it. What replaces its protection: a run names every session the vendor
lacks, and prints the bar's own date. Never bank a threshold on this series alone.

`--try-primary` makes the ONE ordinary logged try a session that root CLAUDE.md § Blocked sites allows
(WQ-897 A). If it answers, its rows replace the vendor's; a refusal is a stop again for that day.

REGISTERED LINES (levels live here; state lives in STATUS)
---------------------------------------------------------
  F1  > 72.41   KB-VIO-116 fire condition
  confirm-3 > 75-76  KB-VIO-123 crack-vs-fade tree leg
  (GATE-VIO-116 re-open — REMOVED 2026-09-04; gate RESOLVED 7/16, KB-VIO-219)
  N1  < 66      stand-down

Exit codes: 0 = a bar was read; 1 = the vendor lacks a recent session (named); 2 = no source answered.
"""
from __future__ import annotations
import argparse, json, re, sys, urllib.error, urllib.request
from datetime import date, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "workbook" / "MOVE.tsv"
URL = "https://www.investing.com/indices/ice-bofaml-move-historical-data"
# Headers are exactly those of PROME's one logged try (12/04 21:05:05 ET, HTTP 200;
# PROME/reports/2026-12-04_one-try-pass/ELIGIBILITY.md request plan). Root CLAUDE.md
# § Blocked sites (WQ-847 B): never vary this name again to get past a stop.
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
      "Accept": "text/html,application/xhtml+xml,*/*;q=0.8"}
# The stop record. Its first line carries the time of the last refusal: no second try that day.
STOP_FILE = ROOT / "workbook" / "MOVE_SOURCE_STOP.txt"
FETCH_LOG = ROOT / "workbook" / "MOVE_FETCH_LOG.tsv"
# Words that mark a challenge or block page. A normal 200 page also carries a
# background "challenge-platform" script and the word "captcha" (PROME 12/04), so
# these words count ONLY when the data store is absent: fail closed, then stop.
CHALLENGE_MARKS = ("just a moment", "_cf_chl_opt", "cf-chl", "attention required",
                   "captcha", "challenge-platform", "access denied", "request blocked",
                   "unusual traffic", "are you a robot")


class SourceStop(RuntimeError):
    """The site asked us to stop (challenge, block page or refusal): no second try today."""


def _log_fetch(status: str, nbytes: int, verdict: str) -> None:
    new = not FETCH_LOG.exists()
    with FETCH_LOG.open("a") as f:
        if new:
            f.write("time_local\turl\tstatus\tbytes\tverdict\n")
        f.write(f"{datetime.now().astimezone().isoformat(timespec='seconds')}\t{URL}\t{status}\t{nbytes}\t{verdict}\n")


def _stop(reason: str) -> None:
    STOP_FILE.write_text(
        f"STOPPED {datetime.now().astimezone().isoformat(timespec='seconds')}: {reason}\n"
        "Root CLAUDE.md § Blocked sites (WQ-897 A): at most one ordinary logged try a session, by hand\n"
        "(move.py --try-primary). Tell PROME (SITE_STOPS.md).\n")
    raise SourceStop(f"investing.com STOPPED: {reason}")

# ⛔ "GATE-VIO-116 re-open > 71.00" WAS REMOVED 2026-09-04 (KB-VIO-219).
# GATE-VIO-116 RESOLVED 2026-07-16 (F3 fired) and holds no live legs — it is not
# even a row in PROME/GATES.tsv any more. This tool printed a re-open leg for it
# at every boot for ~7 weeks: a RESOLVED gate rendered as a live threshold, which
# is the one direction that manufactures work rather than hiding it. Flagged 9/2,
# carried as a known defect, removed today.
# ⚠️ F1 (72.41) was the MOVE re-arm level and N1 (66) the retire level of the
# pause/resume rule (KB-VIO-190), RETIRED 2026-11-05 on Will's word (KB-VIO-377).
# All three LINES below are now reference levels for the convergence vector and
# the CANARY_MAP row; none is a live gate or attaches an action. F1 shares the
# KB-VIO-116 id with the retired gate, which is why the dead leg survived so long.
LINES = [("F1 (KB-VIO-116)", 72.41, "above"),
         ("confirm-3 (KB-VIO-123)", 75.5, "above"),
         ("N1 stand-down", 66.0, "below")]


def fetch_primary(timeout: int = 30) -> list[tuple[str, float]]:
    """investing.com historical table via __NEXT_DATA__. Returns [(iso_date, close)] newest-first."""
    if STOP_FILE.exists():
        first = STOP_FILE.read_text().splitlines()[0]
        m = re.match(r"STOPPED (\d{4}-\d\d-\d\d)", first)
        if not m or m.group(1) == date.today().isoformat():   # unreadable record: fail closed
            raise SourceStop("already refused today, or the stop record is unreadable: " + first[:120])
    try:
        resp = urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=timeout)
        status = resp.status
        html = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        body = e.read()[:4000].decode("utf-8", "replace").lower() if e.fp else ""
        if e.code in (401, 403, 429) or any(k in body for k in CHALLENGE_MARKS):
            _log_fetch(str(e.code), len(body), "STOP refusal")
            _stop(f"HTTP {e.code} to the browser-style name")
        _log_fetch(str(e.code), len(body), "FAIL not a refusal")
        raise RuntimeError(f"HTTP {e.code} (not a refusal class)")
    if status != 200:
        _log_fetch(str(status), len(html), "FAIL not 200")
        raise RuntimeError(f"HTTP {status}")
    m = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', html, re.S)
    rows = None
    if m:
        try:
            blob = json.loads(m.group(1))
            rows = blob["props"]["pageProps"]["state"]["historicalDataStore"]["historicalData"]["data"]
        except (ValueError, KeyError, TypeError):
            rows = None
    if not rows:
        low = html.lower()
        hit = [k for k in CHALLENGE_MARKS if k in low]
        if hit:
            _log_fetch("200", len(html), f"STOP no data store, challenge words {hit}")
            _stop(f"200 without the data store and with challenge words {hit}")
        _log_fetch("200", len(html), "FAIL no data store, no challenge words (markup changed?)")
        raise RuntimeError("historicalDataStore absent — investing.com markup changed")
    _log_fetch("200", len(html), f"OK data store, {len(rows)} rows")
    out = []
    for r in rows:
        ts = r.get("rowDateTimestamp") or ""
        close = (r.get("last_close") or "").replace(",", "")
        if ts[:10] and close:
            try:
                out.append((ts[:10], float(close)))
            except ValueError:
                continue
    if not out:
        raise RuntimeError("parsed 0 usable rows")
    return sorted(out, key=lambda x: x[0], reverse=True)


def fetch_vendor() -> list[tuple[str, float]]:
    """yfinance ^MOVE, newest first. Freezes without saying so: callers must look at the dates."""
    import yfinance as yf
    h = yf.Ticker("^MOVE").history(period="1mo")["Close"].dropna()
    return [(i.date().isoformat(), float(v)) for i, v in h.items()][::-1]


def missing_sessions(have: set[str], n: int = 10) -> list[str]:
    """Of the last n completed sessions in VX_DAILY, those with no MOVE value anywhere."""
    days = [l.split("\t")[0] for l in (ROOT / "workbook" / "VX_DAILY.tsv").read_text().splitlines()[1:]]
    done = [d for d in days if d < date.today().isoformat()][-n:]
    return [d for d in done if d not in have]


def read_ledger() -> dict[str, str]:
    if not LEDGER.exists():
        return {}
    rows = LEDGER.read_text().splitlines()
    return {ln.split("\t")[0]: ln for ln in rows[1:] if ln.strip()}


def write_ledger(new: list[tuple[str, float, str, str]]) -> tuple[int, int]:
    """Upsert by date. Returns (added, updated)."""
    header = "date\tclose\tsource\tcross_check\n"
    existing = read_ledger()
    added = updated = 0
    for d, c, src, xc in new:
        line = f"{d}\t{c:.2f}\t{src}\t{xc}"
        old = existing.get(d, "").split("\t")
        # Same value, same source family: keep the stored provenance note (the 11/20 to
        # 11/27 rows record how they were fetched; a re-read must not erase that).
        if len(old) >= 3 and old[1] == f"{c:.2f}" and old[2].startswith(src) and old[2] != src:
            continue
        if d not in existing:
            existing[d] = line; added += 1
        elif existing[d] != line:
            existing[d] = line; updated += 1
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.write_text(header + "\n".join(existing[k] for k in sorted(existing)) + "\n")
    return added, updated


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--boot", action="store_true", help="same as no flag (boot.py calls it so)")
    ap.add_argument("--try-primary", action="store_true", help="one logged investing.com try (WQ-897 A)")
    ap.add_argument("--history", type=int, default=0, help="print the last N sessions")
    a = ap.parse_args()

    stored = read_ledger()
    if a.try_primary:
        rows = fetch_primary()   # SourceStop propagates: a refusal must be seen, not absorbed
        STOP_FILE.write_text(f"OPEN {datetime.now().astimezone().isoformat(timespec='seconds')}: answered. Tell PROME.\n")
        added, updated = write_ledger([(d, c, "investing.com", "") for d, c in rows])
        tag = "investing.com"
    else:
        try:
            rows = fetch_vendor()
        except Exception as e:  # noqa: BLE001
            print(f"  yfinance ^MOVE failed: {type(e).__name__}: {e}")
            rows = []
        # Completed sessions only, and never over a stored row.
        today, stamp = date.today().isoformat(), datetime.now().strftime("%m/%d")
        added, updated = write_ledger([(d, c, f"yfinance ^MOVE daily bar, read {stamp}", "UNCORROBORATED (single source)")
                                       for d, c in rows if d < today and d not in stored])
        tag = "yfinance, UNCORROBORATED"
    if not rows:
        print("  🔴 NO SOURCE RETURNED A VALUE: MOVE is dark. Do not infer one.")
        return 2
    d, c = rows[0]
    print(f"  MOVE [{d}]: {c:.2f}" + (f"  ({c - rows[1][1]:+.2f} vs {rows[1][0]})" if len(rows) > 1 else "") + f"   [{tag}]")
    for name, lvl, side in LINES:
        met = c > lvl if side == "above" else c < lvl
        print(f"     {'✅' if met else '⬜'} {name:26s} {side} {lvl:>6.2f}   margin {c - lvl:+6.2f}")
    for dd, cc in rows[:a.history]:
        print(f"       {dd}  {cc:7.2f}")
    if added or updated:
        print(f"  ✓ appended to MOVE.tsv: +{added} new, {updated} updated ({len(read_ledger())} rows)")
    if gap := missing_sessions(set(read_ledger()) | {x for x, _ in rows}):
        print(f"  🔴 MOVE MISSING for {', '.join(gap)}: the vendor may be frozen (KB-VIO-177)")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
