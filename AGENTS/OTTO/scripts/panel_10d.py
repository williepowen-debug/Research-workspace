#!/usr/bin/env python3
"""
OTTO — Subprime auto ABS performance panel, built from SEC 10-D trustee reports.

WHY THIS EXISTS
  OTTO's subprime performance read came from the Fitch Auto ABS Index, reached only
  through a free trade-press mirror. That mirror decayed (2026: latest obtainable data
  was MARCH), and the paid alternatives were tested 2026-07-25 and are closed —
  S&P's tracker returns HTTP 403, KBRA's full indices spreadsheet requires an ABS
  Premium subscription. Rather than depend on a republication of someone else's index,
  this builds the series from the same primary documents the agencies use.

  Second reason, and the better one: the Fitch index is a BLEND whose composition is
  dominated by Santander's very large, much cleaner deals. That composition bias is
  what broke OTTO-04 — deep-subprime 2022 collateral was >25% CNL while the blended
  index tracked toward ~24.3%. A self-built panel keeps the tiers SEPARATE by
  construction, which is what the thesis actually asks about.

  Third: 10-Ds disclose an EXTENSION RATE (Exeter and peers) that Fitch never
  published. Extensions are the mechanical lever for making a delinquent loan appear
  current — the conduct the Tricolor superseding indictment describes. That field also
  replaces workbook/EXTENSION_PROXY.tsv, frozen 2026-07-25 as a dead manual stub.

WHAT IT IS NOT
  NOT an index. It is a FIXED PANEL of named deals. Do not average across deals of
  different seasoning and call it a market rate — a basket whose composition drifts
  month to month moves for compositional reasons, which is precisely the error this
  panel exists to avoid. Compare like-vintage to like-vintage, or read deals singly.
  Coverage is ~8 deals, not the ~$100B+ universe Fitch tracks; it is a consistent
  probe, not a market aggregate.

FAIL-LOUD (same contract as scripts/shelf_halt_monitor.py)
  - Every row is RUN-STAMPED. A number without a run stamp is not data.
  - A figure is read only from its own cell, plain and positive, and within CEILING.
  - A field that does not parse is written EMPTY with the miss named in `parse_misses`
    — never 0, never carried forward. A missing extension rate means "this issuer does
    not disclose it," not "extensions were zero."
  - POSITIVE CONTROL: a known deal/field/value must reproduce before any run is
    trusted. Control failure marks the whole run INVALID.
  - Unsupported issuers are reported UNSUPPORTED, never silently skipped.
  - Network/parse errors RAISE. They never degrade into a benign-looking number.

Usage:
  .venv/bin/python3 AGENTS/OTTO/scripts/panel_10d.py                 # latest filing per deal
  .venv/bin/python3 AGENTS/OTTO/scripts/panel_10d.py --history 6     # last 6 filings per deal
  .venv/bin/python3 AGENTS/OTTO/scripts/panel_10d.py --dry-run
  .venv/bin/python3 AGENTS/OTTO/scripts/panel_10d.py --backfill      # re-parse every ledger filing + newer
  .venv/bin/python3 AGENTS/OTTO/scripts/panel_10d.py --selftest      # offline merge/seasoning tests
"""

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

OTTO_DIR = Path(__file__).resolve().parent.parent
LEDGER = OTTO_DIR / "workbook" / "PANEL_10D.tsv"
FTS = "https://efts.sec.gov/LATEST/search-index?"
# WQ-600: the SEC contact lives in the gitignored local .env, read by scripts/sec_contact.py (repo root)
sys.path.append(str(next(p for p in Path(__file__).resolve().parents if (p / "scripts" / "sec_contact.py").is_file()) / "scripts"))
from sec_contact import sec_ua
UA = {"User-Agent": sec_ua("Research OTTO {}")}
DELAY, RETRIES = 0.15, 3

# ── Panel ────────────────────────────────────────────────────────────────────
# tier is the analytical point: keep DEEP and BROAD separate, never blended.
PANEL = [
    ("EART 2022-2", "Exeter Automobile Receivables Trust 2022-2", "DEEP",  "exeter"),
    ("EART 2022-3", "Exeter Automobile Receivables Trust 2022-3", "DEEP",  "exeter"),
    ("EART 2023-1", "Exeter Automobile Receivables Trust 2023-1", "DEEP",  "exeter"),
    ("EART 2024-1", "Exeter Automobile Receivables Trust 2024-1", "DEEP",  "exeter"),
    ("SDART 2022-6", "Santander Drive Auto Receivables Trust 2022-6", "BROAD", "santander"),
    ("SDART 2023-1", "Santander Drive Auto Receivables Trust 2023-1", "BROAD", "santander"),
    ("SDART 2024-1", "Santander Drive Auto Receivables Trust 2024-1", "BROAD", "santander"),
    # Carvana/DriveTime shelf — the Carvana sub-thesis's only primary-source collateral read.
    ("BLAST 2024-1", "Bridgecrest Lending Auto Securitization Trust 2024-1", "CARVANA", "bridgecrest"),
    ("BLAST 2023-1", "Bridgecrest Lending Auto Securitization Trust 2023-1", "CARVANA", "bridgecrest"),
]

# Positive control — must reproduce exactly or the run is INVALID.
#
# ⚠ REBUILT 2026-08-03 (s017). The v1 control was ("EART 2022-3","cnl_pct",27.58)
# compared against whatever the LATEST filing returned. That is a threshold pinned to a
# MOVING quantity: the moment a new 10-D lands — the exact event this instrument exists
# to detect — the control fails and marks a perfectly good run INVALID. It fired on
# 2026-08-03 when Exeter's 07-30 filings posted (2022-3 CNL 27.58 -> 27.86) and
# condemned 9 valid rows. Same failure family as OTTO-04/-07/-30
# (auto-memory `finding_threshold_level_is_a_measurement_not_a_constant`).
#
# v2 pins the control to a FIXED ARCHIVED EXHIBIT. It re-parses that one frozen document
# every run, so it tests the PARSER (which must not drift) and never the WORLD (which must).
CONTROL = {
    "deal":   "EART 2022-3",
    "issuer": "exeter",
    "field":  "cnl_pct",
    "value":  27.58,
    "label":  "10-D filed 2026-06-30 (frozen exhibit)",
    "url":    "https://www.sec.gov/Archives/edgar/data/1931330/"
              "000092963826002447/eart2022-3_exhibit991.htm",
}


# Seasoning positive control (CARL ruling 2026-09-17, acceptance condition 2): >=3 rows per
# shelf, INCLUDING both Exeter double-filing dates (filed 2025-12-01 -> collection 2025-10;
# filed 2026-03-03 -> collection 2026-01). Expected values were read OFF THE EXHIBITS by a
# separate raw-text grep on 2026-10-14 (not by this parser), so the control tests the parser
# against the document. Bridgecrest expectations are hand arithmetic on the exhibit's own
# two dates (agreement "dated as of" = closing date, verified for 2024-1 at its 424B5:
# "on or about January 24, 2024 ... the closing date").
_SA = "https://www.sec.gov/Archives/edgar/data/"
SEASONING_CONTROL = [
    # (deal, issuer, exhibit, expected months_seasoned, expected collection month)
    ("EART 2022-2", "exeter", _SA + "1920761/000092963825004454/eart2022-2_exhibit991.htm", 43, "2025-10"),  # double-filing date
    ("EART 2022-2", "exeter", _SA + "1920761/000092963825004752/eart2022-2_exhibit991.htm", 44, "2025-11"),
    ("EART 2022-2", "exeter", _SA + "1920761/000092963826000840/eart2022-2_exhibit991.htm", 46, "2026-01"),  # double-filing date
    ("EART 2024-1", "exeter", _SA + "2005087/000092963826000850/eart2024-1_exhibit991.htm", 25, "2026-01"),  # double-filing date
    ("SDART 2024-1", "santander", _SA + "1383094/000119312525239308/d67309dex991.htm", 21, "2025-09"),
    ("SDART 2024-1", "santander", _SA + "1383094/000119312526013270/d57557dex991.htm", 24, "2025-12"),
    ("SDART 2024-1", "santander", _SA + "1383094/000119312526106789/d108803dex991.htm", 26, "2026-02"),
    ("BLAST 2024-1", "bridgecrest", _SA + "2006743/000110465925059729/tm2517576d1_ex99-1.htm", 17, "2025-05"),
    ("BLAST 2024-1", "bridgecrest", _SA + "1974820/000110465926062002/tm2613972d2_ex99-1.htm", 28, "2026-04"),
    ("BLAST 2024-1", "bridgecrest", _SA + "1974820/000110465926097635/tm2622707d2_ex99-1.htm", 31, "2026-07"),
    ("BLAST 2023-1", "bridgecrest", _SA + "1974820/000110465926061994/tm2613972d1_ex99-1.htm", 31, "2026-04"),
]


def run_seasoning_control():
    """Re-parse each frozen seasoning-control exhibit. True only if EVERY row reproduces
    both its months_seasoned and its collection month; None if any exhibit is unreachable."""
    ok = True
    for deal, issuer, url, want_ms, want_cp in SEASONING_CONTROL:
        try:
            txt = flatten(fetch(url))
        except Exception as e:
            print(f"\n    (seasoning control exhibit unreachable: {deal} {type(e).__name__})", end="")
            return None
        got_ms, miss = months_seasoned(txt, issuer)
        cp, _ = collection_period(txt)
        if got_ms != want_ms or not cp or cp[:7] != want_cp:
            print(f"\n    ✗ {deal} {want_cp}: months_seasoned {got_ms} (want {want_ms}), "
                  f"collection {cp} (want {want_cp}) {miss or ''}", end="")
            ok = False
    return ok


# Santander had NO control on cnl_pct until 2026-12-15, so the opening-balance fault ran
# through every "control PASS". One frozen exhibit per line-number layout, values read off
# the document by a separate raw-text grep.
CNL_CONTROLS = [
    CONTROL,
    {"deal": "SDART 2024-1", "issuer": "santander", "field": "cnl_pct", "value": 10.42,
     "url": "https://www.sec.gov/Archives/edgar/data/1383094/000119312526496348/d191215dex991.htm"},
    {"deal": "SDART 2023-1", "issuer": "santander", "field": "cnl_pct", "value": 9.05,
     "url": "https://www.sec.gov/Archives/edgar/data/1383094/000119312525239286/d71245dex991.htm"},
]


def run_control():
    """Re-parse each frozen control exhibit. True only if every one reproduces, or None if
    any is unreachable."""
    ok = True
    for c in CNL_CONTROLS:
        try:
            txt = flatten(fetch(c["url"]))
        except Exception as e:
            print(f"  (control exhibit unreachable: {c['deal']} {type(e).__name__})")
            return None
        got = read_exhibit(txt, c["issuer"])[0].get(c["field"])
        if got is None or abs(got - c["value"]) >= 0.005:
            print(f"\n    ✗ {c['deal']} {c['field']}: got {got}, want {c['value']}", end="")
            ok = False
    return ok

# ── Cells ────────────────────────────────────────────────────────────────────
# REBUILT 2026-12-16 (independent read, PROME DOCKET line 1677). Until then each pattern
# searched FORWARD from a label for the first thing that looked like a figure, so a cell it
# could not read (a negative, an empty cell) was passed over and the NEXT row's number came
# back as this field's, status OK. Now nothing is searched for:
#   ROW  = the whole label and the line reference printed after it: "Net losses during period
#          {95}", "Net Charged-Off ... {formula} (49 )". Any number is accepted as the
#          reference (tag numbers move between shelves and months), but only ONE reference.
#   CELL = the figure standing directly after the row, plain and positive, followed by what
#          that issuer prints next (NEXT). Anything else there is REFUSED, whatever it is: the rule
#          lists what a good cell looks like, not the ways a negative can be printed.
# Labels ignore case; NEXT does not. Measured on all 168 ledger exhibits.
# TIGHTENED 2026-12-17 (second independent read, findings 1 and 3):
#   BEFORE the label: these reports print a row's line number on BOTH sides of its label, the
#          same number each time (1,233 of 1,233 numbered prints). Without the one in front, a
#          "Prior period ..." or "Average ..." row passed for the current one.
#   AFTER the figure: only what that issuer really prints there (NEXT). It was a list of bad
#          words (CR, Credit ...), and a word not on it (CREDIT, NEGATIVE) let a sign through.
def _row(label):
    return r"\{(?P<n>\d+)\}\s*(?i:" + label + r")\s*\{(?P=n)\}"


def _brow(label, between=r""):          # Bridgecrest prints "(49 )" and, on some rows, a formula or "(B)"
    return r"\(\s*(?P<n>\d+)\s*\)\s*(?i:" + label + r")\s*" + between + r"\(\s*(?P=n)\s*\)"


NEXT = {
    "exeter":      r"\{\d+\}\s*[A-Z]|Collection\s+Period\s+principal\s+amounts|X\.\s+DELINQUENCY|By:",
    "santander":   r"\{\d+\}\s*[A-Z]|\(a\)\s+Unit\s+count|Total\s+\d|II\.\s+NOTE|X\.\s+CREDIT\s+RISK|There\s+was\s+no\s+material\s+change",
    "bridgecrest": r"\(\s*\d{1,3}\s*\)\s*[A-Z]|\(d\)\s+Historical",
}
USD  = r"\s*(?:\$\s*)?(?P<v>(?:\d{1,3}(?:,\d{3})+|\d+)\.\d{2})"
PCT  = r"\s*(?P<v>\d{1,3}\.\d{2})\s*%"
# Pool factor, printed to 6 decimals; the figure kept is cut to 4, as it has been since 2026-07.
# KNOWN, NOT REPAIRED HERE (2026-12-16): the cut lifts 10 of 57 Santander ANL cells by 0.01pp.
RATE = r"\s*(?P<v>[01]\.\d{4})\d{0,4}"


def cell_pattern(figure, issuer):
    return re.compile(figure + r"(?=\s+(?:" + NEXT[issuer] + r"))")

# The 61-90 / 91-120 / 120+ day buckets were read until 2026-12-16 as a fallback for the 60+
# rate. The fallback is gone: it filled a lost issuer figure with a differently defined one
# (Santander's bucket sum runs 0.62 to 0.73pp lower), so the buckets are no longer read.
SPECS = {
    "exeter": {
        # Issuer-stated 60+ aggregate, tested against the deal's own Delinquency Trigger.
        "dq_60plus_direct": (_row(r"Delinquency Rate as of the end of the Collection Period"), PCT),
        "cnl_pct":    (_row(r"Cumulative\s+net\s+loss\s+ratio"), PCT),
        "ext_rate":   (_row(r"Extension Rate"), PCT),
        "net_loss_period": (_row(r"Net losses during period"), USD),
        "beg_balance":     (_row(r"Beginning of Period Aggregate Principal Balance"), USD),
        "liquidated":      (_row(r"Receivables becoming Liquidated Receivables during period\s*\(including Cram Down Losses\)"), USD),
        "liq_proceeds":    (_row(r"Net Liquidation Proceeds collected during period"), USD),
    },
    "santander": {
        "dq_60plus_direct": (_row(r"Delinquency Percentage as of the End of the Collection Period"), PCT),
        # ⚠ 2026-12-15 (CATO RC15-6): the exhibit prints this label TWICE, "(beginning of
        # period)" and then "(end of period)". Until that date the OPENING dollars were read
        # and every Santander CNL on the ledger was one month stale. derive() also needs the
        # issuer's printed ratio below to agree.
        "cum_loss_dollars": (_row(r"Cumulative\s+Net\s+losses\s+since\s+Cut-off\s+Date\s*\(\s*end\s+of\s+period\s*\)"), USD),
        "cnl_stated":       (_row(r"Cumulative\s+Net\s+Loss\s+Ratio\s*\(\s*Net\s+losses\s+since\s+the\s+Cut-off\s+Date[^){]*\)"), PCT),
        "net_loss_period":  (_row(r"Net losses during period"), USD),
        # Initial Purchase row (no line number; it follows the heading "Pool Balance"):
        # units, cut-off date, closing date, THEN the balance.
        "initial_pool":     (r"Pool\s+Balance\s+Initial Purchase\s+[\d,]+\s+\d\d/\d\d/\d{4}\s+\d\d/\d\d/\d{4}", USD),
        # Pool FACTOR (current balance / original). Needed because ANL computed off the
        # INITIAL pool understates a seasoned deal by the amortisation factor, ~6x here.
        "pool_factor":      (_row(r"Pool Factor\s*\(\{\d+\}\s*/\s*Original Pool Balance\)"), RATE),
        # ext_rate deliberately ABSENT — Santander does not disclose it. Absence is
        # recorded as not-disclosed, never as zero.
    },
    "bridgecrest": {
        "dq_60plus_direct": (_brow(r"Receivables greater than 60 days delinquent at end of Collection Period"), PCT),
        "cum_loss_dollars": (_brow(r"The aggregate amount of Net Charged-Off Receivables losses as of the last day of the current Collection Period"), USD),
        "original_pool":    (_brow(r"Original Pool Balance as of Cutoff Date"), USD),
        "net_loss_period":  (_brow(r"Net Charged-Off Receivables losses occurring in current Collection Period", r"(?:\{[^{}]*\}\s*)?"), USD),
        # "(1) Beginning Pool Balance of the Collection Period (1 ) 14,479 $ 271,583,183.15":
        # the receivable COUNT is part of the row; the cell is the dollar balance.
        "pool_balance":     (_brow(r"Beginning Pool Balance of the Collection Period") + r"\s*[\d,]+(?![\d,.])", USD),
        "ext_balance":      (_brow(r"Principal Balance of receivables extended in Collection Period", r"\(B\)\s*"), USD),
    },
}

# BACKSTOP, independent of the patterns above (2026-12-16). A figure outside 0 to the ceiling
# is not written: the cell stays EMPTY, the miss shows the number and the run ends with code 3.
# Each ceiling is about twice the highest figure in the 168 ledger rows of 2026-12-16 (in
# brackets), except extensions, left wide because a disaster month can multiply them. A real
# figure above a ceiling would be news: read the exhibit, then raise the ceiling here. NOT
# caught: a wrong figure that looks ordinary.
CEILING = {"dq_60plus_pct": 35,    # 16.67
           "cnl_pct": 60,          # 28.91
           "anl_pct": 55,          # 26.93
           "recovery_pct": 80,     # 38.18
           "ext_rate_pct": 30}     # 7.85
DISCLOSED = {"exeter": tuple(CEILING), "santander": ("dq_60plus_pct", "cnl_pct", "anl_pct"),
             "bridgecrest": ("dq_60plus_pct", "cnl_pct", "anl_pct", "ext_rate_pct")}

COLUMNS = ["run_ts", "deal", "tier", "issuer", "filing_date", "collection_period",
           "months_seasoned",
           "dq_60plus_pct", "cnl_pct", "anl_pct", "recovery_pct", "ext_rate_pct",
           "status", "parse_misses", "source_url"]

# The 14-column shape that stood until 2026-09-02, kept ONLY so the upsert can read a
# pre-backfill ledger without discarding rows as ragged. Never written.
LEGACY_COLUMNS_14 = [c for c in COLUMNS if c != "collection_period"]

# ── Collection period ────────────────────────────────────────────────────────
# WHY A COLUMN AND NOT A DERIVATION (WQ-107, Will-ruled 2026-09-01):
#   The panel's L1 test is matched-COLLECTION-MONTH YoY. Until 2026-09-02 the collection
#   month was inferred as filing_month minus one. That inference is wrong wherever a
#   filer goes off cadence — Exeter double-filed Dec-2025 and Mar-2026, producing 8
#   collisions and 9 gaps in the inferred series. A leg table registered on an inferred
#   month is the seasonality-mislabel class the 26-of-26 spec exists to kill, so CARL
#   cannot register the V2 downgrade leg until the DISCLOSED period is on the row.
#
# KEYED ON THE ROW LABEL, NEVER ON A TAG NUMBER (CARL 2026-09-01 §3): tag numbering is
# not stable across shelves OR across months on the SAME deal — EART's older template
# runs buckets {97}-{101} with the stated rate at {103}, the same deal a month later
# runs {98}-{102}/{104}, and EART 2026-1 runs {114}-{118}/{120}. A parser keyed on the
# number silently reads the wrong field.
#
# Three disclosed shapes, all label-anchored:
#   exeter/santander : "Collection Period Beginning: MM/DD/YYYY" … "Ending: MM/DD/YYYY"
#   bridgecrest      : "Collection Period: M/D/YYYY Through M/D/YYYY"
# ⚠ 2026-09-02: the date components are separate HTML CELLS on some Bridgecrest
# exhibits, so the flattened text reads "3 /1/2026" — whitespace INSIDE the date. A
# tight \d{1,2}/\d{1,2}/\d{4} missed 2 of 133 rows and reported them as
# label-not-found, i.e. as a missing disclosure rather than a reader defect. The
# separators therefore tolerate surrounding whitespace; the components do not, so this
# cannot bridge two different numbers on the same line.
_D = r"(?P<{}>\d{{1,2}}\s*/\s*\d{{1,2}}\s*/\s*\d{{4}})"
CP_PATTERNS = [
    # bridgecrest single-line form FIRST — its label is a prefix of nothing else,
    # and the two-label form below would not match it.
    re.compile(r"Collection\s+Period\s*:\s*" + _D.format("a")
               + r"\s*(?:Through|through|-|–|—|to)\s*" + _D.format("b")),
    # exeter / santander two-label form. The two labels are NOT adjacent in the
    # flattened text (an "Original" column header sits between them on Exeter), so
    # they are matched independently rather than as one span.
    None,
]
CP_BEGIN = re.compile(r"Collection\s+Period\s+Beginning\s*:\s*" + _D.format("a"))
CP_END   = re.compile(r"Collection\s+Period\s+Ending\s*:\s*" + _D.format("b"))


def _iso(mdy):
    m, d, y = [p.strip() for p in mdy.split("/")]
    return f"{int(y):04d}-{int(m):02d}-{int(d):02d}"


def collection_period(txt):
    """Return ("YYYY-MM-DD/YYYY-MM-DD", None) or (None, reason).

    NEVER falls back to the distribution/filing date. An unreadable period is
    reported as a miss and written EMPTY — the whole point of the column is that the
    period is DISCLOSED, not inferred (root: fail-loud contract above)."""
    m = CP_PATTERNS[0].search(txt)
    if m:
        return f"{_iso(m.group('a'))}/{_iso(m.group('b'))}", None
    b, e = CP_BEGIN.search(txt), CP_END.search(txt)
    if b and e:
        return f"{_iso(b.group('a'))}/{_iso(e.group('b'))}", None
    if b or e:
        return None, "collection_period-half-matched"
    return None, "collection_period-label-not-found"


# ── Months seasoned (CARL ruling 2026-09-17: ISSUER-STATED, distribution-date clock) ──
# Until 2026-10-14 this column was OTTO-COMPUTED as months between the deal's FIRST 10-D
# filing date and this filing date. Read against the exhibits (2026-09-12) that clock was
# -1 on ordinary rows and 0 at the two Exeter double-filing dates (filed 2025-12-01 ->
# collection 2025-10; filed 2026-03-03 -> collection 2026-01), so it was NON-MONOTONE
# inside a deal (43·43, 46·46) and one value mapped to two collection months. The issuer
# keys "Months Seasoned" to the DISTRIBUTION date (one month after the collection
# period). CARL ruled the issuer clock on the grader-checkability test: a grader checking
# the exhibit must find the number in it.
#
#   exeter / santander : the exhibit STATES it ("Months Seasoned: NN"), read label-anchored.
#   bridgecrest        : the exhibit does NOT state it (checked 2026-10-14). It does state
#     the Sale and Servicing Agreement date ("... dated as of January 24, 2024") and the
#     "Distribution Date:", so the value is computed from those TWO EXHIBIT DATES on the
#     convention the other two issuers use (distribution month minus closing month).
#     EXHIBIT-DERIVED, NOT ISSUER-STATED: a grader can check it from the exhibit by
#     arithmetic but will not find it printed. The one place the ruling's letter cannot
#     be met; flagged to CARL.
# Never falls back to filing dates: an unreadable clock is a named miss, written EMPTY.
MS_STATED = re.compile(r"Months\s+Seasoned\s*:\s*(?P<v>\d{1,3})\b")
_MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
BC_AGREEMENT = re.compile(r"dated\s+as\s+of\s+(?P<v>(?:" + _MONTHS + r")\s+\d{1,2}\s*,\s*\d{4})")
BC_DISTRIBUTION = re.compile(r"Distribution\s+Date\s*:\s*" + _D.format("v"))


def months_seasoned(txt, issuer):
    """Return (int, None) or (None, reason). See the block comment above."""
    if issuer in ("exeter", "santander"):
        m = MS_STATED.search(txt)
        return (int(m.group("v")), None) if m else (None, "months_seasoned-label-not-found")
    if issuer == "bridgecrest":
        a, d = BC_AGREEMENT.search(txt), BC_DISTRIBUTION.search(txt)
        if not (a and d):
            return None, "months_seasoned-dates-not-found"
        ad = datetime.strptime(re.sub(r"\s*,\s*", ", ", re.sub(r"\s+", " ", a.group("v"))), "%B %d, %Y")
        dd = datetime.strptime(_iso(d.group("v")), "%Y-%m-%d")
        return (dd.year - ad.year) * 12 + (dd.month - ad.month), None
    return None, "months_seasoned-no-rule-for-issuer"


def _num(s):
    return float(s.replace(",", "")) if s else None


def decode(raw):
    """UTF-8, else Windows-1252. No byte is ever dropped: until 2026-12-17 an undecodable one
    was, so a minus sent as the single byte 0x96 vanished and left a plain positive figure."""
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        return raw.decode("cp1252", "replace")


def fetch(url, timeout=45):
    last = None
    for a in range(RETRIES):
        try:
            time.sleep(DELAY)
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
                return decode(r.read())
        except Exception as e:
            last = e
            time.sleep(1.5 * (a + 1))
    raise last


def flatten(raw):
    import html as _h
    return _h.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw)))


def resolve_trust_cik(hits, phrase):
    """Resolve the CIK of the TRUST named `phrase` — not the depositor.

    `_source.ciks[0]` is the DEPOSITOR, which is shared across every trust a shelf has
    ever issued (all Santander trusts share CIK 1383094). Taking ciks[0] silently
    returns the same filing list for every deal on a shelf, producing *identical
    metrics for different vintages* — plausible-looking and completely wrong. The
    per-trust CIK is embedded in the matching display_name instead.
    Returns None when no display_name matches, which callers must treat as INVALID.
    """
    for h in hits:
        for n in h["_source"].get("display_names", []):
            if phrase.lower() in n.lower():
                m = re.search(r"CIK\s*(\d{6,10})", n)
                if m:
                    return m.group(1).lstrip("0")
    return None


def deal_filings(phrase, want, since=None):
    """Return [(filing_date, cik, accession, form)] newest-first for this deal's 10-Ds AND
    10-D/As (an amendment restates a servicer report; the (deal, collection_period)
    upsert key lets it supersede the original — see merge()). `since` (YYYY-MM-DD)
    keeps every filing on/after that date instead of the newest `want`."""
    r = json.loads(fetch(FTS + urllib.parse.urlencode({"q": f'"{phrase}"', "forms": "10-D"}), 30))
    hits = r.get("hits", {}).get("hits", [])
    if not hits:
        return []
    cik = resolve_trust_cik(hits, phrase)
    if not cik:
        raise RuntimeError(f"could not resolve a trust CIK whose display_name matches {phrase!r}")
    sub = json.loads(fetch(f"https://data.sec.gov/submissions/CIK{int(cik):010d}.json", 30))
    rec = sub["filings"]["recent"]
    out = [(rec["filingDate"][i], cik, rec["accessionNumber"][i], rec["form"][i])
           for i in range(len(rec["form"])) if rec["form"][i] in ("10-D", "10-D/A")]
    out.sort(reverse=True)
    if since:
        return [f for f in out if f[0] >= since], (out[-1][0] if out else None)
    return out[:want], (out[-1][0] if out else None)


def exhibit_text(cik, accession):
    """Resolve the EX-99.1 servicer report for an accession.

    ⚠ 2026-08-27: `index.json` began returning an INCOMPLETE directory listing for
    these filers — only the primary 10-D document plus the index files, with the
    exhibit ABSENT — while the exhibit itself still resolves 200 at its URL and is
    still correctly typed `EX-99.1` in the human `-index.html` document table. The
    old filename-heuristic path therefore matched nothing and fell through to a
    silent "any .htm" fallback, which returns the 10-D WRAPPER (no data table). Every
    field then missed, the row was written `OK-PARTIAL` with blanks, and the upsert
    REPLACED four good rows with empty ones. The positive control passed throughout,
    because it re-parses a FROZEN LOCAL exhibit and so cannot see a resolution fault.

    Resolution order is now: (1) the `-index.html` document table, keyed on the
    declared TYPE (`EX-99.*`) rather than on a filename convention; (2) the
    index.json filename heuristic, kept as a fallback for filers whose index page
    shape differs. There is deliberately NO third fallback: an unresolved exhibit
    RAISES, because substituting a different document silently is what caused the
    data loss."""
    acc = accession.replace("-", "")
    base = f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}"

    # (1) authoritative: the declared document TYPE in the filing index table
    try:
        page = fetch(f"{base}/{accession}-index.html", 30)
        rows = re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S | re.I)
        for row in rows:
            href = re.search(r'href="([^"]+\.(?:htm|txt))"', row, re.I)
            if not href:
                continue
            cells = [re.sub(r"<[^>]+>", "", c).strip()
                     for c in re.findall(r"<td[^>]*>(.*?)</td>", row, re.S | re.I)]
            if any(re.fullmatch(r"EX-99(\.\d+)?", c, re.I) for c in cells):
                url = "https://www.sec.gov" + href.group(1) if href.group(1).startswith("/") \
                      else f"{base}/{href.group(1).rsplit('/', 1)[-1]}"
                return flatten(fetch(url)), url
    except Exception:
        pass  # fall through to the filename heuristic

    # (2) fallback: filename convention in the JSON directory listing
    try:
        idx = json.loads(fetch(f"{base}/index.json", 30))
        names = [i["name"] for i in idx["directory"]["item"]]
    except Exception as e:
        raise RuntimeError(f"could not resolve exhibit: index.html and index.json both failed ({type(e).__name__})")
    cands = [n for n in names if re.search(r"(ex.?99|exhibit.?99)", n, re.I) and n.endswith((".htm", ".txt"))]
    if not cands:
        # NO wrapper fallback — see the docstring. Fail loud rather than parse the wrong document.
        raise RuntimeError(
            "no EX-99 exhibit resolvable (index.html carried no EX-99 type row and "
            f"index.json listed only {names!r}) — refusing to substitute the 10-D wrapper")
    url = f"{base}/{cands[0]}"
    return flatten(fetch(url)), url


def parse(txt, issuer):
    """({field: figure or None}, [named misses]). Every print of a field's row must carry a
    readable cell, and all prints must agree; otherwise the field is None. A refused cell's
    miss shows what was printed there, so a genuine negative (recoveries above losses) can be
    read off the run's output."""
    vals, misses = {}, []
    for field, (row, figure) in SPECS[issuer].items():
        cell = cell_pattern(figure, issuer)
        ends = [m.end() for m in re.finditer(row, txt)]
        cells = [cell.match(txt, e) for e in ends]
        vals[field] = None
        if not ends:
            misses.append(field)
        elif not all(cells):
            e = ends[cells.index(None)]
            shown = " ".join(txt[e:e + 28].replace(";", ",").split())      # no tab or break may reach the TSV
            misses.append(f"{field}-cell-refused[{shown}]")
        elif len({_num(m.group("v")) for m in cells}) > 1:
            misses.append(f"{field}-conflicting-values")
        else:
            vals[field] = _num(cells[0].group("v"))
    if issuer == "santander" and santander_cnl(vals) is None \
            and all(vals[k] is not None for k in ("cum_loss_dollars", "cnl_stated", "initial_pool")):
        misses.append("cnl-computed-disagrees-with-issuer-ratio")
    return vals, misses


def read_exhibit(txt, issuer):
    """parse() + derive() + the CEILING backstop: (the five metrics, named misses)."""
    v, misses = parse(txt, issuer)
    out = derive(v, issuer)
    for k, top in CEILING.items():
        if out[k] is not None and not 0 <= out[k] <= top:
            misses.append(f"{k}-implausible[{out[k]}, bound 0 to {top}]")
            out[k] = None
    if not misses:                      # e.g. a denominator printed 0.00: never blank without a name
        misses += [f"{k}-not-computable" for k in DISCLOSED[issuer] if out[k] is None]
    return out, misses


def santander_cnl(v):
    """The issuer's printed month-end ratio, returned ONLY if closing dollars / original pool
    reproduces it to the two decimals printed (cent amounts, rounded half up; no tolerance).
    Any input missing, or a disagreement -> None, never the other figure."""
    cl, ip, st = v.get("cum_loss_dollars"), v.get("initial_pool"), v.get("cnl_stated")
    if cl is None or not ip or st is None:
        return None
    ratio = Decimal(str(cl)) / Decimal(str(ip)) * 100
    return st if ratio.quantize(Decimal("0.01"), ROUND_HALF_UP) == Decimal(str(st)) else None


def derive(v, issuer):
    """Compute the four comparable metrics. Any input missing -> output None, never 0."""
    out = {}
    # ⚠ 2026-08-27 — DEFINITION RECONCILED WITH CARL, and the panel was internally
    # INCONSISTENT before it. Bridgecrest read the issuer's stated aggregate while
    # Exeter and Santander SUMMED the 61-90 / 91-120 / 121+ buckets — so the deep and
    # broad tiers were measured one way and Carvana another, INSIDE a panel whose whole
    # purpose is cross-tier comparison. All three shelves in fact disclose an
    # issuer-stated 60+ aggregate, each tested against that deal's OWN Delinquency
    # Trigger: SDART {79} (vs {80} 24.00%), EART {102} (vs {103} 40.00%), BLAST (55)
    # (vs (56) 50.00%). That is the contractually operative number and it is now
    # canonical on every shelf (the bucket-sum fallback was removed 2026-12-16).
    # MEASURED GAP (issuer aggregate MINUS bucket sum): Santander +0.62 to +0.73pp
    # across three deals and three months — the BROAD tier was UNDERSTATED by ~0.7pp,
    # so published deep-vs-broad level bifurcation was overstated by about that much.
    # Exeter +0.01pp (its buckets already ~equal its aggregate).
    # DIRECTION IS UNAFFECTED, which is why CARL's V2 grade stands either way:
    # SDART 2022-6 Jun->Jul reads -0.34pp on buckets and -0.39pp on {79}; 2024-1 reads
    # -0.11pp and -0.13pp. Found by CARL 2026-08-27; adopted here because it also
    # removes a defect internal to this panel.
    out["dq_60plus_pct"] = v.get("dq_60plus_direct")

    if issuer == "exeter":
        out["cnl_pct"] = v.get("cnl_pct")
        nl, bb = v.get("net_loss_period"), v.get("beg_balance")
        out["anl_pct"] = round(nl / bb * 12 * 100, 2) if nl is not None and bb else None
        liq, pr = v.get("liquidated"), v.get("liq_proceeds")
        out["recovery_pct"] = round(pr / liq * 100, 2) if liq and pr is not None else None
        out["ext_rate_pct"] = v.get("ext_rate")
    elif issuer == "bridgecrest":
        cl, op = v.get("cum_loss_dollars"), v.get("original_pool")
        out["cnl_pct"] = round(cl / op * 100, 2) if (cl is not None and op) else None
        nl, pb = v.get("net_loss_period"), v.get("pool_balance")
        out["anl_pct"] = round(nl / pb * 12 * 100, 2) if (nl is not None and pb) else None
        out["recovery_pct"] = None      # gross liquidation balance not separably stated
        eb = v.get("ext_balance")
        out["ext_rate_pct"] = round(eb / pb * 100, 2) if (eb is not None and pb) else None
    else:  # santander: issuer's printed ratio, cross-checked on closing dollars / original pool
        ip = v.get("initial_pool")
        out["cnl_pct"] = santander_cnl(v)
        # ANL must be measured against the CURRENT balance, as Exeter's is. Santander
        # states only the initial balance + a pool factor, so reconstruct:
        #   current balance = initial pool x pool factor
        # NOTE: Santander's own stated definition uses the AVERAGE portfolio balance for
        # the period ((beginning + end)/2); this uses the point-in-time balance, so the
        # figure is a close approximation, not the issuer's own published ratio.
        nl, pf = v.get("net_loss_period"), v.get("pool_factor")
        cur = ip * pf if (ip and pf) else None
        out["anl_pct"] = round(nl / cur * 12 * 100, 2) if (nl is not None and cur) else None
        out["recovery_pct"] = None      # gross liquidation balance not disclosed in this format
        out["ext_rate_pct"] = None      # NOT DISCLOSED by this issuer — not zero
    return out


def months_between(a, b):
    da, db = datetime.strptime(a, "%Y-%m-%d"), datetime.strptime(b, "%Y-%m-%d")
    return (db.year - da.year) * 12 + (db.month - da.month)


# ── Ledger I/O, merge and the seasoning check (2026-10-14 repair) ────────────
def ledger_key(rec):
    """(deal, collection_period); a row with no disclosed period keys on its filing date
    so that two period-less rows can never collapse onto one key."""
    cp = rec.get("collection_period", "")
    return (rec.get("deal", ""), cp if cp else "filed:" + rec.get("filing_date", ""))


def read_ledger(path=None):
    path = path or LEDGER
    existing, order = {}, []
    if not path.exists():
        return order, existing
    with path.open() as fh:
        lines = [ln.rstrip("\n") for ln in fh if ln.strip()]
    if lines and lines[0].split("\t")[0] == COLUMNS[0]:
        lines = lines[1:]
    for ln in lines:
        parts = ln.split("\t")
        if len(parts) == len(LEGACY_COLUMNS_14):
            # Pre-2026-09-02 shape: migrate in memory with an EMPTY collection_period,
            # never a guessed one (a skipped ragged row would drop real history).
            print(f"  ⚠ legacy 14-col row migrated (collection_period left EMPTY): {parts[1]} {parts[4]}")
            rec = dict(zip(LEGACY_COLUMNS_14, parts)); rec["collection_period"] = ""
        elif len(parts) != len(COLUMNS):
            print(f"  ⚠ RAGGED ROW skipped ({len(parts)} of {len(COLUMNS)} fields): {ln[:60]}…")
            continue
        else:
            rec = dict(zip(COLUMNS, parts))
        k = ledger_key(rec)
        if k in existing:
            # A duplicate key already on disk is a pre-repair artefact; keep the newer filing.
            if rec.get("filing_date", "") >= existing[k].get("filing_date", ""):
                existing[k] = rec
            continue
        order.append(k); existing[k] = rec
    return order, existing


# Fields a re-read may not lose without saying so.
KEEP_FIELDS = ("months_seasoned", "dq_60plus_pct", "cnl_pct", "anl_pct", "recovery_pct", "ext_rate_pct")


def accession(rec):
    """The filing's accession folder in source_url, or "" when the row carries no URL."""
    parts = rec.get("source_url", "").split("/")
    return parts[-2] if len(parts) > 2 else ""


def merge(order, existing, rows, accept_blanks=False):
    """Upsert `rows` into (order, existing) on ledger_key. SUPERSEDE RULE: a row replaces
    the one on file only if its filing_date is the SAME OR LATER (a re-parse of the same
    report after a parser fix, or a 10-D/A amending it) AND it is not INVALID while the
    row on file is good. An older filing never overwrites its own amendment, whatever
    order the run fetched them in (runs fetch newest-first, so without this the ORIGINAL
    10-D would be written last and win).

    WHAT IS LISTED (main() prints every list and ends with code 3):
      worse    NOT written, the earlier good row stays whole: the SAME filing came back with a
               blank where the row holds a figure (accept_blanks=True is the one route for a
               deliberate tightening), an INVALID read, or another filing of the same date from
               a different filing agent (accession numbers do not order across agents).
      changed  written: the same filing re-read to a different figure (an INVALID earlier row
               included: it is not protected, but its replacement is listed), or any later
               filing for a period already on file. The note gives old -> new and the later filing's form,
               because a later ordinary 10-D is not an amendment.
      blanked  written: a figure became blank. A later filing's blank STANDS; an amendment is
               never filled from the report it amends.
      partial  written: a row with a named miss, or an INVALID one."""
    order, existing = list(order), dict(existing)
    stats = {"added": 0, "replaced": 0, "kept": 0, "worse": [], "changed": [], "blanked": [], "partial": []}
    for r in rows:
        new = {c: str(r.get(c, "")) for c in COLUMNS}
        k = ledger_key(new)
        old = existing.get(k)
        head = f"{new['deal']} {new['collection_period'] or 'no period'} filed {new['filing_date']}: "
        read = f" [{new['status']}: {new['parse_misses'] or 'no miss named'}]"
        if old is None:
            order.append(k); existing[k] = new; stats["added"] += 1
            if new["status"] != "OK":
                stats["partial"].append(head + "new row" + read)
            continue
        na, oa = accession(new), accession(old)
        sameday = new["filing_date"] == old.get("filing_date", "")
        rival = sameday and na and oa and na[:10] != oa[:10]
        if new["filing_date"] < old.get("filing_date", "") or (sameday and na and oa and not rival and na < oa):
            stats["kept"] += 1
            continue
        good = old.get("status", "").startswith("OK")
        same = na == oa if na and oa else sameday
        lost = [c for c in KEEP_FIELDS if old.get(c, "") != "" and new[c] == ""]
        moved = [c for c in KEEP_FIELDS if old.get(c, "") != new[c] and c not in lost]
        note = (head + (", ".join([f"{c} was {old[c]}, now blank" for c in lost]
                                  + [f"{c} {old[c] or 'blank'} -> {new[c]}" for c in moved]) or "no figure changed")
                + ("" if same else f"; a different filing ({r.get('form') or 'form not stated'}, {na or 'no address'})") + read)
        if good and (new["status"] == "INVALID" or rival or lost and same and not accept_blanks):
            stats["kept"] += 1; stats["worse"].append(note)
            continue
        if lost:
            stats["blanked"].append(note)
        elif moved or good and not same:
            stats["changed"].append(note)
        elif new["status"] != "OK":
            stats["partial"].append(note)
        existing[k] = new; stats["replaced"] += 1
    return order, existing, stats


def _ym(cp):
    y, m = int(cp[:4]), int(cp[5:7])
    return y * 12 + m


def check_seasoning(existing):
    """Acceptance condition 3, FAIL-CLOSED: within each deal, ordered by collection month,
    months_seasoned must rise by EXACTLY the number of collection months elapsed — no
    repeat (the old 43·43), no skip (41 -> 43 across one month). Also fails on any OK row
    with an empty months_seasoned or an empty collection_period (condition 1: on EVERY
    row). Returns a list of defects; empty = pass. A coverage gap (a missing month) is
    NOT a defect in the clock and passes if the clock moves by the same number of months."""
    bad, by = [], {}
    for rec in existing.values():
        if not rec.get("status", "").startswith("OK"):
            continue
        if not rec.get("collection_period") or rec.get("months_seasoned", "") == "":
            bad.append(f"{rec.get('deal')} filed {rec.get('filing_date')}: empty "
                       f"collection_period or months_seasoned")
            continue
        by.setdefault(rec["deal"], []).append(rec)
    for deal, recs in by.items():
        recs.sort(key=lambda r: r["collection_period"])
        for a, b in zip(recs, recs[1:]):
            dm = _ym(b["collection_period"]) - _ym(a["collection_period"])
            ds = int(b["months_seasoned"]) - int(a["months_seasoned"])
            if dm == 0:
                bad.append(f"{deal}: collection month {a['collection_period'][:7]} appears twice")
            elif ds != dm:
                bad.append(f"{deal}: {a['collection_period'][:7]}->{b['collection_period'][:7]} "
                           f"is {dm} month(s) but seasoning moves {a['months_seasoned']}->"
                           f"{b['months_seasoned']} ({ds:+d})")
    return bad


def write_ledger(order, existing):
    tmp = LEDGER.with_suffix(".tsv.tmp")
    with tmp.open("w") as fh:
        fh.write("\t".join(COLUMNS) + "\n")
        for k in order:
            fh.write("\t".join(existing[k].get(c, "") for c in COLUMNS) + "\n")
    os.replace(tmp, LEDGER)                       # atomic; never a half-written ledger


def selftest():
    """Offline tests of merge() and check_seasoning(). No network, nothing written.
    Acceptance condition 4's OVERLAP test lives here: a 10-D/A amending a row that sits
    on an Exeter double-filing date."""
    def row(deal, fd, cp, ms, dq, status="OK"):
        return {c: "" for c in COLUMNS} | {"deal": deal, "filing_date": fd,
                "collection_period": cp, "months_seasoned": str(ms), "dq_60plus_pct": str(dq),
                "status": status}
    results = []
    def t(name, cond):
        results.append(cond); print(f"  {'PASS' if cond else 'FAIL'}  {name}")

    # Double-filing date: Exeter filed TWO reports in Dec-2025 (12-01 -> Oct, 12-23 -> Nov).
    base = [row("EART 2022-2", "2025-11-17", "2025-09-01/2025-09-30", 42, 14.00),
            row("EART 2022-2", "2025-12-01", "2025-10-01/2025-10-31", 43, 14.50),
            row("EART 2022-2", "2025-12-23", "2025-11-01/2025-11-30", 44, 15.00)]
    o, e, s = merge([], {}, base)
    t("double-filing date: two December filings stay TWO rows (distinct periods)", len(o) == 3 and s["added"] == 3)
    t("issuer-clock series passes the seasoning check", check_seasoning(e) == [])

    amend = row("EART 2022-2", "2026-01-20", "2025-10-01/2025-10-31", 43, 14.75)   # 10-D/A
    o2, e2, s2 = merge(o, e, [amend])
    k = ("EART 2022-2", "2025-10-01/2025-10-31")
    t("10-D/A on the double-filing row SUPERSEDES it (no extra row)", len(o2) == 3 and s2["replaced"] == 1)
    t("amended values carried", e2[k]["dq_60plus_pct"] == "14.75" and e2[k]["filing_date"] == "2026-01-20")
    t("the other December row is untouched", e2[("EART 2022-2", "2025-11-01/2025-11-30")]["dq_60plus_pct"] == "15.0")

    # A newest-first run fetches the amendment AND the original; the original must not win.
    o3, e3, s3 = merge(o2, e2, [amend, base[1]])
    t("original 10-D re-read after its amendment does NOT overwrite it", e3[k]["dq_60plus_pct"] == "14.75" and s3["kept"] == 1)
    o4, e4, s4 = merge(o, e, [base[1] | {"status": "INVALID", "dq_60plus_pct": ""}])
    t("an INVALID re-parse never overwrites a good row", e4[k]["dq_60plus_pct"] == "14.5" and s4["kept"] == 1)
    o5, e5, s5 = merge(o, e, [row("EART 2022-2", "2025-05-28", "", "", "")])
    t("a period-less row keys on its filing date, never collides", len(o5) == 4)

    # The OLD clock: 41·43·43·44 (filed-date based) must FAIL closed.
    old = [row("EART 2022-2", "2025-10-28", "2025-09-01/2025-09-30", 41, 1),
           row("EART 2022-2", "2025-12-01", "2025-10-01/2025-10-31", 43, 1),
           row("EART 2022-2", "2025-12-23", "2025-11-01/2025-11-30", 43, 1),
           row("EART 2022-2", "2026-01-28", "2025-12-01/2025-12-31", 44, 1)]
    bad = check_seasoning(merge([], {}, old)[1])
    t("old non-monotone clock (41·43·43·44) FAILS closed", len(bad) == 2)
    gap = [row("SDART 2024-1", "2025-12-15", "2025-11-01/2025-11-30", 23, 1),
           row("SDART 2024-1", "2026-02-17", "2026-01-01/2026-01-31", 25, 1)]
    t("coverage gap with a consistent clock passes", check_seasoning(merge([], {}, gap)[1]) == [])
    skip = [gap[0], row("SDART 2024-1", "2026-01-15", "2025-12-01/2025-12-31", 25, 1)]
    t("a seasoning skip across one month FAILS", len(check_seasoning(merge([], {}, skip)[1])) == 1)
    t("an OK row with empty months_seasoned FAILS", len(check_seasoning(merge([], {}, [row("X", "2026-01-15", "2025-12-01/2025-12-31", "", 1)])[1])) == 1)

    # A worse re-read of the same filing (CATO RC15-6 residue, 2026-12-15).
    U = "https://www.sec.gov/Archives/edgar/data/1383094/{}/x.htm"
    good = row("SDART 2024-1", "2026-12-14", "2026-11-01/2026-11-30", 35, 10.09) | {"cnl_pct": "10.42", "source_url": U.format("000119312526496348")}
    blank = good | {"cnl_pct": "", "status": "OK-PARTIAL", "parse_misses": "cnl_stated"}
    ks = ("SDART 2024-1", "2026-11-01/2026-11-30")
    og, eg, _ = merge([], {}, [good])
    _, e6, s6 = merge(og, eg, [blank])
    t("same filing re-read with a blank: earlier row KEPT and the loss listed",
      e6[ks] == {c: str(good.get(c, "")) for c in COLUMNS} and len(s6["worse"]) == 1
      and "cnl_pct was 10.42" in s6["worse"][0] and "cnl_stated" in s6["worse"][0])
    _, e6b, s6b = merge(og, eg, [{k: v for k, v in blank.items() if k != "source_url"}])
    t("  same, matched on filing date when a row has no address", e6b[ks]["cnl_pct"] == "10.42" and len(s6b["worse"]) == 1)
    _, e6c, s6c = merge(og, eg, [good | {"months_seasoned": ""}])
    t("  same, for a lost months_seasoned", e6c[ks]["months_seasoned"] == "35" and len(s6c["worse"]) == 1)
    _, e7, s7 = merge(og, eg, [blank], accept_blanks=True)
    t("  --accept-blanks writes the blank and lists it", e7[ks]["cnl_pct"] == "" and len(s7["blanked"]) == 1 and not s7["worse"])
    _, e8, s8 = merge(og, eg, [good | {"cnl_pct": "10.43"}])
    t("same filing re-read with a CHANGED figure still replaces", e8[ks]["cnl_pct"] == "10.43" and s8["replaced"] == 1 and not s8["worse"])
    later = blank | {"filing_date": "2026-12-28", "source_url": U.format("000119312526499999")}
    _, e9, s9 = merge(og, eg, [later, good])
    t("amendment with a blank replaces; its blank is NOT filled from the older report",
      e9[ks]["cnl_pct"] == "" and e9[ks]["filing_date"] == "2026-12-28" and len(s9["blanked"]) == 1 and s9["kept"] == 1)
    sameday = later | {"filing_date": "2026-12-14"}
    _, e10, s10 = merge(og, eg, [sameday, good])
    t("  same for an amendment filed the same day (higher accession)", e10[ks]["cnl_pct"] == "" and len(s10["blanked"]) == 1 and s10["kept"] == 1)
    _, e11, s11 = merge(*merge([], {}, [good | {"status": "INVALID"}])[:2], [blank])
    t("an INVALID earlier row is not protected", e11[ks]["cnl_pct"] == "" and not s11["worse"])
    t("  but a figure it held and lost is listed", "cnl_pct was 10.42" in (s11["blanked"] + [""])[0])
    inv = merge([], {}, [good | {"status": "INVALID", "cnl_pct": "9.99"}])[:2]
    _, e11b, s11b = merge(*inv, [good])
    t("  and a figure it held that a clean re-read changes is replaced and listed", e11b[ks]["cnl_pct"] == "10.42" and "cnl_pct 9.99 -> 10.42" in (s11b["changed"] + [""])[0])
    _, e12, s12 = merge(og, eg, [later | {"status": "INVALID"}])
    t("an INVALID amendment keeps the good row and is listed", e12[ks]["cnl_pct"] == "10.42" and len(s12["worse"]) == 1)

    # Same date, another filing agent: accession numbers do not order across agents.
    rival = good | {"cnl_pct": "10.50", "source_url": U.format("000092963826000001")}
    _, e13, s13 = merge(og, eg, [rival])
    t("same-day filing from ANOTHER agent: earlier row kept and listed, not guessed", e13[ks]["cnl_pct"] == "10.42" and len(s13["worse"]) == 1)
    t("same filing, changed figure: listed old -> new", "cnl_pct 10.42 -> 10.43" in (s8["changed"] + [""])[0])
    _, _, s14 = merge(og, eg, [good | {"filing_date": "2026-12-28", "source_url": U.format("000119312526499999"), "form": "10-D"}])
    t("a later ordinary 10-D for the same period is listed with its form", "(10-D, 000119312526499999)" in (s14["changed"] + [""])[0])
    _, _, s15 = merge(og, eg, [blank | {"anl_pct": "9.9"}])
    t("a kept row's note also names a figure that changed", all(x in (s15["worse"] + [""])[0] for x in ("cnl_pct was 10.42", "anl_pct blank -> 9.9")))
    _, _, s16 = merge([], {}, [blank])
    t("a NEW row with a named miss is listed", len(s16["partial"]) == 1)
    _, _, s17 = merge(og, eg, [good])
    t("a clean identical re-read lists nothing", not any(s17[x] for x in ("worse", "changed", "blanked", "partial")))

    selftest_cells(t)
    selftest_santander_cnl(t)
    n_fail = results.count(False)
    print(f"\n  selftest: {len(results) - n_fail}/{len(results)} PASS")
    return 0 if n_fail == 0 else 1


# One real exhibit per issuer, whole, from the saved archive of all 168 ledger exhibits. Each
# field: the words before its cell and the figure there, typed from a reading of the exhibit.
EXHIBITS = "research/2026-12-16_sign-repair/exhibits_168.tar.xz"
CELL_TESTS = {
    "exeter": ("ex/000092963826003722__eart2024-1_exhibit991.htm", {
        "dq_60plus_direct": ("Delinquency Rate as of the end", "10.89%"), "cnl_pct": ("Cumulative net loss ratio", "18.36%"),
        "ext_rate": ("Extension Rate", "5.44%"), "net_loss_period": ("Net losses during period", "$3,960,186.74"),
        "beg_balance": ("Beginning of Period Aggregate", "$271,249,252.19"), "liquidated": ("becoming Liquidated Receivables", "$5,639,852.98"),
        "liq_proceeds": ("Net Liquidation Proceeds collected", "$1,679,666.24")}),
    "santander": ("ex/000119312526496348__d191215dex991.htm", {
        "dq_60plus_direct": ("Delinquency Percentage as of", "10.09 %"), "cum_loss_dollars": ("Cut-off Date (end of period)", "167,720,297.14"),
        "cnl_stated": ("Cumulative Net Loss Ratio (Net", "10.42 %"), "net_loss_period": ("Net losses during period", "3,143,885.16"),
        "initial_pool": ("Initial Purchase", "1,609,643,527.83"), "pool_factor": ("Pool Factor", "0.250289")}),
    "bridgecrest": ("ex/000110465926116044__tm2627320d2_ex99-1.htm", {
        "dq_60plus_direct": ("Receivables greater than 60 days", "16.67 %"), "cum_loss_dollars": ("Net Charged-Off Receivables losses as of the last day of the current", "$ 187,127,770.95"),
        "original_pool": ("Original Pool Balance as of", "$ 700,000,143.00"), "net_loss_period": ("Net Charged-Off Receivables losses occurring", "$ 4,962,038.63"),
        "pool_balance": ("Beginning Pool Balance", "$ 239,829,137.48"), "ext_balance": ("Principal Balance of receivables extended", "$ 11,307,966.73")}),
}
BEFORE = ("({})", "( {} )", "$({})", "$ ({} )", "({} )", "[{}]", "(US${})", "-{}", "-${}", "$-{}", "- {}", "\u2212{}", "\u2013 {}", "\u2010{}", "\u2011{}", "\u2014 {}")
AFTER = ("{}-", "{} -", "{} \u2212", "{} CR", "{} (CR)", "{} Cr", "{} DR", "{} Credit", "{} CREDIT", "{} credit", "{} NEGATIVE",
         "{} Net Recovery", "{} (1)", "{} (a)", "{} (1) (a)", "{}*", "{} *", "{} Zzz")
NOFIGURE = ("", "\u2014", "$ \u2014", "N/A", "(50 )", "$ (50 )", "(50)%", "50")


def selftest_cells(t):
    """Acceptance C1, C2, C5, C9: every field, every print form, in a whole real exhibit. A
    planted cell must blank its own field with a miss that names it, and may not change any
    other field or turn any metric into a different number."""
    import io, tarfile
    tar = tarfile.open(fileobj=io.BytesIO((OTTO_DIR / EXHIBITS).read_bytes()))
    for issuer, (name, fields) in CELL_TESTS.items():
        txt = " ".join(flatten(tar.extractfile(name).read().decode("utf-8")).split())
        base, miss0 = parse(txt, issuer)
        met0, _ = read_exhibit(txt, issuer)
        t(f"{issuer}: the saved exhibit reads clean, every field as typed", not miss0 and set(fields) == set(SPECS[issuer])
          and all(base[k] == _num(v.strip("$% ")[:6] if k == "pool_factor" else v.strip("$% ")) for k, (_, v) in fields.items()))
        for field, (words, cell) in fields.items():
            i = txt.index(cell, txt.index(words)); num = cell.strip("$% "); pc = "%" if "%" in cell else ""
            forms = [x.format(num + pc) for x in BEFORE + AFTER] + list(NOFIGURE)
            if pc:
                forms += [f"({num}){pc}", f"({num} ) {pc}", f"( {num} ){pc}", f"-{num} {pc}"]
            bad = []
            for form in forms:
                u = txt[:i] + form + txt[i + len(cell):]
                v, miss = parse(u, issuer); met, _ = read_exhibit(u, issuer)
                if v[field] is not None or not any(m.startswith(field) for m in miss) \
                        or any(v[k] != base[k] for k in base if k != field) \
                        or any(met[k] not in (None, met0[k]) for k in met0):
                    bad.append(form)
            t(f"{issuer}.{field}: {len(forms)} unreadable cells refused by name" + (f"; NOT refused: {len(bad)}, first {bad[:3]} reads {parse(txt[:i] + bad[0] + txt[i + len(cell):], issuer)[0][field]}" if bad else ""), not bad)
        # A differently named row may not stand in for the current one (2026-12-17). Every print of the
        # row gets a neighbour "{n} Prior period <label> {n} <other figure>"; then the current row is
        # renamed too ("Net (current) losses ..."). Field tests are named "<issuer>.<field> ..." so the acceptance run can find them.
        for field, (words, cell) in fields.items():
            row, figure = SPECS[issuer][field]; bad = []
            whole = re.compile("(?P<row>" + row + r")\s*(?P<cell>" + figure.replace("?P<v>", "?:") + ")")
            for word in ("Prior period", "Average"):
                for intact in (True, False):
                    def sub(m):
                        pat = r"(?:\{\d+\}|\(\s*\d+\s*\)|Pool\s+Balance)\s*"; own = re.match(pat, m["row"])     # no `own` when that guard is off
                        lead = (own or re.search(pat + "$", txt[:m.start()])).group(0); rest = m["row"][len(lead) if own else 0:]
                        c = m["cell"]; j = re.search(r"\d", c).start(); other = c[:j] + ("2" if c[j] == "1" else "1") + c[j + 1:]
                        # an un-numbered row (Initial Purchase) is followed by "Total <units>"; numbered ones by "{n} Next"
                        gap = " " if lead[0] in "{(" else " Total 1 Pool Balance "
                        return f"{lead if own else ''}{word} {rest} {other}{gap}{lead}" + f"{rest if intact else rest.replace(' ', ' (current) ', 1)} {c}"
                    u, k = whole.subn(sub, txt); v, miss = parse(u, issuer); met, _ = read_exhibit(u, issuer)
                    good = (v == base and not miss) if intact else (v[field] is None and any(m.startswith(field) for m in miss)
                           and all(met[x] in (None, met0[x]) for x in met0))
                    if not k or not good:
                        bad.append((word, "current row intact" if intact else "current row relabelled", v[field]))
            t(f"{issuer}.{field} row identity: a 'Prior period' or 'Average' row never stands in" + (f"; FAILED {bad[:2]}" if bad else ""), not bad)
            e = txt.index(cell, txt.index(words)) + len(cell); v, miss = parse(txt[:e], issuer)
            t(f"{issuer}.{field} cut-off: a document that stops at the figure is not read", v[field] is None)
    v, miss = parse(txt[:i] + cell + txt[i + len(cell):], "bridgecrest")
    t("a line reference, a count, (B) and a {formula} before a real cell do not stop it", not miss and v["ext_balance"] == 11307966.73)
    j = txt.index("$ 4,962,038.63"); neg = txt[:j] + "$ (4,962,038.63 )" + txt[j + 14:]
    d, miss = read_exhibit(neg, "bridgecrest")
    t("a negative monthly net loss blanks the loss rate and its miss shows the print", d["anl_pct"] is None and any("(4,962,038.63 )" in m for m in miss))
    t("  a zero net loss is a figure, not a blank", read_exhibit(txt[:j] + "$ 0.00" + txt[j + 14:], "bridgecrest")[0]["anl_pct"] == 0)
    d, miss = read_exhibit(txt.replace("$ 239,829,137.48", "$ 0.00"), "bridgecrest")
    t("  a zero denominator blanks by name", d["anl_pct"] is None and "anl_pct-not-computable" in miss)
    miss = parse(txt[:j] + "$ (4,962;\t038.63 )" + txt[j + 14:], "bridgecrest")[1]
    t("  no tab or semicolon from the exhibit reaches the miss", len(miss) == 1 and not set(miss[0]) & set(";\t\n"))
    d, miss = read_exhibit(txt[:j] + "$ 187,127,770.95" + txt[j + 14:], "bridgecrest")
    t("backstop: the reader's 936.31 loss rate, fed as a clean positive cell, is refused", d["anl_pct"] is None and any("936.31" in m for m in miss))
    t("the five ceiling values are the ones chosen 2026-12-16", CEILING == {"dq_60plus_pct": 35, "cnl_pct": 60, "anl_pct": 55, "recovery_pct": 80, "ext_rate_pct": 30})
    u = (txt[:j] + "\u2013" + txt[j:]).encode("cp1252")
    d, miss = read_exhibit(flatten(decode(u)), "bridgecrest")
    t("a minus sent as the single byte 0x96 is kept and refused, not dropped", b"\x96$ 4,962" in u and d["anl_pct"] is None and any("net_loss_period" in m for m in miss))
    t("  a byte undefined in Windows-1252 too is marked, not dropped", decode(b"\x81\x96 1.00") == "\ufffd\u2013 1.00" and decode("\u2212 1.00".encode()) == "\u2212 1.00")
    for k, top in CEILING.items():
        real = globals()["derive"]
        try:
            for x, ok in ((top, True), (top + 0.01, False), (-0.01, False)):
                globals()["derive"] = lambda v, i, k=k, x=x: {m: None for m in CEILING} | {k: x}
                got, miss = read_exhibit(txt, "bridgecrest")
                if (got[k] == x) != ok or any("implausible" in m for m in miss) == ok:
                    t(f"ceiling {k} at {x}", False); break
            else:
                t(f"ceiling {k}: {top} kept, {top + 0.01:.2f} and -0.01 refused", True)
        finally:
            globals()["derive"] = real


# Issuer-printed ratios, typed from a raw-text read of each saved exhibit (2026-12-15,
# research/2026-12-15_santander-loss-reader/own_check.py, which does not import this file).
SDART_SAVED = {
    "research/2026-10-19_quickwins/sources/SDART_{}.txt": {
        "2022-6-2025-09": 11.06, "2022-6-2026-08": 12.31, "2022-6-2026-09": 12.39,
        "2023-1-2025-09": 9.05, "2023-1-2026-08": 10.40, "2023-1-2026-09": 10.54,
        "2024-1-2025-09": 7.16, "2024-1-2026-08": 9.81, "2024-1-2026-09": 10.00},
    "research/2026-12-15_10d-november/raw/SDART_{}.txt": {
        "2022-6_2025-11": 11.42, "2022-6_2026-11": 12.56, "2023-1_2025-11": 9.37,
        "2023-1_2026-11": 10.73, "2024-1_2025-11": 7.83, "2024-1_2026-11": 10.42},
}


def selftest_santander_cnl(t):
    """CATO RC15-6. A saved exhibit that is absent FAILS: it is never skipped."""
    import gzip
    def cnl(txt):
        v, miss = parse(txt, "santander")
        return derive(v, "santander")["cnl_pct"], miss
    base = None
    for pat, want in SDART_SAVED.items():
        for k, w in want.items():
            p = OTTO_DIR / pat.format(k)
            got = cnl(flatten(p.read_text())) if p.is_file() else ("file absent", [])
            t(f"saved exhibit {k} reads the issuer's {w:.2f}", got == (w, []))
            gz = p.with_suffix(".html.gz")
            if "quickwins" in pat:
                got = cnl(flatten(gzip.open(gz, "rt", encoding="utf-8", errors="ignore").read())) if gz.is_file() else ("file absent", [])
                t(f"  same exhibit from its saved .html.gz", got == (w, []))
            if k == "2024-1_2026-11" and p.is_file():
                base = flatten(p.read_text())
    if base is None:
        t("counterexample base exhibit present", False)
        return
    end, stated = "(end of period) {100} 167,720,297.14", "{101} 10.42 %"
    t("counterexample anchors exist in the exhibit", base.count(end) == 1 and base.count(stated) == 1)
    def rejects(name, txt, why):
        got, miss = cnl(txt)
        t(f"{name}: cell EMPTY, miss named", got is None and any(why in m for m in miss))
    rejects("closing line missing (opening still there)", base.replace(end, ""), "cum_loss_dollars")
    rejects("closing cell is a dash", base.replace(end, "(end of period) {100} —"), "cum_loss_dollars-cell-refused")
    rejects("printed ratio missing", base.replace(stated, "{101} —"), "cnl_stated")
    rejects("printed ratio disagrees with the dollars", base.replace(stated, "{101} 10.22 %"), "cnl-computed-disagrees")
    rejects("two different closing values", base + " {100} Cumulative Net losses since Cut-off Date " + end.replace("167,", "164,") + " {101} Cumulative", "cum_loss_dollars-conflicting")
    rejects("closing dollars at 10.425041% beside a printed 10.42", base.replace(end, "(end of period) {100} 167,806,000.00"), "cnl-computed-disagrees")
    got = cnl(base.replace(end, "(end of period) {100} 167,805,337.00"))     # 10.424999%
    t("  just under the rounding boundary is still read", got == (10.42, []))
    rejects("closing value printed negative", base.replace(end, "(end of period) {100} (167,720,297.14 )"), "cum_loss_dollars-cell-refused")
    rejects("two closing values, equal but one negative",
            base + " {100} Cumulative Net losses since Cut-off Date (end of period) {100} (167,720,297.14 ) {101} Cumulative", "cum_loss_dollars-cell-refused")
    rejects("labels swapped (end label on opening dollars)",
            base.replace("(end of period) {100}", "(X) {100}").replace("(beginning of period) {97}", "(end of period) {97}"),
            "cnl-computed-disagrees")


USAGE = """usage: panel_10d.py [--dry-run] [--only <deal substring>] [--history <N>] [--backfill] [--accept-blanks] | --selftest | --help
  (no flag)   full refresh: fetch the latest 10-D per deal and rewrite workbook/PANEL_10D.tsv
  --dry-run   fetch and print, write nothing
  --only S    restrict to deals whose name contains S (case-insensitive)
  --history N fetch the last N filings per deal
  --backfill  re-parse every filing already on the ledger, plus anything newer
  --accept-blanks  let a re-read of the SAME filing blank a figure on file (a deliberate tightening)
  --selftest  run the offline tests, no network
Exit code: 0 every row read clean and no figure on file changed; 2 refused or not written; 3 something is listed (a read failed,
was refused or INVALID, came back worse, changed or blanked a figure; with --dry-run, a row not read clean: a dry run does NOT
compare its figures with the ledger). 1 is a Python crash.
Any other argument is refused before any fetch (rc 2)."""


def check_args(argv):
    """Refuse unknown or incomplete flags BEFORE any network call or write (added
    2026-12-01, DAEDALUS changelist item 3: a misspelled --dryrun or a --help used to
    fall through to a full refresh that rewrites the LIVE ledger). Returns an rc or None."""
    takes_value = {"--history", "--only"}
    bare = {"--dry-run", "--selftest", "--backfill", "--accept-blanks"}
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in ("--help", "-h"):
            print(USAGE)
            return 0
        if a in takes_value:
            if i + 1 >= len(argv) or argv[i + 1].startswith("-"):
                print(f"panel_10d.py: REFUSED: {a} needs a value; nothing fetched, nothing written", file=sys.stderr)
                return 2
            if a == "--only" and not any(argv[i + 1].lower() in d[0].lower() for d in PANEL):
                # M6 (PROME code read 12/01): a value matching no deal used to run the network
                # checks and rewrite the live ledger with identical content.
                print(f"panel_10d.py: REFUSED: --only {argv[i + 1]!r} matches no deal on the panel; nothing fetched, nothing written", file=sys.stderr)
                return 2
            if a == "--history":
                # int() inside try, then >= 1: "0" used to pass isdigit(), fetch zero filings and
                # append 9 INVALID rows to the LIVE ledger with rc 0 (PROME code read B1, 12/01);
                # isdigit() also accepted "²", which then crashed int() (M7).
                try:
                    n = int(argv[i + 1])
                except ValueError:
                    n = 0
                if n < 1 or not argv[i + 1].isascii():
                    print(f"panel_10d.py: REFUSED: --history needs a whole number of 1 or more, got {argv[i + 1]!r}; nothing fetched, nothing written", file=sys.stderr)
                    return 2
            i += 2
            continue
        if a not in bare:
            print(f"panel_10d.py: REFUSED: unknown argument {a!r}; nothing fetched, nothing written. Run --help for the flags.", file=sys.stderr)
            return 2
        i += 1
    return None


def main():
    rc = check_args(sys.argv[1:])
    if rc is not None:
        return rc
    want = 1
    if "--history" in sys.argv:
        want = int(sys.argv[sys.argv.index("--history") + 1])
    dry = "--dry-run" in sys.argv
    # --only <substr>  → restrict the run to deals whose name contains <substr>
    # (case-insensitive). Added 2026-08-14: a full --history backfill is 9 deals x N
    # filings of rate-limited EDGAR fetches and times out interactive runs. The
    # severity-divergence falsifier reads Exeter ONLY (sole issuer disclosing a
    # recovery rate), so it needs `--only EART` rather than a whole-panel pull.
    only = None
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1].lower()
    if "--selftest" in sys.argv:
        return selftest()
    # --backfill → re-parse EVERY filing already on the ledger for each deal (back to that
    # deal's earliest ledger filing_date) plus anything newer. Added 2026-10-14 for the
    # seasoning-clock repair: the ruling requires ONE parser change + a FULL backfill,
    # never hand edits, and check_seasoning() validates the whole ledger, so a partial
    # re-parse would leave old-clock rows beside new-clock rows and fail closed.
    backfill_since = {}
    if "--backfill" in sys.argv:
        for rec in read_ledger()[1].values():
            if rec.get("filing_date"):
                d0 = backfill_since.get(rec["deal"])
                backfill_since[rec["deal"]] = min(d0, rec["filing_date"]) if d0 else rec["filing_date"]
    run_ts = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")

    print(f"\n{'='*104}\n  OTTO 10-D Performance Panel — {run_ts}   ({want} filing(s)/deal)")
    print(f"  FIXED PANEL of named deals — NOT an index. Tiers stay separate by design.\n{'='*104}")

    rows, control_ok, unread = [], None, []
    for deal, phrase, tier, issuer in PANEL:
        if only and only not in deal.lower():
            continue
        if issuer not in SPECS:
            rows.append(dict(run_ts=run_ts, deal=deal, tier=tier, issuer=issuer, status="UNSUPPORTED",
                             parse_misses="no field spec for issuer", filing_date="", collection_period="",
                             months_seasoned="",
                             dq_60plus_pct="", cnl_pct="", anl_pct="", recovery_pct="", ext_rate_pct="", source_url=""))
            print(f"  {deal:14s} UNSUPPORTED — no field spec"); continue
        try:
            filings, first_date = deal_filings(phrase, want, since=backfill_since.get(deal))
        except Exception as e:
            unread.append(f"{deal}: filings not resolved ({type(e).__name__})")
            print(f"  {deal:14s} ERROR resolving filings: {type(e).__name__}"); continue
        if not filings:
            rows.append(dict(run_ts=run_ts, deal=deal, tier=tier, issuer=issuer, status="INVALID",
                             parse_misses="deal phrase matched no 10-D — check the name stem",
                             filing_date="", collection_period="", months_seasoned="",
                             dq_60plus_pct="", cnl_pct="",
                             anl_pct="", recovery_pct="", ext_rate_pct="", source_url=""))
            print(f"  {deal:14s} INVALID — phrase matched no 10-D (name stem wrong?)"); continue

        for fdate, cik, acc, form in filings:
            try:
                txt, url = exhibit_text(cik, acc)
            except Exception as e:
                unread.append(f"{deal} filed {fdate}: exhibit not fetched ({type(e).__name__})")
                print(f"  {deal:14s} {fdate}  ERROR fetching exhibit: {type(e).__name__}"); continue
            d, misses = read_exhibit(txt, issuer)
            cper, cmiss = collection_period(txt)
            if cmiss:
                misses.append(cmiss)
            mseas, mmiss = months_seasoned(txt, issuer)
            if mmiss:
                misses.append(mmiss)
            # ⚠ 2026-08-27: the ledger upsert is last-write-wins, which silently assumes
            # the newest write is the better one. A FAILED parse also wins. On 8/27 a
            # wrong-document fetch wrote all-blank rows over four good EART rows. A row
            # carrying none of the five headline metrics is a PARSE FAILURE, not a
            # partial read: report it and DROP it, so the good row on disk survives.
            headline = ("dq_60plus_pct", "cnl_pct", "anl_pct", "recovery_pct", "ext_rate_pct")
            if all(d[k] is None for k in headline):
                unread.append(f"{deal} filed {fdate}: no headline figure read")
                print(f"  {deal:14s} {tier:5s} {fdate}  ⛔ PARSE FAILURE — zero of "
                      f"{len(headline)} headline metrics resolved; row DROPPED, not upserted "
                      f"(protects any existing row). source={url}")
                continue
            status = "OK" if not misses else "OK-PARTIAL"
            rows.append(dict(run_ts=run_ts, deal=deal, tier=tier, issuer=issuer, filing_date=fdate,
                             collection_period=cper or "",
                             months_seasoned="" if mseas is None else mseas,
                             status=status, parse_misses=";".join(misses), source_url=url, form=form,
                             **{k: ("" if d[k] is None else d[k]) for k in
                                ("dq_60plus_pct","cnl_pct","anl_pct","recovery_pct","ext_rate_pct")}))
            f = lambda k: f"{d[k]:6.2f}" if d[k] is not None else "   n/d"
            print(f"  {deal:14s} {tier:5s} {fdate}  CP {cper or 'NOT-DISCLOSED':>21s}  MS {mseas if mseas is not None else 'n/d':>3}  60+DQ {f('dq_60plus_pct')}  CNL {f('cnl_pct')}"
                  f"  ANL {f('anl_pct')}  REC {f('recovery_pct')}  EXT {f('ext_rate_pct')}"
                  + (f"   ⚠ missed: {','.join(misses)}" if misses else ""))

    # ── Safety net: identical metric tuples across DIFFERENT deals ──────────────
    # Distinct vintages cannot legitimately produce identical performance. When they
    # do, it means every deal resolved to the same filings — the depositor-CIK bug
    # (fixed 2026-07-25, kept as a detector because the failure LOOKS like valid data).
    seen = {}
    for r in rows:
        if r.get("status", "").startswith("OK") and r.get("cnl_pct") != "":
            key = (r["cnl_pct"], r["dq_60plus_pct"], r["anl_pct"], r["filing_date"])
            seen.setdefault(key, []).append(r["deal"])
    dupes = {k: v for k, v in seen.items() if len(set(v)) > 1}
    if dupes:
        print("\n  ⚠️  DUPLICATE-METRIC DETECTOR TRIPPED — different deals returned identical values:")
        for k, v in dupes.items():
            print(f"       {', '.join(sorted(set(v)))}  ->  cnl={k[0]} dq={k[1]} anl={k[2]}")
        print("       This means deals resolved to the SAME filings. Run marked INVALID.")
        for r in rows:
            if r["deal"] in {d for v in dupes.values() for d in v}:
                r["status"] = "INVALID"
                r["parse_misses"] = (r.get("parse_misses", "") + ";duplicate-metrics-across-deals").strip(";")

    print(f"\n  POSITIVE CONTROL — re-parse {len(CNL_CONTROLS)} frozen exhibits, cnl_pct must equal "
          + ", ".join(f"{c['deal']} {c['value']}" for c in CNL_CONTROLS) + ": ", end="")
    control_ok = run_control()
    if control_ok is None:
        print("NOT EVALUATED (control exhibit unreachable) → run marked INVALID")
        for r in rows: r["status"] = "INVALID"
    elif control_ok:
        print("PASS ✓")
    else:
        print("**FAIL** → every value in this run is untrustworthy; run marked INVALID")
        for r in rows: r["status"] = "INVALID"

    print(f"  SEASONING CONTROL — {len(SEASONING_CONTROL)} frozen exhibits, >=3 per shelf, both "
          f"Exeter double-filing dates: ", end="")
    s_ok = run_seasoning_control()
    if s_ok is None:
        print("\n    NOT EVALUATED (exhibit unreachable) → run marked INVALID")
        for r in rows: r["status"] = "INVALID"
    elif s_ok:
        print("PASS ✓")
    else:
        print("\n    **FAIL** → the seasoning parser does not reproduce the exhibits; run marked INVALID")
        for r in rows: r["status"] = "INVALID"

    if dry:
        flawed = [r for r in rows if r["status"] != "OK"]
        print(f"\n  [--dry-run] nothing written; {len(flawed)} row(s) not read clean, {len(unread)} not read at all\n")
        return 3 if flawed or unread else 0

    # ── UPSERT on (deal, collection_period), atomic write ────────────────────
    # History: a blind append until 2026-08-14 (duplicates inflated n), then an upsert on
    # (deal, filing_date). LIQUID registered the vintage hole in that key 2026-09-02: a
    # 10-D/A filed under a NEW date would land as an ADDITIONAL row, and because the
    # headline test is a matched-collection-month YoY DELTA (two endpoints), one amendment
    # could corrupt every YoY pair touching that deal-month. Fixed 2026-10-14 (CARL ruling
    # 2026-09-17, acceptance condition 4): key on the DISCLOSED collection period, which is
    # the stable identity of a servicer report. See merge() for the supersede rule.
    order, existing = read_ledger()
    order, existing, stats = merge(order, existing, rows, "--accept-blanks" in sys.argv)
    def listed(title, notes):
        if notes:
            print(f"\n  ⚠ {title}:")
            for n in notes:
                print(f"       {n}")
    listed("EARLIER ROW KEPT, new read NOT written (a worse re-read, or two same-day filings whose order is unknown)", stats["worse"])
    listed("NOT READ this run: any earlier row stands", unread)
    bad = check_seasoning(existing)
    if bad:
        print("\n  ⛔ SEASONING CHECK FAILED — ledger NOT written (fails closed):")
        for b in bad:
            print(f"       {b}")
        return 2
    write_ledger(order, existing)
    listed("FIGURE CHANGED or a later filing replaced the row: check it against the exhibit", stats["changed"])
    listed("BLANK WRITTEN over a figure (a later filing, or --accept-blanks)", stats["blanked"])
    listed("WRITTEN WITH A NAMED MISS OR INVALID", stats["partial"])
    print(f"\n  {LEDGER.name}: {stats['added']} new row(s), {stats['replaced']} replaced, "
          f"{stats['kept']} kept (an older, INVALID or worse read never overwrites a good row), "
          f"{len(order)} total (upsert on deal+collection_period); seasoning check PASS\n")
    return 3 if unread or any(stats[k] for k in ("worse", "changed", "blanked", "partial")) else 0


if __name__ == "__main__":
    sys.exit(main())
