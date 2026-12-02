#!/usr/bin/env python3
"""
OTTO Boot Sequence — Master Orchestrator

Runs OTTO's automatable boot steps in one command and prints a consolidated brief.
Replaces the manual price/predictions/calendar sweep that gets skipped under time
pressure (which is how OTTO's dashboard goes stale).

What it runs:
  1. Price snapshot — OTTO's tradeable watchlist (CVNA, ALLY) via FORGE fetch.py
  2. Predictions-due scan — thesis/PREDICTIONS.tsv (boot step 4)
  3. Catalyst countdown — docket/CATALYSTS.tsv (boot step 5)
  4. WINTERKORN cadence, hand-off agreement (STATUS pointer, LAST_COMPLETION top block and
     MEMORY LAST SESSION name one session; no appended LATER lines), ledger staleness

What it does NOT do: OTTO's domain data (fraud filings, ABS surveillance, bank
8-Ks) has no clean automated feed — those are news/EDGAR/PACER lookups done
in-session. (The abs_issuance_tracker.py / extension_proxy.py stubs were retired
to archive/ on 2026-10-14.) This kit automates the calendar/ledger/price hygiene only.

Usage:
  .venv/bin/python3 AGENTS/OTTO/scripts/boot.py
  .venv/bin/python3 AGENTS/OTTO/scripts/boot.py --verbose
  .venv/bin/python3 AGENTS/OTTO/scripts/boot.py --no-price   # skip network price call
"""

import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

DATE_ROW = re.compile(r"\d{4}-\d{2}-\d{2}")  # identifies catalyst data rows in sub-script output
TITLE_STAMP = re.compile(r"— \d{4}-\d{2}-\d{2} \d{2}:\d{2}")  # a sub-script title line, not a row

SCRIPTS_DIR = Path(__file__).resolve().parent
OTTO_DIR = SCRIPTS_DIR.parent
WORKSPACE = OTTO_DIR.parent.parent  # Research-workspace/
VENV_PYTHON = WORKSPACE / ".venv" / "bin" / "python3"
FETCH = WORKSPACE / "FORGE" / "tools" / "market-data" / "fetch.py"
STALENESS = WORKSPACE / "scripts" / "ledger_staleness.py"  # fleet enforcer (PROME PAT-035)

WATCHLIST = ["CVNA", "ALLY"]  # OTTO's tradeable names (TRADE.md)

# (label, script_name, args, marker)
# `marker` = a string the script emits UNCONDITIONALLY when it actually ran to completion.
# Required by CHECK_STANDARD §8 rule 5 (RATIFIED 2026-08-17, Will verbatim; DAEDALUS packet
# to OTTO 8/17, encoded 8/27): the summary verdict is derived from MARKER-PRESENT alongside
# rc, never from rc alone. Reason: rc=1 was being folded into "OK" here because
# predictions_due returns 1 on overdue rows — a real flag, not a failure — but that same
# widening made "crashed after printing nothing" and "ran, found overdue" indistinguishable
# in the summary table. Marker splits them: marker present grades FINDINGS vs OK on rc;
# marker ABSENT is FAIL whatever rc says. The marker is the producer's END line, which it
# prints only from its single exit point after a completed scan (s054), and it must be the
# LAST non-blank stdout line, so the same text inside a row cannot satisfy it.
BOOT_SEQUENCE = [
    # s054 (PROME B2_READ #4): the marker is the producer's END line, printed only after a
    # complete scan. The opening banner was printed before any work, so a crash after it
    # passed the check and graded FINDINGS.
    ("Predictions Due",    "predictions_due.py",    [], "END OTTO Predictions Due"),
    ("Catalyst Countdown", "catalyst_countdown.py", [], "END OTTO Catalyst Countdown"),
]


def run(cmd, timeout=60):
    start = time.time()
    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout, cwd=str(WORKSPACE)
        )
        elapsed = time.time() - start
        output = result.stdout
        # CHECK_STANDARD §8 (RATIFIED 2026-08-17): relay stderr UNCONDITIONALLY. The old
        # `rc != 0 and stderr` guard discarded every producer warning emitted at rc 0 —
        # a silent-fallback warning from panel_10d/abs_issuance/extension could not reach
        # this report, which is the one layer above them. A warning nobody can see is
        # indistinguishable from no warning. (DAEDALUS silent-fallback green sweep 8/17.)
        if result.stderr and result.stderr.strip():
            err = result.stderr.strip()
            tail = err[-400:]  # s054: the TAIL holds the exception (B2_READ #13)
            # s054 (follow-up F3): decide on the FULL stderr, then keep the verdict-bearing
            # lines even when the tail cut drops them.
            tb = "Traceback (most recent call last)"
            if tb in err and tb not in tail:
                output += f"\n  STDERR: {tb} [header cut from the tail below]"
            errs = [l.strip() for l in err.splitlines() if l.strip().startswith("ERROR:")]
            if errs and errs[0] not in tail:
                output += f"\n  STDERR: {errs[0][:200]}"
            output += f"\n  STDERR: {tail}"
        return result.returncode, output, elapsed
    except subprocess.TimeoutExpired:
        return 124, f"  TIMEOUT after {time.time()-start:.0f}s", time.time() - start
    except Exception as e:
        return 1, f"  ERROR: {e}", time.time() - start


WINTERKORN_MEMORY = OTTO_DIR / "docket" / "WINTERKORN_MEMORY.md"
WINTERKORN_DUE_DAYS = 7  # CLAUDE.md § Sub-Agents: every OTTO session >=7 days since the last run
LAST_RUN_HEADING = re.compile(r"^### (\d{4}-\d{2}-\d{2})\b", re.M)


def winterkorn_last_run(text):
    """Newest `### YYYY-MM-DD` heading inside `## LAST RUN`, or None.

    Fails closed: no section, or no dated heading in it, returns None and the
    caller reports FAIL. The weekly-Tue cadence lapsed 81 days (7/25 -> 10/14)
    because nothing measured it; this is the measurement (s029, 2026-10-14).
    """
    m = re.search(r"^## LAST RUN\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    if not m:
        return None
    dates = LAST_RUN_HEADING.findall(m.group(1))
    if not dates:
        return None
    return max(datetime.strptime(d, "%Y-%m-%d").date() for d in dates)


# Hand-off agreement (s055, 2026-12-02, Will's "yes go" 08:52 ET). The next session orients
# on three prose surfaces that no other check reads: the STATUS boot-pointer, the top
# LAST_COMPLETION block and MEMORY's LAST SESSION heading. At s055's first closeout MEMORY
# still named s054 and the hand-off block carried appended "LATER" lines that contradicted
# its own fields; nothing flagged it. This compares the session id each one names.
HANDOFF_SURFACES = [
    ("STATUS pointer",       OTTO_DIR / "STATUS.md",          re.compile(r"^> \*\*s(\d{3})\b", re.M)),
    ("LAST_COMPLETION top",  OTTO_DIR / "LAST_COMPLETION.md", re.compile(r"^## COMPLETION — OTTO — .*?\(s(\d{3})\b", re.M)),
    ("MEMORY LAST SESSION",  OTTO_DIR / "MEMORY.md",          re.compile(r"^## LAST SESSION — s(\d{3})\b", re.M)),
]


def handoff_check(texts):
    """texts: {label: file text or None}. Returns (status, lines). Fails closed."""
    ids, lines = {}, []
    for label, _path, pat in HANDOFF_SURFACES:
        m = pat.search(texts.get(label) or "")
        if not m:
            lines.append(f"❌ {label}: no session id found (file missing or heading changed)")
            continue
        ids[label] = int(m.group(1))
    if len(ids) < len(HANDOFF_SURFACES):
        return "FAIL", lines
    newest = max(ids.values())
    stale = [f"{l} names s{v:03d}" for l, v in ids.items() if v != newest]
    lc = texts["LAST_COMPLETION top"]
    top = lc[lc.index("## COMPLETION"):]
    nxt = top.find("\n## COMPLETION", 1)
    later = [l for l in (top if nxt < 0 else top[:nxt]).splitlines() if l.startswith("LATER")]
    if stale:
        lines.append(f"🟠 hand-off surfaces disagree: newest s{newest:03d}; STALE: " + "; ".join(stale)
                     + " (closeout steps 1, 5, 6 not all written back)")
    if later:
        lines.append(f"🟠 top LAST_COMPLETION block carries {len(later)} appended LATER line(s): "
                     "rewrite the block whole (closeout step 6)")
    if stale or later:
        return "FINDINGS", lines
    return "OK", [f"✓ STATUS pointer, LAST_COMPLETION and MEMORY all name s{newest:03d}"]


def main():
    verbose = "--verbose" in sys.argv
    no_price = "--no-price" in sys.argv

    start_time = time.time()
    now = datetime.now()

    print(f"\n{'#'*72}")
    print(f"#{'OTTO BOOT SEQUENCE':^70}#")
    print(f"#  {now.strftime('%A, %B %d, %Y  %H:%M'):^66}#")
    print(f"{'#'*72}")

    results = []

    # 1. Price snapshot (network)
    if not no_price and FETCH.exists():
        print(f"\n  ⏳ Price snapshot ({', '.join(WATCHLIST)})...", flush=True)
        rc, out, elapsed = run([str(VENV_PYTHON), str(FETCH), "price"] + WATCHLIST, timeout=40)
        if out.strip():
            for ln in out.splitlines():
                if ln.strip():
                    print(f"    {ln}")
        results.append(("Price Snapshot", "OK" if rc == 0 else "FAIL", elapsed))
    elif no_price:
        print(f"\n  ⏩ Skipping price snapshot (--no-price)")
        results.append(("Price Snapshot", "SKIP", 0))

    # 2..N scripts
    for label, script_name, args, marker in BOOT_SEQUENCE:
        script_path = SCRIPTS_DIR / script_name
        print(f"\n  ⏳ {label}...", flush=True)
        if not script_path.exists():
            print(f"    SKIP: {script_name} not found")
            results.append((label, "FAIL", 0))
            continue
        rc, out, elapsed = run([str(VENV_PYTHON), str(script_path)] + args)
        # §8 rule 5 — verdict from MARKER-PRESENT alongside rc, never rc alone.
        # predictions_due returns 1 when overdue rows exist: a flag, not a failure. But
        # rc alone cannot tell that apart from a crash, so the END marker gates it.
        # s054 (CATO OA2, PROME ONE_LIST B2 and B2_READ): a producer that prints ERROR:
        # (missing or malformed ledger), or raised a Traceback, could not scan; its rc is
        # inability, not findings. FAIL, so boot exits 1. The STDERR: prefix is stripped
        # before the test (B2_READ #9); the colon form avoids a row ID like "ERROR-1" (#11).
        def _bare(ln):
            t = ln.strip()
            return t[len("STDERR:"):].strip() if t.startswith("STDERR:") else t
        producer_error = (any(_bare(ln).startswith("ERROR:") for ln in out.splitlines())
                          or "Traceback (most recent call last)" in out)
        stdout_part = out.split("\n  STDERR: ")[0]
        last = [ln.strip() for ln in stdout_part.splitlines() if ln.strip()]
        marker_ok = bool(last) and last[-1].startswith(marker)
        if not marker_ok or producer_error:
            status = "FAIL"          # did not run to completion, whatever rc claims
        elif rc == 0:
            status = "OK"
        elif rc == 1:
            status = "FINDINGS"      # ran, and is telling you something
        else:
            status = "FAIL"
        if verbose:
            if out.strip():
                print(out)
        else:
            key = ("🔴", "🟠", "⚠️", "OVERDUE", "IMMINENT", "HIGH PRIORITY",
                   "RECENTLY FIRED", "due soon", "overdue", "OPEN |",
                   "ACKNOWLEDGED in notes", "RESOLVED EARLY",  # s053: countdown's ack lines
                   "ERROR", "STDERR", "TIMEOUT", "Traceback")  # s054: inability is never filtered away
            # Section-sticky pass for RECENTLY FIRED: every fired row must surface
            # regardless of its priority glyph. A 🟡 fired catalyst is still an UNSWEPT
            # catalyst, and filtering the past-due-catch by priority silently re-creates
            # the exact miss the countdown exists to prevent. (2026-07-25: 3 of 4 fired
            # rows were hidden at boot — incl. the First Brands creditor-vote deadline,
            # a direct dependency of the OTTO-32 resolver.)
            # s054 (12/01, Will's "yes fix the boot summary"): the IMMINENT section is
            # sticky too. The glyph filter hid four 🟡 rows that night, one dated TODAY
            # (Hertz watch) and one inside the 5-trading-day window (EART 2026-5). A row
            # inside IMMINENT is due now whatever its priority. Rows dropped elsewhere
            # are COUNTED on one line, never silently removed.
            sticky_start = ("RECENTLY FIRED", "IMMINENT")
            section_end = ("UPCOMING", "HIGH PRIORITY in horizon")
            in_sticky = False
            shown = False
            hidden = 0
            printed = set()
            for ln in out.splitlines():
                if any(k in ln for k in sticky_start) and not DATE_ROW.search(ln):
                    in_sticky = True
                elif in_sticky and any(k in ln for k in section_end):
                    in_sticky = False
                if in_sticky and DATE_ROW.search(ln):
                    print(f"    {ln}")
                    printed.add(ln)
                    shown = True
                    continue
                if any(k in ln for k in key):
                    print(f"    {ln}")
                    printed.add(ln)
                    shown = True
                elif (DATE_ROW.search(ln) and not ln.lstrip().startswith("↳")
                      and not TITLE_STAMP.search(ln)):
                    hidden += 1
            if hidden:
                print(f"    … {hidden} dated row(s) filtered out (not flagged, not in an "
                      f"IMMINENT or FIRED window); boot.py --verbose lists every row")
                shown = True
            if status == "FAIL":
                # s054 (B2_READ #8): never "ran cleanly" beside a FAIL; show the reason.
                tail = [ln for ln in out.splitlines() if ln.strip()][-4:]
                print(f"    ❌ did not complete a scan (END marker absent, ERROR or Traceback). Last output:")
                for ln in tail or ["(no output)"]:
                    if ln in printed:
                        continue  # follow-up D3: already shown above
                    print(f"      {ln.strip()[:200]}")
            elif not shown:
                print(f"    ✓ ran cleanly, no alerts")
        results.append((label, status, elapsed))

    # WINTERKORN cadence — printed directly (not through the keyword filter above).
    print(f"\n  ⏳ WINTERKORN Cadence...", flush=True)
    t0 = time.time()
    try:
        last = winterkorn_last_run(WINTERKORN_MEMORY.read_text(encoding="utf-8"))
    except OSError as e:
        last, err = None, str(e)
    else:
        err = "no dated `### YYYY-MM-DD` heading under `## LAST RUN`"
    if last is None:
        print(f"    ❌ cannot certify the last WINTERKORN run: {err} ({WINTERKORN_MEMORY.name})")
        wk_status = "FAIL"
    else:
        days = (now.date() - last).days
        if days >= WINTERKORN_DUE_DAYS:
            print(f"    🟠 WINTERKORN last ran {last} ({days} days ago) — DUE this session "
                  f"(CLAUDE.md § Sub-Agents; spec docket/WINTERKORN.md)")
            wk_status = "FINDINGS"
        else:
            print(f"    ✓ WINTERKORN last ran {last} ({days} days ago) — not due "
                  f"(due at {WINTERKORN_DUE_DAYS})")
            wk_status = "OK"
    results.append(("WINTERKORN Cadence", wk_status, time.time() - t0))

    print(f"\n  ⏳ Hand-off Agreement...", flush=True)
    t0 = time.time()
    texts = {}
    for label, path, _pat in HANDOFF_SURFACES:
        try:
            texts[label] = path.read_text(encoding="utf-8")
        except OSError:
            texts[label] = None
    ho_status, ho_lines = handoff_check(texts)
    for ln in ho_lines:
        print(f"    {ln}")
    results.append(("Hand-off Agreement", ho_status, time.time() - t0))

    # N. Ledger staleness — workbook TSVs + trade surface (fleet enforcer, read-only alert; PROME PAT-035)
    if STALENESS.exists():
        for slabel, sargs in [("Workbook", []), ("Trade", ["--trade"])]:
            print(f"\n  ⏳ {slabel} Staleness...", flush=True)
            rc, out, elapsed = run([str(VENV_PYTHON), str(STALENESS), "OTTO", "--quiet"] + sargs)
            line = out.strip() or f"✓ {slabel.lower()} surface current or FROZEN"
            print(f"    {line}")
            # rc contract REVISED 2026-08-17 (DAEDALUS shared-script fix, CHECK_STANDARD
            # §8 rule 3): 0 clean · 1 stale FINDINGS · 2 cannot-certify. FINDINGS = the
            # check ran correctly and reported rot — never render it as script failure.
            status = "OK" if rc == 0 else ("FINDINGS" if rc == 1 else "FAIL")
            results.append((f"{slabel} Staleness", status, elapsed))

    # Summary
    total = time.time() - start_time
    print(f"\n{'='*72}")
    print(f"  BOOT SUMMARY")
    print(f"{'='*72}")
    print(f"\n  {'Step':<22} {'Status':>8} {'Time':>8}")
    print(f"  {'-'*42}")
    for label, status, elapsed in results:
        icon = "✅" if status == "OK" else "⏩" if status == "SKIP" else "⚠️" if status == "FINDINGS" else "❌"
        print(f"  {icon} {label:<20} {status:>6} {elapsed:>6.1f}s")
    print(f"\n  Total boot time: {total:.1f}s")
    print(f"  Date: {now.strftime('%Y-%m-%d')} ({now.strftime('%A')})")
    # s053 (12/01, boot audit F3, Will's go 22:17 ET): this kit is charter step 4-5, run
    # AFTER STATUS/LAST_COMPLETION/MEMORY/LESSONS; the old line sent readers back to them.
    print(f"\n  Next (charter Startup): 5a corrections check, 5b inbox census (both lanes), then report (step 6).")
    print(f"  Steps 1-3a (STATUS, LAST_COMPLETION, MEMORY, LESSONS) come BEFORE this kit; read them first if you have not.")
    print(f"  (Domain intel — fraud filings, ABS surveillance, bank 8-Ks — is in-session web/EDGAR work.)\n")

    return 0 if all(r[1] != "FAIL" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
