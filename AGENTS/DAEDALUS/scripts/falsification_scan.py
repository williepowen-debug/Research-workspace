#!/usr/bin/env python3
"""Falsification Freshness Sweep — detection layer (sweep #3, playbook sweeps/FALSIFICATION_SWEEP.md).

Answers ONE question per surface: does this falsification surface still describe the LIVE thesis?
Sweep #1 (ledger_staleness) asks "is this ledger two-state clean?" — a file-level question a
hygiene edit can launder. This asks a CONTENT-consistency question and is therefore keyed on
IN-CONTENT stamps only, NEVER mtime or git-time (PAT-039 two instances, PAT-044; and
`finding_mtime_is_corrupted_by_git_sync` — git pull restamps mtime, so mtime fails FALSE-NEGATIVE).

DETECTION ONLY. Emits verdicts; mutates nothing. Dispositions are packet-only per the playbook —
re-scoping kill criteria is DOMAIN judgment, and the dormant-freeze pre-approval does NOT extend
to this sweep, because a wrong "fix" here silently changes what would falsify a live thesis.

Design commitments (PAT-074 — audit a check by what its PASS means):
  * A surface with NO parseable in-content stamp is UNSTAMPED, never CURRENT. "No date found"
    is not evidence of freshness; it is the absence of evidence, and it is reported as its own class.
  * Output states what was searched and what was skipped — counts for every class, always.
  * A dead-state banner (STATE_VOCABULARY class 1) is FROZEN-OK: a deliberately frozen surface is
    correct, not stale. That is the whole point of the two-state rule.

cwd-proof (PAT-031). Usage:
    python3 falsification_scan.py                # table, flags first
    python3 falsification_scan.py --tsv          # machine-readable
    python3 falsification_scan.py --agent BRENT  # single agent

Exit codes: 0 no detected findings; 1 candidate findings; 2 invalid invocation.
Production acceptance: --agent BROCK (Market/no visible rail, rc 1),
--agent DAEDALUS (Meta/no thesis, rc 0), and --help (usage only, rc 0).
These cases certify detection/output, not owner rail adequacy or market truth.
"""
import argparse
import os, re, sys
from datetime import date, datetime
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
AGENTS = REPO / "AGENTS"
DIRECTORY = REPO / "AGENTS" / "DAEDALUS" / "FLEET_DIRECTORY.md"

STALE_DAYS = 21          # playbook threshold 2: stamp >21d older than live STATUS while ACTIVE
HEADER_LINES = 18        # a surface's OWN stamp lives in its header block, not in its event prose

# Falsification-surface classes (playbook §3). Matched on path, relative to the agent dir.
SURFACE_PATTERNS = [
    (re.compile(r"(^|/)(THESIS|THESIS_VALIDATION|EXIT_PROTOCOL|COUNTER_THESIS)\.md$", re.I), "thesis/validation"),
    (re.compile(r"(^|/)KILL[_A-Z0-9]*\.(md|tsv)$", re.I), "kill tree/memo"),
    (re.compile(r"(^|/)(FALSIFICATION|CONVICTION)[_A-Z0-9]*\.(md|tsv)$", re.I), "falsification/conviction"),
    (re.compile(r"(^|/)CHANGELOG\.md$", re.I), "changelog/pivot log"),
]
# Subtrees that are NOT live falsification rails (packets, corpora, drafts, dead trees).
# 2026-08-17 (SAM review, reader sam-ledgers): bare `red` REMOVED — SAM's red/ is a LIVE
# adversarial rail (COUNTER_THESIS.md is even named in SURFACE_PATTERNS above; the exclusion
# silently won over the include, hiding a 48d-stale rail with >=3 dead keys from sweep #3).
# handoff_RED (packet lane) stays excluded.
EXCLUDE = re.compile(r"(^|/)(_archive|archive|archived|sources|raw|processed|delivered|inbox|outbox"
                     r"|research|reports|proposals|handoff_RED|audits|output|outputs|prompts"
                     r"|builds|domain|sweeps|BLUEPRINTS|templates|\.git)(/|$)", re.I)

# ── Two surface KINDS, two correct vintage rules. Conflating them is a defect in both directions.
#
#  STATE surfaces (thesis, validation doc, exit protocol, kill memo) DESCRIBE a current state, so
#  their vintage is the HEADER's own freshness claim. Reading their newest interior date instead
#  launders them fresh off an event date in the criteria (the HENRY case).
#
#  APPEND-ONLY surfaces (changelogs, decision logs, TSV ledgers) ACCRUE, so their vintage is their
#  NEWEST ENTRY. Reading their header instead reports their BIRTH date as their age — which flagged
#  WALTER's filtered/kill_log.tsv at 106d when its last row is dated yesterday (349 rows, live).
#  Found by opening the file rather than trusting the verdict.
APPEND_ONLY = re.compile(r"(CHANGELOG|_LOG|LOG)\.(md|tsv)$|\.tsv$", re.I)
#  ...and an append-only MARKDOWN log is dated by its newest ENTRY HEADING, not by the newest date
#  anywhere in the file. Prose inside an entry cites later events than the entry itself, so a
#  whole-file max() launders a dead log fresh — LIQUID's pivot log stops at "## v2.0 — 2026-05-19"
#  (76d, the 7/11 pilot's unfixed finding) but carries 2026-06-25 in that entry's body. Third
#  defect of one family found in this instrument in one run: "which date belongs to the surface?"
ENTRY_HEADING = re.compile(r"^#{2,4}\s+.*$", re.M)
#  EVENT logs fill ONLY when the world does something. Age measures the WORLD, not the surface, so
#  an old one is not rot — flagging it would punish a correctly-quiet ledger. The REASONING stands;
#  the example it used to cite did not. It read "WALTER's FALSIFICATION_FIRED_LOG has 3 rows and no
#  fire since 2026-06-04" — FALSE since 2026-08-11, when RED-FT-06 fired at ^VIX 15.28 (session 5 of
#  5, dispatched SIG-W-20260811-001) and its row went into that very file. WALTER caught it 8/18.
#  Behaviour never depended on it (this classifies by FILENAME, not row count), so it was a stale
#  ASSERTION inside the tool that audits staleness — [[finding_dated_carry_item_has_no_expiry_check]].
#  Cite the MECHANISM, not a countable fact about someone else's live ledger, or the comment rots.
EVENT_LOG = re.compile(r"(FIRED|FIRE)_?LOG", re.I)

# 2026-08-17 (SAM review): banner FORM, not bare word — a live thesis NARRATING a channel
# retirement ("...TAIL IS RETIRED TO LOW.") was classified as a dead doc. A real banner is
# line-anchored (canon: prepend "FROZEN <date> — ...", possibly behind #/>/**/emoji prefixes)
# OR the token is immediately followed by an ISO date ("FROZEN 2026-07-01" mid-line legacy).
DEAD_BANNER = re.compile(
    r"(?:^[\s>#*_\-—⛔🔴🟠⚠️✅\[\('\"]*(?:FROZEN|SUPERSEDED|RETIRED|ARCHIVED(?: SNAPSHOT)?|DEPRECATED)\b"
    r"|\b(?:FROZEN|SUPERSEDED|RETIRED|ARCHIVED(?: SNAPSHOT)?|DEPRECATED)\s+20\d{2}-\d{2}-\d{2})",
    re.M)
STALE_VINTAGE_BANNER = re.compile(
    r"(?:^[\s>#*_\-—⛔🔴🟠⚠️\[\('\"]*STALE-VINTAGE\b|\bSTALE-VINTAGE\s+[—–-]\s*v\d|\bSTALE-VINTAGE\s+20\d{2}-\d{2}-\d{2})", re.M | re.I)
ISO = re.compile(r"(20\d{2})-(\d{2})-(\d{2})")
US = re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{2,4}))?\b")
# 2026-12-02 (label fix, sweep runs #5 and #6): a date written with a month NAME and a year
# ("November 29, 2026", "Nov 5 2026", and the glued "October19,2026"). Changelog entry headings in
# this form were invisible, so the log was dated by an older ISO heading (VIOLET, 73d false flag).
# A month and day with NO year is not read: a bare "November 30 observation" names an event.
MONTHS = {m: i for i, m in enumerate(
    ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
_MONTH = (r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|June?|July?|Aug(?:ust)?"
          r"|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)")
_MONTH_DATE = r"\b" + _MONTH + r"\.?\s*\d{1,2}(?:st|nd|rd|th)?,?\s*20\d{2}\b"
MONTH_NAME = re.compile(
    r"\b(" + _MONTH + r")\.?\s*(\d{1,2})(?:st|nd|rd|th)?,?\s*(20\d{2})\b", re.I)
VERSION = re.compile(r"\bv(\d+)\.(\d+)\b", re.I)
VERSION_FIELD = re.compile(r"\*\*Version:\*\*\s*(\d+)\.(\d+)", re.I)

TODAY = date.today()


def read(p, limit=None):
    # When taking a HEADER window, skip a leading '#' comment preamble first, so
    # the window covers `limit` lines of actual CONTENT. Several fleet surfaces
    # front-load a documentation banner (WALTER's FALSIFICATION_FIRED_LOG carries
    # 7 such lines, added on my own 6c array audit; its STALENESS_SWEEP_*.tsv
    # records use the same convention) — without this, the preamble eats the
    # window and a real stamp below it reads as UNSTAMPED. A false NEGATIVE, and
    # silent. Raised by WALTER 2026-08-18. Blank lines inside the preamble are
    # skipped with it; the first non-comment, non-blank line starts the window.
    try:
        with open(p, encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        if limit:
            i = 0
            # 2026-09-17 (falsification run #3, self-inclusion): the preamble skip treated a MARKDOWN
            # H1 as a TSV comment line and dropped it — REGINALD's `thesis/THESIS.md` carries its
            # retirement ON the title line ("… · ⛔ RETIRED 2026-08-13"), so the banner detector never
            # saw it and the stub's v1.4 graded as the LIVE version (the exact class the docstring
            # of live_thesis() warns about). For .md files a '#' line is content; skip only blanks.
            is_md = str(p).lower().endswith((".md", ".markdown"))
            while i < len(lines) and (not lines[i].strip() or
                                      (not is_md and lines[i].lstrip().startswith("#"))):
                i += 1
            return "".join(lines[i:i + limit])
        return "".join(lines)
    except OSError:
        return ""


def dates_in(text, year_hint=None):
    """Every parseable date: ISO, month-name with a year, then US M/D (year inferred — the fleet
    writes '(7/17)')."""
    out = []
    for m in ISO.finditer(text):
        try:
            out.append(date(int(m.group(1)), int(m.group(2)), int(m.group(3))))
        except ValueError:
            pass
    for m in MONTH_NAME.finditer(text):
        try:
            out.append(date(int(m.group(3)), MONTHS[m.group(1)[:3].lower()], int(m.group(2))))
        except ValueError:
            pass
    for m in US.finditer(text):
        mo, dy, yr = int(m.group(1)), int(m.group(2)), m.group(3)
        if not (1 <= mo <= 12 and 1 <= dy <= 31):
            continue
        if yr:
            yr = int(yr) + 2000 if int(yr) < 100 else int(yr)
        else:
            yr = year_hint or TODAY.year
        try:
            d = date(yr, mo, dy)
            # 2026-12-02: a bare M/D that lands MORE THAN 183 DAYS ahead was written last year
            # (in January, "12/28" is days old, not 360 days ahead). Read it one year back; before
            # this it was dropped, which would have blanked those dates at the year turn.
            # A bare M/D up to 183 days ahead ("next 12/15") is a real future date and stays dropped.
            # ⚠️ Known limit, same class as before the change: in January a bare "12/17" that MEANT
            # next December is read as last December. Bare M/D has no year; this is a best reading.
            if not m.group(3) and not year_hint and (d - TODAY).days > 183:
                d = date(yr - 1, mo, dy)
        except ValueError:
            continue
        if d <= TODAY:            # near-future bare dates and explicit future years stay excluded
            out.append(d)
    return out


def newest(text, year_hint=None):
    ds = [d for d in dates_in(text, year_hint) if d <= TODAY]
    return max(ds) if ds else None


# A surface's OWN freshness claim is a LABELLED date. Un-labelled dates in a falsification
# header are usually EVENT dates inside the criteria ("June CPI (7/14) core hot") — taking
# max() over them launders a stale surface as fresh. Found live on HENRY's THESIS_VALIDATION:
# self-stamped "as of 2026-06-23" (41d) but graded CURRENT/17d off a 7/14 CPI reference
# sitting in a confirm-criterion. Same class as PAT-044, one layer down.
# 2026-10-23: `re-derived` added — blueprint §4 mandates the stamp `Kill rail re-derived: YYYY-MM-DD`,
# and this regex could not read it (FERT/GIBBS/CYPHER/ISHM fell back to INFERRED; PAT-162 class).
# 2026-12-02 (label fix): NEW_LABEL below is the set of freshness words desks ALREADY write in
# rail headers and that this scanner could not read, each from a named instance in sweep runs #5
# and #6: re-graded (HANS), graded (HOMER "Formally graded"), newest entry (VULCAN), restated
# (GIBBS), amended (WATT), reconciled (LIQUID), reviewed (BROCK), re-checked (WAL), re-read
# (OSPREY). Run #6 over-flagged 11 of 15 mostly on these.
# The new words are held to a TIGHTER form than the older group (independent read 12/02, F3/F4):
#   * not preceded by a letter, digit or hyphen ("downgraded", "self-reviewed" are not labels);
#   * the date follows the word DIRECTLY (only spaces, a colon, markdown marks or "on" between),
#     so "Rating reviewed by S&P 2026-11-18" and "restated Q2 financials on 2026-11-14" are not;
#   * the clause before the word does not schedule or negate it (_NOT_A_CLAIM: "to be reviewed",
#     "next", "not", "due", "owed", "unless", "if" ...) -- those cleared a surface the day after
#     the due date (follow-up read 12/02, N1);
#   * a bare M/D followed by a word is a count, not a date ("reviewed: 11/12 legs intact",
#     "graded: 9/10 correct") (N3). Both of the last two fail toward STALE, the loud direction.
# The older group keeps its looser form unchanged (any date within 40 characters, no left bound);
# tightening that is a separate decision with its own fleet diff.
# ⚠️ What a label proves: the OWNER wrote a freshness word beside that date. It does not prove the
# look was right. Two known limits, both pinned by tests and left to the sweep's readers:
#   (1) an EVENT in exact label form still reads as a label ("Credit agreement amended 2026-11-20");
#   (2) a claim about ONE leg dates the whole surface ("K3 re-graded 11/28; K2, K4 not reviewed").
# Four more, from the final confirm read 12/02, all false-fresh, none on the live fleet that day,
# recorded and NOT fixed (a word list cannot be completed; the claim stays the owner's):
#   (3) scheduling or negation outside the _NOT_A_CLAIM list reads as a claim ("must be refreshed",
#       "hasn't been reviewed", "Planned: re-checked", "No leg re-graded");
#   (4) a guard word more than 28 characters before the label is not seen;
#   (5) a count followed by punctuation, not a word, reads as a date ("reviewed: 11/12.");
#   (6) the older label group has no scheduling or negation guard ("to be refreshed 11/30" in a header).
# Nuisance side (fails toward STALE): a real claim followed by prose with a bare M/D ("re-graded
# 11/28 HIT"), a negation earlier in the same clause, day-month order ("30 Nov 2026").
_DATE = r"(20\d{2}-\d{2}-\d{2}|\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b|" + _MONTH_DATE + r")"
_NEW_LABEL = (r"(?<![A-Za-z0-9-])(?:(?:re-?)?graded|newest\s+entry|restated|amended|reconciled|reviewed"
              r"|re-?checked|re-?read)\b")
_ADJACENT = r"[ \t:*_]{0,6}(?:on[ \t]+)?"      # same line only
STAMP_LABEL = re.compile(
    r"(?:last\s+updated|updated|as\s+of|reframed|rewritten|rewrite|revised|revision|built|created|re-?derived"
    r"|current\s+state|refreshed|refresh|stamp(?:ed)?|version|vintage|run)\b[^\n]{0,40}?" + _DATE, re.I)
NEW_CLAIM = re.compile(_NEW_LABEL + _ADJACENT + _DATE, re.I)
_NOT_A_CLAIM = re.compile(
    r"\b(?:to\s+be|next|not|never|due|owed|unless|if|until|will\s+be|pending)\b", re.I)
# The claim a STATUS rail's stamp line may carry beside its derivation date (status_rails). Tighter
# again (independent read 12/02, F1): a short word set, left-bounded, date directly after the word.
# STATUS lines are long prose; the header regex above would read "inversion since 2026-11-20" or
# "rerun 11/28" on such a line as a claim and clear a stale rail.
RAIL_LINE_CLAIM = re.compile(
    r"(?<![A-Za-z0-9-])(?:refreshed|re-?checked|re-?graded|reviewed)\b" + _ADJACENT + _DATE, re.I)


def _claims(rx, text, pos=0, year_hint=None):
    """Dates from tight-form claims (NEW_CLAIM, RAIL_LINE_CLAIM), minus scheduled or negated ones
    and minus counts written like dates. Fails toward 'no claim'."""
    out = []
    for c in rx.finditer(text, pos):
        clause = re.split(r"[.;()|\n]", text[max(0, c.start() - 28):c.start()])[-1]
        if _NOT_A_CLAIM.search(clause):
            continue
        raw = c.group(1)
        if re.fullmatch(r"\d{1,2}/\d{1,2}", raw) and re.match(r"[ \t]*[A-Za-z]", text[c.end():]):
            continue
        out.extend(dates_in(raw, year_hint))
    return out


# A kill rail embedded in the thesis file announces itself by the blueprint §4 stamp (labelled,
# dated) — "Kill rail re-derived: YYYY-MM-DD" — or a "KILL RAIL" title token beside a labelled stamp.
IN_THESIS_RAIL = re.compile(r"kill[ -]rail\s+re-?derived:\s*20\d{2}-\d{2}-\d{2}", re.I)


def labelled_stamp(text, year_hint=None):
    """Newest date that carries an explicit freshness LABEL. None if the header makes no claim."""
    found = []
    for m in STAMP_LABEL.finditer(text):
        found.extend(dates_in(m.group(1), year_hint))
    found.extend(_claims(NEW_CLAIM, text, 0, year_hint))
    found = [d for d in found if d <= TODAY]
    return max(found) if found else None


def live_thesis(agent_dir):
    """(version_tuple, date, path, bannered) for the agent's thesis file, if it has one.

    ⚠️ A thesis file can itself be dead-bannered — REGINALD's `thesis/THESIS.md` leads with
    'STALE-VINTAGE — v1.4 ... The LIVE thesis lives in STATUS.md. Do NOT cite anything below as
    current.' Reading its version as the LIVE version makes every child surface look measured
    against canon when the reference is itself retired. Same class as the surfaces this sweep
    hunts, one level up: the reference must be checked for the defect being detected.
    """
    for cand in ("thesis/THESIS.md", "THESIS.md"):
        p = agent_dir / cand
        if not p.exists():
            continue
        head = read(p, HEADER_LINES)
        m = VERSION_FIELD.search(head) or VERSION.search(head)
        ver = (int(m.group(1)), int(m.group(2))) if m else None
        # 2026-09-17 (P2 reader D-1): the bare substring test matched the PROSE phrase "two
        # stale-vintage recirculation traps" at CARL THESIS.md:2 and classified a LIVE v2.6.6 thesis
        # as dead-bannered (ver forced None, reassuring bucket line printed over it) — the
        # marker-word-in-prose class, the same defect DEAD_BANNER was cured of on 8/17. Banner FORM
        # only: line-anchored token, or token followed by a version/date stamp.
        bannered = bool(DEAD_BANNER.search(head)) or bool(STALE_VINTAGE_BANNER.search(head))
        if bannered:
            ver = None          # never grade a child against a retired parent version
        return ver, newest(head), p, bannered
    return None, None, None, False


def status_date(agent_dir):
    p = agent_dir / "STATUS.md"
    return newest(read(p, HEADER_LINES)) if p.exists() else None


def groups():
    """ACTIVE / TIER-2 / DORMANT / SPECIAL from the generated FLEET_DIRECTORY (my own artifact)."""
    g, cur = {}, None
    if not DIRECTORY.exists():
        sys.exit(f"falsification_scan: FAIL — {DIRECTORY} missing; run render_directory.py first")
    for line in DIRECTORY.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            head = line[3:]
            for key in ("ACTIVE", "TIER-2", "DORMANT", "SPECIAL"):
                if key in head:
                    cur = key
            continue
        if cur and line.startswith("| ") and not line.startswith("| Agent") and "---" not in line:
            name = line.strip("|").split("|")[0].strip()
            if re.fullmatch(r"[A-Z][A-Z0-9]+", name):
                g[name] = cur
    if not g:
        sys.exit("falsification_scan: FAIL — parsed 0 agents from FLEET_DIRECTORY (format changed?)")
    return g


def agent_classes():
    """Agent -> Market/Utility/Meta, from FLEET_MAP.tsv (the owner of record for class).

    ADDED 2026-08-23 (sweep run #2, F1). Class is not cosmetic here: it decides whether
    "no thesis-class file" is EXPECTED or is a FINDING. Market is the one class whose L3
    ladder leg REQUIRES a dated falsification surface, so a Market agent landing in that
    bucket is never 'not applicable' -- it means the rail is somewhere this scan cannot see.
    """
    out = {}
    fm = REPO / "AGENTS" / "DAEDALUS" / "FLEET_MAP.tsv"
    if not fm.exists():
        return out
    for line in fm.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        c = line.split("\t")
        if len(c) >= 2 and c[0].strip() != "Agent":
            out[c[0].strip()] = c[1].strip()
    return out


def cited_version(head, body, append_only, is_md):
    """The thesis version a surface CLAIMS to describe.

    ⚠️ FIXED 2026-08-23 (sweep run #2, F2). The previous implementation was
    `VERSION.search(head)` -- FIRST match in the header slice -- while dates were taken
    max-wins. That mismatch produced BOTH of run #2's false STALE-FLAGs, i.e. the entire
    over-flag set for the run:
      * FALCON: a FORWARD-chronological changelog, so first-match returned the OLDEST
        entry's version (v1.0) against a live v2.1. ⚠️ That file's own convention block
        declares "Reverse chronological" AND IS NOT (inherited wholesale from HAWK at the
        7/12 spinout) -- which is exactly why this must be ORDER-INDEPENDENT rather than
        "read the top entry": a file that misdescribes its own ordering defeats any
        order-dependent reader, and nothing warns you.
      * MARCO: heading `## v3.0 -> v3.1`, so first-match returned v3.0, the FROM side,
        while v3.1 was in fact logged.
    Both manufacture "cited < live" => a false "revision behind".

    Fix: for an append-only markdown surface, take the version from the entry heading with
    the MAX DATE (order-independent), and within that heading take the LAST version token
    (the TO side of a `vX -> vY` transition). Fall back to header first-match otherwise.
    """
    if append_only and is_md:
        best_date, best_heading = None, None
        for h in ENTRY_HEADING.findall(body):
            d = newest(h)
            if d is not None and (best_date is None or d > best_date):
                best_date, best_heading = d, h
        if best_heading is not None:
            found = VERSION.findall(best_heading)
            if found:
                lo, hi = found[-1]          # LAST token = the TO side of "vX -> vY"
                return (int(lo), int(hi))
            return None                     # dated entries exist but name no version
    m = VERSION.search(head)
    return (int(m.group(1)), int(m.group(2))) if m else None


def surfaces(agent_dir):
    out = []
    for root, dirs, files in os.walk(agent_dir):
        rel_root = os.path.relpath(root, agent_dir).replace(os.sep, "/")
        rel_root = "" if rel_root == "." else rel_root
        if rel_root and EXCLUDE.search(rel_root):
            dirs[:] = []
            continue
        for fn in files:
            rel = f"{rel_root}/{fn}" if rel_root else fn
            for pat, cls in SURFACE_PATTERNS:
                if pat.search(rel):
                    out.append((rel, cls))
                    break
    return sorted(out)


def scan_agent(name, group):
    agent_dir = AGENTS / name
    ver, tdate, tpath, tbannered = live_thesis(agent_dir)
    sdate = status_date(agent_dir)
    # The clock a surface is judged against. If the thesis file is itself dead-bannered its date
    # is NOT a live clock, so STATUS is the only admissible reference.
    live_ref = sdate if (sdate or tbannered) else tdate
    rows = []
    for rel, cls in surfaces(agent_dir):
        p = agent_dir / rel
        head = read(p, HEADER_LINES)
        if tpath and p == tpath:
            # The thesis is the reference clock, not a surface — UNLESS the rail lives INSIDE it.
            # 2026-10-28 (HOMER refresh, reader R2): HOMER's thesis/THESIS.md is titled "THESIS +
            # THESIS-LEVEL KILL RAIL" and carries the blueprint §4 stamp `Kill rail re-derived:
            # 2026-09-29` on line 3, frozen and GATES-registered — and this skip dropped it, so the
            # sweep printed HOMER under "HAS A THESIS, NO SEPARATE FALSIFICATION SURFACE": a false
            # finding against a satisfied L3 leg (the S2 defect named at Falsification #4). An
            # in-thesis rail is recognised ONLY by the labelled stamp form (not by prose), and is
            # graded on that stamp like any other STATE surface.
            if IN_THESIS_RAIL.search(head):
                cls = "kill rail (in-thesis)"
            else:
                continue
        append_only = bool(APPEND_ONLY.search(rel))
        event_log = bool(EVENT_LOG.search(rel))
        if append_only:
            body = read(p)                    # vintage = NEWEST ENTRY, not the header's birth date
            if rel.lower().endswith(".md"):
                headings = "\n".join(ENTRY_HEADING.findall(body))
                stamp = newest(headings)      # the entries' own dates only
                loose = newest(body)          # body prose — used to detect laundering below
                if stamp is None:
                    stamp, loose = loose, loose
            else:
                stamp, loose = newest(body), newest(body)
        else:
            stamp = labelled_stamp(head)      # the surface's own freshness CLAIM
            loose = newest(head)              # any date at all, incl. event dates in criteria
        inferred = False
        if stamp is None and loose is not None:
            stamp, inferred = loose, True     # no claim made: fall back, and SAY it was inferred
        banner = bool(DEAD_BANNER.search(head))
        cited = cited_version(head, body if append_only else "", append_only,
                              rel.lower().endswith(".md"))
        age = (live_ref - stamp).days if (stamp and live_ref) else None
        # A labelled stamp much older than the newest date present = the laundering signature.
        launder = (not inferred and stamp and loose and (loose - stamp).days > STALE_DAYS)

        if banner:
            verdict, why = "FROZEN-OK", "dead-state banner in header — deliberately frozen, not rot"
        elif event_log:
            verdict, why = "EVENT-LOG", (
                f"fills only when a trigger fires (last entry {stamp or 'none'}) — age measures the "
                "WORLD, not the surface; not a staleness signal. Whether nothing SHOULD have fired "
                "is a domain question for the owner, not this sweep")
        elif stamp is None:
            verdict, why = "UNSTAMPED", f"no parseable date in first {HEADER_LINES} lines — cannot be judged fresh"
        elif group == "DORMANT":
            verdict, why = "DORMANT-SKIP", "dormant agent: surface may lag legitimately (check the dormant book's own clock)"
        elif append_only and cited and ver and cited == ver:
            # ADDED 2026-08-23 (sweep run #2, third defect of the F2 family — the residual
            # false-positive left standing after the version fix, caught by re-running).
            # An append-only CHANGELOG's job is to track its SUBJECT's revisions. If it has
            # already logged the live thesis version, IT OWES NOTHING and its age measures how
            # long the THESIS has been stable — not how stale the log is. Judging it against
            # STATUS.md instead punishes a correctly-quiet log for its owner's unrelated
            # activity, which is EVENT_LOG's mistake in a different costume ("age measures the
            # world, not the surface"). Live case: MARCO logged `## v3.0 -> v3.1 (2026-07-31)`,
            # the thesis is v3.1 and has not moved since, and STATUS is 8/22 — so the old rule
            # flagged it at 22d for an entry nobody was owed.
            # ⚠️ WHAT THIS CURRENT DOES NOT PROVE (PAT-074): it certifies the log against the
            # thesis's declared VERSION, so a thesis edited without a version bump makes both
            # read clean together. That failure belongs to the thesis, not the log, and the
            # thesis is scanned separately as a STATE surface on its own header claim — but do
            # not read this verdict as "the thesis is current."
            verdict, why = "CURRENT", (
                f"logged v{ver[0]}.{ver[1]} = the LIVE thesis version, so no entry is owed; "
                f"the {age}d age measures how long the THESIS has been stable, not the log")
        elif age is not None and age > STALE_DAYS:
            verdict, why = "STALE-FLAGGED", f"stamp {stamp} is {age}d behind live ref {live_ref} (threshold {STALE_DAYS}d)"
        elif cited and ver and (ver[0] - cited[0]) * 100 + (ver[1] - cited[1]) > 1:
            verdict, why = "STALE-FLAGGED", f"cites v{cited[0]}.{cited[1]} vs live v{ver[0]}.{ver[1]} — >1 revision behind"
        else:
            verdict, why = "CURRENT", f"stamp {stamp}" + (f", {age}d behind ref" if age is not None else "")
        if append_only and verdict in ("CURRENT", "STALE-FLAGGED"):
            why += " — vintage = NEWEST ENTRY (append-only surface)"
        if inferred and verdict in ("CURRENT", "STALE-FLAGGED"):
            why += " — ⚠ stamp INFERRED (no labelled freshness claim in header; may be an event date)"
        if launder:
            why += (f" — ⚠ header also carries {loose}, {(loose - stamp).days}d newer than its own "
                    "stamp: check which one describes the surface")
        rows.append(dict(agent=name, group=group, surface=rel, cls=cls, verdict=verdict,
                         stamp=stamp, live_ref=live_ref, age=age,
                         cited=f"v{cited[0]}.{cited[1]}" if cited else "-",
                         live_ver=(f"v{ver[0]}.{ver[1]}" if ver else
                                   ("thesis-BANNERED" if tbannered else "-")), why=why))
    rows.extend(status_rails(name, group, agent_dir, sdate, ver, tbannered))
    return rows, (ver, tdate, sdate, tbannered)


def status_rails(name, group, agent_dir, sdate, ver, tbannered):
    """2026-10-30 (WAL profile refresh, reader R2 O2; design/2026-10-30_FALSIFICATION_SCAN_STATUS_RAIL.md):
    STATUS.md is this scan's reference clock, never a surface, so a kill rail written INSIDE it had no
    mechanical reader — WAL read CURRENT off its CHANGELOG whatever its STATUS rail stamp did, and
    REGINALD (thesis dead-bannered, live rail in STATUS) was graded on a CHANGELOG and a FROZEN file.
    Recognised ONLY by the labelled stamp (never prose), anywhere in the file (WAL's sits at :90,
    far below HEADER_LINES); one row per occurrence, graded against the STATUS clock."""
    p = agent_dir / "STATUS.md"
    body = read(p)
    out = []
    for i, ln in enumerate(body.splitlines(), 1):
        m = IN_THESIS_RAIL.search(ln)
        if not m:
            continue
        derived = newest(m.group(0))
        # 2026-12-02 (label fix; sweep #6 reader note 2 and its MIDAS question): the stamp line may
        # carry a NEWER labelled claim beside the derivation date ("Kill rail re-derived: 2026-08-07.
        # (Levels refreshed 2026-11-30 ...)"). The letters were derived once and the cells are kept
        # current; grading the line on the derivation date alone flagged that as rot at 115d. Take
        # the newest RAIL_LINE_CLAIM that follows the stamp ON THE STAMP LINE ONLY (never other
        # lines, never text before the stamp), and print both dates.
        after = [d for d in _claims(RAIL_LINE_CLAIM, ln, m.end()) if d <= TODAY]
        claim = max(after) if after else None
        stamp = max(derived, claim) if (derived and claim) else derived
        later = bool(derived and stamp and stamp > derived)
        age = (sdate - stamp).days if (stamp and sdate) else None
        if group == "DORMANT":
            verdict, why = "DORMANT-SKIP", "dormant agent: surface may lag legitimately (check the dormant book's own clock)"
        elif stamp is None:
            verdict, why = "UNSTAMPED", "labelled rail stamp did not parse as a date"
        elif age is None:
            verdict, why = "CURRENT", f"stamp {stamp} — ⚠ STATUS has no parseable date, age not computed"
        elif age > STALE_DAYS:
            verdict, why = "STALE-FLAGGED", f"rail stamp {stamp} is {age}d behind its own STATUS {sdate} (threshold {STALE_DAYS}d)"
        else:
            verdict, why = "CURRENT", f"stamp {stamp}, {age}d behind its own STATUS"
        if later and verdict in ("CURRENT", "STALE-FLAGGED"):
            why += (f" — rail letters re-derived {derived}; {stamp} is a later labelled date on the "
                    "same line, taken as the owner's claim and NOT verified as a freshness claim")
        out.append(dict(agent=name, group=group, surface=f"STATUS.md:{i}", cls="kill rail (in-STATUS)",
                        verdict=verdict, stamp=stamp, live_ref=sdate, age=age, cited="-",
                        live_ver=(f"v{ver[0]}.{ver[1]}" if ver else
                                  ("thesis-BANNERED" if tbannered else "-")), why=why))
    return out


ORDER = {"STALE-FLAGGED": 0, "UNSTAMPED": 1, "CURRENT": 2, "FROZEN-OK": 3,
         "EVENT-LOG": 4, "DORMANT-SKIP": 5}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--agent", type=str.upper, help="scan one named directory agent")
    parser.add_argument("--tsv", action="store_true", help="emit rows and perimeter comments")
    args = parser.parse_args(argv)
    g = groups()
    only = args.agent
    if only is not None:
        if only not in g:
            print(f"🔴 falsification_scan CANNOT-CERTIFY: agent {only!r} not in FLEET_DIRECTORY — "
                  f"0 surfaces scanned (a typo here previously produced a clean-looking zero report)")
            return 2
    rows, no_rail, no_thesis, no_clock, bannered_thesis = [], [], [], [], []
    market_no_thesis = []
    klass = agent_classes()
    for name, grp in sorted(g.items()):
        if only and name != only:
            continue
        if not (AGENTS / name).is_dir():
            continue
        r, (ver, tdate, sdate, tbannered) = scan_agent(name, grp)
        if not r:
            # THREE very different zeros — never collapse them.
            #  (a) has a thesis, no separate surface  -> FINDING (rail is in STATUS/TRADE, or nowhere)
            #  (b) no thesis file AND non-Market      -> genuinely expected (utility/meta)
            #  (c) no thesis file AND MARKET          -> FINDING. Added 2026-08-23, sweep run #2 F1.
            #
            # ⚠️ (c) existed silently for 20 days and is the reason this fix exists. The 8/07 F5 v2
            # cure was applied to bucket (a) -- the one that produced the complaint -- and never to
            # its neighbour, which absorbs every agent whose thesis lives in STATUS.md. Measured at
            # run #2: SEVEN Market agents in the old "not applicable" bucket, FOUR with real rich
            # rails this scan cannot see (BROCK/ZHAO/LABOR/CRUISE -- ZHAO's tripwire had actually
            # FIRED), THREE with real gaps it also cannot see (SHADE/HANS/HOMER). ZERO correct.
            # The label was the worst part: it printed an EXPLANATION that read as a positive
            # finding of not-applicability, so a silent omission was upgraded into a clean bill
            # (PAT-078 n+1).
            if live_thesis(AGENTS / name)[2]:
                no_rail.append(name)
            elif klass.get(name, "").lower().startswith("market"):
                market_no_thesis.append(name)
            else:
                no_thesis.append(name)
        if tbannered:
            bannered_thesis.append(name)
        if not (sdate or tdate):
            no_clock.append(name)
        rows.extend(r)
    rows.sort(key=lambda r: (ORDER.get(r["verdict"], 9), r["agent"], r["surface"]))

    if args.tsv:
        print("Agent\tGroup\tSurface\tClass\tVerdict\tStamp\tLiveRef\tAgeDays\tCitedVer\tLiveVer\tWhy")
        for r in rows:
            print(f"{r['agent']}\t{r['group']}\t{r['surface']}\t{r['cls']}\t{r['verdict']}"
                  f"\t{r['stamp'] or '-'}\t{r['live_ref'] or '-'}\t{r['age'] if r['age'] is not None else '-'}"
                  f"\t{r['cited']}\t{r['live_ver']}\t{r['why']}")
        # NOT-looked-at layer in BOTH modes (PAT-074; self-audit F15 — this mode previously
        # dropped it, contradicting the docstring). '#'-prefixed = comment rows, parsers skip.
        print(f"# NO-RAIL ({len(no_rail)}): {', '.join(no_rail) or 'none'} — thesis w/o separate rail, candidate findings")
        print(f"# MARKET-NO-THESIS ({len(market_no_thesis)}): {', '.join(market_no_thesis) or 'none'} — no visible rail, candidate findings; owner judgment required")
        print(f"# NO-THESIS ({len(no_thesis)}): {', '.join(no_thesis) or 'none'} — falsification n/a (utility/meta)")
        print(f"# BANNERED-THESIS ({len(bannered_thesis)}): {', '.join(bannered_thesis) or 'none'} — graded on STATUS clock")
        print(f"# NO-CLOCK ({len(no_clock)}): {', '.join(no_clock) or 'none'} — age comparisons unavailable")
    else:
        counts = {}
        for r in rows:
            counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1
        scanned = len({r["agent"] for r in rows})
        print(f"# Falsification Freshness Sweep — detection layer · run {TODAY} · in-content stamps only\n")
        print(f"**Searched:** {len(rows)} falsification surfaces across {scanned} agents "
              f"(of {len(g)} in FLEET_DIRECTORY) · threshold {STALE_DAYS}d behind live STATUS/thesis ref\n")
        print("| Verdict | N |")
        print("|---|---:|")
        for k in sorted(counts, key=lambda k: ORDER.get(k, 9)):
            print(f"| {k} | {counts[k]} |")
        print("\n| Agent | Surface | Class | Verdict | Stamp | Ref | Age | Cited/Live | Why |")
        print("|---|---|---|---|---|---|---:|---|---|")
        for r in rows:
            if r["verdict"] in ("CURRENT", "FROZEN-OK", "DORMANT-SKIP", "EVENT-LOG"):
                continue
            print(f"| {r['agent']} | `{r['surface']}` | {r['cls']} | **{r['verdict']}** "
                  f"| {r['stamp'] or '—'} | {r['live_ref'] or '—'} | {r['age'] if r['age'] is not None else '—'} "
                  f"| {r['cited']}/{r['live_ver']} | {r['why']} |")
        # What was NOT looked at — always printed, never inferred from silence (PAT-074).
        print(f"\n**⚠ HAS A THESIS, NO SEPARATE FALSIFICATION SURFACE ({len(no_rail)}):** "
              f"{', '.join(no_rail) if no_rail else 'none'}. **These are candidate findings, not clean rows.** "
              "The agent carries a live thesis but no kill tree / exit protocol / validation doc this pattern "
              "set can find — so its falsification rail is either embedded in STATUS/TRADE prose (unenforceable "
              "by any surface-level check) or absent. Judgment read required per agent.")
        if market_no_thesis:
            print(f"\n🔴 **MARKET AGENT, NO THESIS-CLASS FILE AND NO SURFACE THIS SCAN CAN SEE "
                  f"({len(market_no_thesis)}) — THESE ARE FINDINGS, NOT A CLEAN BILL:** "
                  f"{', '.join(market_no_thesis)}. Market is the ONE class whose L3 ladder leg REQUIRES a "
                  f"dated falsification surface, so 'not applicable' is never the right reading here. Their rails "
                  f"typically live INSIDE `STATUS.md` (## EXIT RULES / Thesis Kill / tripwires), which this "
                  f"pattern set cannot find. **Hand-verify each: a real rail = extract-and-stamp; no rail = a real "
                  f"L3 gap.** Measured 2026-08-23 across the 7 then in this bucket: 4 real rails, 3 real gaps, 0 "
                  f"not-applicable.")
        print(f"\n**No thesis-class file, non-Market — falsification not applicable ({len(no_thesis)}):** "
              f"{', '.join(no_thesis) if no_thesis else 'none'}. Expected for utility/meta agents. "
              f"⚠️ This bucket is scoped by CLASS as of 2026-08-23 — it previously swallowed Market agents and "
              f"printed this same reassuring sentence over them (PAT-078 n+1).")
        if bannered_thesis:
            print(f"\n**Thesis file is itself dead-bannered ({len(bannered_thesis)}):** "
                  f"{', '.join(bannered_thesis)} — STATUS.md is canonical for these, so their child "
                  "surfaces are graded on the STATUS clock and NO live thesis version is asserted. "
                  "A version comparison against a retired parent would read as conformance.")
        if no_clock:
            print(f"\n**No live reference clock:** {', '.join(no_clock)} — no parseable date in STATUS.md "
                  "or thesis header, so age comparisons are unavailable for them.")

    # §9 rc contract (adopted 2026-08-17 self-audit C3 — previously always None/0; exited 0
    # with 3 STALE-FLAGGED live). Include both no-visible-rail candidate buckets;
    # a finding requests judgment and does not establish an absent owner rail.
    flagged = [r for r in rows if r["verdict"] in ("STALE-FLAGGED", "UNSTAMPED")]
    return 1 if (flagged or no_rail or market_no_thesis) else 0


if __name__ == "__main__":
    sys.exit(main())
