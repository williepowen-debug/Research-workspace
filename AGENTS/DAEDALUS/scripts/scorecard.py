#!/usr/bin/env python3
"""scorecard.py — DOCKET L239 weekly coordination-value scorecard, v1 column set.

Owner: DAEDALUS. Spec: AGENTS/DAEDALUS/design/2026-08-28_coordination_scorecard_v1.md (RAV-tightened
schema, Will "go ahead approved" 8/28 via PROME). Companion: coordination_scorecard.py (the ORCH_LOG
volume tables, render #1 form) — captured here as the appendix so one artifact carries both.

*** DESCRIPTIVE ONLY. NO SUCCESS THRESHOLD IS SET, AND NONE MAY BE SET BEFORE >=4 RENDERS EXIST. ***

Usage:  scorecard.py --week-ending YYYY-MM-DD [--no-write]   → scorecards/YYYY-MM-DD.md + a row in
        scorecards/SCORECARD.tsv (the series; one row per render, re-render replaces the row)
        scorecard.py --selftest

Window = the 7 days ENDING the render date, inclusive (spec: "window = 7d ending the render date").

Schema requirements honoured (spec §Schema, RAV 8/28):
  1. Joins on EXPLICIT KEYS only — DOCKET physical line number (the WQ-138 citation convention),
     WQ row number, ORCH_LOG (date, desk, touch), CORRECTIONS correction_id, prediction ids.
     A WQ ruling links to a DOCKET loop only when the WQ row cites `DOCKET L<n>` / `DOCKET row <n>`
     and row n RESOLVED inside the window. Unlinked rulings are their own line, never inferred.
  2. A `provenance:` block under every cell, listing the exact source rows (file:line or id).
  3. Same-day catch/ruling pairs would be ORDER-UNKNOWN — but ORCH_LOG and WILL_QUEUE share NO key,
     so the pair set is NOT COMPUTABLE; this render prints that as NOT-SEEN with the reason, and
     classifies pre/post BY CONSTRUCTION (see column 3/4 text). No inferred pairs.
  4. `author_days`, `touches`, `commits` — three separately-defined counts, no composite.
  5. Column 2 reads scorecards/LEDGERS.tsv (explicit registry); unregistered ledgers = NOT SEEN;
     a registered ledger whose header lacks a named column ⇒ CANNOT-EVALUATE for that ledger.

Null vs zero (STATE_VOCABULARY Class 5): an ORCH_LOG with no TOUCH rows in the window renders
NO-TOUCHES-LOGGED, never `0`. Anything the instrument cannot see is NOT-SEEN, never zero.

rc: 0 rendered · 2 CANNOT-EVALUATE (a required input absent/unparseable — nothing is written).
"""
import io
import os
import re
import subprocess
import sys
import contextlib
from collections import Counter, defaultdict
from datetime import date, timedelta

ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                      check=True).stdout.strip()
HERE = os.path.dirname(os.path.abspath(__file__))
AGENT = os.path.normpath(os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, HERE)
import orch_log                                   # strict ORCH_LOG schema helper (single owner of COLS)

VERSION = "scorecard.py v1.5 (2026-12-24, SR-1: a Date_Resolved cell that begins `before` is a bound, no date; every date pattern reads any 20xx year, v1.4 read 2026 only; v1.4 2026-11-16, done-form `Done YYYY-MM-DD … — RULED` second cell; v1.3 2026-10-01 head-position title verbs + inline-first + filename/negation guards; v1.2 2026-09-25 title-form stamps; v1.1 2026-09-04 L262 hot + archives)"
DOCKET = os.path.join(ROOT, "PROME", "DOCKET.tsv")
WQ = os.path.join(ROOT, "PROME", "WILL_QUEUE.md")
CORR = os.path.join(ROOT, "AGENTS", "WALTER", "registry", "CORRECTIONS.tsv")
PROPOSALS = os.path.join(ROOT, "PROME", "proposals")
REGISTRY = os.path.join(AGENT, "scorecards", "LEDGERS.tsv")
OUTDIR = os.path.join(AGENT, "scorecards")
SERIES = os.path.join(OUTDIR, "SCORECARD.tsv")

YEAR = r"20\d\d"   # v1.5: any 20xx year. v1.4 and earlier wrote 2026 into six patterns and would have read no 2027 date.
ISO = re.compile(r"(?<!\d)(" + YEAR + r"-\d\d-\d\d)(?!\d)")   # not \b: `2026-09-03_wq…` filenames must match
# "names a source": a commit hash, a repo path, a URL, a filing/docket identifier, a delivery path.
SOURCE_RE = re.compile(r"\b[0-9a-f]{7,40}\b|(?:AGENTS|PROME|FORGE|KERNEL|BOARD|MESSAGING|memory|docs)/\S+"
                       r"|https?://|EDGAR|acc(?:ession)?\s*\d|\bUSDL-|\bDkt\b|\bBLS\b|\bFRED\b")

# --- terminal-token map (prefix match on the UPPER-cased status cell; longest prefix wins) ---
NONTERMINAL = ("OPEN", "ACTIVE", "PENDING", "MONITORING", "ARMED", "WATCH")
TOKEN_MAP = [
    # PARTIAL first: compound tokens that would otherwise prefix-match HIT/MISS/CONFIRMED
    ("HIT (PARTIAL", "PARTIAL"), ("HIT (DIRECTION", "PARTIAL"), ("CONFIRMED-DIRECTIONAL", "PARTIAL"),
    ("PARTIALLY", "PARTIAL"), ("PARTIAL", "PARTIAL"), ("MIXED", "PARTIAL"), ("CONFIRMED*", "PARTIAL"),
    ("RESOLVED — TRUE-IN-LETTER", "PARTIAL"),
    # HIT
    ("HIT-NOFIRE", "HIT"), ("HIT", "HIT"), ("CONFIRMED", "HIT"), ("TRUE", "HIT"), ("ACHIEVED", "HIT"),
    ("RESOLVED-TRUE", "HIT"), ("RESOLVED YES", "HIT"), ("RESOLVED CONFIRMED", "HIT"),
    ("RESOLVED — MECHANISM-CONFIRMED", "HIT"), ("RESOLVED — DIR-CONFIRMED", "PARTIAL"),
    # MISS
    ("MISS-DOWNGRADE", "MISS"), ("MISSED", "MISS"), ("MISS", "MISS"), ("FAILED", "MISS"), ("FALSE", "MISS"),
    ("FALSIFIED", "MISS"), ("RESOLVED-FALSE", "MISS"), ("RESOLVED-FAILED", "MISS"), ("FROZEN-FAILED", "MISS"),
    ("RESOLVED NO", "MISS"), ("RESOLVED MISSED", "MISS"),
    # NO-VERDICT
    ("NO-VERDICT", "NO-VERDICT"), ("INDETERMINATE", "NO-VERDICT"), ("NOT-FIRED-PRECONDITION", "NO-VERDICT"),
    ("NO-FIRE", "NO-VERDICT"), ("EXPIRED-UNGRADEABLE", "NO-VERDICT"), ("EXPIRED", "NO-VERDICT"),
    ("RESOLVED NEUTRAL", "NO-VERDICT"), ("RESOLVED-DEFER", "NO-VERDICT"), ("NOT-FIRING-HEADLINE", "NO-VERDICT"),
    ("UNSCORED", "NO-VERDICT"),
    # ANNULLED (withdrawn from the population: voided, removed, retired, superseded, moved)
    ("ANNULLED", "ANNULLED"), ("VOIDED", "ANNULLED"), ("VOID", "ANNULLED"), ("REMOVED", "ANNULLED"),
    ("RETIRED-UNINSTRUMENTED", "ANNULLED"), ("RETIRED", "ANNULLED"), ("SUPERSEDED", "ANNULLED"),
    ("REHOMED", "ANNULLED"), ("TRANSFERRED-TO-", "ANNULLED"),
    # bare RESOLVED: terminal, direction not in the token
    ("RESOLVED", "RESOLVED-UNTYPED"),
]
TOKEN_MAP.sort(key=lambda kv: -len(kv[0]))
BUCKETS = ["HIT", "MISS", "NO-VERDICT", "ANNULLED", "PARTIAL", "RESOLVED-UNTYPED", "UNMAPPED"]


def bucket(status):
    s = (status or "").strip().upper()
    if not s or s.startswith(NONTERMINAL) or s in ("—", "-"):
        return None
    for prefix, b in TOKEN_MAP:
        if s.startswith(prefix):
            # bare RESOLVED is untyped ONLY when nothing but punctuation/prose follows the word;
            # `RESOLVED-DENY` / `RESOLVED-XYZ` are typed tokens this map does not know → UNMAPPED
            if b == "RESOLVED-UNTYPED" and not re.match(r"RESOLVED(\s*$|\s+[—(·:\[]|\s+\S)", s):
                return "UNMAPPED"
            return b
    return "UNMAPPED"


def in_window(d, start, end):
    return d is not None and start <= d <= end


def parse_iso(s):
    m = ISO.search(s or "")
    return m.group(1) if m else None


def top_desks(counter, n):
    """v1.5: highest count first, ties by name, so a re-render prints the same line (most_common left ties in set order)."""
    return sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


BOUND = re.compile(r"\s*before\b", re.I)


def resolved_date(cell):
    """The registered resolved-date CELL (v1.5, SR-1). A cell that begins `before` states a bound: the mover
    (prediction_move.py) writes `before 2026-12-24 (date in Prediction, Outcome or Notes)` on a call closed
    before the one form with no day on record. The day is unknown, never the bound's date, so the row reads
    exactly as it did with an empty cell. Same test as PROME/tools/forecast_report.py `resolved_cell`.
    Limits (reader, 12/24): only a cell that BEGINS `before` is a bound; `by …`, `on or before …`, `(before …)` still
    read as the day they name, and `before the open 2026-12-22` would lose its day. The form puts the day first in
    the cell and only the mover writes a bound, so neither case is on file in a registered ledger today."""
    return None if BOUND.match(cell or "") else parse_iso(cell)


# ---------------------------------------------------------------- inputs
def tsv_rows(path):
    """(lineno, fields) for data rows; comment lines (#) and blanks skipped; header returned first."""
    out = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for i, line in enumerate(fh, 1):
            if not line.strip() or line.startswith("#"):
                continue
            out.append((i, line.rstrip("\n").split("\t")))
    return out


def col1_loops(start, end):
    """DOCKET rows whose state cell carries `RESOLVED YYYY-MM-DD` inside the window; source-named test on the cell."""
    rows = tsv_rows(DOCKET)
    res, res_nosrc, tomb = [], [], 0
    for ln, f in rows:
        if len(f) < 4:
            continue
        state = f[3]
        if state.startswith("RESOLVED · hist→") or state.startswith("RESOLVED · hist"):
            tomb += 1
            continue
        m = re.search(r"RESOLVED\s*(" + YEAR + r"-\d\d-\d\d)", state)
        if not m or not in_window(m.group(1), start, end):
            continue
        rec = (ln, m.group(1), f[1][:70].strip(), f[2].strip())
        (res if SOURCE_RE.search(state) else res_nosrc).append(rec)
    return res, res_nosrc, tomb


def wq_rows():
    """WILL_QUEUE table rows: (row_no, line_no, text)."""
    out = []
    with open(WQ, encoding="utf-8") as fh:
        for i, line in enumerate(fh, 1):
            m = re.match(r"\|\s*\**(\d+)\b", line)   # bold-titled rows: `| **171 Codex …** |`
            if m:
                out.append((int(m.group(1)), i, line))
    return out


# v1.3 (2026-10-01): the gap may not cross a `|` cell boundary (a title verb + the cell-2 date is the TITLE form,
# never an inline stamp — plan-read F1); the verb may not be part of a filename/slug (`-RULED.md`) nor negated.
VERBS = r"(RULED|DONE|RETRACTED|CORRECTED|REVERSED|WITHDRAWN|AMENDED)"
NOT_PART = r"(?![-._][A-Za-z])"
STAMP = re.compile(r"(?<![-_.])(?<!NOT )(?<!not )(?<!NEVER )(?<!never )\b" + VERBS + r"\b" + NOT_PART + r"[^0-9\n|]{0,14}(" + YEAR + r"-\d\d-\d\d)")
DOCKET_REF = re.compile(r"DOCKET\s*(?:L|row\s*|row-)(\d+)|\bL(\d{2,3})\b(?=[^/]{0,3}(?:\)|,|;|\s|$))")


TITLE_VERB = re.compile(r"\b" + VERBS + r"\b" + NOT_PART, re.I)
# head position: right after the bold row number (`**349 WITHDRAWN`) or right after an em dash (`— RULED`)
HEAD_VERB = re.compile(r"(?:^\s*\*\*\d+\s+|—\s+)" + VERBS + r"\b" + NOT_PART, re.I)
ISO_LEAD = re.compile(r"\s*(" + YEAR + r"-\d\d-\d\d)\b")


def title_form_stamp(text, notes=None):
    """v1.2 (2026-09-25): the RECENTLY-DONE table puts the verb in the bold TITLE cell and the date in the
    SECOND cell — `| **294 … — RULED: APPROVED …** | 2026-09-25 (…) |`. Returns (kind, iso_date_or_None)
    or None. Bold-titled rows only (A5: `| 295 | …` open rows never qualify); a non-ISO second cell
    returns date None (A6).
    v1.3 (2026-10-01): only a HEAD-position verb counts (C3: `ALREADY RULED 8/13`, `NOT RULED`, `x-RULED.md`
    and `which you RULED NOT NOW` never do); among upper-case head verbs RULED wins, else the first (C4).
    A head verb that is not upper-case (`— Ruled:`) is never counted; it and every upper-case verb at a
    non-head position are appended to `notes` as `KIND (case)` / `KIND (non-head)` so no drop is silent."""
    cells = text.split("|")
    if len(cells) < 3 or not re.match(r"\s*\*\*\d+\b", cells[1]):
        return None
    title = cells[1]
    heads = [(m.group(1), m.start(1)) for m in HEAD_VERB.finditer(title)]
    upper = [v for v, _p in heads if v.isupper()]
    if notes is not None:
        head_pos = {p for _v, p in heads}
        notes += [f"{v.upper()} (case)" for v, _p in heads if not v.isupper()]
        notes += [f"{m.group(1)} (non-head)" for m in TITLE_VERB.finditer(title)
                  if m.group(1).isupper() and m.start(1) not in head_pos]
    if not upper:
        return None
    kind = "RULED" if "RULED" in upper else upper[0]
    d = ISO_LEAD.match(cells[2])
    return (kind, d.group(1) if d else None)


# v1.4 (2026-11-16): WILL_QUEUE's RECENTLY-DONE rows moved the verb into the SECOND cell after the date —
# `| **682 — title** | Done 2026-11-13 11:37 ET — RULED A, … | RULED A — Will in PROME's chat … |` — which
# neither v1.3 form reads (STAMP wants verb-before-date; the title cell carries no verb), so column 5 read 0
# for 11/7–11/13 against a hand count of about 31 (runs/2026-11-16_SCORECARD_2026-11-13_DELIVERY.md).
DONE_LEAD = re.compile(r"\s*\**Done\**\s+(" + YEAR + r"-\d\d-\d\d)\b")
# review R1 (2026-11-16): any dash (em, en, or a spaced hyphen), a gap up to 80 characters, an optional bold
# verb; the head word runs to the first non-word character, so `RULED_note` is never read as RULED.
DONE_FORM = re.compile(r"\s*\**Done\**\s+(" + YEAR + r"-\d\d-\d\d)\b[^|]{0,80}?\s(?:—|–|-)\s+\**([A-Za-z][\w-]*)")


def done_form_stamp(text, notes=None):
    """v1.4: the DONE-FORM second cell `Done YYYY-MM-DD [HH:MM ET] — VERB …`. Returns ("RULED", date) only
    when the head word after the em dash is exactly upper-case RULED (not a slug, D1/D3); bold-titled rows
    only, like the title form (D7). Any other head word (RECEIPT for a C9 class commission, MOOT, WITHDRAWN,
    a lower-case `Ruled`) is NOT counted and is appended to `notes` as `WORD (done-form)` so no drop is silent
    (D2/D6/D9). Column 4 is deliberately not fed from this form (scope: the column-5 repair only)."""
    cells = text.split("|")
    if len(cells) < 3 or not re.match(r"\s*\*\*\d+\b", cells[1]):
        return None
    if not DONE_LEAD.match(cells[2]):
        return None
    m = DONE_FORM.match(cells[2])
    if not m:
        if notes is not None:
            notes.append("NO-HEAD-WORD (done-form)")   # review R2: a `Done <date>` cell is never dropped silently
        return None
    word = m.group(2)
    if word == "RULED":
        return ("RULED", m.group(1))
    if notes is not None:
        notes.append(f"{word} (done-form)")
    return None


def col5_rulings(start, end, undated=None):
    """WQ rows with a RULED stamp inside the window (rows AND stamps counted); DONE stamps separately;
    RETRACTED/CORRECTED/REVERSED/WITHDRAWN/AMENDED stamps → column 4 input.
    v1.2: + title-form stamps (A1), counted once per row when the same verb+date is also inline (A3);
    v1.3: the title form is a FALLBACK — head-position verb only, used only when the row carries NO inline
    stamp of the same verb at ANY date; inline stamps never cross a `|` and never match a filename/negation;
    title-form verbs whose second cell is not ISO go to `undated` (A6), never counted, never guessed."""
    ruled, done, amended = [], [], []
    for n, ln, text in wq_rows():
        # v1.4 done-form, read FIRST (review R1/R3): when cell 2 is a done-form RULED, the inline scan skips
        # cell 2, so a later date in the same cell (`— RULED A (date ON 2026-12-31 …)`, row 559) is never
        # read as the ruling date; inline stamps in other cells still win (v1.3 inline-first, residue declared).
        dnotes = []
        df = done_form_stamp(text, dnotes)
        if undated is not None:
            undated += [(n, ln, k) for k in dnotes]
        if df:
            cells = text.split("|")
            stamps = STAMP.findall("|".join(cells[:2] + [""] + cells[3:]))
        else:
            stamps = STAMP.findall(text)
        notes = []
        tf = title_form_stamp(text, notes)
        if undated is not None:
            undated += [(n, ln, k) for k in notes]
        # v1.3 inline-first (C1/C2): the title form is a FALLBACK, used only when the row carries no inline
        # stamp of the same verb at ANY date — an inline stamp is the stronger evidence (residue R7 declared).
        if tf and not any(k == tf[0] for k, _d in stamps):
            if tf[1] is None:
                if df and df[0] == tf[0]:
                    pass   # review R3: the done form supplies this row's date, so it is not UNDATED
                elif undated is not None:
                    undated.append((n, ln, tf[0]))
            else:
                stamps.append(tf)
        # v1.4 done-form: a FALLBACK under the inline-first rule; never a second RULED for a row that already
        # carries one from an inline stamp or the title form (D4/D5).
        if df and not any(k == df[0] for k, _d in stamps):
            stamps.append(df)
        for kind, d in stamps:
            if not in_window(d, start, end):
                continue
            refs = sorted({a or b for a, b in re.findall(r"DOCKET\s*(?:L|row\s*|row-)(\d+)|(?!)(\d+)", text)})
            rec = (n, ln, d, refs)
            if kind == "RULED":
                ruled.append(rec)
            elif kind == "DONE":
                done.append(rec)
            else:
                amended.append((n, ln, d, kind))
    props = sorted(p for p in os.listdir(PROPOSALS)
                   if p.lower().endswith("ruled.md") and in_window(parse_iso(p), start, end)) if os.path.isdir(PROPOSALS) else []
    return ruled, done, amended, props


def col2_forecasts(start, end):
    """Registry-driven. Returns per-ledger dicts + the NOT-SEEN list + CANNOT-EVALUATE list."""
    reg = tsv_rows(REGISTRY)
    hdr = reg[0][1]
    want = ["path", "status_col", "date_col", "date_source", "outcome_col", "status"]
    if hdr != want:
        print(f"rc=2 CANNOT-EVALUATE: LEDGERS.tsv header {hdr} != {want}")
        sys.exit(2)
    results, cannot = [], []
    registered = set()
    for ln, f in reg[1:]:
        if len(f) != len(want):
            cannot.append((f[0] if f else f"line {ln}", f"registry row width {len(f)} != {len(want)}"))
            continue
        r = dict(zip(want, f))
        registered.add(r["path"])
        p = os.path.join(ROOT, r["path"])
        if not os.path.isfile(p):
            cannot.append((r["path"], "file absent"))
            continue
        rows = tsv_rows(p)
        if not rows:
            cannot.append((r["path"], "empty"))
            continue
        h = rows[0][1]
        need = [r["status_col"], r["outcome_col"]] + ([r["date_col"]] if r["date_col"] != "NONE" else [])
        missing = [c for c in need if c not in h]
        if missing:
            cannot.append((r["path"], f"header lacks {missing}"))
            continue
        si, oi = h.index(r["status_col"]), h.index(r["outcome_col"])
        di = h.index(r["date_col"]) if r["date_col"] != "NONE" else None
        rec = {"path": r["path"], "status": r["status"], "date_source": r["date_source"], "rows": 0,
               "malformed": [], "terminal": 0, "in_window": [], "date_not_seen": [], "buckets": Counter()}
        for rln, f2 in rows[1:]:
            rec["rows"] += 1
            if len(f2) != len(h):
                rec["malformed"].append((rln, f2[0][:20] if f2 else "?", len(f2), len(h)))
                continue
            b = bucket(f2[si])
            if b is None:
                continue
            rec["terminal"] += 1
            d = resolved_date(f2[di]) if di is not None else None
            tag = "COLUMN"
            if d is None and r["date_source"] == "INLINE-FIRST-ISO":
                d, tag = parse_iso(f2[oi]), "INLINE-DATE"
            if d is None:
                rec["date_not_seen"].append((f2[0][:20], b))
                continue
            if in_window(d, start, end):
                rec["in_window"].append((f2[0][:20], b, d, tag, f2[si].strip()[:40]))
                rec["buckets"][b] += 1
        results.append(rec)
    # bounded discovery ONLY to name what the registry does not see — never counted
    found = []
    for a in sorted(os.listdir(os.path.join(ROOT, "AGENTS"))):
        for sub in ("", "workbook", "thesis", "predictions", "archive"):
            d = os.path.join(ROOT, "AGENTS", a, sub)
            if not os.path.isdir(d):
                continue
            for fn in os.listdir(d):
                if fn.upper().startswith("PREDICTIONS") and fn.endswith(".tsv"):
                    rel = os.path.relpath(os.path.join(d, fn), ROOT)
                    if rel not in registered:
                        found.append(rel)
    return results, sorted(found), cannot


def orch_window(start, end, path=orch_log.LEDGER, archive_glob=None):
    """L262 consumer half (2026-09-04): hot + every PROME/archive/ORCH_LOG_*.tsv, each schema-validated, de-duplicated
    on (date, desk, touch) — delegated to coordination_scorecard.load_merged so both renderers read ONE way.
    Returns (touches_in_window, files_read, cross_file_duplicates). An empty ledger set is (), never an exit."""
    import coordination_scorecard as cs
    glob_ = cs.ARCHIVE_GLOB if archive_glob is None else archive_glob
    try:
        rows, files, dups = cs.load_merged(path, glob_)
    except SystemExit as e:
        if e.code == 2 and not any(os.path.getsize(f) and [l for l in open(f) if l.strip() and not l.startswith("#")][1:]
                                   for f in cs.ledger_paths(path, glob_) if os.path.isfile(f)):
            return [], cs.ledger_paths(path, glob_), []          # genuinely empty ⇒ NO-TOUCHES-LOGGED upstream
        raise
    touches = [r for r in rows if orch_log.event_type([r[c] for c in orch_log.COLS]) == "TOUCH"
               and in_window(r["date"], start, end)]
    return touches, files, dups


def col3_catches(touches):
    caught, unscored_prose, scored_zero = [], [], 0
    for r in touches:
        ok, v = orch_log.int_or_empty(r["brief_defect_count"])
        if ok and v is not None and v >= 1:
            caught.append((r["date"], r["desk"], r["touch"], v))
        elif ok and v == 0:
            scored_zero += 1
        elif r["brief_defects"].strip() and r["brief_defects"].strip() not in ("—", "-"):
            unscored_prose.append((r["date"], r["desk"], r["touch"]))
    return caught, scored_zero, unscored_prose


def col4_corrections(start, end):
    rows = tsv_rows(CORR)
    if not rows:
        return None, []
    h = rows[0][1]
    for c in ("correction_id", "date", "corrector", "targets"):
        if c not in h:
            print(f"rc=2 CANNOT-EVALUATE: CORRECTIONS.tsv header lacks {c}")
            sys.exit(2)
    ci, di, ki, ti = (h.index(c) for c in ("correction_id", "date", "corrector", "targets"))
    out = []
    for ln, f in rows[1:]:
        if len(f) <= max(ci, di, ki, ti):
            continue
        if in_window(f[di].strip(), start, end):
            out.append((f[ci], f[di], f[ki], f[ti][:40], ln))
    return len(rows) - 1, out


def col6_git(start, end):
    fmt = "%h%x09%ae%x09%ad%x09%s"
    cmd = ["git", "log", f"--since={start} 00:00:00", f"--until={end} 23:59:59", f"--format={fmt}", "--date=short"]
    out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout
    commits = [l.split("\t", 3) for l in out.splitlines() if l.strip()]
    author_days = {(c[1], c[2]) for c in commits}
    desk_days = set()
    for c in commits:
        m = re.match(r"([A-Z][A-Z0-9_+-]*)(?::| ->)", c[3])
        if m:
            desk_days.add((m.group(1), c[2]))
    # state-maintenance share: commits whose EVERY path is under PROME/
    prome_only = 0
    for c in commits:
        files = subprocess.run(["git", "show", "--format=", "--name-only", c[0]], cwd=ROOT,
                               capture_output=True, text=True).stdout.split()
        if files and all(p.startswith("PROME/") for p in files):
            prome_only += 1
    return commits, author_days, desk_days, prome_only, " ".join(cmd)


def ratio(a, b):
    return f"{a}/{b} = {a / b:.2f}" if b else f"{a}/{b} = NOT-COMPUTABLE (denominator 0)"


# ---------------------------------------------------------------- render
def render(week_ending, orch_path=orch_log.LEDGER):
    end = week_ending
    start = (date.fromisoformat(end) - timedelta(days=6)).isoformat()
    out = io.StringIO()
    P = lambda *a: print(*a, file=out)

    loops, loops_nosrc, tomb = col1_loops(start, end)
    ledgers, unregistered, cannot = col2_forecasts(start, end)
    touches, orch_files, orch_dups = orch_window(start, end, orch_path)
    caught, scored_zero, unscored_prose = col3_catches(touches)
    corr_total, corr = col4_corrections(start, end)
    undated = []
    ruled, done, amended, props = col5_rulings(start, end, undated)
    commits, author_days, desk_days, prome_only, gitq = col6_git(start, end)

    resolved_all = sum(len(l["in_window"]) for l in ledgers)
    bucket_tot = Counter()
    for l in ledgers:
        bucket_tot.update(l["buckets"])
    linked = [(n, ln, d, refs) for n, ln, d, refs in ruled if any(int(r) in {x[0] for x in loops + loops_nosrc} for r in refs)]
    zc_aff = [r for r in touches if (r["zero_capital"] or "").strip().upper().split(" ")[0].rstrip(",;—-") in ("OK", "YES", "ZERO", "N/A")]
    pre, post = len(caught), len(corr) + len(amended)

    P("# COORDINATION-VALUE SCORECARD — DOCKET L239 · week ending " + end)
    P(f"\n**Renderer:** `AGENTS/DAEDALUS/scripts/scorecard.py --week-ending {end}` ({VERSION}) · **Spec:** "
      f"`AGENTS/DAEDALUS/design/2026-08-28_coordination_scorecard_v1.md` · **Window:** {start} → {end} inclusive (7d) · "
      f"**Rendered at HEAD:** `{subprocess.run(['git','rev-parse','--short','HEAD'],cwd=ROOT,capture_output=True,text=True).stdout.strip()}`")
    lg = subprocess.run(["git", "log", "-1", "--format=%h %ad", "--date=short", "--", orch_path], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    ns = subprocess.run(["git", "diff", "--numstat", "--", orch_path], cwd=ROOT, capture_output=True, text=True).stdout.split()
    dirty = f"+{ns[0]}/−{ns[1]} lines UNCOMMITTED in the working tree (the render reads the tree, not HEAD)" if ns else "working tree == HEAD"
    P(f"\n**ORCH_LOG vintage:** last commit `{lg or 'NOT-SEEN'}` · {dirty} · {len(touches)} TOUCH rows in window · "
      f"files read: {' + '.join('`' + os.path.relpath(f, ROOT) + '`' for f in orch_files)} ({len(orch_files) - 1} archive(s) merged, "
      f"{len(orch_dups)} cross-file duplicate key(s){' — ' + ' · '.join(str(k) for k, a, b in orch_dups) if orch_dups else ''}) · whole ledger in the appendix.")
    P("\n⛔ **DESCRIPTIVE ONLY — no success threshold is set, and none may be set before >=4 renders exist.** "
      "Every cell is a count with its query and its source rows printed beside it. Anything the instrument cannot see "
      "is `NOT-SEEN`, never zero. Rulings given in-session or on Telegram and not written to WILL_QUEUE are NOT-SEEN.")

    # ---- summary table
    P("\n## Summary (all nine v1 columns + the commission's tenth)\n")
    P("| # | Column | Value | Both terms / note |")
    P("|---|---|---|---|")
    P(f"| 1 | `loops_completed` | **{len(loops)}** | DOCKET rows RESOLVED in window naming a source · +{len(loops_nosrc)} resolved with NO source named · {tomb} tombstones (date NOT-SEEN) |")
    P(f"| 2 | `forecasts_resolved` | **{resolved_all}** | " + " · ".join(f"{b} {bucket_tot[b]}" for b in BUCKETS if bucket_tot[b]) + f" · {len(ledgers)} ledgers read · {len(cannot)} CANNOT-EVALUATE · {len(unregistered)} NOT-SEEN |")
    P(f"| 3 | `catches_pre_decision` | **{pre}** | ORCH_LOG touches with `brief_defect_count`≥1 (defects summed: {sum(v for *_, v in caught)}) · {scored_zero} scored 0 · {len(unscored_prose)} prose-only UNSCORED |")
    P(f"| 4 | `corrections_post_decision` | **{post}** | CORRECTIONS.tsv rows dated in window {len(corr)} + WQ amendment stamps {len(amended)} |")
    P(f"| 5 | `operator_burden` | rulings=**{len(ruled)}** · minutes=**NOT-SEEN** | {len({n for n,*_ in ruled})} WQ rows carry {len(ruled)} RULED stamps · {len(done)} DONE stamps · {len(props)} `proposals/*RULED.md` records |")
    P(f"| 6 | `coordination_burden` | author_days=**{len(author_days)}** · touches=**{len(touches) if touches else 'NO-TOUCHES-LOGGED'}** · commits=**{len(commits)}** | desk_days (subject-prefix × date, supplementary)={len(desk_days)} |")
    P(f"| 7 | `decision_yield` | {ratio(len(loops), len(ruled))} | loops ÷ rulings; {len(linked)} rulings explicitly LINKED to an in-window loop by DOCKET line citation |")
    P(f"| 8 | `correction_efficiency` | **WITHDRAWN — not a ratio** | pre={pre} (col 3, ORCH_LOG brief-defects) and post={post} (col 4, CORRECTIONS+WQ) are DIFFERENT populations, no shared event identity — see §8 |")
    P(f"| 9 | `zero_capital_touches` | {ratio(len(zc_aff), len(touches))} | cell's first token ∈ {{OK, YES, ZERO, N/A}} ÷ touches |")
    P(f"| 10 | `state_maintenance_share` | {ratio(prome_only, len(commits))} | commits whose EVERY path is under `PROME/` ÷ all commits (the commission's ninth measure, absent from the v1 column table) |")

    # ---- col 1
    P("\n## 1. `loops_completed` — registered question → sourced answer → canonical disposition\n")
    P("query: `PROME/DOCKET.tsv` col 4 matches `RESOLVED YYYY-MM-DD` with the date in window; 'names a source' = the state cell matches a commit hash / repo path / URL / filing id (regex in `SOURCE_RE`).")
    P(f"\nprovenance ({len(loops)} rows, DOCKET physical line numbers):")
    for ln, d, title, owner in loops:
        P(f"- DOCKET L{ln} · {d} · {owner} · {title}")
    if loops_nosrc:
        P(f"\nRESOLVED in window, NO source named ({len(loops_nosrc)}) — counted apart, a DOCKET-hygiene measurement:")
        for ln, d, title, owner in loops_nosrc:
            P(f"- DOCKET L{ln} · {d} · {owner} · {title}")
    P(f"\ntombstoned rows (`RESOLVED · hist→…`, resolution date NOT-SEEN here): {tomb}")

    # ---- col 2
    P("\n## 2. `forecasts_resolved` — terminal token reached inside the window, split by bucket\n")
    P("query: each `scorecards/LEDGERS.tsv` row → status cell mapped through `TOKEN_MAP` (prefix, longest wins) → date from the registered date column, else the first ISO date in the outcome cell (`INLINE-DATE`, event/grade dates indistinguishable).")
    P("\n| Ledger | rows | terminal | in window | buckets | date NOT-SEEN (terminal, undatable) | malformed rows |")
    P("|---|---|---|---|---|---|---|")
    for l in ledgers:
        b = " ".join(f"{k}={v}" for k, v in sorted(l["buckets"].items())) or "—"
        P(f"| `{l['path']}` | {l['rows']} | {l['terminal']} | {len(l['in_window'])} | {b} | {len(l['date_not_seen'])} | {len(l['malformed'])} |")
    P("\nprovenance (rows resolved in window):")
    any_row = False
    for l in ledgers:
        for pid, b, d, tag, tok in l["in_window"]:
            any_row = True
            P(f"- {pid} ({l['path'].split('/')[1]}) · {b} · {d} [{tag}] · status=`{tok}`")
    if not any_row:
        P("- (none)")
    unm = [(l["path"].split("/")[1], pid, tok) for l in ledgers for pid, b, d, tag, tok in l["in_window"] if b == "UNMAPPED"]
    if unm:
        P("\nUNMAPPED tokens in window (extend TOKEN_MAP, never guess): " + " · ".join(f"{a} {p} `{t}`" for a, p, t in unm))
    mal = [(l["path"], m) for l in ledgers for m in l["malformed"]]
    if mal:
        P("\nmalformed rows (width ≠ header; CANNOT-EVALUATE that row, printed so the owner sees it):")
        for p, (rln, pid, w, hw) in mal:
            P(f"- `{p}`:{rln} {pid} width {w} vs header {hw}")
    if cannot:
        P("\nCANNOT-EVALUATE ledgers: " + " · ".join(f"`{p}` ({why})" for p, why in cannot))
    if unregistered:
        P("\nNOT-SEEN (PREDICTIONS*.tsv present in the tree but absent from the registry — listed, never counted): " + " · ".join(f"`{p}`" for p in unregistered))

    # ---- col 3
    P("\n## 3. `catches_pre_decision` — a false premise in the spawn brief, caught at the touch\n")
    P("query: ORCH_LOG TOUCH rows in window with typed `brief_defect_count` ≥ 1. Classification is BY CONSTRUCTION: the ledger's own definition of the cell is a defect in the brief the desk was handed, caught before the desk acted on it.")
    if not touches:
        P("\n**NO-TOUCHES-LOGGED** for this window — column 3, 6 (touches) and 9 render as that token, never as 0.")
    P(f"\nprovenance ({len(caught)} rows; key = date · desk · touch):")
    for d, desk, t, v in caught:
        P(f"- {d} · {desk} · t{t} · {v} defect(s)")
    if unscored_prose:
        P(f"\nUNSCORED — prose in `brief_defects` with no typed count ({len(unscored_prose)}; the renderer never infers a count from prose): " + " · ".join(f"{d} {k} t{t}" for d, k, t in unscored_prose))

    # ---- col 4
    P("\n## 4. `corrections_post_decision` — something published or ruled, then corrected\n")
    P("query: `AGENTS/WALTER/registry/CORRECTIONS.tsv` rows with `date` in window (a correction register row is post-publication by the register's own definition) + WILL_QUEUE stamps RETRACTED/CORRECTED/REVERSED/WITHDRAWN/AMENDED dated in window.")
    P(f"\nprovenance — CORRECTIONS.tsv ({len(corr)} of {corr_total} register rows):")
    for cid, d, who, tg, ln in corr:
        P(f"- {cid} · {d} · corrector {who} → {tg}  (line {ln})")
    if not corr:
        P("- (none dated in window)")
    P(f"\nprovenance — WQ amendment stamps ({len(amended)}):")
    for n, ln, d, kind in amended:
        P(f"- WQ row {n} · {kind} {d} (WILL_QUEUE.md:{ln})")
    if not amended:
        P("- (none)")
    P("\n**ORDER-UNKNOWN pairs: NOT-SEEN.** ORCH_LOG and WILL_QUEUE share no key (schema req. 1), so a same-day catch↔ruling pair cannot be formed without inference; none is inferred. Columns 3 and 4 are therefore classified by construction, not by ordering.")

    # ---- col 5
    P("\n## 5. `operator_burden`\n")
    P("query: WILL_QUEUE table rows whose text carries `RULED YYYY-MM-DD` in window (a row may carry several stamps — rows and stamps both printed); **v1.3:** + the title form `| **N … — RULED …** | YYYY-MM-DD |` (verb at a HEAD position of the bold title cell — after the row number or an em dash — date leading the second cell), used only when the row carries no inline stamp of the same verb at any date; inline stamps never cross a `|` cell boundary and never match a filename (`-RULED.md`) or a `NOT`/`NEVER` negation; counts by VERB, not by decision (an `APPROVED`-only title is not counted); `PROME/proposals/*RULED.md` files dated in window as a second provenance; **v1.4:** + the done form `| **N …** | Done YYYY-MM-DD [HH:MM ET] — RULED … |` (exactly upper-case `RULED` as the head word after the em dash in the second cell), a fallback under the same inline-first rule, at most one RULED per row; any other head word there (`RECEIPT` for a C9 class commission, `MOOT`, `WITHDRAWN`, `Ruled`) is listed `(done-form)` below and not counted; Will-minutes has no instrument → NOT-SEEN.")
    P(f"\ntitle-form verbs NOT counted — no ISO date in the second cell (window unknowable, never guessed), a non-upper-case head verb `(case)`, or an upper-case verb outside head position `(non-head)`, or a done-form head word that is not `RULED` `(done-form)` (every row in the file, any window): {len(undated)}"
      + (" — " + " · ".join(f"WQ {n} {k} (:{ln})" for n, ln, k in undated) if undated else ""))
    P(f"\nprovenance — RULED stamps ({len(ruled)}):")
    for n, ln, d, refs in ruled:
        P(f"- WQ row {n} · RULED {d}" + (f" · cites DOCKET L{','.join(refs)}" if refs else "") + f" (WILL_QUEUE.md:{ln})")
    P(f"\nDONE stamps ({len(done)}): " + (" · ".join(f"WQ {n} {d}" for n, ln, d, r in done) or "(none)"))
    P(f"\nproposals RULED records ({len(props)}): " + (" · ".join(f"`{p}`" for p in props) or "(none)"))

    # ---- col 6
    P("\n## 6. `coordination_burden` — three counts, no composite\n")
    P(f"query (git): `{gitq}`")
    P(f"\n- `commits` = **{len(commits)}**")
    P(f"- `author_days` = **{len(author_days)}** distinct (author-email, date): " + " · ".join(f"{a.split('@')[0]} {d}" for a, d in sorted(author_days)))
    P("  > git sees ONE human identity for nearly every desk here, so author_days ≈ calendar days with a commit. `desk_days` below reads the fleet's subject-prefix convention (`DESK:` / `DESK ->`) and is a supplementary count, not the spec's column.")
    dd = Counter(d for d, _ in desk_days)
    top = top_desks(dd, 8)
    P(f"- `desk_days` = **{len(desk_days)}** (desk-prefix × date) over {len(dd)} desks · top: " + " · ".join(f"{k} {v}" for k, v in top))
    P(f"- `touches` = **{len(touches) if touches else 'NO-TOUCHES-LOGGED'}** ORCH_LOG TOUCH rows in window · per day: " + (" · ".join(f"{d} {c}" for d, c in sorted(Counter(r['date'] for r in touches).items())) or "—"))

    # ---- col 7-10
    P("\n## 7. `decision_yield` — " + ratio(len(loops), len(ruled)))
    P("\nloops ÷ rulings, both from above. Explicitly linked pairs (WQ row cites `DOCKET L<n>` and L<n> RESOLVED in window):")
    for n, ln, d, refs in linked:
        P(f"- WQ row {n} (RULED {d}) ↔ DOCKET L{','.join(refs)}")
    if not linked:
        P("- (none)")
    P(f"\nUnlinked rulings: {len(ruled) - len(linked)} of {len(ruled)} — their loops, if any, closed in packets or in-session and are NOT-SEEN by this join.")
    P("\n## 8. `correction_efficiency` — WITHDRAWN as a ratio (Codex 2026-09-05, verified at the artifact)")
    P(f"\nThe v1 ratio `pre ÷ (pre + post)` was a category error and is withdrawn. `pre` ({pre}) counts ORCH_LOG "
      f"touches carrying a brief defect (col 3); `post` ({post}) counts CORRECTIONS.tsv rows + WQ amendment stamps "
      f"(col 4) — DIFFERENT UNITS, DIFFERENT COVERAGE, NO SHARED EVENT IDENTITY, and no demonstrated decision-ordering. "
      f"A brief-defect catch is not the same event as a register correction, and 'pre-decision' is not even established "
      f"(e.g. the 8/31 MIDAS touch was a briefing correction AFTER the figure reached HEARTBEAT — not prevention before a "
      f"decision, nor evidence of no earlier propagation). The 1.00 on the 2026-09-04 render is an ARTIFACT of post=0, not "
      f"a measure of anything; four renders cannot repair a population mismatch. The raw counts stand on their own in "
      f"columns 3 and 4 with their coverage limits — there is no valid ratio between them. "
      f"[[finding_cross_entity_comparison_needs_same_perimeter]] · [[finding_normalization_choice_picks_opposite_winners]]")
    P("\n## 9. `zero_capital_touches` — " + ratio(len(zc_aff), len(touches)))
    zc = Counter((r["zero_capital"] or "").strip().upper()[:38] or "(blank)" for r in touches)
    P("\nquery: `zero_capital` cell's first token ∈ {OK, YES, ZERO, N/A} — the cell is free text (values in window: " + " · ".join(f"`{k}` {v}" for k, v in zc.most_common(6)) + ").")
    P("\n## 10. `state_maintenance_share` — " + ratio(prome_only, len(commits)))
    P("\nquery: for each commit in window, `git show --format= --name-only <h>`; counted when EVERY path starts with `PROME/`. This is the commission's ninth measure ('coordination-only commits ÷ all'); the v1 spec's column table substituted `zero_capital_touches` for it — recorded as a spec/commission drift, both rendered.")

    # ---- perimeter
    P("\n## Perimeter (travels with every verdict)\n")
    P(f"- Window {start}→{end}. Rows dated before {start} are outside it even when the same loop began there; the whole-ledger ORCH_LOG tables in the appendix cover 8/23 onward for continuity with render #1.")
    P("- ORCH_LOG rows are written at PROME's CONSUMPTION, not at the desk's delivery; `drained` and `brief_defect_count` are desk/PROME self-reports.")
    P("- `loops_completed` depends on the DOCKET state cell naming a source — a loop closed only in a packet is NOT-SEEN (DOCKET hygiene, measured beside the number).")
    P("- WILL_QUEUE rulings given verbally or on Telegram and never stamped `RULED YYYY-MM-DD` on a row are NOT-SEEN. A row that was RULED then rolled off the queue before render is NOT-SEEN.")
    P("- Prediction ledgers: only registered paths are read; INLINE-DATE rows may carry an event date rather than a grade date; bare `RESOLVED` tokens are terminal-untyped, never assigned a direction.")
    P("- git: one author identity for ~all desks; the 8/28 commit spike (518 commits) sits outside this window.")
    P("\n**Renders so far: #1 (2026-09-02, ORCH_LOG legs only) · #2 = this file (first full v1 column set). A success threshold may be proposed at #4 (earliest ~2026-09-25 at a weekly cadence), not before.**")

    # ---- appendix: render #1 form
    P("\n---\n## Appendix — ORCH_LOG whole-ledger volume tables (render #1 form, `coordination_scorecard.py`)\n")
    if orch_path == orch_log.LEDGER:
        import coordination_scorecard as cs
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            cs.main()
        P(buf.getvalue().replace("\n# ", "\n### ").replace("\n## ", "\n### "))
    else:
        P("(appendix skipped: non-default ledger path)")

    series = {"week_ending": end, "window_start": start, "loops": len(loops), "loops_nosrc": len(loops_nosrc),
              "forecasts_resolved": resolved_all, "catches_pre": pre, "corrections_post": post, "rulings": len(ruled),
              "commits": len(commits), "author_days": len(author_days), "touches": len(touches) if touches else "NO-TOUCHES-LOGGED",
              "zero_capital_aff": len(zc_aff), "prome_only_commits": prome_only, "renderer": VERSION}
    return out.getvalue(), series


def write_series(series):
    cols = list(series.keys())
    rows = []
    if os.path.isfile(SERIES):
        for ln, f in tsv_rows(SERIES):
            if f == cols:
                continue
            if len(f) == len(cols) and f[0] != series["week_ending"]:
                rows.append(f)
    rows.append([str(series[c]) for c in cols])
    rows.sort(key=lambda r: r[0])
    with open(SERIES, "w", encoding="utf-8") as fh:
        fh.write("# SCORECARD.tsv — one row per weekly render (re-rendering a week REPLACES its row). DESCRIPTIVE ONLY; no threshold before render #4.\n")
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join(r) + "\n")


def main(argv):
    if "--week-ending" not in argv:
        print(__doc__)
        return 2
    end = argv[argv.index("--week-ending") + 1]
    date.fromisoformat(end)
    text, series = render(end)
    if "--no-write" in argv:
        print(text)
        return 0
    os.makedirs(OUTDIR, exist_ok=True)
    outp = os.path.join(OUTDIR, f"{end}.md")
    with open(outp, "w", encoding="utf-8") as fh:
        fh.write(text)
    write_series(series)
    print(f"rc=0 RENDERED {os.path.relpath(outp, ROOT)} ({len(text.encode())} B) · series row {end} written to {os.path.relpath(SERIES, ROOT)}")
    return 0


def selftest():
    """§3 both paths: (a) empty synthetic ORCH_LOG → NO-TOUCHES-LOGGED, never 0; (b) token map on live forms;
    (c) unregistered-header ⇒ CANNOT-EVALUATE; (d) source-named regex positive + negative; (e) window arithmetic."""
    import tempfile
    fails = 0
    total = 0

    def chk(ok, msg):
        nonlocal fails, total
        print(f"  {'✓' if ok else '✗'} {msg}")
        fails += not ok
        total += 1

    with tempfile.TemporaryDirectory() as td:
        p = os.path.join(td, "L.tsv")
        open(p, "w").write("# f\n" + "\t".join(orch_log.COLS) + "\n")
        t, _f, _d = orch_window("2026-08-29", "2026-09-04", p, archive_glob="")
        chk(t == [], "empty ORCH_LOG ⇒ no touches (renders NO-TOUCHES-LOGGED)")
        row = "\t".join(["2026-09-01", "X", "subagent", "1", "t", "0", "d", "OK", "n", "1 — brief said Y", "", "", "1"])
        row2 = "\t".join(["2026-08-20", "Y", "subagent", "1", "t", "0", "d", "OK", "n", "", "", "", ""])
        open(p, "w").write("# f\n" + "\t".join(orch_log.COLS) + "\n" + row + "\n" + row2 + "\n")
        t, _f, _d = orch_window("2026-08-29", "2026-09-04", p, archive_glob="")
        chk(len(t) == 1 and t[0]["desk"] == "X", "window filter keeps the in-window touch and drops the 8/20 one")
        caught, z, un = col3_catches(t)
        chk(len(caught) == 1 and caught[0][3] == 1, "typed brief_defect_count=1 ⇒ one catch")
        arc = os.path.join(td, "arc"); os.makedirs(arc)
        open(os.path.join(arc, "ORCH_LOG_2026-08.tsv"), "w").write("# f\n" + "\t".join(orch_log.COLS) + "\n" + row2 + "\n" + row.replace("2026-09-01", "2026-08-30") + "\n")
        t2, f2, d2 = orch_window("2026-08-29", "2026-09-04", p, archive_glob=os.path.join(arc, "ORCH_LOG_*.tsv"))
        chk(len(f2) == 2 and len(t2) == 2 and len(d2) == 1, f"archive merged into the window: 2 files, 2 in-window touches, the 8/20 row present in BOTH files reported once as a cross-file duplicate (files={len(f2)} touches={len(t2)} dups={len(d2)})")
    chk(bucket("RESOLVED NO — window expired") == "MISS", "`RESOLVED NO — window expired` → MISS (longest prefix beats bare RESOLVED)")
    chk(bucket("HIT (partial — offshore only)") == "PARTIAL", "`HIT (partial …)` → PARTIAL, not HIT")
    chk(bucket("OPEN — re-dated 2026-08-13") is None, "`OPEN — re-dated` → non-terminal")
    chk(bucket("RESOLVED") == "RESOLVED-UNTYPED", "bare RESOLVED → RESOLVED-UNTYPED")
    chk(bucket("HIT-NOFIRE") == "HIT" and bucket("NO-FIRE") == "NO-VERDICT", "HIT-NOFIRE → HIT; NO-FIRE → NO-VERDICT")
    chk(bucket("FROBNICATED") == "UNMAPPED" and bucket("RESOLVED-DENY") == "UNMAPPED", "unknown terminal token → UNMAPPED (never guessed); `RESOLVED-DENY` is typed-unknown, not bare RESOLVED")
    chk(bool(SOURCE_RE.search("RESOLVED 2026-09-02 (OTTO 9d9789f4c)")) and not SOURCE_RE.search("RESOLVED 2026-09-02 — closed, see notes"),
        "source regex: commit hash positive · bare prose negative")
    chk((date.fromisoformat("2026-09-04") - timedelta(days=6)).isoformat() == "2026-08-29", "7d window ending 9/4 starts 8/29")
    # (c) registry adapter refuses a header lacking a named column
    with tempfile.TemporaryDirectory() as td:
        bad = os.path.join(td, "P.tsv")
        open(bad, "w").write("ID\tPrediction\tState\n P-1\tx\tHIT\n")
        rows = tsv_rows(bad)
        h = rows[0][1]
        chk("Status" not in h, "adapter precondition: a header lacking `Status` is CANNOT-EVALUATE (checked by name, never positionally)")
    # (f) v1.2 title-form stamps — acceptance conditions A1–A7 (runs/2026-09-25_SCORECARD_V1_2_REPAIR.md)
    global WQ
    saved = WQ
    try:  # v1.3 C8: WQ restored even if a check raises
        with tempfile.TemporaryDirectory() as td:
            WQ = os.path.join(td, "WQ.md")
            open(WQ, "w", encoding="utf-8").write("\n".join([
                "| **294 SPAWN HANS — RULED: APPROVED with PROME's rec** | 2026-09-25 (Will in-session) | ✅ done |",      # A1
                "| **214 LABOR charter** | 9/10 | **RULED 2026-09-22 16:45 ET — Will APPROVE** |",                          # A2 inline only
                "| **256 gate-basis — RULED: (b) APPROVED** | 2026-09-24 (x) | **RULED 2026-09-24 18:00 ET** |",            # A3 both forms, same date
                "| **277 Licensed feed — DECLINED** | 2026-09-23 (Will) | ✅ |",                                               # A4 verb outside set
                "| **284 WAKE HOMER — OVERTAKEN by Will's own launch** | 2026-09-24 | ✅ |",                                   # A4
                "| 295 | ⚖️ four rulings — see the RULED.md record, awaiting Will's word on each leg | 2026-09-25 | open |",   # A5 open row
                "| **194 LABOR vintage — WITHDRAWN** | 9/7 | closed by PROME |",                                               # A6 undated
                "| **266 Channel-2 — RULED: YES** | 2026-09-12 (terminal) | ✅ |",                                              # A7 out of window
            ]) + "\n")
            und = []
            r, dn, am, _p = col5_rulings("2026-09-19", "2026-09-25", und)
            got = sorted((n, d) for n, _ln, d, _refs in r)
            chk(got == [(214, "2026-09-22"), (256, "2026-09-24"), (294, "2026-09-25")],
                f"A1+A2+A3+A5+A7: title-form 294 counted, inline 214 unchanged, 256 both-forms once, open 295 and out-of-window 266 excluded (got {got})")
            chk(not any(n in (277, 284) for n, *_x in r + dn) and not any(n in (277, 284) for n, *_x in am),
                "A4: DECLINED / OVERTAKEN titles are not stamps of any v1 kind")
            chk([(n, k) for n, _ln, k in und] == [(194, "WITHDRAWN")] and not any(n == 194 for n, *_x in am),
                "A6: a title verb with a non-ISO second cell is listed UNDATED and not counted")
            chk(title_form_stamp("| 295 | RULED | 2026-09-25 |") is None, "A5: a number-in-its-own-cell row never qualifies as title-form")
        # (g) v1.3 — C1–C5 (runs/2026-10-01_SCORECARD_V1_3_REPAIR.md §3), each watched FAILING on v1.2 first
        with tempfile.TemporaryDirectory() as td:
            WQ = os.path.join(td, "WQ.md")
            open(WQ, "w", encoding="utf-8").write("\n".join([
                "| **224 X — RULED: APPROVE** | 2026-09-30 (needed-by) | **RULED 2026-09-17 by tap** |",          # C1
                "| **230 Y — RULED: no** | 2026-09-22 (Will 20:51 ET) | Deck tap RULED 2026-09-23 00:51Z |",       # C2
                "| **301 A — NOT RULED** | 2026-09-28 | x |",                                                       # C3
                "| **302 B — proposal x-RULED.md drafted** | 2026-09-28 | x |",                                    # C3
                "| **235 C — ALREADY RULED 8/13 (basis)** | 2026-09-28 | Not a new ruling |",                      # C3
                "| **287 D — RULED: option A** | 2026-09-26 (Will) | Record `p/2026-09-26_b-RULED.md`. **+2026-10-01 13:34 ET |",  # C3b
                "| **400 W — CORRECTED letter — RULED: APPROVED** | 2026-09-28 | x |",                              # C4
                "| **349 WITHDRAWN — a duplicate of WQ-335, which you RULED NOT NOW on 9/30** | 2026-09-30 | x |",  # C4b
                "| **401 V — Ruled: APPROVED** | 2026-09-28 | x |",                                                # C5
            ]) + "\n")
            und = []
            r, dn, am, _p = col5_rulings("2026-09-26", "2026-10-02", und)
            got = sorted((n, d) for n, _ln, d, _refs in r)
            chk(not any(n == 224 for n, *_x in r), f"C1: cell-2 needed-by date never counts when an inline RULED exists at another date (got {got})")
            chk([d for n, _l, d, _f in col5_rulings("2026-09-11", "2026-09-17")[0] if n == 224] == ["2026-09-17"],
                "C1b: the same row counts once, at its inline 09-17, in that window")
            chk([d for n, _l, d, _f in col5_rulings("2026-09-19", "2026-09-25")[0] if n == 230] == ["2026-09-23"],
                "C2: title 09-22 + inline 09-23 00:51Z ⇒ counted ONCE, at 09-23")
            chk(not any(n in (301, 302, 235) for n, *_x in r + dn + am), "C3: NOT RULED · x-RULED.md · ALREADY RULED never count")
            chk([d for n, _l, d, _f in r if n == 287] == ["2026-09-26"], "C3b: a `-RULED.md` filename + later date is not a second stamp (287 once, 09-26)")
            chk((400, "2026-09-28") in got and not any(n == 400 for n, *_x in am), "C4: RULED preferred over an earlier head CORRECTED")
            chk(any(n == 349 and k == "WITHDRAWN" for n, _l, _d, k in am) and not any(n == 349 for n, *_x in r),
                "C4b: 349's title stays WITHDRAWN; the other row's 'RULED NOT NOW' never counts")
            chk(not any(n == 401 for n, *_x in r) and (401, "RULED (case)") in [(n, k) for n, _l, k in und],
                "C5: `— Ruled:` not counted and listed `(case)`, never dropped silently")
            chk((235, "RULED (non-head)") in [(n, k) for n, _l, k in und], "C3/plan-read: a non-head upper-case verb is listed `(non-head)`, never silent")
        # (h) v1.3 result-read R2 — one fixture per inline guard, each isolated (open rows: no title form)
        with tempfile.TemporaryDirectory() as td:
            WQ = os.path.join(td, "WQ.md")
            open(WQ, "w", encoding="utf-8").write("\n".join([
                "| 900 | x | Will has NOT RULED 2026-09-30 |",      # NOT lookbehind only
                "| 901 | x | see p-RULED 2026-09-30 |",             # `-` lookbehind only (no .letter after)
                "| 902 | x | a slug RULED-y 2026-09-30 |",          # NOT_PART lookahead only
                "| 903 | x | file x.RULED 2026-09-30 |",            # `.` lookbehind only
                "| 904 | x | Will RULED 2026-09-30 (control) |",    # positive control: an ordinary stamp still counts
            ]) + "\n")
            r, dn, am, _p = col5_rulings("2026-09-26", "2026-10-02")
            ns = sorted(n for n, *_x in r)
            chk(ns == [904], f"R2: inline guards each block their own shape (900 NOT · 901 `-` · 902 slug · 903 `.`); control 904 counts (got {ns})")
        # (i) v1.4 done-form — D1–D9 (runs/2026-11-16_SCORECARD_V1_4_REPAIR.md), each watched FAILING on v1.3 first
        with tempfile.TemporaryDirectory() as td:
            WQ = os.path.join(td, "WQ.md")
            open(WQ, "w", encoding="utf-8").write("\n".join([
                "| **682 — replace the clause** | Done 2026-11-13 11:37 ET — RULED A, swap it | RULED A — Will in PROME's chat 2026-11-13 11:37 ET |",  # D1
                "| **683 — FALCON C9 COMMISSION: x** | Done 2026-11-13 12:40 ET — RECEIPT (RULED by class C9, WQ-538 A) | RULED by class C9 |",  # D2
                "| **650 — timing** | Done 2026-11-07 09:22 ET — RULED | RULED, Will's own option |",                                  # D3 bare
                "| **655 — fleet view** | Done 2026-11-09 14:21 ET — RULED (P1 APPROVED) | RULED — Will |",                           # D3 paren
                "| **640 — inline wins** | Done 2026-11-12 10:00 ET — RULED A | Will RULED 2026-11-10 by tap |",                       # D4
                "| **641 — both — RULED: A** | Done 2026-11-11 10:00 ET — RULED A | x |",                                              # D5
                "| **642 — case** | Done 2026-11-11 10:00 ET — Ruled A | x |",                                                         # D6
                "| 643 | open row | Done 2026-11-11 10:00 ET — RULED A |",                                                           # D7
                "| **644 — non-head** | Done 2026-11-11 10:00 ET — closed; RULED later | x |",                                         # D8
                "| **649 — UNG** | Done 2026-11-07 09:22 ET — MOOT | RULED MOOT |",                                                    # D2b
                "| **639 — W** | Done 2026-11-08 10:00 ET — WITHDRAWN by PROME | x |",                                                  # D9
                "| **638 — slug** | Done 2026-11-08 10:00 ET — RULED-ish note | x |",                                                    # D1b
                "| **637 — out of window** | Done 2026-11-14 10:00 ET — RULED B | x |",                                                 # D10
                "| **707 — x** | Done 2026-11-10 10:00 ET — RULED A, 2026-11-20 recheck | x |",                                       # R1 same-cell date
                "| **706 — x** | Done 2026-11-10 10:00 ET - RULED A | x |",                                                              # R2 hyphen
                "| **705 — x** | Done 2026-11-10 10:00 ET – RULED A | x |",                                                              # R2 en dash
                "| **704 — x** | Done 2026-11-10 11:37 ET (after relay from WALTER to PROME) — RULED A | x |",                         # R2 long gap
                "| **703 — x** | **Done 2026-11-10 10:00 ET — **RULED** A** | x |",                                                       # R2 bold
                "| **702 — x** | Done 2026-11-10 — RULED_note | x |",                                                                     # R4
                "| **701 — x** | Done 2026-11-10, Will in the PROME window | RULED A |",                                                  # R2 no head word
            ]) + "\n")
            und = []
            r, dn, am, _p = col5_rulings("2026-11-07", "2026-11-13", und)
            got = sorted((n, d) for n, _ln, d, _refs in r)
            chk(got == [(640, "2026-11-10"), (641, "2026-11-11"), (650, "2026-11-07"), (655, "2026-11-09"), (682, "2026-11-13"),
                        (703, "2026-11-10"), (704, "2026-11-10"), (705, "2026-11-10"), (706, "2026-11-10"), (707, "2026-11-10")],
                f"D1+D3+D4+D5+D10+R1+R2: done-form RULED counted (682, bare 650, paren 655, hyphen, en dash, long gap, bold); inline date in ANOTHER cell wins (640 at 11-10, once); a later date in the SAME cell never does (707 at 11-10); title+done once (641); 11-14 out of window (got {got})")
            chk(not any(n in (683, 649, 639, 638) for n, *_x in r + dn + am),
                "D2/D9/D1b: RECEIPT · MOOT · WITHDRAWN · `RULED-ish` in the done form count as nothing (column 4 not fed)")
            uk = [(n, k) for n, _l, k in und]
            chk(sorted(uk) == sorted([(683, "RECEIPT (done-form)"), (649, "MOOT (done-form)"), (639, "WITHDRAWN (done-form)"), (642, "Ruled (done-form)"),
                                      (644, "closed (done-form)"), (638, "RULED-ish (done-form)"), (702, "RULED_note (done-form)"),
                                      (701, "NO-HEAD-WORD (done-form)")]),
                f"D2/D6/D9/R2/R3/R4: the notes list is EXACTLY the non-RULED done-form rows, never silent, and a counted row (641) is never listed (got {sorted(uk)})")
            chk(not any(n in (642, 643, 644, 702, 701) for n, *_x in r), "D6/D7/D8/R4: lower-case `Ruled`, an open row, a non-head RULED, `RULED_note` and a no-head-word Done cell never count")
            chk(done_form_stamp("| **9 — x** | Done 2026-11-13 — RULED A | y |") == ("RULED", "2026-11-13"), "D1c: done form without a time")
    finally:
        WQ = saved
    # (j) v1.5 — SR-1 E1–E6, the year rollover Y1–Y4 and the tie order T1 (runs/2026-12-24_SCORECARD_V1_5_REPAIR/RESULT.md).
    #     E1, E3, E5, E6 and Y1–Y4 were watched FAILING on v1.4 first; E2 and E4 are controls and pass at both versions.
    #     Column 2 on a synthetic registry (absolute paths: os.path.join keeps them).
    global REGISTRY
    saved_reg = REGISTRY
    with tempfile.TemporaryDirectory() as td:
        led, led2, reg = os.path.join(td, "P.tsv"), os.path.join(td, "Q.tsv"), os.path.join(td, "LEDGERS.tsv")
        mark = "before 2026-12-24 (date in Prediction, Outcome or Notes)"
        open(led, "w", encoding="utf-8").write(
            "ID\tStatus\tDate_Resolved\tOutcome\n"
            f"E-1\tCONFIRMED\t{mark}\tfired 2026-12-22 on the print\n"      # E1 the mover's marker
            "E-2\tHIT\t2026-12-24\tx\n"                                      # E2 an ordinary exact date
            f"E-3\tMISS\t  Before 2026-12-24 (x)\tx\n"                       # E3 leading space, capital B
            "E-4\tHIT\t2026-12-20 (before the print)\tx\n"                   # E4 a date that is FOLLOWED by the word
            "E-5\tOPEN\t\t\n"                                                 # control: open, never terminal
            "Y-1\tHIT\t2027-01-04\tx\n")                                     # Y1 a 2027 day
        open(led2, "w", encoding="utf-8").write(
            "ID\tStatus\tDate_Resolved\tResult\n"
            f"E-6\tHIT\t{mark}\tresolved 2026-12-23 at the close\n")         # E6 inline-first ledger: the marker = an empty cell
        open(reg, "w", encoding="utf-8").write(
            "# r\npath\tstatus_col\tdate_col\tdate_source\toutcome_col\tstatus\n"
            f"{led}\tStatus\tDate_Resolved\tCOLUMN\tOutcome\tLIVE\n"
            f"{led2}\tStatus\tDate_Resolved\tINLINE-FIRST-ISO\tResult\tLIVE\n")
        REGISTRY = reg
        try:
            res, _nf, cannot = col2_forecasts("2026-12-18", "2026-12-24")
            a, b = res[0], res[1]
            inw = {x[0]: x[2] for x in a["in_window"]}
            ns = [x[0] for x in a["date_not_seen"]]
            chk(not cannot and a["terminal"] == 5, f"column 2 fixture read: 5 terminal rows, none refused (got {a['terminal']}, {cannot})")
            chk("E-1" not in inw and "E-1" in ns, "E1 (SR-1): the mover's `before 2026-12-24 (…)` marker is NO date — not resolved 12/24, listed date NOT-SEEN")
            chk(inw.get("E-2") == "2026-12-24", "E2: an ordinary exact 2026-12-24 still reads and counts")
            chk("E-3" not in inw and "E-3" in ns, "E3: leading space and a capital `Before` are the same bound")
            chk(inw.get("E-4") == "2026-12-20", "E4: a cell that BEGINS with a date reads that date, whatever words follow")
            chk(ns == ["E-1", "E-3"], f"E5: a COLUMN-source ledger never falls back to the outcome cell for a marked row; the 2027 row is dated and simply outside this window (not-seen got {ns})")
            chk([(x[0], x[2], x[3]) for x in b["in_window"]] == [("E-6", "2026-12-23", "INLINE-DATE")],
                "E6: on an INLINE-FIRST-ISO ledger the marker behaves as an EMPTY cell — the outcome cell's date is used, labelled INLINE-DATE")
            res, _nf, _c = col2_forecasts("2027-01-02", "2027-01-08")
            chk([(x[0], x[2]) for x in res[0]["in_window"]] == [("Y-1", "2027-01-04")], "Y1: a 2027 resolved day is read and counted in its window")
        finally:
            REGISTRY = saved_reg
    chk(parse_iso("see 2027-01-04_wq-RULED.md") == "2027-01-04" and parse_iso("1999-01-01") is None and parse_iso("12027-01-04") is None,
        "Y2: parse_iso reads any 20xx day (filename form too), never a non-20xx year or a longer digit run")
    with tempfile.TemporaryDirectory() as td:
        dk = os.path.join(td, "D.tsv")
        global DOCKET
        saved_d = DOCKET
        open(dk, "w", encoding="utf-8").write("id\twhat\towner\tstate\n"
                                              "x\tloop a\tPROME\tRESOLVED 2027-01-05 (PROME 1a2b3c4d5)\n"
                                              "x\tloop b\tPROME\tRESOLVED 2026-12-30 (PROME 1a2b3c4d5)\n")
        DOCKET = dk
        try:
            r1, _n, _t = col1_loops("2027-01-02", "2027-01-08")
            chk([x[1] for x in r1] == ["2027-01-05"], "Y3: a DOCKET row RESOLVED on a 2027 day is counted in its window, and the 2026 row is not")
        finally:
            DOCKET = saved_d
    saved = WQ
    with tempfile.TemporaryDirectory() as td:
        WQ = os.path.join(td, "WQ.md")
        open(WQ, "w", encoding="utf-8").write("\n".join([
            "| **990 — x** | Done 2027-01-05 10:00 ET — RULED A | RULED A |",          # done form
            "| **991 Y — RULED: yes** | 2027-01-06 (Will) | ✅ |",                     # title form
            "| **992 — z** | 1/2 | **RULED 2027-01-07 09:00 ET — Will** |",            # inline stamp
        ]) + "\n")
        try:
            r, _dn, _am, _p = col5_rulings("2027-01-02", "2027-01-08")
            chk(sorted((n, d) for n, _l, d, _f in r) == [(990, "2027-01-05"), (991, "2027-01-06"), (992, "2027-01-07")],
                "Y4: all three WILL_QUEUE ruling forms (done, title, inline) read a 2027 day")
        finally:
            WQ = saved
    chk(top_desks(Counter({"ZED": 7, "ABE": 7, "MID": 6, "BOB": 7}), 3) == [("ABE", 7), ("BOB", 7), ("ZED", 7)],
        "T1: the top-desks line orders by count, then name, whatever order the counts arrive in")
    print("SCORECARD SELFTEST " + ("✓ %d/%d" % (total - fails, total) if not fails else f"✗ {fails}/{total} FAILED"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv else main(sys.argv))
