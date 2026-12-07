#!/usr/bin/env python3
"""
OTTO — Subprime ABS shelf-activity monitor (OTTO-07 instrument)

REPLACES workbook/ABS_ISSUANCE.tsv + scripts/abs_issuance_tracker.py, which were
FROZEN 2026-07-25 after being found INVERTED: the stub emitted `total_deals_ytd 0 /
shelf_halts 0` for a period STATUS documents as robust issuance (EART 2026-3 upsized
to $1.2bn, priced ~2026-06-24). It emitted zeros because nobody ran it — and a reader
could not tell that from an observation of zero issuance.

    OTTO-07: "At least one subprime ABS shelf halts issuance" (resolve 2026-12-31)

A default-zero instrument CANNOT falsify a "something halts" claim. It can only ever
appear to confirm the null. That defect is why this file exists.

DESIGN REQUIREMENT — fail-loud semantics (DAEDALUS spec, 2026-07-25, PAT-060):
  Every emitted row carries a RUN STAMP (run timestamp + query + per-issuer hit counts).
  A zero is only meaningful when attached to a run that provably executed.

  status=OK       -> the run executed, positive control passed, counts are real data
  status=INVALID  -> the run executed but the POSITIVE CONTROL FAILED; counts are
                     meaningless and must not be read (endpoint/schema/query drift)
  status=ERROR    -> the run failed (network/HTTP/parse). NO counts are written.

  There is deliberately NO code path that writes a bare 0 without a run stamp.
  If this script never runs, the ledger simply gains no rows — absence of a row means
  "nobody looked," which is exactly the state the old stub disguised as "nothing happened."

POSITIVE CONTROL (per [[finding_discovery_tool_wrong_slice_false_zero]]):
  Before trusting any zero, the run queries a KNOWN-ACTIVE shelf. If that control
  returns 0 hits, the query/endpoint is broken, not the market — the whole run is
  marked INVALID rather than reporting a false quiet.

Method + the four EDGAR-FTS rules: see AGENTS/OTTO/EDGAR_8K_MONITOR.md (instrument registry).

INTERPRETATION CORRECTION (2026-10-25, OTS-11):
  The producer probes existence of annual trust vintages, not a rolling 90-day
  issuance series. Its historical NO HALT verdict means only that every
  validated shelf has a vintage in that year. It cannot exclude a later halt
  or establish uninterrupted/current access. Probe logic and schema are
  preserved; detector redesign is outside this text repair.
  s054 (2026-12-01, CATO OA4): the emitted verdict itself changed. A run where
  shelves issued now reads "ANNUAL VINTAGE PRESENT ... current halt status NOT
  determined"; "NO HALT" survives only in historical rows.

Usage (changed 2026-12-01, DAEDALUS changelist item 4: DRY RUN IS THE DEFAULT):
  .venv/bin/python3 AGENTS/OTTO/scripts/shelf_halt_monitor.py             # current-year probe, prints the row, writes nothing
  .venv/bin/python3 AGENTS/OTTO/scripts/shelf_halt_monitor.py --year 2026 # explicit vintage year, writes nothing
  .venv/bin/python3 AGENTS/OTTO/scripts/shelf_halt_monitor.py --write <path.tsv>  # append the row to a dated research file
  --dry-run is still accepted and changes nothing. workbook/SHELF_ACTIVITY.tsv is FROZEN
  (2026-09-02): --write refuses any file whose first line is a FROZEN banner, so a
  routine run can no longer append a live row to frozen history. Allow 180 s (EFTS limits).
"""

import json
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

OTTO_DIR = Path(__file__).resolve().parent.parent
LEDGER = OTTO_DIR / "workbook" / "SHELF_ACTIVITY.tsv"

FTS = "https://efts.sec.gov/LATEST/search-index?"
# WQ-600: the SEC contact lives in the gitignored local .env, read by scripts/sec_contact.py (repo root)
sys.path.append(str(next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "sec_contact.py").is_file()) / "scripts"))
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}

# Subprime / near-subprime auto ABS shelves OTTO tracks, by EXACT EDGAR trust-name stem.
# Issuance is probed by testing whether "<stem> <year>-<n>" exists as a filed entity —
# a deterministic existence check, NOT a relevance-ranked sample. (An earlier draft
# sampled relevance-sorted hits and manufactured a false zero for CPS: the shelf was
# fine, the sampling was wrong. Cf. [[finding_discovery_tool_wrong_slice_false_zero]].)
SHELVES = [
    ("Exeter",    "Exeter Automobile Receivables Trust"),
    ("Santander", "Santander Drive Auto Receivables Trust"),
    ("CPS",       "CPS Auto Receivables Trust"),        # LETTER vintages (2026-A/B), not numeric
    ("Westlake",  "Westlake Automobile Receivables Trust"),
    ("Lendbuzz",  "Lendbuzz Securitization Trust"),
    ("GLS",       "GLS Auto Receivables Issuer Trust"),
    ("ACA",       "American Credit Acceptance Receivables Trust"),
    ("Bridgecrest", "Bridgecrest Lending Auto Securitization Trust"),  # = Carvana/DriveTime shelf
    # NOTE: "Carvana Auto Receivables Trust" is NOT an EDGAR entity — the 2026-07-25 run
    # correctly flagged it INVALID rather than reporting Carvana as a halted shelf.
    # Carvana-originated paper securitizes through Bridgecrest (above).
]

# Some shelves vintage by NUMBER (Exeter 2026-3), others by LETTER (CPS 2026-A).
# Probing only one convention manufactures a false "quiet" — CPS was mis-flagged
# INVALID on the 2026-07-25 first run for exactly this reason.
SUFFIXES = [str(i) for i in range(1, 9)] + list("ABCDEFGH")

# RETIRED FROM THE PROBE SET — corporate action, NOT a shelf halt:
#   Flagship Credit Auto Trust — 4 deals 2022, 3 in 2023, 2 in 2024, ZERO 2025-2026.
#   Shape looked like a textbook OTTO-07 halt. Verification (required by this file's own
#   rule) found Flagship Credit Acceptance was ACQUIRED BY INTERVEST in Nov 2025 and
#   rebranded (~"Flagship Financial"), is revamping originations for 2026, and took a
#   $300M facility. The shelf stopped because the issuer was absorbed, not because
#   funding closed. Logged as a near-miss: the instrument surfaced it, the verification
#   rule killed it. Re-add if a successor shelf appears and then goes quiet.

MAX_VINTAGE = 8          # legacy bound; SUFFIXES governs the probe
CONTROL_YEAR_OFFSET = 1  # per-issuer control: the prior year must show >=1 vintage

COLUMNS = [
    "run_ts", "status", "probe_year", "control_year", "shelves_checked",
    "shelves_issuing", "shelves_quiet", "shelves_invalid",
    "per_issuer_vintages", "verdict", "notes",
]


REQUEST_DELAY = 0.15   # EDGAR fair-use pacing (<10 req/s)
MAX_RETRIES = 3


def phrase_exists(phrase, timeout=30):
    """True if EDGAR full-text search matches this exact phrase at all.

    Retries transient HTTP errors with backoff, then RAISES. It must never return False
    because of a network error — a False here would be indistinguishable from "this shelf
    did not issue," which is the exact defect this whole instrument exists to prevent.
    (The 2026-07-25 first run hit EDGAR rate-limiting on CPS/Flagship; the fail-loud path
    correctly reported them as errors rather than as quiet shelves.)"""
    url = FTS + urllib.parse.urlencode({"q": f'"{phrase}"'})
    last = None
    for attempt in range(MAX_RETRIES):
        try:
            time.sleep(REQUEST_DELAY)
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                payload = json.load(r)
            return int(payload["hits"]["total"]["value"]) > 0
        except Exception as e:
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise last


NUMERIC = [str(i) for i in range(1, 7)]
LETTER = list("ABCDEF")


def detect_convention(stem, control_year):
    """Return 'numeric' | 'letter' | None for how this shelf vintages its trusts.

    Determined against the CONTROL year, so a shelf that simply hasn't issued yet this
    year still resolves its convention. None => the stem never matches => config error,
    which must be reported as INVALID rather than as a quiet shelf.
    """
    if phrase_exists(f"{stem} {control_year}-1"):
        return "numeric"
    if phrase_exists(f"{stem} {control_year}-A"):
        return "letter"
    return None


def probe_shelf(stem, year, convention):
    """List the vintages of `stem` that exist for `year`, using the known convention.
    Stops after two consecutive misses — vintages are issued in order."""
    suffixes = NUMERIC if convention == "numeric" else LETTER
    found, misses = [], 0
    for suf in suffixes:
        if phrase_exists(f"{stem} {year}-{suf}"):
            found.append(f"{year}-{suf}")
            misses = 0
        else:
            misses += 1
            if misses >= 2:
                break
    return found


def write_row(row, target=None):
    if target is None:
        print("\n  [dry run, the default] row NOT written (pass --write <path.tsv> to append it):")
        print("  " + "\t".join(str(row[c]) for c in COLUMNS))
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    new = not target.exists()
    with target.open("a") as f:
        if new:
            f.write("\t".join(COLUMNS) + "\n")
        f.write("\t".join(str(row[c]) for c in COLUMNS) + "\n")


def parse_args(argv):
    """Refuse unknown flags, missing values and a FROZEN write target BEFORE any query.
    Returns (rc, year, target); rc None means proceed."""
    year, target, i = datetime.now().year, None, 0
    while i < len(argv):
        a = argv[i]
        if a in ("--help", "-h"):
            print(__doc__.split("Usage", 1)[1] if "Usage" in __doc__ else __doc__)
            return 0, year, target
        if a == "--dry-run":
            i += 1
            continue
        if a in ("--year", "--write"):
            if i + 1 >= len(argv) or argv[i + 1].startswith("-") or not argv[i + 1].strip():
                print(f"shelf_halt_monitor.py: REFUSED: {a} needs a value; nothing queried, nothing written", file=sys.stderr)
                return 2, year, target
            v = argv[i + 1]
            if a == "--year":
                # M4 (PROME code read 12/01): a 4-digit ASCII year between 2000 and next year.
                if not (v.isascii() and v.isdigit() and len(v) == 4 and 2000 <= int(v) <= datetime.now().year + 1):
                    print(f"shelf_halt_monitor.py: REFUSED: --year needs a 4-digit year from 2000 to {datetime.now().year + 1}, got {v!r}; nothing queried, nothing written", file=sys.stderr)
                    return 2, year, target
                year = int(v)
            else:
                # M1/M3/M5 (PROME code read 12/01): the only legal target is a .tsv file under
                # AGENTS/OTTO/research/ (a dated research path). That refuses the FROZEN
                # workbook ledger by PATH, whatever its banner looks like, and any other
                # workbook ledger (e.g. PANEL_10D.tsv), a directory or an empty name.
                target = Path(v).resolve()
                research = (OTTO_DIR / "research").resolve()
                why = None
                if research not in target.parents:
                    why = f"{v!r} is not under AGENTS/OTTO/research/ (fresh readings go to a dated research file)"
                elif target.suffix != ".tsv":
                    why = f"{v!r} is not a .tsv file"
                elif target.is_dir():
                    why = f"{v!r} is a directory"
                elif target.exists():
                    with target.open(encoding="utf-8-sig", errors="replace") as f:
                        head = [f.readline() for _ in range(8)]
                    if any(l.strip().lstrip("#").strip().upper().startswith(("FROZEN", "STATUS: FROZEN")) for l in head):
                        why = f"{target.name} carries a FROZEN banner in its first 8 lines"
                if why:
                    print(f"shelf_halt_monitor.py: REFUSED: {why}; nothing queried, nothing written", file=sys.stderr)
                    return 2, year, target
            i += 2
            continue
        print(f"shelf_halt_monitor.py: REFUSED: unknown argument {a!r}; nothing queried, nothing written. Run --help.", file=sys.stderr)
        return 2, year, target
    return None, year, target


def main():
    rc, year, target = parse_args(sys.argv[1:])
    if rc is not None:
        return rc
    control_year = year - CONTROL_YEAR_OFFSET
    run_ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    print(f"\n{'='*74}")
    print(f"  OTTO Shelf-Activity Monitor (OTTO-07 instrument) — {run_ts}")
    print(f"  Probing {year} vintages; per-issuer control year {control_year}")
    print(f"{'='*74}")
    print(f"\n  {'Shelf':<12} {'control':>8}  {year} vintages")
    print(f"  {'-'*56}")

    row = dict.fromkeys(COLUMNS, "")
    row.update(run_ts=run_ts, probe_year=year, control_year=control_year,
               shelves_checked=len(SHELVES))

    per, issuing, quiet, invalid, errors = {}, [], [], [], []
    for name, stem in SHELVES:
        try:
            convention = detect_convention(stem, control_year)
            ctrl = probe_shelf(stem, control_year, convention) if convention else []
            if not ctrl:
                # Name/convention doesn't resolve -> config error, NOT a halt.
                per[name] = "INVALID"
                invalid.append(name)
                print(f"  {name:<12} {'NONE':>8}  ⚠️ INVALID — no {control_year} vintage either; "
                      f"trust-name stem likely wrong. NOT counted as quiet.")
                continue
            cur = probe_shelf(stem, year, convention)
        except Exception as e:
            per[name] = "ERR"
            errors.append(f"{name}:{type(e).__name__}")
            print(f"  {name:<12} {'ERR':>8}  ⚠️ query failed — NOT counted as quiet")
            continue
        per[name] = ",".join(cur) if cur else "none"
        if cur:
            issuing.append(name)
            print(f"  {name:<12} {len(ctrl):>8}  ✓ {', '.join(cur)}")
        else:
            quiet.append(name)
            print(f"  {name:<12} {len(ctrl):>8}  🔴 QUIET — issued in {control_year}, nothing in {year}")

    row.update(status="OK" if not errors else "OK-PARTIAL",
               shelves_issuing=len(issuing), shelves_quiet=len(quiet),
               shelves_invalid=len(invalid),
               per_issuer_vintages=";".join(f"{k}={v}" for k, v in per.items()))

    if not issuing and not quiet:
        # M2 (PROME code read 12/01): every probe failed or was INVALID. That is no reading
        # at all, never an observed zero; the old code printed "NO HALT ... REAL observed".
        row.update(status="ERROR", verdict="NO VERDICT — no shelf probe succeeded")
        row["notes"] = (f"0 of {len(SHELVES)} shelves returned a usable probe (errors: {','.join(errors) or 'none'}; "
                        f"INVALID: {','.join(invalid) or 'none'}). Nothing about halts can be read from this run.")
        print(f"\n  VERDICT: {row['verdict']}\n  {row['notes']}")
        write_row(row, target)
        return 1
    if quiet:
        row["verdict"] = f"OTTO-07 CANDIDATE — quiet: {','.join(quiet)}"
        note = (f"{len(quiet)} shelf/shelves issued in {control_year} but show NO {year} vintage. "
                f"This is the OTTO-07 signal shape. VERIFY BEFORE RESOLVING: confirm the issuer was not "
                f"acquired, renamed, or simply slower than annual cadence — a shelf halt requires intent "
                f"or inability to issue, not merely a gap.")
    else:
        # s054 (CATO OA4, PROME ONE_LIST A5): annual-vintage existence cannot exclude a
        # stop later in the year, so the producer reports coverage, never "no halt".
        row["verdict"] = (f"ANNUAL VINTAGE PRESENT on all {len(issuing)} validated shelves; "
                          f"current halt status NOT determined" if not (errors or invalid)
                          else f"ANNUAL VINTAGE PRESENT on the {len(issuing)} shelves read, "
                               f"{len(errors) + len(invalid)} not read; current halt status NOT determined")
        lead = (f"All {len(issuing)} validated shelves show" if not (errors or invalid)
                else f"The {len(issuing)} shelves read show")  # s054, B2_READ #18
        note = (f"{lead} at least one {year} vintage (run {run_ts}, "
                f"per-issuer controls passing against {control_year}). This is annual coverage only: "
                f"it cannot exclude issuance early in the year followed by a later stop, and does not "
                f"by itself resolve OTTO-07 negatively.")
    if invalid:
        note += (f" | {len(invalid)} shelf/shelves marked INVALID (no {control_year} vintage — "
                 f"name stem wrong, not quiet): {','.join(invalid)}. FIX THE STEM, do not read as a halt.")
    if errors:
        note += f" | PARTIAL: query errors on {','.join(errors)} — NOT counted as quiet."
    row["notes"] = note

    print(f"\n  VERDICT: {row['verdict']}")
    print(f"  {note}")
    write_row(row, target)
    print(f"\n  {'(dry run, nothing written)' if target is None else f'Appended to {target}'}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
