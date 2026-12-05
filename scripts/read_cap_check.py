#!/usr/bin/env python3
"""read_cap_check.py — can this desk's BOOT-MANDATED reads be read WHOLE? (fleet tool, P1)

RULE (Will-approved 2026-08-28, verbatim "P1 approved go ahead" — wiring-sweep proposal P1,
record AGENTS/DAEDALUS/runs/2026-08-28_WIRING_SWEEP/RUN_RECORD.md §9; canon
AGENTS/DAEDALUS/BLUEPRINTS/READ_CAP.md): any surface a desk's boot protocol tells a session
to READ WHOLE stays under the BYTE BUDGET = 60% of the harness single-read cap. The budget
binds ABOVE any owner-set number. Owners choose HOW (two-state rotation, hot/cold split),
never WHETHER. Per-surface, never a joint cap.

WHY (measured 2026-08-28): 18 of 39 desks' STATUS.md exceeded the cap itself; 5 of 5 audited
boots mandated a read the tool cannot perform; every LINE cap passed clean (a 161-line file at
905 B/line is 146 KB). Past the cap a Read returns a PARTIAL file — the protocol stays written
and execution silently degrades to fragments (PAT-111). The MEMORY.md auto-load cap (25,600 B,
harness_caps.env) is a DIFFERENT constant and does not bind these surfaces.

CONSTANTS — this file is their single owner (AGENTS/DAEDALUS/scripts/read_cap_check.py imports
them; never restate them elsewhere):
  READ_CAP_TOKENS 25,000  OBSERVED from a live truncation message (2026-08-23), confirmed by
                          INDEX_COLD.md truncating silently at 58,825 B (2026-08-23).
  BYTES_PER_TOKEN 2.17    MEASURED on fleet markdown (emoji/unicode/bold-dense). Content-
                          dependent — the weakest leg; a naive 4 B/tok UNDER-counts ~1.8x, the
                          dangerous direction. Re-measure on any new truncation.
  => cap 54,250 B · budget 32,550 B (60%) · rotation trigger 75% of budget · target <70%.

PRODUCTION ACCEPTANCE SET (CHECK_STANDARD §3(e), added 2026-09-07 — re-run at every edit of a regex
in this file): DEFECTIVE input = AGENTS/BRENT/CLAUDE.md:26 ("Read `STATUS.md`" → STATUS.md 74,061 B,
must print 🔴 OVER THE CAP); CLEAN input = AGENTS/BRENT/CLAUDE.md:52 ("log every consumed item to
`board_log.tsv`" → a write target, must NOT appear in the table). Both live paths, both watched
2026-09-07 21:2x on the real files.

WHAT A PASS PROVES (PAT-074 / PAT-129): rc 0 = every file THIS CHECK FOUND in the desk's boot
protocol is under budget. The perimeter is a HEURISTIC and is printed: a `.md`/`.tsv` token on
a boot-step line containing "read" (any case) inside the charter's SPAWN/BOOT section, plus
STATUS.md always (root Critical Rule: STATUS is canonical truth, every desk reads it). NOT seen:
reads performed inside boot.py, files named only in prose outside the boot section, and
whole-file reads a session decides on its own. R7 stage-2 READS.tsv (~9/14) replaces the
heuristic with a declaration; until then a clean line says "of the files this heuristic found".

Exit contract (CHECK_STANDARD §9): 0 clean · 1 FINDINGS (≥1 mandated read over budget, OR ≥1
                                     MANIFEST DEFECT) · 2 CANNOT-EVALUATE (no charter / unknown
                                     desk / unreadable)

⛔ rc IS THREE-STATE AND CARRIES A ONE-BIT REASON. Do not infer WHY from rc, and never from the
totals sentence: with an identical "0/37 over BUDGET" summary, rc 0, 1 and 2 are three different
worlds. READ THE LAST LINE instead — `READ-CAP-RESULT v1 …`, stable key=value pairs, the reason
channel this tool emits for its callers (added 2026-09-14, DOCKET L355). `assessed=0` on that line
means NO COUNT ON IT WAS EARNED; a consumer must not read one. Three problem severities exist and
only two of them move rc: P_DEFECT (the declaration is broken) does; P_ADVISORY (a reading this
tool explicitly refuses to adjudicate, e.g. an executable declared cap-bearing) never does, and
bundling it into rc is DOCKET L354's false RED.

⛔ AND AT EVERY CALL SITE: a three-state contract is defeated by `||`, `and`, `if not`, and every
other two-valued idiom in the language. Writing `rc 0/1/2` in a docstring does not make a caller
three-valued — only a call site that names the states is. Test `-eq 0` / `-eq 1` / `-eq 2`.

Usage (cwd-proof):
    python3 "$(git rev-parse --show-toplevel)/scripts/read_cap_check.py" --agent <NAME>
    python3 "$(git rev-parse --show-toplevel)/scripts/read_cap_check.py" --fleet
    python3 "$(git rev-parse --show-toplevel)/scripts/read_cap_check.py" FILE [FILE ...]
"""
import datetime
import glob
import importlib.util
import os
from pathlib import Path
import re
import sys

READ_CAP_TOKENS = 25_000
BYTES_PER_TOKEN = 2.17
TARGET_UTILISATION = 0.60
ROTATE_AT = 0.75          # of BUDGET — start rotating here (DAEDALUS byte-tier convention)
ROTATE_TO = 0.70          # of BUDGET — stop rotating here

CAP_BYTES = int(READ_CAP_TOKENS * BYTES_PER_TOKEN)
BUDGET_BYTES = int(READ_CAP_TOKENS * TARGET_UTILISATION * BYTES_PER_TOKEN)
# Desk charters (`AGENTS/<NAME>/CLAUDE.md` only) have their own ceiling: root CLAUDE.md § Data Hygiene,
# WQ-701 A2, Will 2026-11-16 22:07 ET; READ_CAP rule 20 as amended. Root CLAUDE.md, PROME/CLAUDE.md and
# sub-agent charters are NOT desk charters under that text and keep BUDGET_BYTES (PROME 2026-11-18, on the
# letter of root § Data Hygiene: the exception names a desk's AGENTS/<NAME>/CLAUDE.md and nothing else).
# The ceiling applies in EVERY mode wherever a desk charter is graded (PROME 2026-11-18, same basis: the
# root sentence has no mode condition); no rotation band under it (a band would be a new number).
CHARTER_CEILING_BYTES = 50_000
CHARTER_TAG = "desk charter, % shown is of the 50,000 B charter ceiling"

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))

SECTION_RE = re.compile(r"^#{1,4}\s.*\b(SPAWN|BOOT|WHEN SPAWNED|SESSION START|START OF SESSION)\b", re.I)
HEADING_RE = re.compile(r"^#{1,3}\s")
FILE_TOKEN_RE = re.compile(r"`([^`\s]+?\.(?:md|tsv))`")
# "read" as a NOUN is not a verb: "the READ CAP", "a read window", "boot read" — fourth live
# correction, on DAEDALUS's own charter ("Measure against the READ CAP … `FLEET_MAP.tsv` then sat
# at 121%" was parsed as read → object). A heuristic's own author's file is the best test fixture.
READ_VERB_RE = re.compile(r"\bre-?read\b(?!\s*-?\s*(?:cap|window|set|tool|instrument))"
                          r"|\bread\b(?!\s*-?\s*(?:cap|window|set|tool|instrument))"
                          r"|\bscan\b|\bconsume\b")
# "log <items> to FILE" is a WRITE whose target sits inside the read-verb window of the same
# sentence ("… decide *consume now* … log every consumed item to `board_log.tsv`") — sixth live
# correction (BRENT 2026-09-07): board_log.tsv (308 KB) was scored a whole read on BRENT's
# CLAUDE.md:52 and shipped in two packets. Bare `log` is NOT a write verb (a noun in "read the
# log"); the lookahead requires a "to" within 40 chars, which is the write form.
WRITE_VERB_RE = re.compile(r"\b(append|write|update|log a row|git mv|regenerate|commit"
                           r"|log\b(?=[^`]{0,40}\bto\b))\b")
OBJECT_WINDOW = 160        # chars between the read verb and the file token it governs
QUALIFIER_TAIL = 80        # chars AFTER the token in which 'on demand'/'cold'/'grep' still qualifies it
# SCOPED READS ARE NOT WHOLE READS (fifth correction, WAL 2026-08-28, one-directional bias): "the
# top `CHANGELOG.md` entry", "`THESIS.md` header + calibration tables", "cross-reference KB.tsv" were
# scored as whole reads — a scoped read can only OVER-count, never under, so the fleet figure was
# inflated and rankings shifted. A scope token in the verb→token window or the qualifier tail
# means a PART is read; the file drops out. READS.tsv will declare scope explicitly.
SCOPE_MARKERS = ("header", "the top", "top entry", "top of", "top block", "head of",
                 "tail of", "section", "block", "table", "tables", "cross-reference", "skim", "spot-check",
                 "consult", "lines ", "rows ", "preamble", "summary", "bottom line", "only the", "just the")
# 'first '/'last ' were BARE tokens until 2026-09-04 and matched "from last session" in VIOLET's
# boot step 2 ("Read `SCRATCH.md` — ephemeral handoff from last session"), scoring an 18 KB WHOLE
# read as SCOPED and dropping it from the perimeter — a false NEGATIVE, the direction this tool
# must not fail in. A scoping qualifier is "first/last N" or "first/last <unit>"; "last session",
# "last week", "first boot" are not. Found on the VIOLET profile refresh (DAEDALUS).
# LOCATIVE "at the top" is not a scope (2026-10-22, DAEDALUS bank-cluster review, WAL): WAL's
# "**Read `MEMORY.md`** — the current handoff and next steps are at the top; …" scored a 10 KB WHOLE
# read as SCOPED via the bare "the top" marker in the qualifier tail and dropped it (a false
# negative, the direction this tool must not fail in). "the TOP 2–3 entries" (RED) still scopes;
# only the locative "at the top" is excluded. Fleet diff: WAL MEMORY.md is the only change.
LOCATIVE_TOP_RE = re.compile(r"\bat the top\b")
SENTENCE_END_RE = re.compile(r"[.!?](?:\*\*|\*|`|\))*\s+[A-Z*]")
SCOPE_ORDINAL_RE = re.compile(r"\b(?:first|last)\s+(?:\d+|n\b|few\b|entry|entries|row|rows|line|lines|block|blocks|section|sections|item|items|paragraph|paragraphs|page|pages)")
# Sub-headings nested under a boot heading that are protocols, not boot steps (WAL: a KB.tsv
# mention inside "Inbox Processing Protocol" under the boot section was scored as a boot read).
NON_BOOT_SUBHEAD_RE = re.compile(r"\b(inbox|protocol|closeout|mail|output|writing|delivery|escalation)\b", re.I)
ON_DEMAND_MARKERS = ("on demand", "on-demand", "grep", "cold", "by id", "per-agent", "do not read",
                     "never read", "not a boot read", "read per-agent")
STEP_RE = re.compile(r"^\s*(?:[-*]|\d+[a-z]?[.)]|[A-Z]\d[a-z]?[.)])\s")


def desk_home(name):
    """Resolve a desk to its home. SECOND LOCATION added 2026-09-12 (DAEDALUS) on PHAN's report:
    sub-agents live at `AGENTS/<PARENT>/sub_agents/<NAME>/`, so the one-template resolver returned
    CANNOT-EVALUATE for every one of them and the layer read as covered because the fleet sweep is
    clean on the names it CAN resolve — `finding_scan_keyed_on_naming_reads_local_form_as_absence`.
    It cost something real: PHAN's DOSSIER.md (a boot whole-read) hit 41,078 B = 126% of budget and
    no fleet instrument could flag it. PHAN enumerated SEVEN, all under CARL; the sweep for the
    PATTERN finds EIGHT — `AGENTS/MARCO/sub_agents/TOURISM/CLAUDE.md` is the eighth (PAT-136: an
    enumeration is exhaustive only of its author's search). `--fleet` is unchanged and still walks
    ROSTER/FLEET_DIRECTORY only: sub-agents are not fleet desks and must not be graded as such."""
    if name == "PROME":
        return os.path.join(ROOT, "PROME")
    direct = os.path.join(ROOT, "AGENTS", name)
    if os.path.isfile(os.path.join(direct, "CLAUDE.md")) or not os.path.isdir(os.path.join(ROOT, "AGENTS")):
        return direct
    subs = sorted(p for p in
                  (os.path.join(ROOT, "AGENTS", parent, "sub_agents", name)
                   for parent in sorted(os.listdir(os.path.join(ROOT, "AGENTS"))))
                  if os.path.isfile(os.path.join(p, "CLAUDE.md")))
    if len(subs) == 1:
        return subs[0]
    if len(subs) > 1:
        # Ambiguity is a finding, never a silent pick of the first parent.
        desk_home.ambiguous = subs
    return direct


def fleet_desks():
    """Active + tier-2 from the generated FLEET_DIRECTORY.md (same source as corrections_boot_check)."""
    fd = os.path.join(ROOT, "AGENTS", "DAEDALUS", "FLEET_DIRECTORY.md")
    desks, section = [], None
    try:
        for ln in open(fd, encoding="utf-8"):
            if ln.startswith("## "):
                section = ln
            m = re.match(r"^\| ([A-Z]+) \|", ln)
            if m and section and ("ACTIVE" in section or "TIER-2" in section) and m.group(1) != "Agent":
                desks.append(m.group(1))
    except OSError:
        return None
    return desks


def _resolve(home, tok, charter):
    """Resolve a file token: as written relative to home, else by basename anywhere shallow in home."""
    cand = os.path.normpath(os.path.join(home, tok.lstrip("./")))
    if not os.path.isfile(cand):
        cand = None
        for dp, dn, fn in os.walk(home):
            dn[:] = [d for d in dn if d not in ("archive", "_archive", "processed", "inbox", "outbox")]
            if os.path.basename(tok) in fn:
                cand = os.path.join(dp, os.path.basename(tok)); break
    return cand if cand and cand != charter else None


def boot_reads(name):
    """(files, perimeter_note) — the boot-mandated whole-read set found in the charter."""
    home = desk_home(name)
    charter = os.path.join(home, "CLAUDE.md")
    if not os.path.isfile(charter):
        return None, f"no charter at {os.path.relpath(charter, ROOT)}"
    lines = open(charter, encoding="utf-8", errors="replace").read().split("\n")
    # locate the boot/spawn section(s): from a matching heading to the next heading of <= its level
    starts = [i for i, l in enumerate(lines) if SECTION_RE.match(l)]
    spans = []
    for s in starts:
        lvl = len(lines[s]) - len(lines[s].lstrip("#"))
        e = next((j for j in range(s + 1, len(lines)) if HEADING_RE.match(lines[j])
                  and (len(lines[j]) - len(lines[j].lstrip("#"))) <= lvl), len(lines))
        spans.append((s, e))
    found = {}
    scoped_overcap = {}
    scanned = 0
    skipped_on_demand = 0
    skipped_scoped = 0
    inherited_n = 0
    for s, e in spans:
        boot_lvl = len(lines[s]) - len(lines[s].lstrip("#"))
        in_nonboot_sub = False
        list_context = None
        list_indent = None
        initial_blanks = 0
        for i in range(s, e):
            l = lines[i]
            if HEADING_RE.match(l) or l.startswith("####"):
                lvl = len(l) - len(l.lstrip("#"))
                in_nonboot_sub = lvl > boot_lvl and bool(NON_BOOT_SUBHEAD_RE.search(l))
            if in_nonboot_sub:
                list_context = None
                continue
            low = l.lower()
            reads = [m.start() for m in READ_VERB_RE.finditer(low)]
            inherited = False
            parent_context = ""
            # L530: inherit an explicit list introducer, not an arbitrary preceding
            # command. Preserve its entire context (including BEFORE the read verb)
            # so 'on demand' and 'read only headers' never become whole reads.
            if (reads and low.rstrip().endswith(":") and not FILE_TOKEN_RE.search(l)
                    and not WRITE_VERB_RE.search(low) and not HEADING_RE.match(l)):
                list_context, list_indent, initial_blanks = low, None, 0
                continue
            if list_context is not None:
                if not low.strip() and list_indent is None and initial_blanks == 0:
                    initial_blanks += 1
                    continue
                indent = len(l) - len(l.lstrip())
                if (not reads and STEP_RE.match(l) and FILE_TOKEN_RE.search(l)
                        and not WRITE_VERB_RE.search(low)
                        and (list_indent is None or indent == list_indent)):
                    list_indent = indent
                    parent_context = list_context
                    reads, inherited = [0], True
                else:
                    # A heading, blank after a member, prose, indentation change or
                    # independent read/write command terminates this enumeration.
                    list_context = None
            if not reads:
                continue
            scanned += 1
            if inherited:
                inherited_n += 1
            chain_end = None   # end of the last token this line's read verb already governs
            for m in FILE_TOKEN_RE.finditer(l):
                tok = m.group(1)
                if tok.startswith(("http", "$")):
                    continue
                # The token must be the OBJECT of a read verb: a `read` within OBJECT_WINDOW chars
                # BEFORE it, with no write verb in between. Second live run: a write-back step
                # ("update STATUS.md; log to PATTERNS.tsv … readable directory") captured five files
                # because "read" was a SUBSTRING of "readable" and the verb-object link was never tested.
                before = low[:m.start()]
                rp = max((r for r in reads if r < m.start()), default=None)
                # ENUMERATION CHAIN (2026-10-22, FLG report): the window is measured from the read
                # verb OR from the previous token that verb already governs on this line, so a long
                # read list ("Read root `CLAUDE.md` · `AGENTS.md` · `USER.md` (…) → … → `TRIGGERS.tsv`")
                # does not silently drop its tail once the verb is >160 chars back. The write-verb
                # test below still runs from the verb, so a write clause breaks the chain.
                # The chain continues only inside one sentence: a sentence end between the governed
                # token and this one ("…at boot — not at closeout.** An overdue … Grade against `X`")
                # breaks it (CREED fleet-diff catch, 2026-10-22).
                if chain_end is not None and SENTENCE_END_RE.search(l[chain_end:m.start()]):
                    chain_end = None
                anchor = max(rp, chain_end) if (rp is not None and chain_end is not None) else rp
                # LEADING-VERB STEP: a numbered/bulleted step whose first verb is the read verb
                # ("1. **Read** … → `TRIGGERS.tsv`") governs its whole first sentence, however long.
                step_m = STEP_RE.match(l)
                leading = (step_m is not None and rp is not None and rp == reads[0]
                           and rp - step_m.end() <= 6
                           and not SENTENCE_END_RE.search(l[rp:m.start()]))
                if rp is None or (not inherited and not leading and m.start() - anchor > OBJECT_WINDOW):
                    continue
                if WRITE_VERB_RE.search(before[rp:]):
                    continue
                chain_end = m.end()
                # An ON-DEMAND / grep marker between the read verb and the token means this token is
                # not a whole read ("read FLEET_MAP.tsv per-agent on demand: grep …"). Judged per
                # TOKEN, not per line — a line-level skip (third live run) dropped FLEET_DIRECTORY.md
                # because the SAME line also said "grep" about a different file. The list is a
                # heuristic; it is printed in the perimeter note so a reader can judge it.
                after = low[m.end():m.end() + QUALIFIER_TAIL]
                context = parent_context + " " + before[rp:]
                if any(k in context or k in after for k in ON_DEMAND_MARKERS):
                    skipped_on_demand += 1
                    continue
                after_s = LOCATIVE_TOP_RE.sub(" ", after)
                context_s = LOCATIVE_TOP_RE.sub(" ", context)
                if (any(k in context_s or k in after_s for k in SCOPE_MARKERS)
                        or SCOPE_ORDINAL_RE.search(context) or SCOPE_ORDINAL_RE.search(after)):
                    skipped_scoped += 1
                    # READ_CAP rule 8 (WALTER): a scoped read of an over-cap file is a PARTIAL fix —
                    # the read is honest, the file is not lean. Keep it visible, never counted.
                    sc = _resolve(home, tok, charter)
                    if sc and os.path.getsize(sc) >= CAP_BYTES:
                        scoped_overcap[sc] = f"boot-step line {i+1}"
                    continue
                cand = _resolve(home, tok, charter)
                if cand:
                    found[cand] = f"boot-step line {i+1}"
    status = os.path.join(home, "STATUS.md")
    if os.path.isfile(status):
        found.setdefault(status, "STATUS.md — universal boot read (root canon)")
    note = (f"perimeter: {len(spans)} boot section(s) in CLAUDE.md, {scanned} 'read' line(s) scanned "
            f"({skipped_on_demand} on-demand/grep + {skipped_scoped} SCOPED-read token(s) excluded by marker; {inherited_n} list item(s) inherited the parent line's read verb, L530), {len(found)} whole-read file(s) found; "
            f"boot.py-internal reads and prose outside the boot section NOT seen (heuristic — READS.tsv replaces it)")
    if not spans:
        note = "perimeter: NO boot/spawn section heading found in CLAUDE.md — only STATUS.md assumed; " + note
    boot_reads.scoped_overcap = {k: v for k, v in scoped_overcap.items() if k not in found}
    return found, note


# ── R7-stage-2: the CONSUMER half of the DECLARATION (DOCKET L209, DAEDALUS 2026-09-12) ──────
# `PROME/registry/READS.tsv` is the desk-authored boot-read manifest (born 2026-08-31, PROME).
# Where a desk has ATTESTED its manifest, that declaration REPLACES the charter heuristic above.
# WHY (measured 2026-09-12, not inferred from one desk): the heuristic scans `CLAUDE.md` boot
# sections, and 29 of 37 active+tier-2 desks delegate their boot protocol to a file it never opens
# (`BOOT.md`, `scripts/boot.py`, `MAINTENANCE.md`, `design/BOOT_PROTOCOL.md`). PROME's own verdict
# read "✅ 1 boot-mandated read" against a 29-row declared perimeter — a clean scan against the
# wrong reference (`finding_instrument_reports_clean_against_the_wrong_reference`).
# ⛔ THE MANIFEST'S OWN RULES, ENFORCED HERE — its header owns the text, this file never restates it:
#   · `whole`/`programmatic` are CAP-BEARING. `scoped`/`grep`/`summary` are declared-and-VISIBLE but
#     NEVER counted. Collapsing the two axes re-creates the false breach `mode` exists to prevent.
#   · An ATTESTATION row is valid ONLY where declared_by == reader. PROME cannot attest for a desk.
#   · An UNATTESTED desk is UNKNOWN, never clean.
# Sentinel distinguishing UNAVAILABLE manifest evidence from a desk ABSENT from a good manifest.
# They are different states with different verdicts (rc 2 vs the heuristic) and one object cannot
# carry both — CODEX finding 2.
UNAVAILABLE = object()

# ── PROBLEM SEVERITY SPLIT (2026-09-14, DOCKET L354 + L355) ──────────────────────────────────
# `problems` was a FLAT list of strings and `rc = 1 if (n_over_budget or problems)`, so THREE
# heterogeneous classes shared one bucket and one severity. Two opposite-direction failures came
# out of that single collapse:
#   · L354 (false RED): the executable-declared-cap-bearing line is ADVISORY BY ITS OWN TEXT —
#     "Not reclassified here — the declaration is the reader's." A check that explicitly declines
#     to adjudicate drove rc 1, so a legitimate `programmatic` declaration could never be green.
#   · L355 (false GREEN one surface downstream): validate_all's D1 leg received rc 1 plus a
#     `0/37 over BUDGET` summary, could not tell a MANIFEST DEFECT from a SIZE BACKLOG, read the
#     zero counts and returned PASS — dropping the defect.
# ⛔ The forbidden fix is making every rc 1 blocking: that erases the intentional advisory
# treatment of the over-budget desks and converts a size backlog into a boot blocker.
# The fix is to give the reason a CHANNEL. A three-state rc carrying a one-bit reason is the
# defect; `problems` rows are now typed, rc is computed from DEFECTS only, and the counts travel
# to callers on an explicit machine-readable line instead of being re-derived from prose.
P_DEFECT = "DEFECT"        # the DECLARATION is broken — owner fixes the row or the file. Drives rc.
P_ADVISORY = "ADVISORY"    # a reading this tool will not adjudicate. Prints, counts, NEVER drives rc.

READS_TSV = os.path.join(ROOT, "PROME", "registry", "READS.tsv")
CAP_BEARING_MODES = ("whole", "programmatic")
# DOCKET L538 (DAEDALUS 2026-10-02): a declared read that lives in ANOTHER repo is declared for
# visibility and never byte-graded here — the same roots `PROME/tools/reads_check.py` exempts
# (keep the two tuples equal). Before this, a concrete `RESEARCH-INTAKE/...` row graded "DOES NOT
# EXIST on disk" (rc 1) and a glob there would have been an empty CLASS row — both wrong, both
# toward a false defect on a correct declaration (WALTER 9/28).
EXTERNAL_ROOTS = ("RESEARCH-INTAKE/",)
VISIBLE_MODES = ("scoped", "grep", "summary")


# ── AN EMPTY CAP-BEARING CLASS ROW: DRAINED OR TYPO'D? (ruled 2026-09-24, DAEDALUS lead, replacing
# the flat-DEFECT constant shipped the same day) ──────────────────────────────────────────────
# Flat DEFECT fired on every legitimately drained CONDITIONAL class — WALTER's `outbox/REQ-*.md`
# (its own row says "Conditional") turned WALTER red, and DAEDALUS/BROCK would go red on every
# inbox drain: a permanent false red. Flat ADVISORY would let a TYPO'D glob read quiet forever.
# The discriminator is HISTORY: a glob that has EVER matched a committed file is a real class that
# is empty today (ADVISORY, rc unchanged); a glob that has NEVER matched anything is a probable typo
# (DEFECT, fail closed — PAT-155). History UNAVAILABLE (not a repo, git missing, timeout) cannot
# prove "drained", so it fails closed to DEFECT too.
# `--diff-filter=AR`, not `A` alone: a file `git mv`'d INTO the class path matched it as surely as
# one created there. `:(glob)` magic so `*` stops at `/` exactly as glob.glob does.
_HIST_CACHE = {}


def class_history(pattern, root):
    """Distinct committed paths that EVER matched `pattern` (repo-relative to `root`), or None when
    history is unavailable. Read-only git; never raises."""
    key = (root, pattern)
    if key not in _HIST_CACHE:
        import subprocess
        try:
            r = subprocess.run(["git", "-C", root, "log", "--format=", "--diff-filter=AR",
                                "--name-only", "--", f":(glob){pattern}"],
                               capture_output=True, text=True, timeout=60)
            _HIST_CACHE[key] = (len({l for l in r.stdout.splitlines() if l.strip()})
                                if r.returncode == 0 else None)
        except (OSError, subprocess.SubprocessError):
            _HIST_CACHE[key] = None
    return _HIST_CACHE[key]


def _class_members(pth, base_root):
    """Rule-16 CLASS-row expansion: every FILE the glob matches, repo-root-relative to `base_root`,
    normalised and sorted. ONE helper shared by declared_reads (the reader's perimeter) and
    foreign_reads (the owner's notice, L530) so the two can never expand one glob two ways."""
    return sorted(os.path.normpath(f) for f in glob.glob(os.path.join(base_root, pth), recursive=True)
                  if os.path.isfile(f))


def load_reads(path=None):
    """(rows, error). Parse failure => an error string, NEVER an empty row list: READS.tsv lives in
    PROME/ and PROME edits it, so a half-written file must surface as rc 2, not as 'no rows'."""
    p = path or READS_TSV
    rel = os.path.relpath(p, ROOT)
    if not os.path.isfile(p):
        return None, f"no manifest at {rel}"
    try:
        with open(p, encoding="utf-8") as stream:
            lines = [l.rstrip("\n") for l in stream
                     if not l.startswith("#") and l.strip()]
    except OSError as e:
        return None, f"{rel} unreadable ({e.__class__.__name__})"
    if not lines:
        return None, f"{rel} has no rows"
    hdr = lines[0].split("\t")
    missing = [c for c in ("row_kind", "reader", "path", "mode", "declared_by") if c not in hdr]
    if missing:
        return None, f"{rel} header missing column(s): {', '.join(missing)}"
    rows = []
    for n, ln in enumerate(lines[1:], 2):
        cells = ln.split("\t")
        if len(cells) < 5:
            return None, (f"{rel} row {n}: {len(cells)} cell(s), header has {len(hdr)} — refusing to "
                          f"grade a partially-written manifest")
        rows.append(dict(zip(hdr, cells)))
    return rows, None


def signal_companion_members(row, mine, members, base_root):
    """L889: apply an explicit, validated MEMBER EXCEPTION to one CLASS row.

    Notes alone never authorize substitution. The existing WALTER validator owns
    identity, approval, dates and budget. Independent whole-source declarations
    and other CLASS rows remain cap-bearing. Invalid exceptions retain originals.
    Production acceptance: REGINALD's selected BOARD class + declared SIG-W-20260619-008
    companion; removing the exception or changing any bound bytes restores the source.
    """
    notes = row.get("notes") or ""
    if "MEMBER EXCEPTION" not in notes:
        return members, [], []
    visible, problems = [], []
    try:
        spec = importlib.util.spec_from_file_location(
            "signal_companion_validation", os.path.join(
                ROOT, "AGENTS/WALTER/tools/signal_read_check.py"))
        validator = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(validator)
        ids = set(re.findall(r"\bSIG-W-\d{8}-\d{3}\b", notes))
        accepted = set()
        for signal_id in sorted(ids):
            record, _body = validator.validate(
                signal_id, repo=Path(base_root), byte_budget=BUDGET_BYTES)
            companion = record["companion"]
            if companion not in notes or not any(
                    r.get("row_kind") == "READ" and r.get("path") == companion
                    and r.get("mode") == "whole"
                    and r.get("source_boot_step") == row.get("source_boot_step")
                    for r in mine):
                raise ValueError(f"{signal_id}: exact whole companion declaration at the same step missing")
            source = os.path.normpath(os.path.join(base_root, record["source"]))
            if source not in members:
                raise ValueError(f"{signal_id}: registered source is not a member of this CLASS row")
            accepted.add(source)
            visible.append((record["source"],
                            f"whole via validated reading copy `{companion}`; source not loaded by this CLASS row",
                            row.get("source_boot_step") or "READS.tsv"))
        if not accepted:
            raise ValueError("MEMBER EXCEPTION has no exact registered signal ID")
        return [m for m in members if m not in accepted], visible, []
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ImportError) as exc:
        problems.append((P_DEFECT, f"CLASS row `{row.get('path')}` MEMBER EXCEPTION invalid: {exc}; "
                         "original members retained; owner re-validates the reading copy"))
        return members, [], problems


EXCLUDED_MEMBER_RE = re.compile(r"MEMBER EXCLUDED (\d{4}-\d{2}-\d{2}) \[([^\]\s]+)\]")


def excluded_members(row, members, base_root, all_members=None):
    """WQ-850 A (Will 2026-12-05): a reader's explicit MEMBER EXCLUDED declaration on its own CLASS row.

    A cap-bearing CLASS row is measured per member because the tool cannot know which members the
    reader's rule selects. Where the reader attests that one named member can no longer be selected,
    the row may carry `MEMBER EXCLUDED YYYY-MM-DD [repo-relative path]` and that member leaves THIS
    row's measurement. It stays printed on every run, with its size. Fail closed: every occurrence
    of the token must parse with a real date and a normalised repo-relative path; the path must be
    a current member of this row; the member must grade over the budget (an exclusion is never a
    way to silence a rotation notice) and under the physical cap (a file one read would truncate
    needs a real remedy, not a declaration), by the same boundaries grade() uses; a desk charter is
    graded at its own ceiling and cannot be excluded. Any failure retains every member this row
    was measuring and is a manifest DEFECT. Another row that declares the same file still measures
    it. Not covered: the owner-directed notice (rule 15) still lists a file its reader excluded.
    """
    notes = row.get("notes") or ""
    if "MEMBER EXCLUDED" not in notes:
        return members, [], []
    try:
        entries = EXCLUDED_MEMBER_RE.findall(notes)
        if not entries or len(entries) != notes.count("MEMBER EXCLUDED"):
            raise ValueError("every `MEMBER EXCLUDED` must read `MEMBER EXCLUDED YYYY-MM-DD "
                             f"[repo-relative path]`; {notes.count('MEMBER EXCLUDED')} occurrence(s), "
                             f"{len(entries)} well-formed")
        accepted, visible = set(), []
        for day, rel in entries:                    # every occurrence is checked BEFORE duplicates fold
            try:
                datetime.date.fromisoformat(day)
            except ValueError:
                raise ValueError(f"`{day}` is not a calendar date")
            if os.path.isabs(rel) or rel != os.path.normpath(rel).replace(os.sep, "/"):
                raise ValueError(f"`{rel}` is not a normalised repo-relative path")
        for day, rel in dict((rel, (day, rel)) for day, rel in entries).values():
            full = os.path.normpath(os.path.join(base_root, rel))
            if full not in members:
                if all_members is not None and full in all_members:
                    raise ValueError(f"`{rel}` is already handled by a MEMBER EXCEPTION on this row; "
                                     "keep one of the two declarations")
                raise ValueError(f"`{rel}` is not a current member of this CLASS row")
            if re.fullmatch(r"AGENTS/[^/]+/CLAUDE\.md", rel):
                raise ValueError(f"`{rel}` is a desk charter, graded at its own ceiling; it cannot be excluded")
            size = os.path.getsize(full)
            if size < BUDGET_BYTES:
                raise ValueError(f"`{rel}` is {size:,} B, under the {BUDGET_BYTES:,} B budget; "
                                 "the exclusion is not needed and must be removed")
            if size >= CAP_BYTES:
                raise ValueError(f"`{rel}` is {size:,} B, at or over the {CAP_BYTES:,} B cap; a declaration "
                                 "cannot cover a file that one read would truncate")
            accepted.add(full)
            visible.append((rel,
                            f"EXCLUDED from the measurement of CLASS row `{row.get('path')}` by its reader's "
                            f"declaration of {day} (that row's rule no longer selects it); "
                            f"{size / BUDGET_BYTES:.0%} of budget, under the cap; any other row that "
                            "declares this file still measures it",
                            row.get("source_boot_step") or "READS.tsv"))
        return [m for m in members if m not in accepted], visible, []
    except (OSError, ValueError) as exc:
        return members, [], [(P_DEFECT, f"CLASS row `{row.get('path')}` MEMBER EXCLUDED invalid: {exc}; "
                              "every member this row was measuring is retained; the reader corrects or "
                              "removes the entry")]


def declared_reads(name, path=None, root=None):
    """(cap_bearing, visible, problems, attested, note) from the manifest.
    THREE return states, and a caller MUST distinguish them (cold read F1, 2026-09-12 — this
    line still described the merged two-state contract after the split, and it is the sentence a
    future caller reads before writing `if cap_bearing is None: fall back`):
      UNAVAILABLE  the manifest exists but cannot be READ -> rc 2, NEVER a heuristic fallback
      None         this desk is simply ABSENT from a well-formed manifest -> use the heuristic
      a dict       the desk is declared; grade it.
    `path`/`root` exist so --selftest can drive FROZEN tempdir fixtures rather than live surfaces
    (a regression test pinned to a live doc certifies nothing past the next edit — PROME 2026-09-09)."""
    rows, err = load_reads(path)
    base_root = root or ROOT
    class_rows = []        # (glob, mode, src, [members], history|None) — cap-bearing CLASS rows (rule 16)
    declared_reads.class_rows = class_rows      # reset on EVERY call — never a prior desk's state
    # ⛔ A1 (CODEX finding 2, 2026-09-12): a MALFORMED manifest and a desk merely ABSENT from a
    # well-formed one returned the SAME absence-shaped tuple, and check_agent read both as
    # "undeclared" and fell back to the charter heuristic — so UNAVAILABLE evidence was reported as
    # ABSENT evidence, and absent evidence has a defined benign path. That is L294's own invariant,
    # violated in the tool I shipped the sweep from, and it broke my own written condition C10.
    # The two states are now distinguishable by the caller: UNAVAILABLE returns the sentinel.
    if rows is None:
        return UNAVAILABLE, None, None, None, err
    mine = [r for r in rows if r.get("reader") == name]
    if not mine:
        return None, None, None, None, f"desk {name} has NO rows in the manifest"
    # A3 (CODEX, 2026-09-12): an ATTESTATION row is only an attestation if it is WELL-FORMED.
    # The mode leg was never checked, so a row with a bogus mode still printed "ATTESTED by the
    # desk itself" and cleared the desk.
    attested = any(r.get("row_kind") == "ATTESTATION" and r.get("declared_by") == name
                   and (r.get("mode") or "").strip() == "manifest-complete" for r in mine)
    cap_bearing, visible, problems = {}, [], []
    for r in mine:
        if (r.get("row_kind") == "ATTESTATION" and r.get("declared_by") == name
                and (r.get("mode") or "").strip() != "manifest-complete"):
            # F3: without this the desk got rc 2 "you must attest" while its attestation row
            # EXISTED and was one cell wrong — sending the owner to file a duplicate instead of
            # fixing a typo. A READ row with a bad mode already gets a precise line; an
            # ATTESTATION row did not.
            problems.append((P_DEFECT,
                f"ATTESTATION row carries mode `{(r.get('mode') or '').strip() or '(blank)'}` — "
                f"an attestation must be `manifest-complete`, so this row does NOT attest and the "
                f"desk reads UNATTESTED. Fix the one cell; do not file a second attestation."))
        if r.get("row_kind") == "ATTESTATION" and r.get("declared_by") != name:
            problems.append((P_DEFECT, f"ATTESTATION signed by `{r.get('declared_by') or '(blank)'}`, not by "
                            f"{name} — INVALID (manifest ⛔ who-may-attest: reading someone else's "
                            f"charter is INFERENCE, not attestation)"))
    for r in mine:
        if r.get("row_kind") != "READ":
            continue                                    # ATTESTATION / BASIS rows are not reads
        mode = (r.get("mode") or "").strip()
        pth = (r.get("path") or "").strip()
        src = (r.get("source_boot_step") or "READS.tsv").strip()
        if not pth or mode.startswith("RETIRED"):
            continue
        if mode not in CAP_BEARING_MODES and mode not in VISIBLE_MODES:
            problems.append((P_DEFECT, f"`{pth}` ({src}) carries mode `{mode}` — not in the manifest's "
                            f"own mode vocabulary"))
            continue
        if pth.startswith(EXTERNAL_ROOTS):              # L538: a valid external declaration is visible, not graded
            if ".." in pth.split("/"):
                problems.append((P_DEFECT, f"`{pth}` ({src}) contains parent traversal — cannot certify "
                                "the external-root exemption; declare the path without `..`"))
                continue
            visible.append((pth, mode + " · EXTERNAL repo, declared for visibility, not byte-graded", src))
            continue
        if "*" in pth or "?" in pth:                    # a CLASS row: a glob, never one file
            # ── RULE 16 CLASS-ROW RULING (DAEDALUS 2026-09-24, PROME packet `AGENTS/DAEDALUS/inbox/
            # 2026-09-24_from-PROME_NEXUS-perimeter-undeclared-five-briefs-over-cap-read-cap-lane.md`) ──
            # Until today EVERY class row printed "not cap-bearing, not counted", whatever its mode —
            # so a `whole` glob (a session reading every member whole) was invisible to the cap, and
            # a class of five briefs at 133–253% of budget could be declared and still read clean.
            # A `whole`/`programmatic` class row IS cap-bearing PER MEMBER: expand it (repo-root-
            # relative) and measure each file exactly like a single-file row. `scoped`/`grep`/
            # `summary` class rows stay declared-and-visible, never counted (unchanged).
            if mode in CAP_BEARING_MODES:
                members = _class_members(pth, base_root)
                if not members:
                    # Discriminated by HISTORY (see class_history): drained => ADVISORY, never
                    # matched or history unavailable => DEFECT (fail closed, PAT-155).
                    hist = class_history(pth, base_root)
                    if hist:
                        problems.append((P_ADVISORY,
                            f"CLASS row `{pth}` ({src}) declared `{mode}` matched 0 files today ({hist} "
                            f"files matched historically) — correctly quiet, not counted"))
                    elif hist == 0:
                        problems.append((P_DEFECT,
                            f"CLASS row `{pth}` ({src}) declared `{mode}` matched 0 files and has NEVER "
                            f"matched a committed file in git history — probable typo; cannot certify "
                            f"this row"))
                    else:
                        problems.append((P_DEFECT,
                            f"CLASS row `{pth}` ({src}) declared `{mode}` matched 0 files and git history "
                            f"is UNAVAILABLE — cannot prove it drained; cannot certify this row"))
                    class_rows.append((pth, mode, src, [], hist))
                    continue
                effective, replacements, defects = (signal_companion_members(r, mine, members, base_root)
                                                     if attested else (members, [], []))
                visible.extend(replacements)
                problems.extend(defects)
                if attested:
                    effective, excluded, defects = excluded_members(r, effective, base_root, members)
                    visible.extend(excluded)
                    problems.extend(defects)
                for f in effective:
                    cap_bearing.setdefault(f, (mode, src, pth))   # a single-file row for the same
                class_rows.append((pth, mode, src, members, None))  # path wins (it overwrites below)
                continue
            visible.append((pth, mode + " · CLASS row, not a single file", src))
            continue
        full = os.path.join(base_root, pth)
        if not os.path.exists(full):
            # The condition the heuristic STRUCTURALLY cannot produce: a scan finds only what
            # exists, so a manifest pointing at a deleted file reads as silence.
            problems.append((P_DEFECT, f"declared {mode} read `{pth}` ({src}) DOES NOT EXIST on disk"))
            continue
        if mode in CAP_BEARING_MODES and os.path.isfile(full):
            cap_bearing[full] = (mode, src, None)
        else:
            visible.append((pth, mode + (" · directory" if os.path.isdir(full) else ""), src))
    # ── AN EXECUTABLE DECLARED CAP-BEARING (added 2026-09-12, on the FIRST new desk to declare) ──
    # The manifest's hardest distinction is `programmatic` vs `summary`, and its failure direction
    # MANUFACTURES a breach. BROCK — the first desk to file after the consumer half shipped — declared
    # three INVOKED TOOLS (`ledger_staleness.py`, `dashboard.py`, `corrections_boot_check.py`) as
    # `programmatic`, which is cap-bearing, producing a 🔴 OVER THE CAP on a desk that is fine. The
    # manifest's own rule settles it: "a programmatic read COUNTS if its CONTENTS ENTER SESSION
    # CONTEXT; if the tool only computes a bounded output, register `summary`." BROCK RUNS those
    # tools; it does not read their source.
    # ⚠️ MY FIRST CUT OF THIS CHECK WAS WRONG AND THE REGRESSION RUN CAUGHT IT. I keyed on CROSS-READER
    # disagreement — "this path is cap-bearing here and `summary` for another reader" — and it fired on
    # PROME/STATUS.md, which PROME reads WHOLE and WALTER reads SCOPED. Both correct: READS.tsv ruling 1
    # says in terms that ONE PATH MAY APPEAR UNDER SEVERAL READERS and that this is CORRECT, never a
    # duplicate. Different readers legitimately do different operations on one file, and my check could
    # not tell "same operation, two verdicts" from "two operations". The real signal is narrower and is
    # about the FILE, not the disagreement: nobody reads an EXECUTABLE's SOURCE into context at boot —
    # they run it. Cross-reader agreement is corroborating evidence, printed when present, never the test.
    # ⛔ THE TOOL DOES NOT RECLASSIFY. The declaration belongs to the reader; silently correcting it
    # would defeat the point of a declared perimeter. It reports; the owner fixes.
    others = {}
    for r in rows:
        if r.get("row_kind") == "READ" and r.get("reader") != name:
            others.setdefault((r.get("path") or "").strip(), set()).add((r.get("mode") or "").strip())
    for full, (mode, src, _cls) in list(cap_bearing.items()):
        rel = os.path.relpath(full, base_root)
        if not rel.endswith((".py", ".sh")):
            continue
        soft = sorted(m for m in others.get(rel, set()) if m in VISIBLE_MODES)
        corrob = (f" Another reader declares this same path `{'/'.join(soft)}` (NOT cap-bearing)."
                  if soft else "")
        # ⚠️ ADVISORY, NOT A DEFECT (severity split 2026-09-14, DOCKET L354). The sentence this
        # message ENDS with — "Not reclassified here — the declaration is the reader's" — is a
        # refusal to adjudicate, and a refusal to adjudicate cannot be a blocking verdict. Before
        # the split this line drove rc 1, so a desk whose `programmatic` declaration was CORRECT
        # had no reachable green state. It still prints, still counts, still travels on the
        # machine-readable line; it just does not decide.
        problems.append((P_ADVISORY,
            f"`{rel}` ({src}) is an EXECUTABLE declared `{mode}`, which is CAP-BEARING — so its SOURCE "
            f"is being measured against the read budget. A tool you INVOKE emits a bounded output and "
            f"is `summary`; `programmatic` is for a file whose CONTENTS ENTER CONTEXT (the manifest's "
            f"own ruling 3).{corrob} ⛔ Not reclassified here — the declaration is the reader's."))

    note = (f"perimeter: DECLARED in {os.path.relpath(READS_TSV, ROOT)} — {len(cap_bearing)} "
            f"cap-bearing (whole/programmatic) measured, {len(visible)} declared-not-counted "
            f"(scoped/grep/summary), {len(mine)} manifest row(s) for this desk; "
            + (f"{sum(1 for v in cap_bearing.values() if v[2])} of the measured are MEMBERS of "
               f"{len(class_rows)} cap-bearing CLASS row(s), each measured per member (rule 16); "
               if class_rows else "")
            + ("ATTESTED by the desk itself" if attested else
               "⛔ NOT ATTESTED by this desk — the perimeter is PARTIAL"))
    return cap_bearing, visible, problems, attested, note


# ── OWNER-DIRECTED NOTICE (DOCKET L530 open leg, DAEDALUS 2026-10-08 — READ_CAP rule 15) ──────────
# Rule 15 counts a cross-agent whole read in the READER's perimeter and promises the OWNER a notice.
# Until this, the notice existed only in prose: the breach printed in the READER's run (and turned
# the READER red), while the owner — the only desk that can rotate the bytes (rule 4) — ran its own
# check and never saw the file. Measured 2026-10-08: `--agent WALTER` showed AGENTS/HANS/registry/
# THRESHOLDS.tsv at 103% of budget (WALTER:6b); `--agent HANS` never named it.
# ⛔ NOT CAP-BEARING HERE: the notice never enters the owner's totals and never moves its rc by
# default — moving the verdict onto the owner is a CANON question (`--owner-notice-blocking`, opt-in,
# unadopted). Owner = the desk whose home contains the path; READS.tsv has no `owner` column today,
# and if one is ever populated a disagreement with the path is REPORTED, never silently resolved.
def foreign_reads(name, path=None, root=None):
    """(entries, findings) or (UNAVAILABLE, err).
    entries:  {abs_path: {"readers": [reader:step (mode), ...], "missing": bool}} — every file under
              `name`'s home that ANOTHER reader's cap-bearing READ row loads (CLASS rows expanded per
              member with the SAME helper as declared_reads).
    findings: [str] — OWNER/PATH disagreements (A5); never attributed either way."""
    rows, err = load_reads(path)
    if rows is None:
        return UNAVAILABLE, err
    base_root = root or ROOT
    home = os.path.normpath(desk_home(name))
    home_rel = os.path.relpath(home, ROOT).replace(os.sep, "/").rstrip("/") + "/"
    sub_rel = home_rel + "sub_agents/"          # sub-agent desks own their own subtree (A5)

    def under_home(rel):
        # W1 (independent read 2026-10-08): a `sub_agents/<S>/` subtree leaves the parent ONLY when S
        # is a chartered desk (CLAUDE.md present, desk_home's own test). A charterless S (MARCO has
        # four) resolves nowhere, so excluding it here hid a foreign read from EVERY run and printed a
        # false clean line. A file sitting directly in `sub_agents/` likewise stays with the parent.
        rel = rel.replace(os.sep, "/")
        if not rel.startswith(home_rel):
            return False
        if rel.startswith(sub_rel):
            parts = rel[len(sub_rel):].split("/", 1)
            if len(parts) == 2 and os.path.isfile(os.path.join(base_root, sub_rel, parts[0], "CLAUDE.md")):
                return False
        return True

    entries, findings = {}, []
    for r in rows:
        if r.get("row_kind") != "READ" or (r.get("reader") or "").strip() == name:
            continue
        mode = (r.get("mode") or "").strip()
        pth = (r.get("path") or "").strip()
        if not pth or mode not in CAP_BEARING_MODES or pth.startswith(EXTERNAL_ROOTS):
            continue                                # RETIRED / visible / bad-mode rows: the reader's run owns them
        rdr, step = (r.get("reader") or "?").strip(), (r.get("source_boot_step") or "?").strip()
        who = (step if step.startswith(rdr + ":") else f"{rdr}:{step}") \
              + ("" if mode == "whole" else f" ({mode})")
        if "*" in pth or "?" in pth:
            targets = [(m, False) for m in _class_members(pth, base_root)]
        else:
            full = os.path.normpath(os.path.join(base_root, pth))
            # W2 (independent read 2026-10-08): "missing" = does not exist (declared_reads' test). A
            # directory exists, is not cap-bearing, and is the reader's run's to show — never "DOES
            # NOT EXIST" here.
            if os.path.isdir(full):
                continue
            targets = [(full, not os.path.exists(full))]
        oc = (r.get("owner") or "").strip()
        for full, missing in targets:
            rel = os.path.relpath(full, base_root)
            mine = under_home(rel)
            if oc and (oc == name) != mine:
                findings.append(f"OWNER/PATH DISAGREE: `{rel}` ({who}) — owner column `{oc}`, path "
                                f"{'IS' if mine else 'is NOT'} under {home_rel} — not attributed; the "
                                f"reader fixes the row")
                continue
            if not mine:
                continue
            e = entries.setdefault(full, {"readers": [], "missing": missing})
            if who not in e["readers"]:
                e["readers"].append(who)
    return entries, findings


# ── GENERATED-FILE DETECTOR (added 2026-09-12, RED's report, and it is a REMEDY-ROUTING question) ──
# PAT-161's remedy — rotate, or collapse pointers into one index — is WRONG for a GENERATED file, and
# wrong in the worst way: rotation is MEANINGLESS (the next generator run restores every byte, because
# a projection has no history to move) and rewording is IMPOSSIBLE (the generator copies its source
# verbatim, so the file's own author cannot reword it). RED: "it tells the owner to rotate, the owner
# complies because the instrument said so, nothing changes — and worse, the instrument then reads as
# having been followed." `finding_record_of_an_action_is_not_the_action`, manufactured by the advice.
# ⚠️ A GENERATED FILE'S SIZE IS NOT A PROPERTY OF ITSELF. It is a function of someone else's writing
# habits on a different surface, so a read-cap flag on a projection is really a flag on its SOURCE and
# routes to the SOURCE's owner. The only remedies are upstream: narrow the projected column set, or
# type the source column so narrative cannot enter it.
# ⛔ RED suggested keying on a line-0 `# GENERATED` banner. MEASURED BEFORE BUILDING, and the cheap
# version is already wrong: `AGENTS/DAEDALUS/FLEET_DIRECTORY.md` is generated and its LINE 1 carries no
# marker (the banner is on line 3), and `BOARD/INDEX.md` hides its in an HTML comment. Keying on line 0
# would MISS them — `finding_scan_keyed_on_naming_reads_local_form_as_absence`, in a detector built to
# answer a report about exactly that class. So: first FIVE lines, and the marker alone is not enough —
# prose says "generated" constantly — it must sit beside an edit prohibition or a regenerate command.
# Measured on the tree at build time: 13 files of 12,994 match, and the handful of false positives are
# packets DESCRIBING a generated file, which are never boot whole-reads. The message is phrased
# conditionally ("announces itself as") so a false positive is self-correcting: the reader can see the
# banner or its absence.
_GEN_MARK = re.compile(r"\bAUTO-?GENERATED\b|\bGENERATED\b", re.I)
_GEN_PROHIB = re.compile(r"do not (?:hand-)?edit|never hand-edit|regenerate\b|rendered from", re.I)


def generated_banner(path):
    """The banner line if this file announces itself GENERATED, else None. Read-only, never raises."""
    for ln in _head_lines(path):
        if _GEN_MARK.search(ln) and _GEN_PROHIB.search(ln):
            return ln.strip()[:150]
    return None


def _head_lines(path, n=5):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            return [next(fh, "") for _ in range(n)]
    except OSError:
        return []


# ── WHO THE GENERATED FLAG ROUTES TO (added 2026-09-14, DOCKET L349 condition C7) ─────────────
# The remedy paragraph shipped 2026-09-12 and says the right thing — rotation is meaningless, the
# size is a property of the SOURCE surface, the flag routes to the SOURCE's owner. It never said
# WHO. `finding_imperfect_level_to_the_right_owner_beats_a_perfect_one_to_nobody`: half a
# dispatch's value is the owner re-reading its own file, and "route it upstream" with no upstream
# named is a remedy the reader cannot execute — which is the same shape as the inapplicable remedy
# the row was raised about. A named-but-imperfect target beats a correct-but-addressless one.
# MEASURED BEFORE BUILDING, on the two live generated boot-reads: RED's
# FALSIFICATION_TRIGGERS_SCAN.tsv banner carries `canon=registry/FALSIFICATION_TRIGGERS.tsv` and
# `Regenerate: python3 AGENTS/RED/scripts/gen_trigger_scan.py`; DAEDALUS's FLEET_DIRECTORY.md names
# PROME/ROSTER.md, AGENTS/DAEDALUS/FLEET_MAP.tsv and render_directory.py across lines 1-3. So the
# generator and the sources ARE stated in the banner region — they just were not being read out.
# ⛔ This DERIVES a candidate, it does not adjudicate one. Where the banner names nothing, the
# function says so in those words rather than guessing a desk from the file's own path — a
# generated file's location tells you its READER, which is precisely the wrong owner.
_PATHY = re.compile(r"(?<![\w/.-])((?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+\.(?:tsv|md|py|sh|json|csv))")


def generated_sources(path, n=5):
    """(source_paths, owner_desks) named in this file's banner region. ([], []) when none are."""
    me = os.path.normpath(os.path.relpath(os.path.abspath(path), ROOT))
    srcs, owners = [], []
    for ln in _head_lines(path, n):
        for hit in _PATHY.findall(ln):
            hit = os.path.normpath(hit)
            if hit == me or os.path.basename(hit) == os.path.basename(me):
                continue                      # the file naming itself is not its own source
            if hit not in srcs:
                srcs.append(hit)
            parts = hit.split(os.sep)
            if len(parts) >= 2 and parts[0] == "AGENTS" and parts[1] not in owners:
                owners.append(parts[1])
            elif len(parts) >= 2 and parts[0] == "PROME" and "PROME" not in owners:
                owners.append("PROME")
    return srcs, owners


# ── DISTANCE TO THE STOP THRESHOLD (2026-09-14, PAT-176 — RED's ML-RED-249 + DAEDALUS's own) ──
# ⛔ THIS IS A MECHANICAL GUARD REPLACING A REMEMBERED DISCIPLINE, and it exists because BOTH
# DAEDALUS AND RED broke READ_CAP rule 5 THE SAME DAY, ON THE SAME CANON, WITHOUT COORDINATING.
# Rule 5 has TWO thresholds: START rotating at >=75% of budget, STOP at <70%. This tool printed
# only the START ("rotate-tier (>=75% of budget)") and the pass/fail mark — so the START was the
# number in front of the reader, and BOTH desks reported against it:
#   · RED  reported "7.6x the starting headroom" to PROME twice; STATUS ended 8,664 B ABOVE the
#     stop threshold and RE-BREACHED WITHIN HOURS of the trim.
#   · DAEDALUS stopped at 74.9%, called it "under the trigger", and had 32 B of headroom — so the
#     next append re-breached. It reported the 81%->75% DELTA as the outcome.
# ⇒ THE FAILURE IS A PROPERTY OF THIS REPORTING SURFACE, NOT OF EITHER DESK: a two-threshold rule
# whose START is the number the instrument PRINTS will be reported against the START. A discipline
# ("report against the threshold") is forgettable; printing the REMAINING BYTES is not.
# ⚠️ And the stop threshold is not decoration — its whole job is that a surface does not re-breach
# the same week (PAT-055 regrowth). Landing between 70% and 75% is NOT a completed rotation, and
# that is exactly the band both desks stopped in and called done.
# ⚠️ SCOPE, AND I GOT IT WRONG ON THE FIRST CUT — CAUGHT BY MEASURING THE POPULATION, NOT BY THE
# SELFTEST, WHICH PASSED 81/81 ON THE MECHANISM WHILE THE SCOPE WAS WRONG (PAT-173, minted today).
# The first version printed the alert for EVERY file at or above the STOP threshold: 34 of 37 desks.
# A guard firing on 92% of the fleet is permanent-red = silent-green inverted (CHECK_STANDARD §3(e)).
# The error: treating the STOP threshold as a STANDING OBLIGATION on every file, when rule 5 makes it
# the TERMINAL CONDITION OF A ROTATION. A file at 72% that never breached 75% is not mid-rotation.
# MEASURED bands fleet-wide: 63 files >=75% (obligated, and ALREADY flagged) · 8 in the 70–75% band
# (rc 0, UNFLAGGED — the blind spot) · 93 under 70% (clean). ⇒ Two different messages: for the
# obligated population the distance is the actionable number on a line that already alerts, so it
# adds no noise; for the 70–75% band the check CANNOT tell a half-finished rotation from a file that
# never breached, so it states BOTH readings and asks the owner. 8 files is nameable; 34 was not.
def stop_distance(b):
    """(bytes still to remove to reach rule 5's STOP threshold, the threshold) — or (0, thr) if under."""
    thr = int(BUDGET_BYTES * ROTATE_TO)
    return (max(0, b - thr + 1), thr)


def in_ambiguous_band(b):
    """True for the 70–75% band: rc 0 and unflagged, yet NOT a completed rotation."""
    return int(BUDGET_BYTES * ROTATE_TO) <= b < int(BUDGET_BYTES * ROTATE_AT)


def grade(b):
    """(mark, utilisation-of-BUDGET, why).

    ⚠️ THE PERCENTAGE IS DENOMINATED IN THE BUDGET, NOT THE CAP — changed 2026-09-12 (DAEDALUS)
    on a MEASURED second instance, not an inference. Until today this returned `b / CAP_BYTES`
    while every verdict above is keyed to BUDGET_BYTES, so one row carried two numbers that read
    OPPOSITELY under one word ("cap"):
        BROCK/STATUS.md   41,162 B   displayed " 76% of cap"   =  126.5% of budget   verdict 🟠
        BROCK/LESSONS.md  35,545 B   displayed " 66% of cap"   =  109.2% of budget   verdict 🟠
    BROCK's 2026-09-12 completion note quoted the NUMBER and not the VERDICT — "STATUS.md still
    75% of read-cap … still over budget; hot/cold split deliberately not started" — and deferred
    the split partly on that reading, while the file sat 8,612 B OVER the budget it is graded on.
    A reader taking the percentage understated severity by ~40 points; only the adjacent verdict
    saved them, and only if they read it.
    SAME FAMILY AS THE L258 OPERATOR MISMATCH: the letter names one denominator and the
    instrument carries another. `finding_distance_to_a_threshold_is_a_claim_about_its_basis`.
    ACCEPTANCE CONDITION (PROME's, in the defect's own terms rather than the symptom's):
    a reader who quotes ONLY the percentage reaches the SAME severity conclusion as a reader who
    quotes only the verdict. So: ≥100% now means "over the thing the verdict grades", always.
    The CAP is still reported — but only where it binds, in the 🔴 text, which is the one place
    the cap is the operative limit."""
    util = b / BUDGET_BYTES
    if b >= CAP_BYTES:
        return "🔴", util, f"OVER THE CAP ({b / CAP_BYTES:.0%} of the {CAP_BYTES:,} B cap) — cannot be read whole"
    if b >= BUDGET_BYTES:
        return "🟠", util, "over budget (readable, no headroom)"
    if b >= BUDGET_BYTES * ROTATE_AT:
        return "🟡", util, "rotate-tier (≥75% of budget)"
    return "✅", util, ""


def is_desk_charter(path):
    """True only for `AGENTS/<NAME>/CLAUDE.md` (the root text's own words); never root, PROME or a sub-agent."""
    rel = os.path.relpath(os.path.normpath(path), ROOT).replace(os.sep, "/")
    return re.fullmatch(r"AGENTS/[^/]+/CLAUDE\.md", rel) is not None


def grade_charter(b):
    """(mark, utilisation-of-CEILING, why) for a desk charter, in any mode where it is graded (WQ-701 A2).
    The ceiling takes the place of the budget for this file (root: "in place of 32,550 B"; a charter
    "stays under 50,000 B"), so at or over it the row is 🟠 over budget and drives rc exactly as any
    surface over its budget does; over the single-read CAP stays 🔴. Corrected 2026-11-18: the first
    build made the 50,000–54,249 B band an rc-neutral advisory and attributed that choice to Will; no
    ruling says so (independent review, runs/2026-11-18_READ_CAP_CHARTER_CEILING_REVIEW.md).
    Under the ceiling is ✅ with no 75% rotate tier: the ruling names a ceiling and no rotation band
    (DAEDALUS's reading, put to PROME at review)."""
    util = b / CHARTER_CEILING_BYTES
    if b >= CAP_BYTES:
        return "🔴", util, f"OVER THE CAP ({b / CAP_BYTES:.0%} of the {CAP_BYTES:,} B cap) — cannot be read whole ({CHARTER_TAG})"
    if b >= CHARTER_CEILING_BYTES:
        return "🟠", util, (f"at or over the ceiling (+{b - CHARTER_CEILING_BYTES:,} B) — over budget; the owner "
                            f"trims by moving history out, never by compressing what remains ({CHARTER_TAG})")
    return "✅", util, f"under the ceiling ({CHARTER_TAG}; not graded at the {BUDGET_BYTES:,} B budget)"


# ── RULE 20: THE CHARTER IS OUT OF PERIMETER, AND THE OUTPUT MUST SAY SO (ruled 2026-09-19,
# DAEDALUS — record AGENTS/DAEDALUS/runs/2026-09-19_READ_CAP_CHARTER_RULING.md; HANS's finding) ──
# `_resolve()` excludes the desk's own CLAUDE.md by construction and `boot_reads()` never adds it.
# That is CORRECT — the charter is harness-INJECTED into the system prompt, a CONTEXT cost, not a
# Read the single-read cap can truncate. But this tool PARSES the charter to derive its perimeter,
# so a clean `over_budget=0` read as "clean charter" to anyone who did not know the exclusion:
# `finding_instrument_reports_clean_against_the_wrong_reference`, 12th form — an instrument that
# reads a file to derive its own perimeter never measures THAT file. The fix is HONESTY, not
# binding: one line per desk naming the file, its size and why it is not graded. Output-only —
# rc and every existing count are unchanged; `charter_bytes` is APPENDED to the machine line.
def charter_info(name):
    """(repo-relative charter path, bytes or None if absent). Read-only, never raises."""
    ch = os.path.join(desk_home(name), "CLAUDE.md")
    try:
        return os.path.relpath(ch, ROOT), os.path.getsize(ch)
    except OSError:
        return os.path.relpath(ch, ROOT), None


def charter_line(name, charter_mode="unspecified"):
    rel, b = charter_info(name)
    size = f"{b:,} B" if b is not None else "ABSENT"
    if charter_mode == "explicit":
        return f"charter {rel} = {size} — explicit whole read; root and local charters INCLUDED"
    basis = ("caller declares confirmed injection" if charter_mode == "injected" else
             "injection UNCONFIRMED; explicit-read runtime coverage NOT assessed")
    over = ""
    if b is not None and b >= CHARTER_CEILING_BYTES and is_desk_charter(os.path.join(ROOT, rel)):
        over = (f" · ⚠️ CHARTER-OVER-CEILING: {b - CHARTER_CEILING_BYTES:,} B over the {CHARTER_CEILING_BYTES:,} B "
                f"desk-charter ceiling (root § Data Hygiene, WQ-701 A2)"
                + (f" and over the {CAP_BYTES:,} B single-read cap, so it cannot be read whole" if b >= CAP_BYTES else "")
                + "; this advisory does not change rc (a charter DECLARED as a whole read is graded at the ceiling in its own row)")
    return (f"charter {rel} = {size} — OUT OF PERIMETER by rule 20 unless declared; "
            f"{basis}; composite-injection context cost not graded here{over}")


def check_agent(name, quiet=False, require_manifest=False, charter_mode="unspecified",
                owner_notice_blocking=False):
    if charter_mode not in ("explicit", "injected", "unspecified"):
        raise ValueError("Invalid charter mode")
    check_agent.owner_notice = None             # (n, n_over_budget) or "UNKNOWN"; reset EVERY call
    # R7-stage-2 precedence: a desk's own ATTESTED declaration beats a scan of its charter.
    cap_bearing, visible, problems, attested, dnote = declared_reads(name)
    if cap_bearing is UNAVAILABLE:
        # A1: the manifest exists but could not be READ. That is UNAVAILABLE evidence, not absent
        # evidence, and it must NOT fall through to the charter heuristic — which would print a
        # clean line built from a different perimeter while the declared one was unreadable.
        # Restores acceptance condition C10 (runs/2026-09-12_R7_STAGE2_READS_CONSUMER.md), which
        # was written, tested at the PARSER, and never enforced at the CALLER.
        if not quiet:
            print(f"READ-CAP 2 CANNOT-EVALUATE [{name}]: {dnote}. The manifest is UNREADABLE, which is "
                  f"NOT the same as this desk being undeclared — so the charter heuristic is NOT used "
                  f"as a fallback here. Fix the manifest, or re-run once the writer finishes.")
        return 2, None
    declared = cap_bearing is not None
    if declared and not attested:
        # The manifest's own ⛔: rows without an attestation are a PARTIAL perimeter, and a check
        # over a partial perimeter must report UNKNOWN. Reporting clean here is the exact defect
        # this file exists to retire. Fail CLOSED, never to the heuristic (which would read clean).
        if not quiet:
            print(f"READ-CAP 2 CANNOT-EVALUATE [{name}]: {dnote}. An unattested desk is UNKNOWN, "
                  f"never clean — the desk itself must attest (packet to PROME/inbox/; no desk may "
                  f"commit inside PROME/, and PROME may not attest on a desk's behalf).")
            for sev, pr in problems or []:
                print(f"  {'⛔' if sev == P_DEFECT else 'ℹ️ ADVISORY:'} {pr}")
        return 2, None
    if declared:
        files = {p: f"{mode} · {src}" for p, (mode, src, _c) in cap_bearing.items()}
        member_of = {p: c for p, (_m, _s, c) in cap_bearing.items() if c}
        class_rows = list(getattr(declared_reads, "class_rows", []))
        note = dnote
        boot_reads.scoped_overcap = {}          # not the heuristic's run; don't carry its state
    else:
        if require_manifest:
            if not quiet:
                print(f"READ-CAP 2 CANNOT-EVALUATE [{name}]: {dnote} (--require-manifest). The "
                      f"charter heuristic is available without this flag, and says so in its verdict.")
            return 2, None
        files, note = boot_reads(name)
        problems, visible = [], []
        member_of, class_rows = {}, []          # the heuristic has no CLASS rows (unchanged)
    if files is None:
        if not quiet:
            print(f"READ-CAP 2 CANNOT-EVALUATE [{name}]: {note}")
        return 2, None
    # Runtime overlay, not a new desk attestation. Dictionary union prevents
    # double counting a charter already declared as a whole read.
    if charter_mode == "explicit":
        for charter in (os.path.join(ROOT, "CLAUDE.md"),
                        os.path.join(desk_home(name), "CLAUDE.md")):
            try:
                with open(charter, "rb") as stream:
                    stream.read()
            except OSError as exc:
                if not quiet:
                    print(f"READ-CAP 2 CANNOT-EVALUATE [{name}]: explicit charter {charter}: {exc}")
                return 2, None
            aliases = [p for p in files if os.path.normpath(p) == os.path.normpath(charter)]
            sources = [files.pop(p) for p in aliases]
            files[charter] = " | ".join(sources) if sources else "whole · runtime explicit charter"
            for alias in aliases:
                if alias != charter and alias in member_of:
                    member_of.setdefault(charter, member_of.pop(alias))
        visible = [(p, mode, src) for p, mode, src in visible
                   if os.path.normpath(os.path.join(ROOT, p)) not in files]
    # ── OWNER-DIRECTED NOTICE (L530 / rule 15): other desks' cap-bearing reads of THIS desk's files.
    # Overlap (A4): a file this desk also reads itself is annotated ONCE in its own row, not repeated.
    fr, fr_findings = foreign_reads(name)
    notice = []                                  # [(abs_path, readers, missing)] — NOT in this perimeter
    if fr is not UNAVAILABLE:
        own = {os.path.normpath(p): p for p in files}
        for full, e in sorted(fr.items()):
            if full in own:
                files[own[full]] = f"{files[own[full]]} · ALSO read whole by {', '.join(e['readers'])}"
            else:
                notice.append((full, e["readers"], e["missing"]))
    rows = []
    base = ROOT if declared else desk_home(name)      # declared rows are repo-relative + cross-agent
    for p in sorted(files, key=lambda x: -os.path.getsize(x)):
        b = os.path.getsize(p)
        if is_desk_charter(p):              # any mode: explicit overlay OR a declared whole read
            mark, util, why = grade_charter(b)
        else:
            mark, util, why = grade(b)
        rows.append((mark, os.path.relpath(p, base), b, util, why, files[p]))
    n_over_cap = sum(1 for r in rows if r[0] == "🔴")
    n_over_budget = sum(1 for r in rows if r[0] in ("🔴", "🟠"))
    # ── rc IS COMPUTED FROM DEFECTS ONLY (severity split 2026-09-14, DOCKET L354) ──
    # Was `1 if (n_over_budget or problems)`. An ADVISORY is a reading this tool refuses to
    # adjudicate; it can never be the reason a desk is not green. DEFECTS and the size backlog
    # both still drive rc 1 — what changed is that they are now SEPARATELY COUNTED and stated, so
    # no consumer has to re-derive which one fired (DOCKET L355 condition C1/C2).
    defects = [m for sev, m in (problems or []) if sev == P_DEFECT]
    advisories = [m for sev, m in (problems or []) if sev == P_ADVISORY]
    rc = 1 if (n_over_budget or defects) else 0
    # GENERATED reads carrying a REMEDY-BEARING tier, counted so the count can travel (L349 / C7).
    # ⚠️ THE TIER SET IS 🔴/🟠/🟡, NOT 🔴/🟠 — found by reading the LIVE instance the row was
    # raised about instead of the row's description of it. The 9/12 generated branch sat inside
    # `if rc:`, so it could only ever fire on an OVER-BUDGET file. But the live case,
    # AGENTS/RED/registry/FALSIFICATION_TRIGGERS_SCAN.tsv (WALTER:6b, `whole`), is 30,691 B = 94%
    # of budget — 🟡, rc 0 — and grade() hands it the word "rotate-tier (≥75% of budget)".
    # ⇒ THE INAPPLICABLE REMEDY WAS ALREADY PRINTING, ONE TIER BELOW WHERE THE FIX WAS BUILT, and
    # at rc 0 where no caveat could reach it. L349 was registered as "fix BEFORE the instrument
    # starts printing at scale"; it had already started. `finding_scan_keyed_on_naming_reads_local_
    # form_as_absence` — the branch was keyed on the two marks someone had named, and the third
    # mark carries the same remedy word. A remedy word, not a severity, is what needs the caveat.
    REMEDY_TIERS = ("🔴", "🟠", "🟡")
    gen_flagged = [(rel, generated_banner(os.path.join(base, rel)))
                   for mark, rel, *_ in rows if mark in REMEDY_TIERS]
    gen_flagged = [(r, bn) for r, bn in gen_flagged if bn]
    if not quiet:
        print(f"READ-CAP [{name}] — cap {CAP_BYTES:,} B · budget {BUDGET_BYTES:,} B (60%) · ALL % BELOW ARE OF BUDGET (the number every verdict grades; ≥100% = over), except desk-charter rows, which say 'of ceiling' (50,000 B) · {note}")
        def _print_row(mark, rel, b, util, why, src, indent="  "):
            unit = "of ceiling" if CHARTER_TAG in why else "of budget"   # the % names what the verdict grades
            print(f"{indent}{mark} {rel:<34}{b:>9,} B  {util:>5.0%} {unit}  {why}  ({src})")
            # PAT-176: whenever a file sits above rule 5's STOP threshold, say HOW MANY BYTES are
            # left to remove. Printed for 🟡 too — 🟡 is rc 0, and "not flagged" is precisely where
            # a half-finished rotation hides. The reader never has to hold the rule.
            need, thr = stop_distance(b)
            if CHARTER_TAG in why:
                need = 0                        # a desk charter has a ceiling, not the rule-5 rotation band
            if need and not in_ambiguous_band(b):
                print(f"      ↳ rule 5 STOP is <70% of budget ({thr:,} B): REMOVE {need:,} MORE B to finish "
                      f"rotating. The owner rotates by moving dated history VERBATIM to archive/ with a "
                      f"one-line pointer left behind, or by splitting the file hot/cold. ⛔ Never meet the "
                      f"budget by deleting the spaces between words and numbers (root CLAUDE.md § Output "
                      f"Canon). ⛔ Stopping at the 75% TRIGGER is not finishing — that band re-breaches on "
                      f"the next append (PAT-055 regrowth), which is why rule 5 has two thresholds.")
            elif need:
                print(f"      ↳ 70–75% BAND — rc 0 and unflagged, and this check CANNOT tell which case you "
                      f"are in: if this surface was JUST ROTATED it is NOT finished and owes {need:,} B more "
                      f"(rule 5 stops at <70% = {thr:,} B); if it has never breached 75%, NOTHING is owed. "
                      f"To tell which: `git log --stat -5 -- <this file>` (a recent large shrink is a "
                      f"rotation). ⚠️ Headroom to the trigger: "
                      f"{int(BUDGET_BYTES * ROTATE_AT) - b:,} B.")
        for r in rows:
            if os.path.join(base, r[1]) not in member_of:
                _print_row(*r)
        # ── RULE 16: a cap-bearing CLASS row prints as ONE block, its members measured and COUNTED
        # in the totals above like any single-file row, but LISTED only where they matter: members
        # at >=70% of budget (rule 5's STOP threshold) print individually, the rest collapse to one
        # count line — a 30-packet inbox must not bury the table it sits in.
        STOP_B = int(BUDGET_BYTES * ROTATE_TO)
        for pth, cmode, csrc, members, hist in class_rows:
            mrows = [r for r in rows if member_of.get(os.path.join(base, r[1])) == pth]
            if not members:
                if hist:
                    print(f"  ▣ {pth:<34}{'—':>9}  declared `{cmode}` · CLASS row matched 0 files today "
                          f"({hist} files matched historically) — correctly quiet, not counted  ({csrc})")
                else:
                    why0 = ("has NEVER matched a committed file — probable typo" if hist == 0
                            else "git history UNAVAILABLE — cannot prove it drained")
                    print(f"  ▣ {pth:<34}{'—':>9}  declared `{cmode}` · CLASS row matched 0 files, {why0} "
                          f"— cannot certify this row (counted as a manifest defect below)  ({csrc})")
                continue
            nb_c = sum(1 for r in mrows if r[0] in ("🔴", "🟠"))
            nc_c = sum(1 for r in mrows if r[0] == "🔴")
            big = max(mrows, key=lambda r: r[2]) if mrows else None
            shadowed = len(members) - len(mrows)
            print(f"  ▣ {pth:<34}{'':>9}  declared `{cmode}` · CLASS row — cap-bearing PER MEMBER "
                  f"(rule 16 ruling 2026-09-24): {len(mrows)} member(s) measured, {nb_c} over budget, "
                  f"{nc_c} over the CAP"
                  + (f", largest {big[2]:,} B ({big[3]:.0%} of budget)" if big else "")
                  + (f"; {shadowed} member(s) graded through another row or validated reading copy, or declared excluded; see declarations" if shadowed else "")
                  + f"  ({csrc})")
            hot = sorted((r for r in mrows if r[2] >= STOP_B), key=lambda r: -r[2])
            for r in hot:
                _print_row(*r, indent="      ")
            rest = len(mrows) - len(hot)
            if rest:
                print(f"      {'+ ' if hot else ''}{rest} member(s) all under 70% of budget "
                      f"(<{STOP_B:,} B)")
        for sp, src in sorted(getattr(boot_reads, "scoped_overcap", {}).items(), key=lambda kv: -os.path.getsize(kv[0])):
            b = os.path.getsize(sp)
            print(f"  ℹ️ {os.path.relpath(sp, desk_home(name)):<34}{b:>9,} B  {b / BUDGET_BYTES:>5.0%} of budget  "
                  f"scoped read on an OVER-CAP file — honest read, not lean (READ_CAP rule 8: partial fix; not counted)  ({src})")
        for pth, mode, src in visible or []:
            # Declared and VISIBLE, never counted: the mode says the rows do not enter context.
            # Printed so nobody later "discovers" one as a breach (manifest header, NOT CAP-BEARING).
            sz = os.path.join(ROOT, pth)
            bs = f"{os.path.getsize(sz):,} B" if os.path.isfile(sz) else "—"
            tail = "" if mode.startswith("EXCLUDED from the measurement") else " — not cap-bearing, not counted"
            print(f"  ◦ {pth:<34}{bs:>9}  declared `{mode}`{tail}  ({src})")
        for sev, pr in problems or []:
            print(f"  {'⛔' if sev == P_DEFECT else 'ℹ️ ADVISORY:'} {pr}")
        if rc:
            # ── THE BREACH LINE CARRIES THE SAME PERIMETER CAVEAT AS THE CLEAN LINE (2026-09-14) ──
            # ⛔ FOUND BY RED FALLING INTO IT, ON THIS INSTRUMENT, TWENTY MINUTES AFTER I SHIPPED THE
            # STOP-DISTANCE BUILD. The clean line said "PERIMETER IS THE CHARTER HEURISTIC … NOT a
            # clean bill"; the BREACH line asserted flatly and handed over a directive remedy. So the
            # tool HEDGED WHERE IT MIGHT BE WRONGLY REASSURING AND ASSERTED WHERE IT MIGHT BE WRONGLY
            # ALARMING — `finding_a_registry_reclassification_is_an_interface_consumers_guard_one_way`,
            # guarded in one direction only, in a file whose whole subject is perimeter honesty.
            # THE LIVE COST: RED's `workbook/SCHEMA.tsv` was reported over budget off a heuristic match
            # on CHARTER LINE 69 — which is step **9b, self-labelled "(closeout, not boot)"**, invoking
            # `schema_check.py`. No boot step carries a Read verb for that file. RED was one commit away
            # from splitting a live co-signed contract that owes NOTHING on cap grounds.
            # ⚠️ AND THE FALSE-BREACH DIRECTION IS THE EXPENSIVE ONE: a false green costs a delayed
            # rotation; a false red costs destructive edits to a contract other desks resolve against.
            # 34 of 37 desks currently run on this heuristic.
            if not declared:
                print(f"⚠️  READ-CAP [{name}] — READ THIS BEFORE ACTING ON THE FINDING BELOW. The perimeter "
                      f"is the CHARTER HEURISTIC, not a declaration: this check GUESSED which files this "
                      f"desk reads at boot, by matching a `.md`/`.tsv` token on a line containing 'read' "
                      f"inside the boot section.\n"
                      f"   ⛔ FIRST QUESTION, BEFORE ANY TRIM: is the flagged file actually READ AT BOOT? "
                      f"A match on a CLOSEOUT step, a script invocation, or a file merely NAMED in the "
                      f"boot section is a FALSE BREACH — measured live 2026-09-14 on a desk whose match "
                      f"was a step self-labelled '(closeout, not boot)'.\n"
                      f"   ⇒ If it is NOT a boot read, this finding is VOID and nothing is owed; declare "
                      f"the file in {os.path.relpath(READS_TSV, ROOT)} so no later run repeats the guess. "
                      f"⛔ NEVER trim a live contract to satisfy a guessed perimeter.")
            if n_over_budget:
                print(f"⚠️  READ-CAP 1 [{name}]: {n_over_budget} boot-mandated read(s) over budget, "
                      f"{n_over_cap} over the CAP itself. Remedy = two-state rotation (move dated history "
                      f"verbatim, crc-stamped, to archive/ and leave a one-line pointer) or hot/cold split — "
                      f"per surface, owner's choice of HOW. ⛔ Never meet the budget by deleting the spaces "
                      f"between words and numbers (root CLAUDE.md § Output Canon): a glued date is a different "
                      f"token to every date-reading instrument. "
                      f"⛔ Never raise the budget: the read cap is not ours to move.\n"
                      # BROCK 2026-09-12, measured from inside its own repair and asked for here by name:
                      # the first instinct is to tighten the prose, and tightening is an EDIT — it notices
                      # what is unclear and adds the missing qualifier. BROCK's two rewrite passes came out
                      # +242 B and +451 B; collapsing verbose pointers into one terse index is what worked.
                      # DAEDALUS reproduced it the same day on its own STATUS. PAT-161.
                      f"   ⛔ AND DO NOT TRY TO REWRITE ALREADY-COMPRESSED TEXT UNDER: a tightening pass over "
                      f"settled prose RELIABLY ADDS bytes (measured +242 B and +451 B on two real attempts) "
                      f"because the compression is already gone and all a re-read adds is the disambiguation "
                      f"it notices. Only MOVING text out removes them — rotate, or collapse several verbose "
                      f"pointers into ONE terse index; both are mechanical, a rewrite is not. (RED 2026-09-12: "
                      f"a reword DOES gain on a first draft you wrote an hour ago and have not yet compressed "
                      f"— +584 B there — but it hits a content floor, and rotation is what clears budget.)\n"
                      # BROCK 2026-09-12, and it cost it a cycle: it wrote "SCOPED READ, NEVER WHOLE" —
                      # semantically exact — and this scanner STILL scored the file a WHOLE read, because
                      # ON_DEMAND_MARKERS matches the literal substring "never read" and BROCK wrote "never
                      # whole". A CORRECT PROTOCOL STATEMENT THE INSTRUMENT CANNOT PARSE IS WORTH ZERO.
                      # BROCK explicitly did NOT ask for a looser matcher — fail-closed is right here, and a
                      # fuzzy one would silently exempt real breaches — but the marker vocabulary is invisible
                      # unless you read this source, and 29 of 37 desks have not. So: PRINT IT. Same reasoning
                      # as PAT-161's line — tell the desk the MECHANICAL MOVE, not the principle.
                      f"   ℹ️  IF A FLAGGED FILE IS NOT ACTUALLY READ WHOLE, the fix may be your CHARTER'S\n"
                      f"      WORDING, not the file. This scanner keys on LITERAL phrases; a semantically exact\n"
                      f"      paraphrase does NOT match (BROCK wrote 'never whole' and stayed flagged).\n"
                      f"      Phrases that EXCLUDE a file: {', '.join(repr(k) for k in ON_DEMAND_MARKERS)}.\n"
                      f"      Phrases that mark a PART read: 'header', 'section', 'the top', 'first/last N',\n"
                      f"      'only the', 'just the', 'rows ', 'lines ', 'table', 'summary'.\n"
                      f"      ⛔ The matcher is deliberately LITERAL and fail-closed. Say the exact words — or\n"
                      f"      declare the file in PROME/registry/READS.tsv, which supersedes this heuristic.")
            if defects:
                print(f"⚠️  READ-CAP 1 [{name}]: {len(defects)} manifest defect(s) above. A declared "
                      f"read that does not resolve is a defect of the DECLARATION, not of the cap — "
                      f"the owner fixes the row (or the file), never this check.")
        elif declared:
            print(f"✅ READ-CAP 0 [{name}]: every CAP-BEARING read in this desk's ATTESTED manifest is "
                  f"under budget ({len(rows)} measured, {len(visible)} declared-not-counted). "
                  f"Perimeter = the desk's own declaration"
                  + (" plus explicit root/local charter reads." if charter_mode == "explicit" else ", not a scan."))
        else:
            print(f"✅ READ-CAP 0 [{name}]: every boot-mandated read this check found is under budget "
                  f"({len(rows)} file(s)). ⚠️ PERIMETER IS THE CHARTER HEURISTIC — this desk has no "
                  f"declaration in {os.path.relpath(READS_TSV, ROOT)}, so this is 'clean within what the "
                  f"scan found', NOT a clean bill. 29 of 37 desks delegate boot to a file it cannot see.")
        # RULE 20 — every assessed desk, every verdict, both perimeters: the count above EXCLUDES
        # the charter by design, and the reader must be told so on the same screen.
        print(f"  ℹ️  {charter_line(name, charter_mode)}")
        # ── GENERATED PROJECTIONS: PRINTED AT EVERY REMEDY TIER, NOT ONLY INSIDE `if rc:` ──
        # Hoisted out of the rc branch 2026-09-14 (DOCKET L349). While it lived under `if rc:` it
        # could not reach a 🟡 rotate-tier row, which is rc 0 — and the live instance the row was
        # raised about is exactly that: 94% of budget, rc 0, handed the word `rotate-tier` with no
        # caveat attached. A caveat that only fires once the file is ALREADY over budget arrives
        # after the owner has acted on the advice it was meant to qualify.
        for rel, banner in gen_flagged:
            print(f"   ⚠️  {rel} ANNOUNCES ITSELF AS GENERATED — every remedy this check names for it, in the\n"
                      f"      table row above (`rotate-tier`) and in any over-budget paragraph, does NOT apply.\n"
                  f"      banner: {banner}\n"
                  f"      Rotation is MEANINGLESS (the next generator run restores every byte; a projection\n"
                  f"      has no history to move) and rewording is IMPOSSIBLE (the generator copies its\n"
                  f"      source verbatim). A generated file's SIZE IS NOT A PROPERTY OF ITSELF — it is a\n"
                  f"      function of writing habits on its SOURCE surface. ⇒ This flag is really a flag on\n"
                  f"      the SOURCE and routes to the SOURCE's owner. The only remedies are upstream:\n"
                  f"      narrow the projected column set, or TYPE the source column so narrative cannot\n"
                  f"      enter it. (RED 2026-09-12, on its own FALSIFICATION_TRIGGERS_SCAN.tsv.)")
            # C7 (2026-09-14): say WHO. "Route it upstream" with no upstream named is itself a
            # remedy the reader cannot execute — the same shape as the inapplicable advice this
            # branch exists to retire. Derived from the banner region, never from the file's own
            # path (that names its READER, which is the wrong owner by construction).
            srcs, owners = generated_sources(os.path.join(base, rel))
            if owners or srcs:
                print(f"      ➜ ROUTE TO: {', '.join(owners) if owners else '(no desk named in the banner)'}"
                      f"   SOURCE(S) the banner names: {', '.join(srcs) if srcs else '(none)'}\n"
                      f"        ⚠️  DERIVED from this file's own banner, not adjudicated — confirm before "
                      f"sending. The reader's desk is NOT the owner of these bytes.")
            else:
                print(f"      ➜ ROUTE TO: ⛔ CANNOT DERIVE — this file's banner names no source path and no\n"
                      f"        generator. Ask its owner who regenerates it; do NOT infer the owner from the\n"
                      f"        file's location, which names the READER, not the source.")

    n_notice_over = 0
    nrows = []
    for full, readers, missing in notice:
        if missing:
            nrows.append((None, full, None, None, None, readers))
            continue
        b = os.path.getsize(full)
        mark, util, why = grade(b)
        n_notice_over += mark in ("🔴", "🟠")
        nrows.append((mark, full, b, util, why, readers))
    nrows.sort(key=lambda r: -(r[2] or -1))
    check_agent.owner_notice = "UNKNOWN" if fr is UNAVAILABLE else (len(notice), n_notice_over)
    if not quiet:
        home_rel = os.path.relpath(desk_home(name), ROOT).replace(os.sep, "/") + "/"
        if fr is UNAVAILABLE:
            print(f"  ⛔ OWNER-DIRECTED NOTICE UNKNOWN [{name}] (READ_CAP rule 15): {fr_findings} — cannot say "
                  f"whether another desk's declared boot read loads a file under {home_rel} whole. "
                  f"This is NOT a clean result.")
        elif not notice and not fr_findings:
            n_also = len(fr) - len(notice)
            print(f"  ℹ️  OWNER-DIRECTED NOTICE [{name}] (READ_CAP rule 15): no file under {home_rel} is "
                  f"loaded whole by another desk OUTSIDE this desk's own perimeter (manifest scanned, CLASS "
                  f"rows expanded)" + (f"; {n_also} file(s) this desk also reads are annotated `ALSO read "
                  f"whole by` in the table above" if n_also else "") + " — nothing further to report.")
        else:
            print(f"  ✉️  OWNER-DIRECTED NOTICE [{name}] (READ_CAP rule 15): {len(notice)} file(s) under "
                  f"{home_rel} that OTHER desks' declared boot reads load WHOLE — counted in THOSE "
                  f"readers' perimeters, NOT in this desk's totals or rc. The bytes are this desk's to "
                  f"rotate (rule 4); a breach here is also turning the READER's check red.")
            for mark, full, b, util, why, readers in nrows:
                rel = os.path.relpath(full, ROOT)
                if mark is None:
                    print(f"     ⛔ {rel:<34}{'—':>9}  DOES NOT EXIST on disk — the reader's manifest defect "
                          f"(declared by {', '.join(readers)})")
                    continue
                print(f"     {mark} {rel:<34}{b:>9,} B  {util:>5.0%} of budget  {why or 'under 75% of budget'}"
                      f"  ← read whole by {', '.join(readers)}")
            for f in fr_findings:
                print(f"     ⚠️  {f}")
    if owner_notice_blocking:
        # ⚠️ OPT-IN, UNADOPTED: rule 15 keeps the verdict in the READER's perimeter. Making the OWNER
        # red for another desk's read is a CANON question for PROME/Will, not this patch's to decide.
        bump = 2 if fr is UNAVAILABLE else (1 if n_notice_over else 0)
        if bump > rc:
            rc = bump
        if not quiet:
            print(f"  ⚠️  --owner-notice-blocking (OPT-IN · CANON QUESTION for PROME/Will, NOT adopted): "
                  + ("notice UNKNOWN ⇒ rc 2" if fr is UNAVAILABLE else
                     f"{n_notice_over} foreign-read file(s) over budget ⇒ rc {rc}"))

    # W3: `problems` travels with the result. main() previously inferred the REASON for rc from
    # the over-budget counts, which is what produced the mark bug and then repeated it in the
    # label one line later. One instance did mean two; the fix is to stop inferring.
    if not quiet:
        for r in rows:
            if r[0] in ("🟠", "🔴") and CHARTER_TAG in r[4]:
                print(f"⚠️  CHARTER-OVER-CEILING [{name}]: {r[1]} = {r[2]:,} B, over the {CHARTER_CEILING_BYTES:,} B "
                      f"desk-charter ceiling by {r[2] - CHARTER_CEILING_BYTES:,} B (root § Data Hygiene, WQ-701 A2). "
                      f"Counted over budget (rc 1).")
    if advisories and not quiet:
        print(f"ℹ️  READ-CAP ADVISORY [{name}]: {len(advisories)} reading(s) this check will NOT "
              f"adjudicate (above). ⛔ These do NOT affect rc — the declaration is the reader's, and a "
              f"refusal to adjudicate cannot be a blocking verdict (severity split 2026-09-14, L354).")
    return rc, (name, len(rows), n_over_budget, n_over_cap, rows, defects, advisories, gen_flagged,
                charter_info(name)[1])


HDR = "row_kind\treader\tpath\tmode\tsource_boot_step\tdeclared_by\tdeclared_on\tnotes"


def _fixture(tmp, rows, sizes=None):
    """Write a FROZEN manifest + sized files under tmp. Fixtures are frozen here, never pinned to a
    live surface: a regression test asserting a live doc's current strings certifies nothing past the
    next edit (PROME 2026-09-09, applied to validate_all the same day)."""
    for rel, n in (sizes or {}).items():
        f = os.path.join(tmp, rel)
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "w").write("x" * n)
    man = os.path.join(tmp, "READS.tsv")
    open(man, "w", encoding="utf-8").write("# frozen fixture\n" + HDR + "\n" + "\n".join(rows) + "\n")
    return man


# ── THE SUITE ASSERTS ITS OWN SIZE (2026-09-14) ───────────────────────────────────────────────
# WHY: a pass line that prints `n_ok / <count of what ran>` is SELF-REPORTING, not asserting.
# Delete a check and the suite prints a smaller number and still exits 0 — an unreachable or
# deleted test is indistinguishable from a passing one in the only output anyone reads (PAT-172).
# MEASURED on this file before the fix: deleting one check took it from 71/71 to 70/70, rc 0.
# ⚠️ I MINTED PAT-172 AND HANDED THIS REMEDY TO RED WHILE ALL THREE OF MY OWN SUITES HAD THE GAP.
# ⛔ AND RED'S ADOPTION OF IT REPRODUCED THE CLASS: it incremented an expected-count in a second
# place, which drifted from the verdict, and the suite printed a FAIL line and ALL PASS together.
# So: EXPECTED is a CONSTANT compared against the count derived from the SAME if/else that sets
# the verdict, and the mismatch is appended to the SAME failure list that drives rc. One number,
# one verdict, no second accumulator to drift. Falsify it by deleting a check, never by trusting it.
EXPECTED_LEGS = 143   # +4 H1–H4 charter heuristic (2026-10-22, bank-cluster review) · +6 at L538 (C12, 2026-10-02) · +13 at L530 owner notice (N1–N8, 2026-10-08) · +2 W1/W2 (N9–N10, 2026-10-08) · +6 CH1–CH6 desk-charter ceiling (WQ-701 A2, 2026-11-16) · +3 CH7–CH9 boundaries, gate order, default over-cap text (review 2026-11-18) · +3 CH10–CH12 any-mode ceiling, sub-agent stays (PROME 2026-11-18)


def selftest():
    """CHECK_STANDARD §3: every leg watched on a CAPABLE case (the alert fires) AND a CLEAN case
    (the clean line prints). rc 0 = all legs pass. Closes this file's own gap-register row — leg A9
    of scripts/validate_all.py was NOT REGISTERED because this check had no --selftest."""
    import tempfile, io, contextlib
    global READS_TSV, ROOT
    ok, fail = 0, []

    def chk(leg, got, want):
        nonlocal ok
        if got == want:
            ok += 1
        else:
            fail.append(f"{leg}: expected {want!r}, got {got!r}")

    A = "ATTESTATION\tD\t.\tmanifest-complete\ts\tD\t2026-09-12\tattested by the desk"
    with tempfile.TemporaryDirectory() as t:
        # C1/C2 — CLEAN: a whole read under budget passes; an over-cap `summary` row is NOT counted.
        m = _fixture(t, [A,
                         "READ\tD\tsmall.md\twhole\ts1\tD\t2026-09-12\t-",
                         "READ\tD\thuge.tsv\tsummary\ts2\tD\t2026-09-12\tbounded verdict only"],
                     {"small.md": 100, "huge.tsv": CAP_BYTES + 5000})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C1 declared perimeter used", len(cb), 1)
        chk("C2 summary not cap-bearing", len(vis), 1)
        chk("C1 attested", att, True)
        chk("C2/C5 no problems on a clean manifest", pr, [])
        chk("C2/C5 a clean manifest yields no DEFECT and no ADVISORY",
            ([sev for sev, _x in pr], len(pr)), ([], 0))
        # C2 — CAPABLE: the SAME file declared `whole` must now be measured (and is over the cap).
        m = _fixture(t, [A, "READ\tD\thuge.tsv\twhole\ts2\tD\t2026-09-12\t-"],
                     {"huge.tsv": CAP_BYTES + 5000})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C2 whole IS cap-bearing", len(cb), 1)
        chk("C2 grade fires over cap", grade(os.path.getsize(list(cb)[0]))[0], "🔴")
        # C3 — CAPABLE: rows but no attestation => UNKNOWN, never clean.
        m = _fixture(t, ["READ\tD\tsmall.md\twhole\ts1\tD\t2026-09-12\t-"], {"small.md": 100})
        chk("C3 unattested", declared_reads("D", m, t)[3], False)
        # C5 — CAPABLE: an attestation signed by someone else is INVALID and does not clear the desk.
        m = _fixture(t, ["ATTESTATION\tD\t.\tmanifest-complete\ts\tPROME(from-charter)\t2026-09-12\tx",
                         "READ\tD\tsmall.md\twhole\ts1\tD\t2026-09-12\t-"], {"small.md": 100})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C5 foreign attestation rejected", att, False)
        chk("C5 foreign attestation reported", any("INVALID" in x for _s, x in pr), True)
        chk("C5 ...and it is a DEFECT, not an advisory",
            sorted({_s for _s, x in pr if "INVALID" in x}), [P_DEFECT])
        # C6 — CAPABLE: a declared read that does not exist on disk. The heuristic CANNOT produce this.
        m = _fixture(t, [A, "READ\tD\tgone.md\twhole\ts1\tD\t2026-09-12\t-"], {})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C6 absent declared path reported", any("DOES NOT EXIST" in x for _s, x in pr), True)
        chk("C6 absent path not silently measured", len(cb), 0)
        # C12 (L538) — an EXTERNAL-repo row, concrete or glob, is visible and never a defect: the
        # concrete form graded "DOES NOT EXIST" before; the glob form would have been an empty class.
        for ext in ("RESEARCH-INTAKE/data/2026-09-28/news.json", "RESEARCH-INTAKE/data/*/news.json"):
            m = _fixture(t, [A, f"READ\tD\t{ext}\twhole\ts1\tD\t2026-09-12\tother repo"], {})
            cb, vis, pr, att, _ = declared_reads("D", m, t)
            chk(f"C12 external row `{ext}` not graded", len(cb), 0)
            chk(f"C12 external row `{ext}` visible as EXTERNAL", any("EXTERNAL" in v[1] for v in vis), True)
            chk(f"C12 external row `{ext}` raises no problem", pr, [])
        # C7 — a RETIRED row is skipped, not measured and not a problem.
        m = _fixture(t, [A, "READ\tD\tgone.md\tRETIRED-2026-09-01\ts1\tD\t2026-09-12\tretired"], {})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C7 retired skipped", (len(cb), len(vis), pr), (0, 0, []))
        # C9 — a CLASS row is neither dropped nor counted as one file.
        m = _fixture(t, [A, "READ\tD\tAGENTS/*/STATUS.md\tsummary\ts1\tD\t2026-09-12\tclass"], {})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        chk("C9 class row visible not measured", (len(cb), len(vis), pr), (0, 1, []))
        # C10 — CAPABLE: a half-written manifest is an ERROR, never an empty (clean) row set.
        bad = os.path.join(t, "bad.tsv")
        open(bad, "w").write(HDR + "\nREAD\tD\n")
        chk("C10 short row => UNAVAILABLE sentinel (not None: None means ABSENT)",
            declared_reads("D", bad, t)[0] is UNAVAILABLE, True)
        open(bad, "w").write("reader\tpath\n")
        chk("C10 bad header => UNAVAILABLE sentinel", declared_reads("D", bad, t)[0] is UNAVAILABLE, True)
        chk("C10 missing manifest file => UNAVAILABLE sentinel",
            declared_reads("D", os.path.join(t, "nope.tsv"), t)[0] is UNAVAILABLE, True)
        # C11/C4 — a desk with NO rows falls through to the heuristic (cap_bearing is None).
        m = _fixture(t, [A], {})
        chk("C4 desk ABSENT from a good manifest => None, which means use the heuristic",
            declared_reads("ZZZ", m, t)[0] is None, True)
        # unknown mode is a manifest defect, not a silent skip
        m = _fixture(t, [A, "READ\tD\tsmall.md\tskim\ts1\tD\t2026-09-12\t-"], {"small.md": 100})
        chk("unknown mode reported",
            any("mode vocabulary" in x for _s, x in declared_reads("D", m, t)[2]), True)
        # BASIS rows are not reads
        m = _fixture(t, [A, "BASIS\tD\tsmall.md\tboot-defining\ts1\tD\t2026-09-12\t-"], {"small.md": 100})
        chk("BASIS row is not a read", declared_reads("D", m, t)[:2], ({}, []))

        # ── DISPLAY DENOMINATOR (PROME 2026-09-12, measured second instance at BROCK) ──────────
        # ACCEPTANCE CONDITION: a reader who quotes ONLY the percentage reaches the SAME severity
        # conclusion as a reader who quotes only the verdict. Tested at the BOUNDARY in both
        # directions, because the old defect lived entirely in the gap between budget and cap.
        over_budget_under_cap = (BUDGET_BYTES + CAP_BYTES) // 2      # BROCK's actual region
        mark, util, why = grade(over_budget_under_cap)
        chk("display: over-budget row is flagged", mark, "🟠")
        chk("display: over-budget row READS as over (>=100%)", util >= 1.0, True)
        mark, util, why = grade(BUDGET_BYTES)                        # exactly on the line
        chk("display: exactly at budget is flagged", mark, "🟠")
        chk("display: exactly at budget reads 100%", f"{util:.0%}", "100%")
        mark, util, why = grade(BUDGET_BYTES - 1)                    # one byte under
        chk("display: one byte under budget is NOT flagged", mark in ("✅", "🟡"), True)
        chk("display: one byte under budget reads <100%", util < 1.0, True)
        mark, util, why = grade(CAP_BYTES + 1)                       # over the cap too
        chk("display: over-cap row still 🔴", mark, "🔴")
        chk("display: over-cap 'why' names the CAP explicitly", "of the" in why and "cap" in why, True)
        chk("display: over-cap util is still budget-denominated", util > 1.6, True)

        # ── EXECUTABLE-DECLARED-CAP-BEARING (BROCK 2026-09-12) ───────────────────────────────
        # ⚠️ This guard's v1 keyed on CROSS-READER disagreement and false-positived on PROME/STATUS.md
        # (PROME reads it whole, WALTER scoped — both correct under READS.tsv ruling 1). The negative
        # legs below are that regression, frozen: a .md declared `whole` must NEVER flag, however many
        # other readers declare it differently.
        m = _fixture(t, [A,
                         "READ\tD\ttool.py\tprogrammatic\ts1\tD\t2026-09-12\t-",
                         "READ\tD\tdoc.md\twhole\ts2\tD\t2026-09-12\t-",
                         "READ\tE\tdoc.md\tscoped\ts3\tE\t2026-09-12\tanother reader, a PART",
                         "READ\tE\ttool.py\tsummary\ts4\tE\t2026-09-12\tE invokes it"],
                     {"tool.py": 100, "doc.md": 100})
        cb, vis, pr, att, _ = declared_reads("D", m, t)
        exe = [x for sev, x in pr if "EXECUTABLE" in x]
        chk("exe: .py declared programmatic is flagged", len(exe), 1)
        chk("exe: the corroborating cross-reader mode is named", "summary" in exe[0], True)
        chk("exe: a .md whole read is NOT flagged though another reader says scoped",
            any("doc.md" in x for sev, x in pr), False)
        # ── SEVERITY SPLIT (2026-09-14, DOCKET L354) ─ the executable line is ADVISORY, not a
        # DEFECT, and the split is asserted on the TYPE, not on the message text: a message can be
        # reworded, a severity token cannot drift silently. Both directions watched.
        chk("split: the executable reading is typed ADVISORY",
            sorted({sev for sev, x in pr if "EXECUTABLE" in x}), [P_ADVISORY])
        _sr, _sroot = READS_TSV, ROOT
        READS_TSV, ROOT = m, t
        _adv_rc, _adv_res = check_agent("D", quiet=True)
        READS_TSV, ROOT = _sr, _sroot
        chk("split: an ADVISORY-only desk is rc 0 — a legitimate `programmatic` CAN be green",
            _adv_rc, 0)
        chk("split: ...and the advisory is still REPORTED, not deleted (it counts)",
            (len(_adv_res[6]), len(_adv_res[5])), (1, 0))
        m2 = _fixture(t, [A, "READ\tD\tgone.md\twhole\ts1\tD\t2026-09-12\t-"])
        pr2 = declared_reads("D", m2, t)[2]
        chk("split: a missing declared file is typed DEFECT (not advisory)",
            sorted({sev for sev, x in pr2}), [P_DEFECT])
        m2 = _fixture(t, [A, "READ\tD\tdoc.md\tbogusmode\ts1\tD\t2026-09-12\t-"], {"doc.md": 10})
        chk("split: a bad mode is typed DEFECT",
            sorted({sev for sev, x in declared_reads("D", m2, t)[2]}), [P_DEFECT])
        # OVERLAP NEIGHBOUR (the category that would have been missed): a desk carrying BOTH an
        # advisory and a defect must report BOTH, each under its own severity, and be rc 1 for the
        # DEFECT — never rc 1 "because of the advisory" and never advisory-suppressed by the defect.
        m2 = _fixture(t, [A,
                          "READ\tD\ttool.py\tprogrammatic\ts1\tD\t2026-09-12\t-",
                          "READ\tD\tgone.md\twhole\ts2\tD\t2026-09-12\t-"], {"tool.py": 100})
        pr3 = declared_reads("D", m2, t)[2]
        chk("overlap: both severities survive together",
            (sorted({sev for sev, x in pr3}), len(pr3)), ([P_ADVISORY, P_DEFECT], 2))
        m = _fixture(t, [A, "READ\tD\ttool.py\tsummary\ts1\tD\t2026-09-12\t-"], {"tool.py": 100})
        chk("exe: .py declared summary is clean (the correct form)",
            [x for sev, x in declared_reads("D", m, t)[2] if "EXECUTABLE" in x], [])

        # ── GENERATED-FILE REMEDY ROUTING (RED 2026-09-12) ────────────────────────────────────
        # The banner must be found ANYWHERE in the first five lines, not on line 0: this repo's own
        # generated files put it on line 3 (FLEET_DIRECTORY.md) and inside an HTML comment
        # (BOARD/INDEX.md), so a line-0 detector misses them — and the cost of a miss here is
        # printing a remedy that CANNOT work while the instrument reads as having been followed.
        for rel, body, want, why in [
            ("l1.tsv", "# GENERATED VIEW — do not hand-edit. Regenerate: python3 gen.py\nx\n", True,
             "banner line 1"),
            ("l3.md", "# Title\n\n> **GENERATED — DO NOT EDIT.** Rendered from X\n", True,
             "banner line 3 — a line-0 detector MISSES this"),
            ("html.md", "# T\n\n<!-- GENERATED by gen.py — do not hand-edit. -->\n", True,
             "banner in an HTML comment"),
            ("prose.md", "# T\n\nThe report was generated last week from the desk's notes.\n", False,
             "prose says 'generated' — marker alone must NOT match"),
            ("plain.md", "# Ordinary hand-written file\nbody\n", False, "no marker"),
            ("short.md", "", False, "empty file must not raise"),
        ]:
            f = os.path.join(t, rel)
            open(f, "w").write(body)
            chk(f"generated banner: {why}", generated_banner(f) is not None, want)
        chk("generated banner: missing file returns None, never raises",
            generated_banner(os.path.join(t, "nope.md")), None)

        # ── STOP-THRESHOLD DISTANCE (2026-09-14, PAT-176) — BOTH DIRECTIONS, and the boundary
        # asserted exactly, because the whole defect is that the 70–75% band reads as finished.
        STOP = int(BUDGET_BYTES * ROTATE_TO)
        chk("stop-distance: one byte OVER the stop threshold owes exactly 2 B", stop_distance(STOP + 1)[0], 2)
        chk("stop-distance: exactly AT the threshold still owes 1 B (rule 5 says '<70%', not '<=')",
            stop_distance(STOP)[0], 1)
        chk("stop-distance: one byte UNDER the threshold owes NOTHING", stop_distance(STOP - 1)[0], 0)
        chk("stop-distance: the threshold it reports is rule 5's STOP, not its START",
            (stop_distance(STOP)[1], stop_distance(STOP)[1] < int(BUDGET_BYTES * ROTATE_AT)), (STOP, True))
        # ⭐ THE CASE THE INSTRUMENT WAS BLIND TO, AND THE ONE BOTH DESKS LANDED IN: a file in the
        # 70–75% band is rc 0, unflagged, and STILL OWES BYTES. DAEDALUS sat at 74.9% with 32 B of
        # headroom and called it done; RED at 94.1% re-breached within hours.
        mid = int(BUDGET_BYTES * 0.749)
        _, util_mid, why_mid = grade(mid)
        chk("stop-distance: a 74.9% file is NOT flagged by grade()...", why_mid, "")
        chk("stop-distance: ...but still owes bytes to the STOP threshold", stop_distance(mid)[0] > 0, True)
        # and it must actually PRINT on such a file, not merely be computable (CHECK_STANDARD §3)
        _sr, _sroot = READS_TSV, ROOT
        try:
            ROOT = t
            os.makedirs(os.path.join(t, "AGENTS", "MD"), exist_ok=True)
            open(os.path.join(t, "AGENTS", "MD", "STATUS.md"), "w").write("x" * mid)
            READS_TSV = _fixture(t, ["ATTESTATION\tMD\t.\tmanifest-complete\ts\tMD\t2026-09-14\tok",
                                     "READ\tMD\tAGENTS/MD/STATUS.md\twhole\ts\tMD\t2026-09-14\t-"], {})
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc_mid = check_agent("MD")[0]
            out = buf.getvalue()
            open(os.path.join(t, "AGENTS", "MD", "STATUS.md"), "w").write("x" * (BUDGET_BYTES + 50))
            _ob = io.StringIO()
            with contextlib.redirect_stdout(_ob):
                check_agent("MD")
            _obout = _ob.getvalue()
            chk("stop-distance: the 74.9% file is rc 0 (the alert line must not depend on rc)", rc_mid, 0)
            chk("stop-distance: ALERT PRINTS on the unflagged 74.9% file", "70–75% BAND" in out, True)
            chk("stop-distance: ...and STATES BOTH READINGS rather than asserting one",
                ("NOTHING is owed" in out and "owes" in out), True)
            chk("stop-distance: an OVER-BUDGET file gets the DIRECTIVE form, not the ambiguous one",
                ("REMOVE" in _obout and "70–75% BAND" not in _obout), True)
            # ── PERIMETER CAVEAT ON A BREACH (2026-09-14, RED's false breach) — BOTH DIRECTIONS ──
            # A heuristic-perimeter breach must warn; a DECLARED-perimeter breach must NOT (the
            # declaration is authoritative, so the hedge would be noise). The asymmetry the fix
            # removes is between CLEAN and BREACH, never between guessed and declared.
            os.makedirs(os.path.join(t, "AGENTS", "HEU"), exist_ok=True)
            open(os.path.join(t, "AGENTS", "HEU", "CLAUDE.md"), "w").write(
                "# HEU\n## SPAWN PROTOCOL\n1. Read `STATUS.md`\n")
            open(os.path.join(t, "AGENTS", "HEU", "STATUS.md"), "w").write("x" * (BUDGET_BYTES + 99))
            READS_TSV = _fixture(t, ["ATTESTATION\tMD\t.\tmanifest-complete\ts\tMD\t2026-09-14\tok"], {})
            _hb = io.StringIO()
            with contextlib.redirect_stdout(_hb):
                check_agent("HEU")
            _hbo = _hb.getvalue()
            chk("perimeter caveat: a HEURISTIC breach warns before the remedy",
                "READ THIS BEFORE ACTING" in _hbo, True)
            chk("perimeter caveat: ...and asks the boot-read question first",
                "is the flagged file actually READ AT BOOT?" in _hbo, True)
            chk("perimeter caveat: ...and says the finding is VOID if it is not",
                "VOID" in _hbo, True)
            chk("perimeter caveat: a DECLARED breach does NOT carry it (declaration is authoritative)",
                "READ THIS BEFORE ACTING" in _obout, False)
            # CLEAN case: a file under the stop threshold must print NOTHING (§3(b))
            open(os.path.join(t, "AGENTS", "MD", "STATUS.md"), "w").write("x" * (STOP - 10))
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                check_agent("MD")
            chk("stop-distance: CLEAN case — a file under the threshold prints NO alert",
                "REMOVE" in buf2.getvalue(), False)
        finally:
            READS_TSV, ROOT = _sr, _sroot

        # ── ROUTING TARGET (2026-09-14, DOCKET L349 / C7) — "route it upstream" must name WHO ──
        # Both directions: a banner that names sources yields them; a banner that names none must
        # say CANNOT DERIVE rather than guess from the file's own path (which names its READER).
        _sroot = ROOT
        try:
            ROOT = t
            open(os.path.join(t, "r1.tsv"), "w").write(
                "# GENERATED VIEW — do not hand-edit. Regenerate: python3 AGENTS/ZZ/scripts/gen.py "
                "| canon=AGENTS/ZZ/registry/CANON.tsv\nrow\n")
            srcs, owners = generated_sources(os.path.join(t, "r1.tsv"))
            chk("route: the banner's source paths are read out",
                sorted(srcs), ["AGENTS/ZZ/registry/CANON.tsv", "AGENTS/ZZ/scripts/gen.py"])
            chk("route: the owning desk is derived from the source path", owners, ["ZZ"])
            open(os.path.join(t, "r2.tsv"), "w").write(
                "# GENERATED — do not hand-edit.\nrow\n")
            chk("route: a banner naming nothing derives NOTHING (never guesses)",
                generated_sources(os.path.join(t, "r2.tsv")), ([], []))
            open(os.path.join(t, "r3.tsv"), "w").write(
                "# GENERATED — do not hand-edit. Regenerate: python3 r3_gen.py from r3.tsv\nrow\n")
            # A BARE filename (no directory) is deliberately NOT derived, and this leg pins that
            # choice rather than the convenience: a bare token is relative to an unstated cwd, so it
            # names no desk and cannot answer the only question this function is asked — WHO owns
            # these bytes. The honest output is CANNOT DERIVE, which sends the reader to ask.
            # Loosening the matcher to bare tokens would also start matching ordinary prose.
            chk("route: a BARE filename derives no owner (fail closed, do not guess)",
                generated_sources(os.path.join(t, "r3.tsv")), ([], []))
        finally:
            ROOT = _sroot

        # ── PUBLIC-PATH LEGS (CODEX findings 2 & 3, 2026-09-12) ───────────────────────────────
        # ⛔ THESE EXIST BECAUSE THE HELPER LEGS WERE NOT ENOUGH AND A GREEN SUITE CERTIFIED A
        # FALSE-GREEN TOOL. C10 above asserts `declared_reads(...)[0] is None` on a malformed
        # manifest — TRUE, the parser was always right — while `check_agent` read that same value as
        # "undeclared" and fell back to the charter heuristic, printing a clean line. I tested the
        # COMPONENT UNDER the defect instead of the PATH THROUGH it. Third instance of that shape in
        # one day across three desks (RED's §5 gate; PROME's spawn_list, whose tests drove the writer
        # and the gate but never main()). Every leg below drives a PUBLIC entry point and asserts the
        # rc a CALLER sees — never a helper's return value.
        sav_r2, sav_root2 = READS_TSV, ROOT
        try:
            ROOT = t
            os.makedirs(os.path.join(t, "AGENTS", "ZD"), exist_ok=True)
            open(os.path.join(t, "AGENTS", "ZD", "CLAUDE.md"), "w").write(
                "# ZD\n## SPAWN PROTOCOL\n1. Read `STATUS.md`\n")
            open(os.path.join(t, "AGENTS", "ZD", "STATUS.md"), "w").write("s")
            AZ = "ATTESTATION\tZD\t.\tmanifest-complete\ts\tZD\t2026-09-12\tok"
            # A1 — UNAVAILABLE manifest must be rc 2 AT THE CALLER, never a heuristic fallback.
            bad2 = os.path.join(t, "bad2.tsv"); open(bad2, "w").write("broken\n")
            READS_TSV = bad2
            chk("A1 public: malformed manifest => check_agent rc 2 (C10, at the CALLER)",
                check_agent("ZD", quiet=True)[0], 2)
            open(bad2, "w").write(HDR + "\nREAD\tZD\n")      # short row
            chk("A1 public: short-row manifest => check_agent rc 2",
                check_agent("ZD", quiet=True)[0], 2)
            # and a desk genuinely ABSENT from a WELL-FORMED manifest still gets the heuristic
            READS_TSV = _fixture(t, [AZ, "READ\tZD\tAGENTS/ZD/STATUS.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            os.makedirs(os.path.join(t, "AGENTS", "QQ"), exist_ok=True)
            open(os.path.join(t, "AGENTS", "QQ", "CLAUDE.md"), "w").write(
                "# QQ\n## SPAWN PROTOCOL\n1. Read `STATUS.md`\n")
            open(os.path.join(t, "AGENTS", "QQ", "STATUS.md"), "w").write("s")
            chk("A1 public: desk ABSENT from a GOOD manifest still uses the heuristic (rc 0)",
                check_agent("QQ", quiet=True)[0], 0)
            # A3 — an ATTESTATION with a bad mode is NOT an attestation => rc 2, not a green line.
            READS_TSV = _fixture(t, ["ATTESTATION\tZD\t.\tbogus\ts\tZD\t2026-09-12\tx",
                                     "READ\tZD\tAGENTS/ZD/STATUS.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            chk("A3 public: ATTESTATION with a bogus mode => rc 2 UNATTESTED",
                check_agent("ZD", quiet=True)[0], 2)
            # A2 — --fleet must never read greener than --agent.
            READS_TSV = _fixture(t, [AZ, "READ\tZD\tAGENTS/ZD/gone.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            rc_agent = check_agent("ZD", quiet=True)[0]
            chk("A2: a missing declared file is rc 1 at --agent", rc_agent, 1)
            fd = os.path.join(t, "AGENTS", "DAEDALUS")
            os.makedirs(fd, exist_ok=True)
            open(os.path.join(fd, "FLEET_DIRECTORY.md"), "w").write(
                "## ACTIVE\n| ZD | desk |\n")
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc_fleet = main(["x", "--fleet"])
            chk("A2: and --fleet does NOT report it greener", rc_fleet >= rc_agent, True)
            chk("A2: the fleet ROW shows the defect, not a clean tick",
                "MANIFEST DEFECT" in buf.getvalue(), True)
            chk("A2: a MANIFEST-only defect is marked ⛔", "⛔ ZD" in buf.getvalue(), True)
            # …and an OVER-BUDGET desk must KEEP its cap mark, not be overwritten by ⛔.
            open(os.path.join(t, "AGENTS", "ZD", "big.md"), "w").write("x" * (BUDGET_BYTES + 10))
            READS_TSV = _fixture(t, [AZ, "READ\tZD\tAGENTS/ZD/big.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            buf2 = io.StringIO()
            with contextlib.redirect_stdout(buf2):
                main(["x", "--fleet"])
            # ── COLD-READ REPAIR LEGS (F1/F2/F3/W1, 2026-09-12) ───────────────────────────────
            # Every one drives a PUBLIC path and asserts what a CALLER or a DOWNSTREAM PARSER sees.
            # F2: a run that assessed NOTHING must not print a totals line a parser can read as green.
            broke = os.path.join(t, "broke.tsv"); open(broke, "w").write("broken\n")
            READS_TSV = broke
            b3 = io.StringIO()
            with contextlib.redirect_stdout(b3):
                rc_all = main(["x", "--fleet"])
            o3 = b3.getvalue().replace("\n", " ")
            chk("F2: all-CANNOT-EVALUATE fleet run returns rc 2", rc_all, 2)
            chk("F2: and prints NO totals line a parser could read as green",
                re.search(r"over BUDGET:\s*\d+\s*/\s*\d+.*?over the CAP", o3) is None, True)
            chk("F2: and names the MANIFEST, not N desks", "broke.tsv" in o3, True)
            # F3: a malformed ATTESTATION must NAME the cell, not just say "you must attest".
            READS_TSV = _fixture(t, ["ATTESTATION\tZD\t.\tbogus\ts\tZD\t2026-09-12\tx",
                                     "READ\tZD\tAGENTS/ZD/STATUS.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            b4 = io.StringIO()
            with contextlib.redirect_stdout(b4):
                rc4 = check_agent("ZD")
            chk("F3: bogus ATTESTATION mode => rc 2", rc4[0], 2)
            chk("F3: and the offending CELL is named, not just 'you must attest'",
                "must be `manifest-complete`" in b4.getvalue(), True)
            # W1: a desk BOTH over budget AND manifest-defective must show BOTH, not just the cap.
            open(os.path.join(t, "AGENTS", "ZD", "big2.md"), "w").write("x" * (BUDGET_BYTES + 10))
            READS_TSV = _fixture(t, [AZ,
                                     "READ\tZD\tAGENTS/ZD/big2.md\twhole\ts\tZD\t2026-09-12\t-",
                                     "READ\tZD\tAGENTS/ZD/gone2.md\twhole\ts\tZD\t2026-09-12\t-"], {})
            b5 = io.StringIO()
            with contextlib.redirect_stdout(b5):
                main(["x", "--fleet"])
            chk("W1: over-budget AND manifest-defective shows the cap mark AND the defect label",
                "🟠 ZD" in b5.getvalue() and "MANIFEST DEFECT" in b5.getvalue(), True)
            chk("A2: an OVER-BUDGET desk keeps its cap mark (🟠), not ⛔",
                "🟠 ZD" in buf2.getvalue() and "⛔ ZD" not in buf2.getvalue(), True)
        finally:
            READS_TSV, ROOT = sav_r2, sav_root2

        # END-TO-END rc contract, both directions (the verdict, not just the parser).
        sav_r, sav_root = READS_TSV, ROOT
        try:
            ROOT = t
            READS_TSV = _fixture(t, [A, "READ\tD\tsmall.md\twhole\ts1\tD\t2026-09-12\t-"],
                                 {"small.md": 100})
            chk("E2E clean => rc 0", check_agent("D", quiet=True)[0], 0)
            READS_TSV = _fixture(t, [A, "READ\tD\thuge.tsv\twhole\ts1\tD\t2026-09-12\t-"],
                                 {"huge.tsv": CAP_BYTES + 5000})
            chk("E2E over cap => rc 1", check_agent("D", quiet=True)[0], 1)
            READS_TSV = _fixture(t, [A, "READ\tD\tgone.md\twhole\ts1\tD\t2026-09-12\t-"], {})
            chk("E2E manifest defect => rc 1", check_agent("D", quiet=True)[0], 1)
            READS_TSV = _fixture(t, ["READ\tD\tsmall.md\twhole\ts1\tD\t2026-09-12\t-"],
                                 {"small.md": 100})
            chk("E2E unattested => rc 2 (UNKNOWN, never clean)", check_agent("D", quiet=True)[0], 2)
            READS_TSV = _fixture(t, [A], {})
            chk("E2E --require-manifest on an undeclared desk => rc 2",
                check_agent("ZZZ", quiet=True, require_manifest=True)[0], 2)

            # ── RULE 16 CLASS ROWS (DAEDALUS ruling 2026-09-24) — all three branches, PUBLIC path ──
            # CAPABLE: a `whole` class row whose member is over budget is COUNTED, like a single file.
            KA = "ATTESTATION\tKC\t.\tmanifest-complete\ts\tKC\t2026-09-24\tok"
            READS_TSV = _fixture(t, [KA, "READ\tKC\tcls/*/BRIEF.md\twhole\tk1\tKC\t2026-09-24\t-"],
                                 {"cls/a/BRIEF.md": BUDGET_BYTES + 10, "cls/b/BRIEF.md": 100})
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc, kres = check_agent("KC")
            _ko = _kb.getvalue()
            chk("K1 class `whole`: EVERY member is measured (not 0, not 1)", kres[1], 2)
            chk("K1 class `whole`: the over-budget member is COUNTED and drives rc 1",
                (krc, kres[2], len(kres[5])), (1, 1, 0))
            chk("K1 class `whole`: the member >=70% is listed individually under the class row",
                "cls/a/BRIEF.md" in _ko and "CLASS row — cap-bearing PER MEMBER" in _ko, True)
            chk("K1 class `whole`: the rest collapse to one count line, not one line each",
                ("+ 1 member(s) all under 70%" in _ko, "cls/b/BRIEF.md" in _ko), (True, False))
            # CLEAN: the same class, every member small => rc 0 and the collapsed line alone.
            READS_TSV = _fixture(t, [KA, "READ\tKC\tcls/*/BRIEF.md\twhole\tk1\tKC\t2026-09-24\t-"],
                                 {"cls/a/BRIEF.md": 100, "cls/b/BRIEF.md": 100})
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc, kres = check_agent("KC")
            chk("K2 class `whole` CLEAN: all members under budget => rc 0, 2 measured",
                (krc, kres[1], kres[2]), (0, 2, 0))
            chk("K2 class `whole` CLEAN: prints the collapsed count line",
                "2 member(s) all under 70%" in _kb.getvalue(), True)
            # NOT COUNTED: a `grep` class row stays declared-and-visible, whatever its members weigh.
            READS_TSV = _fixture(t, [KA, "READ\tKC\tcls/*/BRIEF.md\tgrep\tk1\tKC\t2026-09-24\t-"],
                                 {"cls/a/BRIEF.md": CAP_BYTES + 10})
            cb, vis, pr, att, _ = declared_reads("KC", READS_TSV, t)
            chk("K3 class `grep`: not cap-bearing, visible, no problem", (len(cb), len(vis), pr), (0, 1, []))
            chk("K3 class `grep`: an over-cap member does NOT move rc", check_agent("KC", quiet=True)[0], 0)
            # EMPTY CLASS ROW — discriminated by GIT HISTORY (lead ruling 2026-09-24). A frozen git
            # repo is built in the tempdir (throwaway; never the project repo) so both branches run
            # against REAL `git log`, not a stub: K4b's glob matched a committed file that is gone
            # today (drained), K4a's glob never matched anything (probable typo).
            import subprocess
            g = os.path.join(t, "gitroot")
            os.makedirs(os.path.join(g, "outbox"), exist_ok=True)
            open(os.path.join(g, "outbox", "REQ-1.md"), "w").write("req")
            _git = ["git", "-C", g, "-c", "user.name=selftest", "-c", "user.email=selftest@invalid",
                    "-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null"]
            _gok = all(subprocess.run(_git + a, capture_output=True).returncode == 0 for a in
                       (["init", "-q"], ["add", "outbox/REQ-1.md"], ["commit", "-q", "-m", "fixture"]))
            os.remove(os.path.join(g, "outbox", "REQ-1.md"))            # drained: history, no file
            chk("K4 fixture: throwaway git repo built (else K4a/K4b certify nothing)", _gok, True)
            ROOT = g
            # K4a — NEVER matched: MANIFEST DEFECT, rc 1 (fail closed, PAT-155).
            READS_TSV = _fixture(g, [KA, "READ\tKC\tnowhere/*/BRIEF.md\twhole\tk1\tKC\t2026-09-24\t-"], {})
            pr = declared_reads("KC", READS_TSV, g)[2]
            chk("K4a never-matched class: typed DEFECT and says NEVER matched",
                [sev for sev, x in pr if "NEVER" in x], [P_DEFECT])
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc, kres = check_agent("KC")
            chk("K4a never-matched class: a manifest defect, rc 1, never a clean zero",
                (krc, len(kres[5]), len(kres[6]), kres[1]), (1, 1, 0, 0))
            chk("K4a never-matched class: says it cannot certify the row",
                "probable typo — cannot certify this row" in _kb.getvalue(), True)
            # K4b — DRAINED (matched historically, empty today): ADVISORY, rc UNCHANGED.
            READS_TSV = _fixture(g, [KA, "READ\tKC\toutbox/REQ-*.md\twhole\tk1\tKC\t2026-09-24\t-"], {})
            pr = declared_reads("KC", READS_TSV, g)[2]
            chk("K4b drained class: typed ADVISORY with the historical count",
                [(sev, "(1 files matched historically)" in x) for sev, x in pr], [(P_ADVISORY, True)])
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc, kres = check_agent("KC")
            chk("K4b drained class: rc 0, counted in advisories, NOT a defect",
                (krc, len(kres[5]), len(kres[6]), kres[1]), (0, 0, 1, 0))
            chk("K4b drained class: prints 'correctly quiet, not counted'",
                "matched 0 files today (1 files matched historically) — correctly quiet, not counted"
                in _kb.getvalue(), True)
            # K4c — history UNAVAILABLE (not a git repo): cannot prove drained => DEFECT, fail closed.
            ROOT = t
            READS_TSV = _fixture(t, [KA, "READ\tKC\toutbox/REQ-*.md\twhole\tk1\tKC\t2026-09-24\t-"], {})
            pr = declared_reads("KC", READS_TSV, t)[2]
            chk("K4c no git history available: DEFECT (never assumed drained)",
                [(sev, "UNAVAILABLE" in x) for sev, x in pr], [(P_DEFECT, True)])

            # ── RULE 20 CHARTER LINE (ruled 2026-09-19) — output-only; rc must NOT follow it ──
            os.makedirs(os.path.join(t, "AGENTS", "KC"), exist_ok=True)
            open(os.path.join(t, "AGENTS", "KC", "CLAUDE.md"), "w").write("c" * (CAP_BYTES + 777))
            READS_TSV = _fixture(t, [KA, "READ\tKC\tcls/*/BRIEF.md\twhole\tk1\tKC\t2026-09-24\t-"],
                                 {"cls/a/BRIEF.md": 100, "cls/b/BRIEF.md": 100})
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc = main(["x", "--agent", "KC"])
            _ko = _kb.getvalue()
            chk("R20 an OVER-CAP charter does NOT move rc (not graded, rule 20)", krc, 0)
            chk("R20 the charter line names the file, its size, and rule 20",
                f"charter AGENTS/KC/CLAUDE.md = {CAP_BYTES + 777:,} B — OUT OF PERIMETER by rule 20" in _ko,
                True)
            chk("R20 machine line carries charter_bytes as its LAST field; over_budget still 0",
                (_ko.strip().splitlines()[-1].endswith(f"charter_bytes={CAP_BYTES + 777}"),
                 " over_budget=0 " in _ko.strip().splitlines()[-1]), (True, True))
            fd = os.path.join(t, "AGENTS", "DAEDALUS")
            os.makedirs(fd, exist_ok=True)
            open(os.path.join(fd, "FLEET_DIRECTORY.md"), "w").write("## ACTIVE\n| KC | desk |\n")
            _kb = io.StringIO()
            with contextlib.redirect_stdout(_kb):
                krc = main(["x", "--fleet"])
            chk("R20 --fleet: per-desk charter line AND a summary that says the totals EXCLUDE charters",
                ("OUT OF PERIMETER by rule 20" in _kb.getvalue(),
                 "EXCLUDE every charter by design" in _kb.getvalue(), krc), (True, True, 0))

            # ── DESK-CHARTER CEILING 50,000 B (WQ-701 A2, Will 2026-11-16; READ_CAP rule 20 amended) ──
            # On the pre-change file CH1/CH2/CH5/CH7 fail by assertion; CH3/CH4 are no-change legs (pass on both);
            # CH6 needs the new function (corrected 2026-11-18: the first comment said every leg failed there).
            _kcc = os.path.join(t, "AGENTS", "KC", "CLAUDE.md")
            _rootc = os.path.join(t, "CLAUDE.md")
            open(_rootc, "w").write("r" * 100)
            def _kc(size, *argv):
                open(_kcc, "w").write("c" * size)
                _b = io.StringIO()
                with contextlib.redirect_stdout(_b):
                    _rc = main(["x", "--agent", "KC", *argv])
                return _rc, _b.getvalue(), _b.getvalue().strip().splitlines()[-1]
            _rc, _o, _ml = _kc(40_000, "--charter-mode", "explicit")
            chk("CH1 explicit: a 40,000 B desk charter is under its ceiling — rc 0, over_budget=0, rotation_due=0, % labelled of ceiling",
                (_rc, " over_budget=0 " in _ml, " rotation_due=0 " in _ml, CHARTER_TAG in _o, "REMOVE" in _o, "80% of ceiling" in _o),
                (0, True, True, True, False, True))
            _rc, _o, _ml = _kc(52_000, "--charter-mode", "explicit")
            chk("CH2 explicit: 52,000 B is over the ceiling — over budget, rc 1, rotation due, named line",
                (_rc, " over_budget=1 " in _ml, " rotation_due=1 " in _ml, "CHARTER-OVER-CEILING [KC]" in _o, "by 2,000 B" in _o),
                (1, True, True, True, True))
            _rc, _o, _ml = _kc(CAP_BYTES + 777, "--charter-mode", "explicit")
            chk("CH3 explicit: over the single-read CAP stays 🔴 and rc 1 (unchanged: one read is cut off)",
                (_rc, " over_cap=1 " in _ml), (1, True))
            _kv = dict(x.split("=", 1) for x in _ml.split() if "=" in x)
            chk("CH9 explicit over the CAP: over_cap <= over_budget <= rotation_due (the order prome_gate checks)",
                int(_kv["over_cap"]) <= int(_kv["over_budget"]) <= int(_kv["rotation_due"]), True)
            _edge = []
            for _sz in (CHARTER_CEILING_BYTES - 1, CHARTER_CEILING_BYTES, CAP_BYTES - 1, CAP_BYTES):
                _r, _x, _l = _kc(_sz, "--charter-mode", "explicit")
                _edge.append((_r, " over_budget=1 " in _l, " over_cap=1 " in _l))
            chk("CH7 boundaries: 49,999 clean · 50,000 over budget · CAP-1 over budget not over cap · CAP over cap",
                _edge, [(0, False, False), (1, True, False), (1, True, False), (1, True, True)])
            _rc, _o, _ml = _kc(CAP_BYTES + 777)
            chk("CH8 default mode over the CAP: charter line says it cannot be read whole; rc unchanged (0)",
                (_rc, "cannot be read whole" in _o), (0, True))
            open(_rootc, "w").write("r" * (BUDGET_BYTES + 10))
            _rc, _o, _ml = _kc(100, "--charter-mode", "explicit")
            chk("CH4 explicit: ROOT CLAUDE.md keeps the 32,550 B budget — over it is still rc 1",
                (_rc, " over_budget=1 " in _ml), (1, True))
            open(_rootc, "w").write("r" * 100)
            _rc, _o, _ml = _kc(52_000)
            _rc2, _o2, _ml2 = _kc(40_000)
            chk("CH5 default mode: the charter line warns over the ceiling and only there; rc 0 both",
                (_rc, "CHARTER-OVER-CEILING: 2,000 B over" in _o, _rc2, "CHARTER-OVER-CEILING" in _o2), (0, True, 0, False))
            chk("CH6 desk charter = AGENTS/<NAME>/CLAUDE.md only (never root, PROME or a sub-agent)",
                [is_desk_charter(os.path.join(ROOT, x)) for x in
                 ("AGENTS/KC/CLAUDE.md", "CLAUDE.md", "PROME/CLAUDE.md", "AGENTS/CARL/sub_agents/DOC/CLAUDE.md")],
                [True, False, False, False])
            # ── ANY MODE (PROME 2026-11-18 on root's letter): a desk charter DECLARED whole is graded at the
            # ceiling in default mode too; a declared SUB-AGENT charter stays at the budget. Watched failing on
            # the 11/18 explicit-only file: CH10 fails there; CH11 passes on both (52,000 B is over either number).
            _saved_reads = READS_TSV
            READS_TSV = _fixture(t, [KA, "READ\tKC\tAGENTS/KC/CLAUDE.md\twhole\tk1\tKC\t2026-11-18\t-"], {})
            _rc, _o, _ml = _kc(40_000)
            chk("CH10 default mode, charter DECLARED whole at 40,000 B: graded at the ceiling, rc 0",
                (_rc, " over_budget=0 " in _ml, "80% of ceiling" in _o), (0, True, True))
            _rc, _o, _ml = _kc(52_000)
            chk("CH11 default mode, charter DECLARED whole at 52,000 B: over budget, rc 1, rotation due",
                (_rc, " over_budget=1 " in _ml, " rotation_due=1 " in _ml), (1, True, True))
            _subc = os.path.join(t, "AGENTS", "KC", "sub_agents", "S", "CLAUDE.md")
            os.makedirs(os.path.dirname(_subc), exist_ok=True)
            open(_subc, "w").write("s" * 40_000)
            READS_TSV = _fixture(t, [KA, "READ\tKC\tAGENTS/KC/sub_agents/S/CLAUDE.md\twhole\tk1\tKC\t2026-11-18\t-"], {})
            _rc, _o, _ml = _kc(100)
            chk("CH12 a declared SUB-AGENT charter at 40,000 B stays graded at the 32,550 B budget (rc 1)",
                (_rc, " over_budget=1 " in _ml, "of budget" in _o), (1, True, True))
            os.remove(_subc)
            READS_TSV = _saved_reads
            os.remove(_rootc)                     # tempdir fixture file, not repo content
            open(_kcc, "w").write("c" * (CAP_BYTES + 777))

            # ── OWNER-DIRECTED NOTICE (L530 open leg / READ_CAP rule 15, 2026-10-08) — PUBLIC path ──
            # Each leg runs on the unpatched file too and FAILS there by assertion (no crash): the
            # notice text, the machine keys and the opt-in flag do not exist before the change.
            def _run(*argv):
                _b = io.StringIO()
                with contextlib.redirect_stdout(_b):
                    _rc = main(["x", *argv])
                return _rc, _b.getvalue(), _b.getvalue().strip().splitlines()[-1]
            OA = "ATTESTATION\tOW\t.\tmanifest-complete\ts\tOW\t2026-10-08\tok"
            OWN = "READ\tOW\tAGENTS/OW/own.md\twhole\tOW:1\tOW\t2026-10-08\t-"
            FOREIGN = "READ\tRD\tAGENTS/OW/reg/T.tsv\twhole\tRD:6b\tRD\t2026-10-08\tanother desk reads it whole"
            sz = {"AGENTS/OW/own.md": 100, "AGENTS/OW/reg/T.tsv": BUDGET_BYTES + 10}
            # N1 ORDINARY (capable): another desk's whole read of an over-budget OW file is NOTICED in
            # OW's run, and OW's own verdict/rc does not move (rule 15: counted in the READER's perimeter).
            READS_TSV = _fixture(t, [OA, OWN, FOREIGN], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N1 notice does NOT move the owner's rc or its own over_budget count",
                (nrc, " over_budget=0 " in nml), (0, True))
            chk("N1 notice names the file, its band and the foreign reader:step",
                ("OWNER-DIRECTED NOTICE [OW]" in nout, "AGENTS/OW/reg/T.tsv" in nout,
                 "← read whole by RD:6b" in nout, "🟠" in nout), (True, True, True, True))
            chk("N1 machine line carries the notice counts; charter_bytes stays LAST",
                ("owner_notices=1 owner_notices_over_budget=1" in nml, nml.split()[-1].startswith("charter_bytes=")),
                (True, True))
            # N2 OPT-IN VARIANT: --owner-notice-blocking makes the owner red and says it is a canon question.
            nrc, nout, nml = _run("--agent", "OW", "--owner-notice-blocking")
            chk("N2 --owner-notice-blocking: rc 1 and labelled a CANON QUESTION, not adopted",
                (nrc, "CANON QUESTION" in nout), (1, True))
            # N3 OVERLAP: the owner reads the file itself AND two foreign readers load it (one concrete,
            # one CLASS row) => ONE line, in the owner's own table, annotated with BOTH readers.
            READS_TSV = _fixture(t, [OA, "READ\tOW\tAGENTS/OW/reg/T.tsv\twhole\tOW:2\tOW\t2026-10-08\t-",
                                     FOREIGN, "READ\tR2\tAGENTS/*/reg/T.tsv\twhole\tR2:3\tR2\t2026-10-08\tclass"], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N3 overlap: annotated once in the owner's own row with BOTH foreign readers",
                "ALSO read whole by R2:3, RD:6b" in nout or "ALSO read whole by RD:6b, R2:3" in nout, True)
            chk("N3 overlap: never repeated in the notice (file printed once; owner_notices=0)",
                (nout.count("AGENTS/OW/reg/T.tsv"), "owner_notices=0 " in nml), (1, True))
            # N4 CLEAN: no foreign cap-bearing read => an explicit clean line, never silence.
            READS_TSV = _fixture(t, [OA, OWN], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N4 clean: explicit clean notice line and owner_notices=0",
                ("no file under AGENTS/OW/ is loaded whole by another desk" in nout,
                 "owner_notices=0 owner_notices_over_budget=0" in nml), (True, True))
            # N5 WRONG OWNER: an `owner` column that disagrees with the path is REPORTED, never attributed;
            # a sub-agent's subtree belongs to the sub-agent, not the parent.
            man = os.path.join(t, "READS_owner.tsv")
            open(man, "w", encoding="utf-8").write(
                "row_kind\treader\tpath\tmode\tsource_boot_step\tdeclared_by\tdeclared_on\tnotes\towner\n"
                f"{OA}\tOW\n{OWN}\tOW\n"
                "READ\tRD\tAGENTS/OW/x.md\twhole\tRD:7\tRD\t2026-10-08\t-\tZZ\n"
                "READ\tRD\tAGENTS/OW/sub_agents/S/y.md\twhole\tRD:8\tRD\t2026-10-08\t-\t\n")
            for rel in ("AGENTS/OW/x.md", "AGENTS/OW/sub_agents/S/y.md", "AGENTS/OW/sub_agents/S/CLAUDE.md"):
                os.makedirs(os.path.dirname(os.path.join(t, rel)), exist_ok=True)
                open(os.path.join(t, rel), "w").write("y" * 50)
            READS_TSV = man
            nrc, nout, nml = _run("--agent", "OW")
            chk("N5 owner-column/path disagreement REPORTED and not attributed (owner_notices=0)",
                ("OWNER/PATH DISAGREE" in nout and "AGENTS/OW/x.md" in nout, "owner_notices=0 " in nml),
                (True, True))
            chk("N5 CHARTERED sub-agent subtree NOT attributed to the parent desk",
                "sub_agents/S/y.md" in nout, False)
            # N9 W1 CHARTERLESS SUB-AGENT DIR (capable): S2 has no CLAUDE.md, so it is no desk and its
            # file stays with OW — the foreign read is NOTICED, never a false clean line.
            rel9 = "AGENTS/OW/sub_agents/S2/z.md"
            os.makedirs(os.path.dirname(os.path.join(t, rel9)), exist_ok=True)
            open(os.path.join(t, rel9), "w").write("z" * (BUDGET_BYTES + 5))
            READS_TSV = _fixture(t, [OA, OWN, f"READ\tRD\t{rel9}\twhole\tRD:10\tRD\t2026-10-08\t-"], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N9 charterless sub_agents/<S2>/ file read whole by another desk: NOTICED, no clean line",
                (rel9 in nout, "is loaded whole by another desk" in nout,
                 "owner_notices=1 owner_notices_over_budget=1" in nml), (True, False, True))
            # N10 W2 DIRECTORY ROW: a foreign whole row naming a DIRECTORY under OW is not 'DOES NOT EXIST'.
            os.makedirs(os.path.join(t, "AGENTS/OW/adir"), exist_ok=True)
            READS_TSV = _fixture(t, [OA, OWN, "READ\tRD\tAGENTS/OW/adir\twhole\tRD:11\tRD\t2026-10-08\t-"], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N10 foreign whole row naming a directory: no DOES NOT EXIST, owner_notices=0, rc 0",
                ("DOES NOT EXIST" in nout, "owner_notices=0 " in nml, nrc), (False, True, 0))
            # N6 MISSING FILE: a foreign concrete row pointing at a file that is gone prints as the
            # reader's defect, never as 0 B, and is not counted over budget.
            READS_TSV = _fixture(t, [OA, OWN, "READ\tRD\tAGENTS/OW/gone.tsv\twhole\tRD:9\tRD\t2026-10-08\t-"], sz)
            nrc, nout, nml = _run("--agent", "OW")
            chk("N6 missing foreign file: DOES NOT EXIST line, counted 1 notice / 0 over budget, rc 0",
                ("AGENTS/OW/gone.tsv" in nout and "DOES NOT EXIST" in nout,
                 "owner_notices=1 owner_notices_over_budget=0" in nml, nrc), (True, True, 0))
            # N7 MANIFEST UNAVAILABLE AT NOTICE TIME (concurrent writer): UNKNOWN, fail-closed wording,
            # never a clean line; the default rc is unchanged, the opt-in variant goes to rc 2.
            READS_TSV = _fixture(t, [OA, OWN], sz)
            _real_lr, _calls = load_reads, []
            def _flaky(path=None):
                _calls.append(1)
                return _real_lr(path) if len(_calls) == 1 else (None, "manifest mid-write (test)")
            globals()["load_reads"] = _flaky
            try:
                nrc, nout, nml = _run("--agent", "OW")
                _calls.clear()
                brc, _bo, _bm = _run("--agent", "OW", "--owner-notice-blocking")
            finally:
                globals()["load_reads"] = _real_lr
            chk("N7 unreadable manifest at notice time: UNKNOWN printed, machine UNKNOWN, no clean line",
                ("OWNER-DIRECTED NOTICE UNKNOWN [OW]" in nout, "owner_notices=UNKNOWN" in nml,
                 "is loaded whole by another desk" in nout), (True, True, False))
            chk("N7 ...default rc unchanged (0); opt-in blocking variant fails closed to rc 2",
                (nrc, brc), (0, 2))
            # N8 USAGE: the opt-in flag is --agent only.
            nrc, nout, _nml = _run("--fleet", "--owner-notice-blocking")
            chk("N8 --owner-notice-blocking without --agent is a USAGE error, rc 2",
                (nrc, "requires --agent" in nout), (2, True))
        finally:
            READS_TSV, ROOT = sav_r, sav_root

    # H1–H4 — the charter HEURISTIC (2026-10-22, bank-cluster review): both directions per rule.
    global desk_home
    sav_home = desk_home
    try:
        with tempfile.TemporaryDirectory() as t:
            for f in ("STATUS.md", "MEMORY.md", "CHANGELOG.md", "TRIGGERS.tsv", "LOG.tsv", "OTHER.md"):
                open(os.path.join(t, f), "w").write("x")
            desk_home = lambda _n: t

            def _heur(body):
                open(os.path.join(t, "CLAUDE.md"), "w").write("# D\n## BOOT\n" + body + "\n")
                return sorted(os.path.basename(k) for k in boot_reads("D")[0])
            chk("H1 locative 'at the top' after the token keeps a WHOLE read (WAL MEMORY.md)",
                "MEMORY.md" in _heur("3. **Read `MEMORY.md`** — the handoff and next steps are at the top; history is archived."), True)
            chk("H2 'the TOP 2–3 entries' after the token still SCOPES the read (RED CHANGELOG)",
                "CHANGELOG.md" in _heur("4. **Read `CHANGELOG.md`** — the TOP 2–3 entries (newest-first)."), False)
            chk("H3 a long read list keeps its tail past 160 chars of the verb (FLG TRIGGERS.tsv)",
                "TRIGGERS.tsv" in _heur("1. **Read** `STATUS.md` (" + "identify the runtime, model and tools, and record them; " * 3 + ") → `TRIGGERS.tsv`"), True)
            chk("H4 the chain stops at a sentence end (CREED 'Grade against' shape)",
                "OTHER.md" in _heur("4b. **Scan `STATUS.md` now, at boot — not at closeout.** " + "An overdue row is information this session needs before it works; " * 2 + "Grade against `OTHER.md`."), False)
    finally:
        desk_home = sav_home

    total = ok + len(fail)
    if total != EXPECTED_LEGS:
        fail.append(f"SUITE SIZE CHANGED: {total} leg(s) ran, EXPECTED_LEGS says {EXPECTED_LEGS}. "
                    f"A deleted or unreachable leg is invisible in a self-reported count (PAT-172) — "
                    f"if you added or removed legs deliberately, update EXPECTED_LEGS in the same edit.")
    for f in fail:
        print(f"  ❌ {f}")
    print(f"{'✅' if not fail else '❌'} READ-CAP SELFTEST {ok}/{total} leg(s) pass "
          f"(R7-stage-2 manifest consumer: C1–C12 + N1–N8 owner notice + rc contract, frozen tempdir fixtures)")
    return 0 if not fail else 1


# ── THE MACHINE-READABLE REASON CHANNEL (2026-09-14, DOCKET L355 conditions C1/C3) ───────────
# WHY THIS EXISTS AND WHY A PROSE SUMMARY IS NOT IT. scripts/validate_all.py's D1 leg ran this
# tool, matched a regex against the TOTALS SENTENCE, and decided PASS/ADVISORY from the two
# numbers it found. That is re-deriving a REASON from a RESULT. With an identical
# "0/37 over BUDGET" summary the child's rc 0, 1 and 2 are three different worlds, and the
# summary is byte-identical in all three — so a MISSING DECLARED FILE (manifest defect, rc 1,
# zero over-budget desks) rendered as PASS. The counts were true; the verdict was invented.
#
# ⛔ THE RULE THIS ENCODES: pass the reason ACROSS the boundary; never re-derive it from prose on
# the far side. A three-state rc carrying a one-bit reason is not a contract, it is a guess with
# an exit code attached.
#
# CONTRACT — one line, last line of output, stable key=value pairs, never localised, never
# reordered by content. `assessed` GATES EVERY OTHER COUNT: assessed=0 means no number on this
# line was earned and a consumer MUST NOT read one (the same discipline as the fleet totals
# suppression added 2026-09-12 — a number is never printed where it cannot be earned, and never
# BELIEVED where it could not be). Keys may be ADDED; existing keys never change meaning.
RESULT_PREFIX = "READ-CAP-RESULT v1"


def _result_line(mode, rc, assessed, **counts):
    parts = [RESULT_PREFIX, f"mode={mode}", f"rc={rc}", f"assessed={assessed}"]
    parts += [f"{k}={v}" for k, v in counts.items()]
    return " ".join(parts)


def main(argv):
    args = argv[1:]
    if "--selftest" in args:
        return selftest()
    # HIDDEN TEST OVERRIDE (2026-09-24, rule 16 build): `--reads-path FILE` points the consumer at a
    # manifest COPY so a capable case can be constructed without editing PROME's live registry (no
    # desk may write inside PROME/). For tests ONLY — never cite a verdict produced under it. It
    # announces itself on STDERR so the stdout contract (one READ-CAP-RESULT last line) is untouched.
    if "--reads-path" in args:
        global READS_TSV
        i = args.index("--reads-path")
        if i + 1 >= len(args):
            print("READ-CAP 2 USAGE: --reads-path needs a FILE"); return 2
        READS_TSV = os.path.abspath(args[i + 1])
        args = args[:i] + args[i + 2:]
        print(f"⚠️  TEST OVERRIDE: manifest = {READS_TSV} (NOT PROME/registry/READS.tsv) — "
              f"no verdict from this run is citable", file=sys.stderr)
    charter_mode = "unspecified"
    if "--charter-mode" in args:
        i = args.index("--charter-mode")
        if (args.count("--charter-mode") != 1 or i + 1 >= len(args) or args[i + 1] not in ("explicit", "injected", "unspecified")
                or "--agent" not in args or "--fleet" in args):
            print("READ-CAP 2 USAGE: --charter-mode explicit|injected|unspecified requires --agent")
            return 2
        charter_mode = args[i + 1]
        args = args[:i] + args[i + 2:]
    require_manifest = "--require-manifest" in args
    if require_manifest:
        args = [a for a in args if a != "--require-manifest"]
    owner_notice_blocking = "--owner-notice-blocking" in args
    if owner_notice_blocking:
        if "--agent" not in args or "--fleet" in args:
            print("READ-CAP 2 USAGE: --owner-notice-blocking requires --agent (opt-in canon-question variant)")
            return 2
        args = [a for a in args if a != "--owner-notice-blocking"]
    if "--agent" in args:
        name = args[args.index("--agent") + 1]
        rc, res = check_agent(name, require_manifest=require_manifest, charter_mode=charter_mode,
                              owner_notice_blocking=owner_notice_blocking)
        if res is None:
            # rc 2: nothing was assessed. Every count below is ZERO because it is UNEARNED, not
            # because it is clean, and `assessed=0` is the flag that says so.
            _cb = charter_info(name)[1]
            print(_result_line("agent", rc, 0, desk=name, reads=0, over_budget=0, over_cap=0,
                               manifest_defects=0, advisories=0, generated_flagged=0,
                               rotation_due=0, active_decisions_over_budget=0,
                               charter_mode=charter_mode, charter_reads=0,
                               owner_notices=0, owner_notices_over_budget=0,
                               charter_bytes=_cb if _cb is not None else "NA"))
        else:
            _, n, nb, nc, _rows, defs, advs, gen, _cb = res
            _on = check_agent.owner_notice or "UNKNOWN"
            print(_result_line("agent", rc, 1, desk=name, reads=n, over_budget=nb, over_cap=nc,
                               manifest_defects=len(defs), advisories=len(advs),
                               generated_flagged=len(gen),
                               # a desk charter is rotation-due only at/over its ceiling, so the
                               # over_cap <= over_budget <= rotation_due order prome_gate checks holds
                               rotation_due=sum((r[2] >= CHARTER_CEILING_BYTES) if CHARTER_TAG in r[4]
                                                else (r[2] >= BUDGET_BYTES * ROTATE_AT) for r in _rows),
                               active_decisions_over_budget=int(any(
                                   r[1] == "PROME/ACTIVE_DECISIONS.md" and r[2] >= BUDGET_BYTES
                                   for r in _rows)),
                               charter_mode=charter_mode,
                               charter_reads=2 if charter_mode == "explicit" else 0,
                               # APPENDED 2026-10-08 (L530 owner notice, rule 15). NOT graded
                               # counts — they never move rc unless --owner-notice-blocking is set.
                               owner_notices=(_on if _on == "UNKNOWN" else _on[0]),
                               owner_notices_over_budget=(_on if _on == "UNKNOWN" else _on[1]),
                               # APPENDED 2026-09-24 (rule 20). A MEASUREMENT, not a graded count —
                               # it never moves rc. Consumers verified key=value, not positional:
                               # validate_all.parse_rc_result, prome_gate.coverage_result.
                               charter_bytes=_cb if _cb is not None else "NA"))
        return rc
    if "--fleet" in args:
        desks = fleet_desks()
        if not desks:
            print("READ-CAP 2 CANNOT-EVALUATE: FLEET_DIRECTORY.md unreadable — regenerate it")
            print(_result_line("fleet", 2, 0, desks=0, cannot_evaluate=0, desks_over_budget=0,
                               desks_over_cap=0, desks_with_manifest_defect=0,
                               desks_with_advisory=0, generated_flagged=0))
            return 2
        print(f"READ-CAP FLEET — cap {CAP_BYTES:,} B · budget {BUDGET_BYTES:,} B · {len(desks)} active+tier-2 desks · "
              f"perimeter per desk = heuristic boot-read set (see --agent for each)")
        print(f"  {'desk':10}{'reads':>6}{'>budget':>9}{'>cap':>6}  worst file (% is of BUDGET — the number the verdict grades)")
        tot_b = tot_c = tot_def = tot_adv = tot_gen = tot_unfinished = 0; bad = []; cant = []
        for d in desks:
            rc, res = check_agent(d, quiet=True)
            if res is None:
                # A2 (CODEX finding 3): rc 2 desks were already collected here, but a desk with an
                # rc 1 MANIFEST DEFECT returned a result whose over-budget COUNTS were zero, and the
                # fleet verdict was computed from those counts alone — so a missing declared file or
                # an invalid mode rendered as a GREEN, ZERO-READ row. A desk we could not assess must
                # never read greener in --fleet than it does in --agent.
                cant.append(d); continue
            name, n, nb, nc, rows, probs, advs, gen, _cb = res
            tot_b += (nb > 0); tot_c += (nc > 0)
            tot_def += (len(probs) > 0); tot_adv += (len(advs) > 0); tot_gen += len(gen)
            # PAT-176: how many desks hold a boot read that is above rule 5's STOP threshold —
            # i.e. mid-rotation, whether or not it is over budget. `_r[2]` is the measured size.
            tot_unfinished += any(in_ambiguous_band(_r[2]) for _r in rows)
            worst = rows[0] if rows else None
            w = f"{worst[1]} {worst[3]:.0%} of budget" if worst else "—"
            mark = "🔴" if nc else ("🟠" if nb else "✅")
            # ⚠️ ONLY when there is no CAP finding to show. rc is 1 for ANY finding, so an
            # unguarded `if rc` overwrote 🟠/🔴 on every over-BUDGET desk and destroyed the
            # cap/manifest distinction this mark exists to make — a defect I introduced in the
            # CODEX repair and caught by READING THE ROWS, not the rc. My own A2 leg asserted the
            # new label appeared and the rc propagated; it never asserted the MARK of a desk whose
            # rc came from a CAP breach. Testing what I added, not what I broke.
            if probs and not nb:
                mark = "⛔"           # a manifest defect, with no cap finding to display
            print(f"  {mark} {name:8}{n:>6}{nb:>9}{nc:>6}  {w}"
                  + ("   MANIFEST DEFECT — see `--agent " + name + "`" if probs else ""))
            print(f"      ℹ️  {charter_line(name)}")           # rule 20, per desk
            # W1: the label is keyed on `probs` ALONE, not `probs and not nb` — a desk that is
            # BOTH over budget and manifest-defective showed a plain 🟠 and the defect vanished,
            # sending the owner to apply a rotation remedy to a declaration defect.
            if nb or rc: bad.append(name)
        # ❌F2 (cold read, 2026-09-12): this line printed "0/37 · 0/37" for a run that assessed
        # NOTHING. One malformed row in a manifest PROME edits live sends EVERY desk to `cant`,
        # and the totals still read green — while scripts/validate_all.py's D1 leg parses THIS
        # STRING and never inspects the returncode, so a registered fleet check reported PASS.
        # ⛔ The repair for the false-green class introduced a false green one surface downstream.
        # Totals are now stated over what was ACTUALLY ASSESSED, and are SUPPRESSED entirely when
        # nothing was — a number is never printed where it cannot be earned.
        n_assessed = len(desks) - len(cant)
        if n_assessed == 0:
            print(f"\n  ⛔ NO DESK WAS ASSESSED — {len(cant)}/{len(desks)} CANNOT-EVALUATE. No totals are "
                  f"printed, because none can be earned from this run.\n"
                  f"     Most likely cause: {os.path.relpath(READS_TSV, ROOT)} is unreadable or "
                  f"half-written — check THAT ONE FILE first, not {len(desks)} desks. "
                  f"Run `--agent <NAME>` on any one of them for the reason.")
        else:
            print(f"\n  desks with ≥1 boot read over BUDGET: {tot_b}/{n_assessed} · over the CAP: "
                  f"{tot_c}/{n_assessed}" + (f"   (of {n_assessed} ASSESSED, not {len(desks)} — "
                  f"{len(cant)} CANNOT-EVALUATE: {', '.join(cant)})" if cant else ""))
        # RULE 20 — the fleet summary states what the totals above EXCLUDE. Measured over EVERY
        # desk (a charter's size does not depend on whether the desk could be assessed).
        _ch = [(d, charter_info(d)[1]) for d in desks]
        _chm = [(d, b) for d, b in _ch if b is not None]
        if _chm:
            _big = max(_chm, key=lambda x: x[1])
            print(f"  ℹ️  charters: {len(_chm)}/{len(desks)} measured, {sum(b for _d, b in _chm):,} B total, "
                  f"largest {_big[0]} {_big[1]:,} B — OUT OF PERIMETER by rule 20 (harness-injected, context "
                  f"cost not truncation; not graded here; composite-injection advisory is PROME/Will's). "
                  f"⛔ The over-BUDGET/over-CAP totals above EXCLUDE every charter by design — they are "
                  f"NOT a clean-charter verdict." + (f" ABSENT: {', '.join(d for d, b in _ch if b is None)}."
                                                     if len(_chm) < len(desks) else ""))
        if tot_adv:
            print(f"  ℹ️  {tot_adv} desk(s) carry an ADVISORY reading this check will not adjudicate "
                  f"(`--agent <NAME>` for the text). ⛔ Advisories do NOT drive rc — a refusal to "
                  f"adjudicate cannot be a blocking verdict (severity split 2026-09-14, DOCKET L354).")
        if tot_unfinished:
            print(f"  ↳ {tot_unfinished} desk(s) hold a boot read in the 70–75% BAND — rc 0, unflagged, and "
                  f"NOT a completed rotation if the surface was just rotated (rule 5 stops at <70% = "
                  f"{int(BUDGET_BYTES * ROTATE_TO):,} B). ⛔ This is the band both DAEDALUS and RED stopped in "
                  f"on 2026-09-14 and called done; `--agent <NAME>` prints the bytes owed (PAT-176).")
        if tot_gen:
            print(f"  ℹ️  {tot_gen} flagged read(s) are GENERATED projections — those flags route to the "
                  f"SOURCE surface's owner, not to the reader's desk (`--agent <NAME>` names the target).")
        rc_fleet = 2 if cant else (1 if bad else 0)
        print(_result_line("fleet", rc_fleet, n_assessed, desks=len(desks),
                           cannot_evaluate=len(cant), desks_over_budget=tot_b,
                           desks_over_cap=tot_c, desks_with_manifest_defect=tot_def,
                           desks_with_advisory=tot_adv, generated_flagged=tot_gen,
                           desks_above_stop_threshold=tot_unfinished))
        return rc_fleet
    # explicit files (legacy form)
    paths = args
    # UNKNOWN FLAG GUARD (2026-09-03, Codex/PROME: `--all` fell through to this legacy path, was read
    # as a FILENAME, and died "CANNOT-EVALUATE (FileNotFoundError)" — a usage error dressed as an
    # instrument failure, which then became "UNKNOWN until this runs" in a fleet audit). Any `--flag`
    # that is not a mode is a usage error, named, rc 2. Modes: --agent NAME · --fleet · [FILE ...].
    unknown = [a for a in paths if a.startswith("--")]
    if unknown:
        print(f"READ-CAP 2 USAGE: unknown flag(s) {', '.join(unknown)} — modes are `--agent <NAME>` "
              f"[--require-manifest], `--fleet`, `--selftest`, or explicit file paths; there is no "
              f"`--all` (fleet mode is `--fleet`)")
        return 2
    if not paths:
        print(__doc__); return 2
    rc = 0
    for p in paths:
        try:
            b = os.path.getsize(p)
        except OSError as e:
            print(f"READ-CAP 2 CANNOT-EVALUATE: {p} ({e.__class__.__name__})"); return 2
        mark, util, why = grade(b)
        print(f"  {mark} {os.path.relpath(p, ROOT):<50}{b:>9,} B  {util:>5.0%} of budget  {why}")
        rc = max(rc, 1 if mark in ("🔴", "🟠") else 0)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv))
