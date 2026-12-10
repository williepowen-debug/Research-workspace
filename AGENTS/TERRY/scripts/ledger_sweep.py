#!/usr/bin/env python3
"""
TERRY ledger sweep — catches the two drift classes that bit this desk 5x on 2026-07-30.

WHY THIS EXISTS
---------------
Every correction pass this desk runs updates the NARRATIVE surfaces (STATUS banners,
the card body, POSTMORTEMS, MEMORY) and forgets the LEDGERS (SETUPS.tsv, PAPER_BOOK.tsv,
setups/INDEX.md, TRADE_BOOK.md). That is `finding_ledger_drift_behind_narrative` and
`finding_state_token_sweep_all_surfaces`, and it recurred FIVE times in a single session:

  1. SIGNALS.tsv carried a 5/15 vintage for 7 days while the banner said "decay discharged"
  2. diesel verdict moved to NO AT THIS PRICE on the card; 3 ledgers still said CONDITIONAL
  3. VIXCS corrections (18.71 / 1.0888 / beta 0.28 / n=2) never reached SETUPS.tsv row 8,
     PAPER_BOOK.tsv PB-0003, or the STATUS BOTTOM LINE
  4. TRY-FIRE-001 carried "HY OAS 269, moved AWAY" for 9 days while the gate was crossing
  5. found BY THIS SCRIPT while building it: the diesel card's own HEADER verdict still
     said CONDITIONAL after the ledgers had been swept to NO AT THIS PRICE

Detection was never the gap — INVOCATION was. So this runs at boot and at closeout, and it
EXITS 1 on any finding. It is a guard; a guard that fails quietly is worse than no guard
(`finding_test_the_guard_not_just_the_guarded`), hence --selftest injects synthetic defects
and asserts they are caught.

THE THREE CHECKS
----------------
C. CARD HEADER vs ITS OWN BODY — does a card's body declare a verdict its header never
   learned? Runs FIRST because it is where the drift starts, and check A is structurally
   blind to it: on 7/30 at 12:35 the header AND all three ledgers agreed on CONDITIONAL
   while the body twice declared "VERDICT: NO AT THIS PRICE". Unanimous agreement on a
   stale value is exactly what a consistency check cannot see.

A. STATE AGREEMENT — for each setup_id, does every surface claim the same state?
   Matched on the KEY (setup_id), never a substring (`finding_reconcile_match_on_key_not_substring`
   — bare-numeric matching is what gave consumer_check.py ~123 false positives on "0.28").

B. SUPERSEDED-VALUE DRIFT — values you corrected (`label ~~old~~ -> new`) in recent TERRY
   commits that are still asserted NAKED somewhere else. Derived from the git diff, so it
   needs no register and no discipline. Returns (label, value) PAIRS: matching a bare
   number is the defect itself, since "0.53" is simultaneously a withdrawn beta and a real
   25C leg fill price.

CONVENTIONS THIS ENCODES (they are load-bearing — see --explain)
  * A card's FIRST "**Terry verdict:**" is its CURRENT state. Later in-body verdict lines
    are dated history and are ignored.
  * ~~Struck text~~ is history everywhere. Stripped before any state match.
  * "(was X)" / "(previously X)" parentheticals are history. Stripped.
  * TRADE_BOOK.md is a dated ledger: only the LAST row naming a setup_id is a state claim.
  * States are matched CASE-SENSITIVELY. A lowercase "conditional" is prose, not a claim.
  * Hyphenated compounds are different nouns: GATE-CLOSED is not a CLOSED card.
  * A current state is a declaration prefix; trailing narrative cannot donate state.
  * MGMT identity fields participate in A/D/F. Shared cards declare Current state [ID]
    separately for each ID. Check C's narrative comparison remains TRY-card-only.

NEVER silence a finding by widening COMPATIBLE — that is relaxing a guard to make it pass,
the move root rule #6's break test forbids. Either the surfaces disagree (fix them) or the
normalizer is wrong (fix it, and add the case to --selftest).

Usage:
  (cd "$(git rev-parse --show-toplevel)" && python3 AGENTS/TERRY/scripts/ledger_sweep.py)
  ... --since "3 days ago"    # widen check B's commit window (default: 2 days ago)
  ... --selftest              # synthetic bad-input injection + live run
  ... --explain               # print the conventions above and exit
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from inbox_paths import packet_paths

# ---------------------------------------------------------------- surfaces

TERRY = Path("AGENTS/TERRY")
SETUPS_TSV = TERRY / "SETUPS.tsv"
INDEX_MD = TERRY / "setups" / "INDEX.md"
TRADE_BOOK = TERRY / "TRADE_BOOK.md"
CARD_DIR = TERRY / "setups"

# Surfaces swept by check B. Ledgers first — they are the ones that rot.
# 🔴 CARDS ADDED 2026-08-04 — check B had the SAME blind spot check E was built
# without: it swept the ledgers and never the cards. Found the day before the
# VIXCS resolve, and it was load-bearing — `VIOLET_prefomc-vix-callspread` §11.D-1
# still asserted the SUPERSEDED `beta ~0.28` (true value ~0.6 at that card's 9->6
# DTE), and §11.D-1 is *precisely what row 3 of the pre-registered 8/5 evaluation
# grades*. The withdrawn number was invisible to a guard reporting CLEAN, on the
# one surface a dated obligation was about to be resolved against.
# ⇒ A ledger rots quietly; a CARD rots while someone is about to trade off it.
DRIFT_SURFACES = [
    *sorted((Path("AGENTS/TERRY") / "setups").glob("*.md")),
    TERRY / "SETUPS.tsv",
    TERRY / "PAPER_BOOK.tsv",
    TERRY / "SIGNALS.tsv",
    TERRY / "STATUS.md",
    TERRY / "TRADE_BOOK.md",
    TERRY / "POSTMORTEMS.md",
    TERRY / "MEMORY.md",
    TERRY / "setups" / "INDEX.md",
]

# ---------------------------------------------------------------- state vocab
# ORDER MATTERS: most-terminal / most-specific first, so that a cell reading
# "NO AT THIS PRICE (was CONDITIONAL)" resolves to NO_AT_THIS_PRICE, not CONDITIONAL.
# The (?<!-) guards matter: "GATE-CLOSED/ADJUDICATION-PENDING" describes the GATE, not the
# card, and "0-fired" is a count. A hyphenated compound is a different noun — reading the
# state out of one is the substring error this whole script exists to prevent.
#
# 🔴 `DEAD` WAS MISSING UNTIL 2026-08-04, and its absence is why the TRY-FIRE-005
# defect survived. On 8/4 `SETUPS.tsv` read `CONDITIONAL || SHELVED` while
# `INDEX.md` read `🔴 DEAD — terminal, killed by its own kill rule`. SHELVED parsed;
# DEAD did not. Check A needs >=2 surfaces carrying a state to compare, so with one
# side parsing to None it returned ZERO findings — and printed ✓.
# ★ An unknown state word does not make a surface DISAGREE; it makes the surface
#   VANISH. The more terminal and unusual the state, the likelier it drops out —
#   exactly backwards from where the risk is. See check F, which now catches the
#   general case so the next missing word is found without knowing it in advance.
STATES: list[tuple[str, str]] = [
    (r"NO\s+AT\s+THIS\s+PRICE", "NO_AT_THIS_PRICE"),
    # ⚠️ TRAILING guard too, and it was needed IMMEDIATELY. Adding DEAD with only the
    # leading `(?<!-)` produced a false positive on its FIRST live run: TRY-FIRE-007's
    # INDEX cell reads "005 is DEAD-terminal per its own kill rule" — a state word
    # about a DIFFERENT card — and DEAD outranks CONDITIONAL, so 007 was reported as
    # disagreeing with itself. `(?!-)` clears it while 005's own cells still parse
    # ("DEAD —" em-dash, "DEAD (terminal)", "DEAD / TERMINAL"). This is the same
    # hyphenated-compound class this block already warns about for GATE-CLOSED.
    # Current-state prefixes now delimit attribution; foreign state words in
    # trailing narrative are not candidates. Keep the vocabulary/guards unchanged.
    (r"(?<!-)\bDEAD\b(?!-)", "DEAD"),
    (r"(?<!-)\bCLOSED\b", "CLOSED"),
    # 🔴 DELIBERATELY *NOT* ADDED: SUPERSEDED / EXPIRED / PENDING / APPROVED / PROPOSED /
    # REJECTED / DRAFT — TRADE_BOOK.md's own documented Status Values. I added all seven
    # to clear a check-F finding and it REGRESSED the sweep on its first run:
    # TRY-BRENT-USOARM began reporting SUPERSEDED, because that card's header contains the
    # ordinary English "✅ SUPERSEDED by the 12:24 chain" — a claim about a stale GRADE,
    # not about the card — and SUPERSEDED outranked its real CONDITIONAL.
    # ★ THE RULE THIS BUYS: this vocabulary may only contain words this desk uses AS A
    #   STATE CLAIM. Those seven double as ordinary prose verbs in almost every cell we
    #   write, so admitting them trades a silent MISS for a confident WRONG ANSWER —
    #   strictly worse. Widening the vocabulary to clear a finding is the same move as
    #   widening COMPATIBLE, which this file forbids by name.
    # ⇒ The correct response to a check-F finding is to fix the SURFACE or the EXTRACTOR
    #   (as was done for TRADE_BOOK's column index and the card-dialect regex), or to
    #   leave it flagged for a human. Check F's job is to SURFACE unreadable claims, never
    #   to be silenced by teaching the parser to guess.
    (r"\bLAPSED\b", "LAPSED"),
    (r"\bRETIRED\b", "RETIRED"),
    (r"\bPARKED\b", "PARKED"),
    (r"\bSHELVED\b", "SHELVED"),
    (r"\bDORMANT\b", "DORMANT"),
    (r"NO[\s-]+FIRE\b", "NO_FIRE"),
    (r"(?<!-)\bFIRED\b", "FIRED"),
    (r"\bARMABLE\b", "ARMABLE"),
    (r"\bARMED\b", "ARMED"),
    (r"NO\s+TRADE\b", "NO_TRADE"),
    # 🔴 DECISION-READY TRIED AND REVERTED, 2026-08-04 15:52 — the SECOND time today a
    # vocabulary addition regressed the sweep, and the reason is different from the first.
    # Check F correctly flagged TRY-RESHAPE-BC as carrying an unreadable state, and
    # DECISION-READY passed the prose test cleanly (uppercase 12x, only ever a state;
    # lowercase 14x, only ever prose). Adding it still broke things: cards are written
    # "CONDITIONAL — DECISION-READY, UNARMED", so the new token collided with an existing
    # one and check A reported TRY-BRENT-USOARM and TRY-FIRE-007 as disagreeing with
    # themselves. They do not disagree — they say ONE state in TWO words at different
    # granularity.
    # ★ THE REAL DEFECT IS IN THE SURFACES, NOT THE VOCABULARY: SETUPS.tsv writes bare
    #   "DECISION-READY" where the cards write "CONDITIONAL". Normalise the WORDING and
    #   the token becomes safe to add. Doing that at 15:52 with a 16:15 gate live is how
    #   a cosmetic fix breaks a trading surface, so it is deferred, not forgotten.
    # ⛔ And adding (CONDITIONAL, DECISION_READY) to COMPATIBLE would have been the
    #   forbidden move by name — teaching the checker that two words mean the same thing
    #   instead of making the ledgers say the same thing.
    (r"\bCONDITIONAL\b", "CONDITIONAL"),
    (r"\bSTAGED\b", "STAGED"),
    (r"\bCLEAN\b", "CLEAN"),
]

# States that legitimately coexist across surfaces: one describes the CARD's verdict,
# the other the POSITION's lifecycle. Pairs here are not reported as disagreement.
COMPATIBLE: set[frozenset[str]] = {
    frozenset({"FIRED", "CLEAN"}),          # fired card keeps its CLEAN construction verdict
    frozenset({"CLOSED", "CLEAN"}),         # ditto once closed
    # CLOSED and FIRED are successive lifecycle states, not compatible current
    # claims. Dated firing history is stripped before comparison; accepting this
    # pair would hide a registry that still calls a closed position live.
    frozenset({"STAGED", "CONDITIONAL"}),   # staged card awaiting a trigger
    frozenset({"STAGED", "NO_TRADE"}),      # template placeholder verdict on a staged card
    frozenset({"STAGED", "NO_FIRE"}),       # trigger met, TERRY declined -> card stays staged
    frozenset({"ARMABLE", "NO_TRADE"}),
    frozenset({"ARMABLE", "CONDITIONAL"}),
    frozenset({"DORMANT", "CONDITIONAL"}),
    frozenset({"RETIRED", "LAPSED"}),
}

# Correction markers: a line carrying one of these is ANNOTATING an old value, not
# asserting it. Check B ignores such lines.
CORRECTION_MARKERS = re.compile(
    r"(~~|->|→|\bCORRECT|\bWITHDRAWN\b|\bWITHDRAW\b|\bSUPERSED|\bRETIRED\b|\bTRUE\b|"
    r"\bWAS\b|\bREFUTED\b|\bSTALE\b|\bRETRACT|\bNARROWED\b|\bPENDING\b|\bERROR\b|\bWRONG\b)",
    re.IGNORECASE,
)

# All card namespaces participate in the same registry comparisons. IDEA cards
# were read from card/TSV but silently omitted from INDEX/TRADE_BOOK until 10/25.
SETUP_ID_RE = re.compile(r"\b(?:TRY|MGMT|IDEA)-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")


# ---------------------------------------------------------------- helpers

def strip_history(text: str) -> str:
    """Remove text that is, by convention, a dated historical record rather than a claim."""
    text = re.sub(r"~~.*?~~", " ", text, flags=re.DOTALL)          # struck = history
    # "(was X)" / "(moved from X)" / "(upgraded from X)" — the arrow-of-time idioms this
    # desk actually writes. Everything after them names a PRIOR state, never the current one.
    prior = r"was|previously|formerly|moved\s+from|upgraded\s+from|downgraded\s+from|revised\s+from|changed\s+from"
    text = re.sub(rf"\((?:{prior})\b[^)]*\)", " ", text, flags=re.IGNORECASE)
    text = re.sub(rf"\*?\(?(?:{prior})\s+[^*)\n]{{0,60}}", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"\bwas\s+[A-Z][A-Z _/-]{2,}", " ", text)        # "was CONDITIONAL"
    return text


def state_of(cell: str) -> str | None:
    """
    Normalize a prose cell to one state token, or None if it makes no state claim.

    Matched CASE-SENSITIVELY (states are written in CAPS on every surface of this desk).
    Lowercase is prose, not a claim: the VIXCS card reads "CLEAN ON TERRY'S AXIS ... the
    pricing condition that made it conditional is discharged" — that trailing adjective is
    describing history, and reading a state out of it inverts the card's actual verdict.
    """
    clean = strip_history(cell)
    # Only current declaration prefixes carry state. Narrative about another
    # position must never donate a terminal token. Two explicit axes (||) retain
    # the existing priority/compatibility semantics.
    candidates = []
    for axis in clean.split("||"):
        head = re.split(r"[—;\n]", axis, maxsplit=1)[0]
        part = re.sub(r"^[^A-Za-z0-9]+", "", head.strip())
        part = re.sub(r"^now\s+", "", part)
        part = re.sub(r"^EXECUTED-EARLY\s*/\s*", "", part)
        candidates.append(part)
    for pattern, token in STATES:
        if any(re.match(pattern, part) for part in candidates):
            return token
    return None


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8") if p.exists() else ""


def md_cells(line: str) -> list[str]:
    parts = line.split("|")
    if len(parts) < 3:
        return []
    return [c.strip() for c in parts[1:-1]]


# ---------------------------------------------------------------- extractors
# Each takes text and returns {setup_id: state_claim_string}. Pure functions on
# strings so --selftest can drive them with synthetic content.

def cards_from_text(name: str, text: str) -> tuple[str | None, str | None]:
    """(setup_id, current verdict cell) from a card file. FIRST verdict line only."""
    m = re.search(r"\*\*Setup ID:\*\*\s*`?([A-Z0-9-]+)`?", text)
    sid = m.group(1) if m else None
    # TWO CARD DIALECTS, and the order matters. Found 2026-08-04 by check F.
    #   (i) label-then-verdict:  **Terry verdict:** 🟡 **CONDITIONAL — …**
    #  (ii) verdict-INSIDE-bold: **Terry verdict (2026-07-17): CONDITIONAL — …**
    # The old code tried (i) first with `[^*]*` after the label, which on a dialect-(ii)
    # card happily ran THROUGH the verdict to the closing `**` and captured the PROSE
    # AFTER IT. `TRY-FIRE-004`'s card returned "What improved vs the 7/16 NO-ADD: …" as
    # its verdict — parsing to no state, so 004's card silently contributed nothing to
    # check A. Same signature as the other two 8/4 bugs: a surface present in the
    # output, absent from the comparison, under a green tick.
    # ⚠️ ANCHOR AT THE FIRST OCCURRENCE, THEN PICK THE DIALECT — never the reverse.
    # My first attempt ordered the two patterns by SPECIFICITY and searched the whole
    # document with each in turn. That instantly broke the diesel card: its CURRENT
    # verdict is dialect (i) at line 6 ("NO AT THIS PRICE … *(current, as of 7/30)*"),
    # but a dialect-(ii) line 149 lines further down ("**Terry verdict: CONDITIONAL —
    # thesis confirmed…**", dated history) matched first and won. A whole-document
    # search silently reorders the file's own governing convention — FIRST verdict is
    # current, later ones are history — which is the one rule this extractor exists to
    # implement. Locate the first label, then decide which dialect it is.
    head = re.search(r"\*\*Terry verdict", text)
    if not head:
        return sid, None
    tail = text[head.start():]
    for pat in (r"\*\*Terry verdict[^:*]*:\s*([^*]+?)\s*\*\*",     # (ii) verdict inside the bold
                r"\*\*Terry verdict[^*]*:?\*\*\s*:?\s*(.+)",       # (i)  label, then verdict
                r"\*\*Terry verdict[^:]*:\s*(.+?)\*\*"):           # legacy fallback
        v = re.match(pat, tail)
        if v:
            return sid, v.group(1).strip()
    return sid, None


def management_states(text: str) -> dict[str, str]:
    """Current state per explicitly identified MGMT card; never infer from prose.

    A shared card must declare each ID separately. Single-ID cards may keep the
    existing first Terry-verdict convention. Missing declarations fail check F.
    """
    header = text.split("\n## ", 1)[0]
    ids = set()
    for match in re.finditer(r"\*\*(?:Ids?|Card ID):\*\*([^\n]*)", header):
        prefix = re.match(r"\s*((?:`?MGMT-[A-Z0-9-]+`?(?:\s*\(×\d+\))?\s*(?:[·,]\s*)?)+)", match[1])
        if prefix:
            ids.update(SETUP_ID_RE.findall(prefix[1]))
    explicit = {}
    for match in re.finditer(r"^\*\*Current state \[(MGMT-[A-Z0-9-]+)\]:\*\*\s*([^\n]*)", header, re.M):
        explicit.setdefault(match[1], match[2].strip())
    ids.update(explicit)
    _, verdict = cards_from_text("", text)
    return {sid: explicit.get(sid) or (verdict if len(ids) == 1 else None)
            or "MISSING_CURRENT_STATE" for sid in sorted(ids)}


def setups_tsv_states(text: str) -> dict[str, str]:
    """
    Parse SETUPS.tsv keyed on the REAL header row.

    The naive `lines[0]` version shipped in this file's first commit and worked only because
    SETUPS.tsv has no banner *yet*. `SIGNALS.tsv` and `PAPER_BOOK.tsv` both already carry one,
    the fleet Data-Hygiene rule actively encourages the two-clock header (PAT-044), and the
    day SETUPS.tsv gains one this function would have returned {} — so check A would report
    "all surfaces agree" having read nothing. That is the exact false-clean this script was
    written to prevent, latent inside the guard itself.
    """
    out: dict[str, str] = {}
    lines = [l for l in text.split("\n") if l.strip()]
    hdr_i = next((i for i, l in enumerate(lines) if l.count("\t") > 1), None)
    if hdr_i is None:
        return out
    hdr = lines[hdr_i].split("\t")
    try:
        i_id, i_v, i_s = hdr.index("setup_id"), hdr.index("verdict"), hdr.index("status")
    except ValueError:
        return out
    lines = lines[hdr_i:]
    for line in lines[1:]:
        c = line.split("\t")
        if len(c) <= max(i_id, i_v, i_s):
            continue
        out[c[i_id].strip()] = f"{c[i_v]} || {c[i_s]}"
    return out


def index_md_states(text: str, *, include_idea_structure: bool = False) -> dict[str, str]:
    """Read current state; live IDEA claims also carry their normal structure cell.

    Keep state first so A/F retain their declaration-prefix semantics. G uses
    the existing first-mention fingerprint policy on the appended structure.
    Legacy TRY/MGMT claim extraction is unchanged by this bounded IDEA repair.
    """
    out: dict[str, str] = {}
    for line in text.split("\n"):
        cells = md_cells(line)
        if len(cells) < 2:
            continue
        ids = SETUP_ID_RE.findall(cells[0])
        if len(ids) == 1:
            out[ids[0]] = cells[1]
            if include_idea_structure and ids[0].startswith("IDEA-") and len(cells) >= 4:
                out[ids[0]] += " || " + cells[3]
    return out


def trade_book_states(text: str) -> dict[str, str]:
    """LAST row naming an id wins — earlier rows are dated history.

    🔴 COLUMN INDEX FIXED 2026-08-04. This read `cells[5]` with the comment
    "# Status column". TRADE_BOOK.md rows are NOT uniform — 8 rows carry 7 cells
    and 2 carry 6 — so on a 6-cell row `cells[5]` is the trailing FILE PATH, which
    parses to no state at all. Effect: **`TRY-BRENT-USOARM` contributed NOTHING to
    check A while check A printed "✓ all surfaces agree" for it** — and that is the
    id whose TRADE_BOOK row was found two revisions stale on 8/4.

    ★ I diagnosed that miss as "check A only compares state TOKENS, not structure."
    That was true in general and WRONG as the cause here: the surface was not being
    read at all. A hardcoded positional index silently degrades to garbage the
    moment a row's column count varies, and garbage parses to None, and None is
    indistinguishable from silence.

    The file path is reliably LAST, so the status column is `cells[-2]` — anchored
    to the end, which is stable under a leading-column change too.
    """
    out: dict[str, str] = {}
    for line in text.split("\n"):
        cells = md_cells(line)
        if len(cells) < 6:
            continue
        ids = SETUP_ID_RE.findall(cells[1]) if len(cells) > 1 else []
        if len(set(ids)) == 1:
            out[ids[0]] = cells[-2]         # Status column — anchored to the END, never a fixed index
    return out


# ---------------------------------------------------------------- check A

def check_state_agreement(
    card_states: dict[str, dict[str, str]],
) -> list[str]:
    findings: list[str] = []
    for sid in sorted(card_states):
        claims = card_states[sid]
        resolved = {surf: state_of(cell) for surf, cell in claims.items()}
        resolved = {s: v for s, v in resolved.items() if v}
        if len(resolved) < 2:
            continue
        distinct = set(resolved.values())
        if len(distinct) == 1:
            continue
        if distinct in COMPATIBLE or any(
            distinct <= combo for combo in COMPATIBLE
        ):
            continue
        detail = "; ".join(f"{s}={v}" for s, v in sorted(resolved.items()))
        findings.append(
            f"STATE DISAGREEMENT  {sid}\n"
            f"      {detail}\n"
            f"      -> surfaces disagree on this card's CURRENT state. "
            f"Decide which is right, sweep the others."
        )
    return findings


# ---------------------------------------------------------------- check D

def check_read_sanity(claims: dict[str, dict[str, str]]) -> list[str]:
    """
    Did each surface actually PARSE? A check that finds nothing must distinguish
    "nothing wrong" from "nothing read."

    This is the generalised fix for the 2026-07-30 boot.py false-clean: adding a banner to
    SIGNALS.tsv made csv.DictReader key every row off the banner, so the boot card printed
    "active rows: 0 of 15" -- which reads as a quiet ledger, not a dead one, and went
    unnoticed for a full session. A silent zero is the most dangerous output a guard has
    (`finding_silent_blank_evades_review`), so zero is now a FINDING, never a pass.
    """
    findings: list[str] = []
    seen: dict[str, int] = {}
    for surfaces in claims.values():
        for surf in surfaces:
            key = "cards" if surf.startswith("card(") else surf
            seen[key] = seen.get(key, 0) + 1
    expected = {
        "cards": CARD_DIR.exists() and any(
            p.name != "INDEX.md" for p in CARD_DIR.glob("*.md")),
        "SETUPS.tsv": SETUPS_TSV.exists(),
        "INDEX.md": INDEX_MD.exists(),
        "TRADE_BOOK.md": TRADE_BOOK.exists(),
    }
    for surf, should_have_rows in expected.items():
        if should_have_rows and seen.get(surf, 0) == 0:
            findings.append(
                f"SURFACE PARSED TO ZERO ROWS  {surf}\n"
                f"      the file exists and is non-empty, but no setup_id was read from it.\n"
                f"      -> this is a PARSER defect, not a clean ledger. A banner line, a renamed\n"
                f"         column or a changed table shape will do it. Do NOT read the rest of\n"
                f"         this report as clean until it is resolved."
            )
    for sid, surfaces in claims.items():
        if sid.startswith("MGMT-") and "INDEX.md" in surfaces and not any(
                surface.startswith("card(") for surface in surfaces):
            findings.append(f"MANAGEMENT CARD NOT PARSED  {sid}\n"
                            "      INDEX names this ID, but no card supplies its current declaration.\n"
                            "      -> check the card identity and current-state fields.")
    return findings


# ---------------------------------------------------------------- check C
# A card's body declares a verdict its own header never learned.
#
# This is where the 2026-07-30 diesel drift ACTUALLY started, and check A cannot see it:
# at that moment the header said CONDITIONAL and all three ledgers said CONDITIONAL, so
# every state field AGREED — while the card body twice declared "VERDICT: NO AT THIS PRICE".
# Unanimous agreement on a stale value is the failure mode a consistency check is blindest
# to, so it needs its own check: compare the card's LAST in-body verdict declaration to its
# header. Catch it here and check A's ledger sweep follows for free.
VERDICT_DECL_RE = re.compile(
    r"(?:\*\*)?VERDICT\s*[:—-][^.\n]{0,140}"
    r"|verdict\s+(?:moves?|moved|UNCHANGED|stays?|holds?)[^.\n]{0,140}",
    re.IGNORECASE,
)


def declared_verdict(text: str) -> tuple[str | None, str | None]:
    """(state, raw) of the LAST in-body verdict declaration, or (None, None)."""
    last: tuple[str | None, str | None] = (None, None)
    for m in VERDICT_DECL_RE.finditer(text):
        raw = m.group(0)
        # "moved CONDITIONAL -> NO AT THIS PRICE": only what follows the LAST arrow is current.
        tail = re.split(r"->|→", raw)[-1]
        tail = re.sub(r"^(?:\*\*)?VERDICT\s*[:—-]\s*|^verdict\s+(?:moves?|moved|UNCHANGED|stays?|holds?)\s*", "", tail, flags=re.I)
        st = state_of(tail)
        if st:
            last = (st, raw.strip())
    return last


def check_header_vs_body(cards: dict[str, tuple[str, str, str]]) -> list[str]:
    findings: list[str] = []
    for sid, (fname, header_cell, body) in sorted(cards.items()):
        head_state = state_of(header_cell)
        body_state, raw = declared_verdict(body)
        if not head_state or not body_state or head_state == body_state:
            continue
        if {head_state, body_state} in COMPATIBLE:
            continue
        findings.append(
            f"CARD HEADER LAGS ITS OWN BODY  {sid}  ({fname})\n"
            f"      header says {head_state}: {header_cell[:70]}\n"
            f"      body declares {body_state}: {raw[:90]}\n"
            f"      -> the card is the last surface to learn its own verdict. Update the "
            f"header, then re-run to sweep the ledgers."
        )
    return findings


# ---------------------------------------------------------------- check B

# A CORRECTED VALUE looks like `~~18.71~~ -> 19.11`, not like a struck paragraph.
# Striking a SENTENCE does not supersede every number inside it — the fill prices in
# "~~Will beat me at ($0.70 vs $0.75) and ($0.45 vs $0.40)~~" are still true facts; what
# was withdrawn was the CLAIM about them. Requiring (a) a short strike that is essentially
# just the value and (b) a replacement arrow nearby is what separates the two.
# Without both, this check reproduces consumer_check.py's ~123 bare-numeric false positives.
STRUCK_VALUE_RE = re.compile(r"(.{0,60}?)~~([^~]{1,30}?)~~(.{0,45})", re.DOTALL)
REPLACEMENT_NEARBY = re.compile(r"(->|→|\bTRUE\b|\bCORRECT|\bWITHDRAWN\b|\bSUPERSED)", re.IGNORECASE)
VALUE_RE = re.compile(r"\d+\.\d{2,}|\bn=\d+\b")
LABEL_RE = re.compile(r"([A-Za-z][A-Za-z0-9-]{2,})[^A-Za-z0-9]*$")
MARKER_WINDOW = 140

# Words that label nothing — never accept them as the key for a value.
STOPWORDS = {
    "the", "and", "was", "with", "from", "that", "this", "its", "our", "his", "her",
    "not", "but", "for", "are", "were", "has", "had", "into", "than", "then", "own",
    "corrected", "true", "wrong", "still", "only", "just", "vs", "per", "via", "at",
}


# ---------------------------------------------------------------------------
# MANUAL SUPERSESSION REGISTRY (PROME review 2026-07-30, D2)
# ---------------------------------------------------------------------------
# Check B learns corrections ONLY from the `label ~~old~~ -> new` diff form. PROME
# demonstrated the hole live: the 1.0888 -> 1.0683 correction was never written that
# way ANYWHERE, so the guard never learned it, and it passed two naked instances
# (PB-0003 + SETUPS r8) while reporting "✓ no naked superseded values". A guard whose
# CLEAN certifies less than it reads as certifying is the warning-reads-as-vigilance
# class — the same one this desk banked fleet-wide the same day.
#
# So: corrections that were NOT written in diff form get seeded here BY HAND. Same
# (label, value) contract as the learned pairs — never a bare number.
# ADD A ROW whenever you correct a value without using the `~~old~~ -> new` form.
MANUAL_SUPERSESSIONS: set[tuple[str, str]] = {
    ("VIX3M/VIX min", "1.0888"),     # -> 1.0683 (7/30; 10:11-ET min of 5m CLOSES)
    ("session high", "18.71"),       # -> 19.11  (same defect, same session)
    ("beta", "0.28"),                # -> beta(tenor), ~0.6 at 9->6 DTE
    ("beta", "0.53"),                # -> superseded 5h later by beta(tenor)
}


def struck_tokens_from_diff(diff: str) -> set[tuple[str, str]]:
    """
    Values newly CORRECTED by recent commits, i.e. `label ~~old~~ -> new`.

    ⚠️ This ONLY learns the diff form. Corrections written any other way are invisible
    here and must be seeded in MANUAL_SUPERSESSIONS above — see that block for the live
    miss that forced it (PROME, 2026-07-30).

    Returns (label, value) pairs, NOT bare values. Matching a bare number across the desk
    is the defect that gave consumer_check.py ~123 false positives this morning: "0.53" is
    simultaneously a withdrawn beta AND the real 25C leg fill price, and no amount of
    context-window tuning can separate them without the KEY.
    (`finding_reconcile_match_on_key_not_substring`)

    Deliberately narrow on three axes: a SHORT strike (<=30 chars, so it wraps the value
    and not a paragraph), a replacement marker CLOSE BEHIND it, and a usable label in front.
    """
    pairs: set[tuple[str, str]] = set()
    for line in diff.split("\n"):
        if not line.startswith("+") or line.startswith("+++"):
            continue
        for preceding, inner, trailing in STRUCK_VALUE_RE.findall(line):
            if not REPLACEMENT_NEARBY.search(trailing):
                continue
            found = VALUE_RE.findall(inner)
            if not (1 <= len(found) <= 2):
                continue
            m = LABEL_RE.search(re.sub(r"[*_`~#|]", " ", preceding))
            if not m:
                continue
            label = m.group(1).lower()
            if label in STOPWORDS or VALUE_RE.fullmatch(label):
                continue
            for v in found:
                pairs.add((label, v))
    return pairs


def check_superseded_drift(pairs: set[tuple[str, str]], surfaces: dict[str, str]) -> list[str]:
    """Flag a superseded value only where its LABEL also appears — key+value, never value alone."""
    findings: list[str] = []
    for label, tok in sorted(pairs):
        naked: list[str] = []
        for path, text in surfaces.items():
            for n, line in enumerate(text.split("\n"), 1):
                start = 0
                while (i := line.find(tok, start)) != -1:
                    start = i + len(tok)
                    # Whole number only: "1.65" inside "$321.65" or "1.650" is a
                    # different number. False positive 2026-12-01 (a closed card's
                    # realized "+$321.65" read as a superseded "limit 1.65").
                    if (i > 0 and (line[i - 1].isdigit() or line[i - 1] in ".,")) or (
                            start < len(line) and line[start].isdigit()):
                        continue
                    window = line[max(0, i - MARKER_WINDOW): i + len(tok) + MARKER_WINDOW]
                    # Must be THIS quantity (label present) and not already annotated.
                    # ⚠️ BOTH sides lowered. This compared a raw `label` against a
                    # lowered window, so any label carrying a capital (e.g.
                    # "VIX3M/VIX min") could NEVER match and its registry entry was
                    # SILENTLY INERT — the check reported the pair in its header line
                    # while being structurally incapable of firing on it. Found
                    # 2026-07-30 only by calling this function directly; a stdout grep
                    # for the value "passed" because the header echoes the registry.
                    # (finding_test_the_guard_not_just_the_guarded)
                    if label.lower() in window.lower() and not CORRECTION_MARKERS.search(window):
                        naked.append(f"{path}:{n}")
                        break
        if naked:
            findings.append(
                f"SUPERSEDED VALUE STILL NAKED  {label} = {tok}\n"
                f"      corrected in a recent commit but still asserted, unannotated, at:\n"
                + "".join(f"        {loc}\n" for loc in naked[:8])
                + f"      -> annotate or correct each, or the ledger outlives the correction."
            )
    return findings


# ---------------------------------------------------------------- check F
#
# UNPARSEABLE-vs-SILENT. The single most valuable check here, because it is the one
# that finds the NEXT bug rather than the last one.
#
# Check A compares state claims across surfaces and needs >=2 claims to say anything.
# A cell that carries text but matches no word in STATES yields None — which is
# byte-identical, to check A, to a surface that said nothing. So a surface can
# silently DROP OUT of every comparison and check A still prints "✓ all surfaces
# agree." Two live instances on 2026-08-04, both found only by hand:
#   1. TRY-FIRE-005 — INDEX said "DEAD", not in the vocabulary => vanished. The
#      SHELVED-vs-DEAD contradiction was invisible for weeks.
#   2. TRY-BRENT-USOARM — trade_book_states read a hardcoded cells[5], which on a
#      6-cell row is the FILE PATH => vanished. That id's TRADE_BOOK row was two
#      revisions stale while check A reported agreement.
#
# ★ Different bugs, identical signature: a surface present in the output, contributing
#   nothing to the comparison, under a green tick. "Everything agrees" and "I could
#   not read any of it" must never render the same (`finding_verification_zero_is_ambiguous`).
#
# It flags a NON-EMPTY cell that yields no state. Empty cells stay silent — absence
# is legitimate; unreadability is not.

# Cells that legitimately carry no state: a bare file path, a scaffold row.
UNPARSEABLE_EXEMPT = re.compile(r"^\s*[`'\"]?[\w/.\-]+\.md[`'\"]?\s*$|^\s*N/?A\b", re.I)


def check_unparseable_claims(claims: dict[str, dict[str, str]]) -> list[str]:
    findings: list[str] = []
    for sid in sorted(claims):
        for surface, cell in sorted(claims[sid].items()):
            body = cell.strip()
            if not body or UNPARSEABLE_EXEMPT.match(body):
                continue
            if state_of(cell) is not None:
                continue
            findings.append(
                f"UNREADABLE STATE CLAIM  {sid}  on {surface}: the cell has text but matches no "
                f"known state, so it contributes NOTHING to check A and its agreement is UNVERIFIED "
                f"(not confirmed).\n      -> declare this ID's current state with the existing vocabulary, or fix the extractor. "
                f"cell={body[:90]!r}"
            )
    return findings


# ---------------------------------------------------------------- check G
#
# STRUCTURE FINGERPRINT. Check A compares STATE tokens; on 8/4 all five surfaces
# said "CONDITIONAL" while strike, size, limit, cost and breakeven disagreed —
# unanimous agreement on the token is what a token-level check cannot see.
#
# ⚠️ Scoped to STRIKES and EXPIRY only, deliberately. A ledger cell legitimately
# names a recommended structure AND its alternatives AND its superseded history, so
# "extract the quantity" is ill-defined for most keys. These two are taken from the
# FIRST non-struck mention — the headline structure — which is well-defined. Adding
# `limit`/`qty` here would re-litigate values check B already owns, on cells full of
# alternatives; that is how a checker earns ~123 false positives (consumer_check.py).
STRIKES_RE = re.compile(r"\b(\d{2,4})\s*([CP])?\s*/\s*(\d{2,4})\s*([CP])\b")
EXPIRY_RE = re.compile(
    r"\b((?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)-\d{1,2}(?:-\d{4})?)\b", re.I)


def fingerprint(cell: str) -> dict[str, str]:
    """First non-struck strike-pair and expiry — the headline structure, not every
    structure the cell happens to discuss."""
    txt = strip_history(cell)
    fp: dict[str, str] = {}
    m = STRIKES_RE.search(txt)
    if m:
        fp["strikes"] = f"{m.group(1)}/{m.group(3)}"
    e = EXPIRY_RE.search(txt)
    if e:
        fp["expiry"] = e.group(1).title()
    return fp


def check_structure_agreement(claims: dict[str, dict[str, str]]) -> list[str]:
    findings: list[str] = []
    for sid in sorted(claims):
        seen: dict[str, dict[str, str]] = {}
        for surface, cell in sorted(claims[sid].items()):
            for k, v in fingerprint(cell).items():
                seen.setdefault(k, {})[surface] = v
        for key, bysurf in sorted(seen.items()):
            vals = set(bysurf.values())
            if len(vals) > 1:                      # silent unless two surfaces both assert AND differ
                detail = " · ".join(f"{s}={v}" for s, v in sorted(bysurf.items()))
                findings.append(
                    f"STRUCTURE DRIFT  {sid}  surfaces agree on STATE but disagree on {key.upper()}: "
                    f"{detail}\n      -> the state token is not the trade. Sweep them together."
                )
    return findings


# ---------------------------------------------------------------- check E
#
# FUTURE-DATED STAMPS. Added 2026-08-04 after a systematic +66 to +69 minute skew
# was found in hand-written prose timestamps across BOTH TERRY's and BRENT's
# surfaces — card §9 stamped "8/4 12:20" on work committed 11:11; a BRENT ruling
# packet stamped "~12:55 ET" written at 11:48. Git times matched the wall clock
# throughout, so the COMMITS were right and only the hand-written stamps were wrong.
#
# 🔴 Why this is not pedantry: RISK_RULES durable finding #6 — *grade execution only
# against SAME-TIMESTAMP marks* — exists because a 21-minute timestamp gap
# manufactured a fake n=2 execution finding about TERRY's own limit-setting. A
# 69-minute systematic skew is 3x that gap, written into the fill-time record we
# would later reconstruct sequence from.
#
# ★ A future timestamp is NEVER legitimate, which is what makes this cheap: the
# check needs no threshold tuning and has no judgement call in it.
#
# ⚠️ DELIBERATELY NARROW, and the gap is stated rather than hidden. Requiring all
# three of {stamp keyword, today's date on the line, future time} means it will
# MISS an inline stamp with no date beside it (e.g. card §9.D's "Live at 12:20").
# That is the intended trade: a broad "any future HH:MM" rule fires on every
# scheduled obligation this desk carries — "8/7 15:30 COT", "leg (a) grades ~16:15"
# — and an alarm that fires on the normal state stops being read. That failure mode
# has already cost this desk twice (mark_asof's "STALE 10bd", boot.py's "0 of 15").
#
# 🔴 THE GAP IS NOT THEORETICAL, AND IT IS THE COMMON CASE — DEMONSTRATED WITHIN
# THE HOUR. Writing the card section that adopts RISK_RULES #14, I stamped its
# footer "§12 added 13:35" at a wall clock of 13:32. A future stamp, inferred
# rather than read, in the very commit that adds the rule against inferring them —
# and this check ran CLEAN over it, because "13:35" sits nowhere near a date token.
#
# ⇒ Structured stamps (banner headers, packet `Sent:` lines, card `Date:` /
#   `Chain pulled:`) ARE date-adjacent and ARE caught. Free-prose stamps
#   ("§12 added 13:35", "re-marked at 11:30", "Live at 12:20") are NOT, and they
#   are the majority of what actually gets written. Treat coverage as
#   "structured stamps only" and do not read a clean E as "no skew".
#
# QUEUED, NOT BOLTED ON: the plausible extension is to allow adjacency to an
# AUTHORING VERB ("added|written|sent|pulled|stamped|recorded") as well as to a
# date — "§12 added 13:35" has the verb 7 chars away, while the live false
# positive "…GRADED BY TERRY — …on the close ~16:15" has its verb ~50 chars away,
# so adjacency would still do the work. It is deliberately NOT implemented here:
# v1 of this check shipped a lexical rule that passed 11 selftests and then broke
# on live data, and bolting a second lexical rule on under a 16:15 gate is how
# that happens twice. Extend it with the live ledger in hand, not in a hurry.

STAMP_WORDS = (
    "updated", "sent:", "current state", "chain pulled", "as-of", "asof",
    "revised", "update ", "closeout", "-ruled", "ruled:", "graded", "re-graded",
    "pulled", "live at", "banner",
)
# If one of these shares the line, the time is describing something SCHEDULED
# rather than something recorded. Belt-and-braces on top of the keyword gate.
FUTURE_EVENT_WORDS = (
    "expires", "expiry", "due ", "resolves", "resolver", "deadline", "scheduled",
    "obligation", "grades on", "will grade", "before the close", "at the close",
    "upcoming", "eta ", "no earlier",
)
# ISO-seconds repair (DAEDALUS 2026-11-16, PROME packet of that date, Will's 13:45 ET
# word on the examination list): the old `\b..\b` form could not start after the
# ISO "T" (no word boundary between "T" and "20"), so in "2026-11-16T20:22:46" it
# matched the MINUTES:SECONDS pair and read 20:22 as 22:46 -- a false future stamp
# that blocked clean closeouts. Now: a start right after "<digit>T" is allowed, a
# start right after a word character or ":" is not (so ":46" is never an hour), and
# the end refuses a following word character as `\b` did ("12:30ET" stays unmatched).
TIME_RE = re.compile(r"(?:(?<=\dT)|(?<![\w:]))([01]?\d|2[0-3]):([0-5]\d)(?!\w)")
# An ISO stamp carrying an explicit zone ("...T16:20:05Z", "+00:00", "-05:00") is not
# compared with the local clock; it is skipped rather than misread. Applied ONLY right
# after an ISO "T": a spaced range such as "12:20-12:45" must not read "-12:45" as an
# offset (independent review 2026-11-16 found that false negative). Residue, stated:
# local-offset ISO stamps (TERRY's board_log "...T13:45:58-05:00") stay unchecked by
# E; the old regex never checked them correctly either.
ZONE_AFTER_RE = re.compile(r"(?::[0-5]\d(?:\.\d+)?)?(?:Z|[+-][01]\d:?[0-5]\d)(?![\w])")
STAMP_SKEW_TOLERANCE_MIN = 2  # a stamp may trail write-lag by a minute or two

# ★ THE STRUCTURAL RULE THAT REPLACED A KEYWORD BLACKLIST.
# First cut gated on {stamp keyword} AND NOT {future-event keyword}. All 11
# selftest cases passed and the LIVE run then produced two false positives on
# real rows — "LEG (a) STILL NOT GRADED BY TERRY - BRENT's gate, on the close
# ~16:15". It carried the stamp word "graded" and my blacklist had "at the close"
# but not "on the close". Whack-a-mole, and it would have shipped an alarm firing
# on this desk's normal state.
#
# The real distinction is STRUCTURAL, not lexical: in a genuine stamp the time
# sits immediately after the date — "2026-08-04 ~12:55", "8/4 12:20",
# "2026-08-04 Tue **12:30 ET**". In a scheduled-event mention the two are far
# apart, often in different clauses of a very long ledger cell. So: require
# ADJACENCY. That is a property of how stamps are written, not a list of words
# someone has to keep extending.
STAMP_ADJACENCY_CHARS = 12


def today_tokens(now: datetime) -> tuple[str, ...]:
    return (now.strftime("%Y-%m-%d"), f"{now.month}/{now.day}", now.strftime("%m/%d"))


# Token-boundary repair (DAEDALUS 2026-12-10, PROME's permission of that date, DOCKET
# line 1592; defect found by TERRY 2026-12-03, research/2026-12-03_session/NOTE.md:61).
# Today's date was found by plain substring search, so on 12/03 the token "12/3"
# matched inside "12/31" ("Thu 12/31 15:00 ET", a time stop on setups/INDEX.md) and
# check E reported a future stamp. The same false fire recurs on the left side from
# January: "1/15" inside "11/15". Now a token counts as today's date only when no digit
# touches it on either side. Residue, stated: a US-style "3/1/26" read on 1/26 still
# matches (a "/" on the left is allowed, because "2026/1/26" is today's date); none of
# TERRY's ledgers used that form on 2026-12-10.
# Half-padded forms of today's date are searched for by name. The plain substring
# search found "01/5" through the unpadded token "1/5", and with boundaries it would
# not, so that form is kept. "1/05" was NOT found before and is found now: new
# detection of a true stamp, not preserved detection.
# Residue that this repair does not touch (each fired before it and still fires;
# independent read 2026-12-10): today's month/day in ANOTHER year ("12/3/2025 12:20"
# read on 2026-12-03), a range that starts today ("12/3-12/5 16:20", where the time
# belongs to 12/5), and fraction- or version-like text ("1/2/3 12:20" read on 2/3).
def today_date_ends(line: str, now: datetime) -> list[int]:
    forms = set(today_tokens(now)) | {f"{now.month:02d}/{now.day}", f"{now.month}/{now.day:02d}"}
    return [m.end() for t in sorted(forms)
            for m in re.finditer(rf"(?<!\d){re.escape(t)}(?!\d)", line)]


def check_future_stamps(surfaces: dict[str, str], now: datetime) -> list[str]:
    findings: list[str] = []
    cutoff = now.hour * 60 + now.minute + STAMP_SKEW_TOLERANCE_MIN
    for name, text in surfaces.items():
        for lineno, raw in enumerate(text.splitlines(), 1):
            # Struck text is history by convention (same rule check B uses) — a
            # corrected stamp must not be re-flagged as a live one.
            line = strip_history(raw)
            low = line.lower()
            if not any(w in low for w in STAMP_WORDS):
                continue
            if any(w in low for w in FUTURE_EVENT_WORDS):
                continue
            # Every position where today's date ends, so adjacency can be tested.
            date_ends = today_date_ends(line, now)
            if not date_ends:
                continue
            for tm in TIME_RE.finditer(line):
                if not any(0 <= tm.start() - de <= STAMP_ADJACENCY_CHARS for de in date_ends):
                    continue  # a time floating elsewhere in the line is not this date's stamp
                if line[tm.start() - 1:tm.start()] == "T" and ZONE_AFTER_RE.match(line, tm.end()):
                    continue  # explicit UTC/offset stamp: not on the local clock (see ZONE_AFTER_RE)
                h, m = tm.group(1), tm.group(2)
                if int(h) * 60 + int(m) > cutoff:
                    findings.append(
                        f"FUTURE-DATED STAMP  {name}:{lineno}  reads {int(h):02d}:{m} "
                        f"but it is {now.strftime('%H:%M')} — a stamp cannot be in the future.\n"
                        f"      -> read the clock (`date`), do not infer it. "
                        f"…{line[max(0, tm.start()-60):tm.end()+40].strip()}…"
                    )
                    break  # one finding per line is enough to act on
    return findings


# ---------------------------------------------------------------- check H
# H. CONTRACT COUNT vs OPEN REAL PAPER ROWS (added 2026-08-19, tasking-3 build).
#
# 🔴 FOUNDING DEFECT: the 7/31 harvest took TRY-FIRE-004 from 30 to 25 contracts,
# and the fill-day `30×` stood on INDEX.md, TRADE_BOOK.md and SETUPS.tsv for
# NINETEEN DAYS — flagged by WALTER on 8/19, invisible to check A because a
# contract COUNT is not a state token. All seven checks printed CLEAN over a
# registry asserting a position 20% larger than the live book.
#
# DESIGN:
#   * REFERENCE = the OPEN, lane == "real" rows of PAPER_BOOK.tsv (broker-truth
#     mirror of actual fills, marked to close). lane == "paper" would-fire rows
#     (PB-0001 x45, PB-0004 x2) are NOT positions and must not bind the registry.
#     No open real row for a setup_id -> nothing to validate -> skipped.
#   * Per surface, extract contract-count tokens from that setup_id's OWN row
#     (exact-id match on the ID cell — cross-card mentions like "separate from
#     004's $500" must not donate counts, same leakage class check A documents).
#   * PASS if the live count appears anywhere un-struck in the region — history
#     ("filled 30× ... 25 remain") legitimately carries both numbers, so the rule
#     is "the live count must be PRESENT", not "old counts must be absent".
#   * FIRE if the region makes count claims and the live count is not among them.
#   * ⛔ Multipliers are not counts: "3.23×" (realized), "≥3×" (harvest gate),
#     "~17×" (payoff) are guarded by lookbehind on [.$≥>~-] — a false fire here
#     would teach the desk to ignore the check (alert-fatigue class).

_CNT = r"(\d{1,3})"
_CNT_GUARD = r"(?<![\d.$≥>~-])"
COUNT_RES = [
    # count then instrument/at: "30× TLT", "30× 77P", "×30 @", "FILLED 30x"
    re.compile(rf"{_CNT_GUARD}{_CNT}\s*[x×]\s*(?=TLT\b|[A-Z]{{2,5}}\b|\d{{2,3}}(?:\.\d)?[PC]\b|@)"),
    # count tagged live/remain or ending a clause: "25× live", "25x (", "30×,"
    re.compile(rf"{_CNT_GUARD}{_CNT}\s*[x×](?=\s*[,;.)(]|\s+(?:live|remain|LIVE|REMAIN))"),
    # instrument then count: "77P x25", "x25 ("
    re.compile(rf"[PC]\s*[x×]\s*{_CNT}\b"),
    re.compile(rf"\b[x×]{_CNT}\b"),
    # bare-unit forms: "25 ct", "10 contracts", "25 remain"
    re.compile(rf"{_CNT_GUARD}{_CNT}\s+(?:ct\b|contracts?\b|remain\b)"),
]

_SID_RE = SETUP_ID_RE


def counts_in(text: str) -> set[int]:
    """Contract-count tokens in a state-claim region, history-stripped."""
    clean = strip_history(text)
    return {int(m.group(1)) for rx in COUNT_RES for m in rx.finditer(clean)}


def paper_live_counts(text: str | None = None) -> dict[str, int]:
    """setup_id -> live contract count, summed over OPEN lane=real PAPER_BOOK rows."""
    refs: dict[str, int] = {}
    source = read(TERRY / "PAPER_BOOK.tsv") if text is None else text
    for line in source.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        f = line.split("\t")
        if len(f) < 20 or f[12] != "OPEN" or f[18] != "real":
            continue
        n = re.search(r"[x×](\d{1,3})\b", f[4])
        sid = _SID_RE.match(f[1])
        if n and sid:
            refs[sid.group(0)] = refs.get(sid.group(0), 0) + int(n.group(1))
    return refs


def contract_count_findings(sid: str, live: int, regions: dict[str, str]) -> list[str]:
    """Pure core, selftest-injectable: regions = {surface_name: row/header text}."""
    findings: list[str] = []
    for surf, text in sorted(regions.items()):
        got = counts_in(text)
        if got and live not in got:
            findings.append(
                f"CONTRACT-COUNT DRIFT  {sid}  {surf} claims {sorted(got)}× but the OPEN "
                f"lane=real paper row(s) hold {live} live.\n"
                f"      -> a count is not a state token, so check A cannot see this; "
                f"reconcile the surface to the live book (history may keep the old count "
                f"beside it — the live count just has to be PRESENT)."
            )
    return findings


def _own_row(lines: list[str], sid: str, cell_idx: int) -> str | None:
    """Last md-table row whose ID cell's FIRST setup ID is exactly sid."""
    hit = None
    for line in lines:
        if sid not in line or not line.strip().startswith("|"):
            continue
        cells = md_cells(line)
        if len(cells) > cell_idx:
            ids = _SID_RE.findall(cells[cell_idx])
            if ids and ids[0] == sid:
                hit = line
    return hit


def check_contract_counts(cards: dict[str, tuple[str, str, str]]) -> list[str]:
    findings: list[str] = []
    refs = paper_live_counts()
    if not refs:
        return findings
    idx_lines = read(INDEX_MD).splitlines()
    tb_lines = read(TRADE_BOOK).splitlines()
    st_lines = read(SETUPS_TSV).splitlines()
    for sid, live in sorted(refs.items()):
        regions: dict[str, str] = {}
        row = _own_row(idx_lines, sid, 0)
        if row:
            regions["INDEX.md"] = row
        row = _own_row(tb_lines, sid, 1)
        if row:
            regions["TRADE_BOOK.md(last row)"] = row
        st = [l for l in st_lines if f"\t{sid}\t" in l]
        if st:
            regions["SETUPS.tsv"] = st[-1]
        if sid in cards:
            name, _, body = cards[sid]
            regions[f"card({name}) header"] = body.split("═", 1)[0]
        findings.extend(contract_count_findings(sid, live, regions))
    return findings


# ---------------------------------------------------------------- gather

def gather_live():
    claims: dict[str, dict[str, str]] = {}
    cards: dict[str, tuple[str, str, str]] = {}

    def add(sid: str, surface: str, cell: str) -> None:
        if sid and cell:
            claims.setdefault(sid, {})[surface] = cell

    for card in sorted(CARD_DIR.glob("*.md")):
        if card.name == "INDEX.md":
            continue
        body = read(card)
        sid, verdict = cards_from_text(card.name, body)
        if sid and verdict:
            add(sid, f"card({card.name})", verdict)
            cards[sid] = (card.name, verdict, body)
        for management_id, cell in management_states(body).items():
            add(management_id, f"card({card.name})", cell)

    for sid, cell in setups_tsv_states(read(SETUPS_TSV)).items():
        add(sid, "SETUPS.tsv", cell)
    for sid, cell in index_md_states(read(INDEX_MD), include_idea_structure=True).items():
        add(sid, "INDEX.md", cell)
    for sid, cell in trade_book_states(read(TRADE_BOOK)).items():
        add(sid, "TRADE_BOOK.md", cell)

    return claims, cards, {str(p): read(p) for p in DRIFT_SURFACES if p.exists()}


INBOX = TERRY / "inbox"


def open_inbox_packets() -> list[tuple[str, str, int | None]]:
    """Undrained packets at CLOSEOUT — the gap boot.py's inbox report cannot cover.

    ⚠️ WHY THIS EXISTS (Will-directed 2026-08-27). boot.py already reports the inbox,
    but a boot report is a SNAPSHOT: packets that land AFTER the drain are invisible
    for the rest of the session, and nothing re-checks. Live instance the day this
    shipped — SAM delivered a 20-day-owed branch at 10:46, minutes after the boot
    drain took the inbox 4 -> 0. It surfaced only because Will asked "did TERRY
    check/process inbox?". The fix cannot be "remember to look again"
    ([[finding_mechanize_the_cap_not_the_ritual]]): it goes where closeout already
    stops.

    ⛔ ADVISORY, NEVER BLOCKING, AND THAT IS A DESIGN DECISION NOT AN OVERSIGHT.
    If an open packet blocked closeout, the CHEAPEST remedy would be `git mv` to
    processed/ WITHOUT READING IT — manufacturing a false "consumed" record, which
    is strictly worse than the packet simply sitting there where the next boot
    shouts about it. A guard whose cheapest remedy is a bad action buys nothing
    ([[finding_gate_calibration_is_a_claim_about_its_remedys_price]]). "Arrived
    16:29, consuming next boot" is a LEGITIMATE disposition and must stay cheap.

    ⚠️ AGE IS DERIVED FROM THE GIT-ADD COMMIT, NEVER FROM mtime — git sync restamps
    mtime and the failure is a FALSE NEGATIVE ([[finding_mtime_is_corrupted_by_git_sync]],
    and root Data Hygiene forbids keying a NEW freshness mechanism on it by name).

    The age split is the whole signal:
      UNCOMMITTED -> a peer wrote it and has not committed; in flight right now.
      0d          -> landed today; most likely arrived mid-session. THE GAP THIS FIXES.
      >=1d        -> it SURVIVED AT LEAST ONE BOOT REPORT. That is not late mail,
                     that is a drain failure, and it is the more serious of the two.

    Scope: inbox/ and inbox/<AGENT>/, excluding any processed/ dir. inbox/WILL/ is
    EXCLUDED by design — it is Will's raw drop zone (gitignored, reported separately
    by boot.py), not an agent packet lane; counting it would fire on his own files.
    """
    if not INBOX.exists():
        return []
    out: list[tuple[str, str, int | None]] = []
    today = datetime.now().date()
    for f in packet_paths(INBOX):
        try:
            iso = subprocess.run(
                ["git", "log", "--diff-filter=A", "--format=%cI", "-1", "--", str(f)],
                capture_output=True, text=True, timeout=30, check=False,
            ).stdout.strip()
        except Exception:
            iso = ""
        if not iso:
            out.append((str(f.relative_to(TERRY)), "UNCOMMITTED", None))
        else:
            try:
                age = (today - datetime.fromisoformat(iso).date()).days
            except ValueError:
                out.append((str(f.relative_to(TERRY)), "UNPARSEABLE-DATE", None))
                continue
            out.append((str(f.relative_to(TERRY)), iso[:10], age))
    return out


def advisory_red_count(pk: list[tuple[str, str, int | None]]) -> int:
    """How many section-I rows print 🔴 — i.e. are DRAIN FAILURES, not late mail.

    Feeds the verdict line's perimeter clause (DAEDALUS F-1, 2026-09-05). It must
    count EXACTLY what the section prints in red, or the summary and the body
    disagree again in the other direction — which is the same defect, mirrored.

    Only `age >= 1` is 🔴: those SURVIVED at least one boot report. An `age == 0`
    packet landed after today's drain and a `None` age is UNCOMMITTED/in flight or
    an unparseable date — none of those is a drain failure, and counting them would
    train the reader to ignore the clause, which is how an advisory dies.
    """
    return sum(1 for _rel, _when, age in pk if age is not None and age >= 1)


def recent_diff(since: str) -> str:
    try:
        return subprocess.run(
            ["git", "log", f"--since={since}", "-p", "--unified=0", "--",
             str(TERRY), f":(exclude){TERRY}/scripts"],
            capture_output=True, text=True, timeout=60, check=False,
        ).stdout
    except Exception:
        return ""


# ---------------------------------------------------------------- selftest

def selftest() -> int:
    """Inject synthetic defects and assert they are CAUGHT. Testing the guard, not the guarded."""
    print("SELFTEST — synthetic injection")
    fails = 0

    def ok(label: str, cond: bool) -> None:
        nonlocal fails
        print(f"  {'PASS' if cond else 'FAIL'}  {label}")
        if not cond:
            fails += 1

    # IDEA namespace regression: exercise the extractors BEFORE the checks.
    # A check given a handcrafted claims dict cannot expose a missing reader.
    _idea = "IDEA-QQQ-PUTWALL-OCT22"
    _idea_index = f"| **{_idea}** | CLOSED | IDEA | QQQ Nov-20 690P/670P x1 |"
    _idea_tb = (f"| old | {_idea} | Will | CONDITIONAL | pending | CLOSED | a.md |\n"
                f"| new | {_idea} | Will | CLEAN | approved | FIRED / LIVE | a.md |")
    _idea_card = f"**Setup ID:** `{_idea}`\n**Terry verdict:** FIRED / LIVE\n"
    ok("IDEA: full ID read from card, INDEX and LAST trade-book row",
       cards_from_text("a.md", _idea_card) == (_idea, "FIRED / LIVE")
       and index_md_states(_idea_index) == {_idea: "CLOSED"}
       and trade_book_states(_idea_tb) == {_idea: "FIRED / LIVE"})
    _idea_claims = {_idea: {"card": cards_from_text("a.md", _idea_card)[1],
                           "INDEX.md": index_md_states(_idea_index)[_idea],
                           "TRADE_BOOK.md": trade_book_states(_idea_tb)[_idea]}}
    ok("IDEA A: reader-exposed state drift fires",
       len(check_state_agreement(_idea_claims)) == 1)
    ok("IDEA A: matching surfaces stay clean",
       check_state_agreement({_idea: {"card": "FIRED / LIVE", "INDEX.md": "FIRED / LIVE"}}) == [])
    _idea_struct = {_idea: {"INDEX.md": "FIRED / LIVE QQQ Nov-20 690P/670P",
                           "TRADE_BOOK.md": "FIRED / LIVE QQQ Nov-20 690P/665P"}}
    ok("IDEA G: same state with different strikes fires",
       len(check_structure_agreement(_idea_struct)) == 1)
    # Read-1 F1: exercise gather_live, not a handcrafted G claims dictionary.
    # The ordinary INDEX structure is cell 3, outside the state cell.
    import tempfile as _idea_tf
    with _idea_tf.TemporaryDirectory() as _idea_dir:
        _idea_card_dir = Path(_idea_dir)
        _idea_path = _idea_card_dir / "idea.md"
        _idea_path.write_text(_idea_card)
        _idea_index_normal = f"| **{_idea}** | FIRED / LIVE | IDEA | QQQ Nov-20 690/670P x2 | trigger | owner | idea.md |"
        _idea_tb_normal = f"| now | {_idea} | Will | CLEAN | approved | FIRED / LIVE — QQQ Nov-20 690/670P x2 | idea.md |"
        _idea_overrides = {_idea_path: _idea_card, INDEX_MD: _idea_index_normal,
                           TRADE_BOOK: _idea_tb_normal,
                           SETUPS_TSV: f"setup_id\tverdict\tstatus\n{_idea}\tCLEAN\tFIRED / LIVE\n"}
        _idea_saved_read, _idea_saved_dir = read, CARD_DIR
        try:
            globals()["CARD_DIR"] = _idea_card_dir
            globals()["read"] = lambda path: _idea_overrides.get(path, "")
            _idea_gathered, _, _ = gather_live()
            ok("F1: gather reads the normal IDEA INDEX structure and matching G stays clean",
               "690/670P" in _idea_gathered[_idea]["INDEX.md"]
               and check_structure_agreement(_idea_gathered) == [])
            _idea_overrides[INDEX_MD] = _idea_index_normal.replace("690/670P", "690/665P")
            _idea_gathered, _, _ = gather_live()
            ok("F1: normal INDEX structure-column mismatch fires end to end",
               len(check_structure_agreement(_idea_gathered)) == 1)
            ok("F1: structure-column mismatch does not alter state agreement",
               check_state_agreement(_idea_gathered) == [])
            _idea_overrides[INDEX_MD] = _idea_index_normal
            _idea_overrides[TRADE_BOOK] = _idea_tb_normal.replace("690/670P", "690/665P")
            _idea_gathered, _, _ = gather_live()
            ok("F1: last TRADE_BOOK mismatch fires against normal INDEX structure",
               len(check_structure_agreement(_idea_gathered)) == 1)
            _idea_overrides[TRADE_BOOK] = _idea_tb_normal
            _idea_overrides[INDEX_MD] = _idea_index_normal.replace("Nov-20", "Nov-27")
            _idea_gathered, _, _ = gather_live()
            ok("F1: normal INDEX expiry-column mismatch fires end to end",
               len(check_structure_agreement(_idea_gathered)) == 1)
        finally:
            globals()["read"], globals()["CARD_DIR"] = _idea_saved_read, _idea_saved_dir
    ok("F1: absent structure cell is not invented",
       index_md_states(f"| **{_idea}** | FIRED / LIVE |", include_idea_structure=True)
       == {_idea: "FIRED / LIVE"})
    ok("F1: TRY/MGMT state extraction remains unchanged in live mode",
       index_md_states("| **TRY-FIRE-004** | CLOSED | FLOW | TLT Sep-30 77/75P |\n"
                       "| **MGMT-GLD-SHARES-OCT24** | CONDITIONAL | MGMT | GLD shares |",
                       include_idea_structure=True)
       == {"TRY-FIRE-004": "CLOSED", "MGMT-GLD-SHARES-OCT24": "CONDITIONAL"})
    _idea_fields = [""] * 20
    _idea_fields[1], _idea_fields[4] = _idea, "QQQ Nov-20 690P/670P x2"
    _idea_fields[12], _idea_fields[18] = "OPEN", "real"
    ok("IDEA H: OPEN real count uses the complete compound ID",
       paper_live_counts("\t".join(_idea_fields)) == {_idea: 2})
    _idea_fields[18] = "paper"
    ok("IDEA H: paper lane is excluded", paper_live_counts("\t".join(_idea_fields)) == {})
    _idea_fields[18], _idea_fields[12] = "real", "CLOSED"
    ok("IDEA H: CLOSED real is excluded", paper_live_counts("\t".join(_idea_fields)) == {})
    _idea_own = _own_row([_idea_index], _idea, 0)
    ok("IDEA H: own-row stale count fires",
       _idea_own is not None and len(contract_count_findings(_idea, 2, {"INDEX.md": _idea_own})) == 1)
    ok("IDEA H: cross-card prose cannot donate a count",
       _own_row([f"| **IDEA-OTHER** | CONDITIONAL; compare {_idea} x2 |"], _idea, 0) is None)
    ok("identity: TRY and MGMT compound keys still parse",
       index_md_states("| **TRY-FIRE-004** | CLOSED | x |\n| **MGMT-GLD-SHARES-OCT24** | CONDITIONAL | x |")
       == {"TRY-FIRE-004": "CLOSED", "MGMT-GLD-SHARES-OCT24": "CONDITIONAL"})

    # --- normalizer
    ok("terminal state beats trailing history",
       state_of("NO AT THIS PRICE (was CONDITIONAL 7/26)") == "NO_AT_THIS_PRICE")
    ok("struck text ignored",
       state_of("~~CONDITIONAL~~ now CLOSED") == "CLOSED")
    ok("'was CONDITIONAL' prose ignored",
       state_of("FIRED LIVE, was CONDITIONAL before the arm") == "FIRED")
    ok("CLOSED versus FIRED current lifecycle claims disagree",
       len(check_state_agreement({"TRY-A": {"card": "CLOSED", "registry": "FIRED / LIVE"}})) == 1)
    ok("closed card retains dated firing history without a false disagreement",
       check_state_agreement({"TRY-A": {"card": "CLOSED (was FIRED LIVE)", "registry": "CLOSED"}}) == [])
    ok("★ '(moved from CONDITIONAL)' is prior state, not current",
       state_of("🟢 **CLEAN ON TERRY'S AXIS** *(moved from 🟡 CONDITIONAL — 7/27)*") == "CLEAN")
    ok("★ hyphenated compound is a different noun — GATE-CLOSED is not a CLOSED card",
       state_of("CONDITIONAL || GATE-CLOSED/ADJUDICATION-PENDING") == "CONDITIONAL")
    ok("'0-fired' count is not a FIRED state",
       state_of("STAGED — 0-fired live, $0 at risk") == "STAGED")
    ok("★ lowercase adjective is prose, not a state claim (the VIXCS card's trailing "
       "'made it conditional' must not override its CLEAN verdict)",
       state_of("🟢 **CLEAN ON TERRY'S AXIS** — the pricing condition that made it "
                "conditional is discharged; it was staged and is now filled") == "CLEAN")
    ok("no state claim -> None", state_of("thesis owner BRENT, see packet") is None)
    ok("foreign terminal state cannot close a conditional card",
       state_of("CONDITIONAL — MGMT-TLT82P-OCT16 CLOSED; TBT remains") == "CONDITIONAL")
    ok("foreign DEAD mention cannot retire a clean card",
       state_of("CLEAN / details: TRY-OTHER is DEAD") == "CLEAN")
    ok("foreign terminal prose cannot mask a real mismatch",
       len(check_state_agreement({"TRY-X": {"card": "CONDITIONAL — TRY-Y CLOSED",
                                            "INDEX.md": "CLOSED"}})) == 1)
    ok("unsupported leading prose fails unreadable check instead of borrowing a state",
       len(check_unparseable_claims({"TRY-X": {"INDEX.md": "see TRY-Y CLOSED"}})) == 1)
    ok("explicit construction/lifecycle axes retain their original priority",
       state_of("CLEAN || FIRED / LIVE") == "FIRED")
    _multi = ("**Ids:** `MGMT-A` (×1) · `MGMT-B` (×3). Prose mentions `MGMT-OTHER`.\n"
              "**Current state [MGMT-A]:** CLOSED — sold\n"
              "**Current state [MGMT-B]:** CONDITIONAL — remains\n"
              "**Terry verdict:** CONDITIONAL — MGMT-A CLOSED\n")
    ok("combined management card keeps distinct states and excludes prose identities",
       management_states(_multi) == {"MGMT-A": "CLOSED — sold", "MGMT-B": "CONDITIONAL — remains"})
    ok("missing per-ID declaration on shared management card is a finding",
       len(check_unparseable_claims({sid: {"card": cell} for sid, cell in
           management_states(_multi.replace("**Current state [MGMT-B]:** CONDITIONAL — remains\n", "")).items()})) == 1)
    ok("single management identity excludes foreign IDs in parenthetical explanations",
       management_states("**Id:** `MGMT-A` (distinct from MGMT-B).\n**Terry verdict:** CLOSED\n") == {"MGMT-A": "CLOSED"})
    ok("inline Card ID dialect participates in state comparison",
       management_states("**Date:** old · **Card ID:** `MGMT-A`\n**Terry verdict:** CLOSED\n") == {"MGMT-A": "CLOSED"})
    ok("first explicit management state wins over later dated declarations",
       management_states("**Id:** MGMT-A\n**Current state [MGMT-A]:** CLOSED\n"
                         "**Current state [MGMT-A]:** CONDITIONAL\n") == {"MGMT-A": "CLOSED"})
    ok("management closure versus current conditional registry is detected",
       len(check_state_agreement({"MGMT-A": {"card": "CLOSED", "INDEX.md": "CONDITIONAL"}})) == 1)
    ok("a registered management identity without a parsed card is not silently omitted",
       any("MGMT-A" in finding for finding in check_read_sanity({"MGMT-A": {"INDEX.md": "CLOSED"}})))
    ok("management INDEX and last trade-book row are both read",
       index_md_states("| **MGMT-A** | CLOSED | x |") == {"MGMT-A": "CLOSED"}
       and trade_book_states("| old | MGMT-A | Will | CONDITIONAL | x | CONDITIONAL | `a.md` |\n"
                             "| new | MGMT-A | Will | CLOSED | x | CLOSED | `a.md` |") == {"MGMT-A": "CLOSED"})

    # --- check A catches the real 7/30 defect
    injected = {"TRY-X": {
        "card(x.md)": "🟡 **CONDITIONAL — not at Monday's price.**",
        "SETUPS.tsv": "NO AT THIS PRICE || unarmed",
        "INDEX.md": "🔴 **NO AT THIS PRICE**",
    }}
    ok("catches card-vs-ledger disagreement (the live 7/30 diesel defect)",
       len(check_state_agreement(injected)) == 1)

    ok("clean state -> silent", check_state_agreement({"TRY-Y": {
        "card(y.md)": "🔴 NO AT THIS PRICE", "SETUPS.tsv": "NO AT THIS PRICE || unarmed"}}) == [])

    ok("compatible pair not flagged", check_state_agreement({"TRY-Z": {
        "card(z.md)": "🟢 CLEAN ON TERRY'S AXIS", "INDEX.md": "🔒 CLOSED — realized -$111.60"}}) == [])

    ok("single surface -> no verdict", check_state_agreement({"TRY-W": {"card(w.md)": "CLEAN"}}) == [])

    # --- check D: a silent zero must never read as clean
    ok("★ SETUPS.tsv parses when it gains a two-clock BANNER (the boot.py false-clean class, "
       "latent in this guard until 7/30)",
       setups_tsv_states("# TERRY SETUPS.tsv — LIVE. Last real data refresh: 2026-07-30\n"
                         "setup_id\tverdict\tstatus\nTRY-A\tCLEAN\tFIRED\n") == {"TRY-A": "CLEAN || FIRED"})
    ok("★ a surface parsing to ZERO rows is a FINDING, not a pass",
       len(check_read_sanity({"TRY-A": {"card(a.md)": "CLEAN"}})) >= 1)
    ok("all surfaces present -> read sanity silent",
       check_read_sanity({"TRY-A": {"card(a.md)": "CLEAN", "SETUPS.tsv": "x",
                                    "INDEX.md": "y", "TRADE_BOOK.md": "z"}}) == [])

    # --- check C: the defect check A is structurally blind to
    ok("★ catches a card whose BODY declares a verdict its HEADER never learned — the "
       "exact 7/30 12:35 diesel state, where header AND all 3 ledgers agreed on the stale value",
       len(check_header_vs_body({"TRY-D": (
           "d.md",
           "\U0001f7e1 **CONDITIONAL — and specifically, NOT AT MONDAY'S PRICE.**",
           "... **VERDICT: NO AT THIS PRICE.** The thesis strengthened ...")})) == 1)
    ok("header matching body -> silent", check_header_vs_body({"TRY-E": (
        "e.md", "\U0001f534 **NO AT THIS PRICE**", "**VERDICT: NO AT THIS PRICE** unchanged")}) == [])
    ok("arrow declaration resolves to the RIGHT side",
       declared_verdict("verdict moved \U0001f7e1 CONDITIONAL -> \U0001f7e2 CLEAN today")[0] == "CLEAN")
    ok("card with no body declaration -> silent",
       check_header_vs_body({"TRY-F": ("f.md", "CONDITIONAL", "no declarations here")}) == [])

    # --- check B extraction: must catch real corrections, must NOT catch struck prose
    toks = struck_tokens_from_diff("+| VIX high ~~18.71~~ **-> 19.11** |\n+beta ~~n=2~~ WITHDRAWN\n")
    ok("extracts (label, value) pairs, not bare values", toks == {("high", "18.71"), ("beta", "n=2")})

    ok("★ struck PROSE containing true prices is NOT harvested (the consumer_check.py "
       "false-positive class this check was built to avoid)",
       struck_tokens_from_diff(
           "+~~The one thing I got beaten on: entry ($0.70 vs my $0.75) and exit "
           "($0.45 vs my $0.40 start), both filled.~~ WITHDRAWN IN FULL\n") == set())
    ok("short strike with NO replacement nearby is not a correction",
       struck_tokens_from_diff("+the old level ~~7.496~~ is gone\n") == set())
    ok("stopword is never accepted as a label",
       struck_tokens_from_diff("+it was ~~0.28~~ -> 0.53\n") == set())

    ok("catches naked superseded value where its LABEL is present",
       len(check_superseded_drift({("high", "18.71")},
           {"SETUPS.tsv": "row\tVIX cash-session high 18.71 vs the 23 line"})) == 1)
    ok("★ same number under a DIFFERENT label is NOT flagged — 0.53 is both a withdrawn "
       "beta and a real 25C leg fill price (key+value, never value alone)",
       check_superseded_drift({("beta", "0.53")},
           {"STATUS.md": "long 20C $1.23 / short 25C $0.53, filled at mark"}) == [])
    ok("annotated value is NOT flagged",
       check_superseded_drift({("high", "18.71")}, {"S.tsv": "high ~~18.71~~ -> TRUE 19.11"}) == [])
    ok("value annotated later in a long cell is NOT flagged (window, not segment)",
       check_superseded_drift({("high", "18.71")}, {
           "S.tsv": "session high 18.71 vs the >=23 line, no trigger missed -> CORRECTED to 19.11"}) == [])
    ok("value absent -> silent", check_superseded_drift({("high", "18.71")}, {"S.tsv": "nothing"}) == [])
    ok("value inside a LONGER number is NOT flagged (1.65 in $321.65)",
       check_superseded_drift({("limit", "1.65")},
           {"c.md": "Sell 1, limit $6.02 (Day), filled $6.06; realized +$321.65"}) == [])
    ok("same value as a whole number still fires ($1.65)",
       len(check_superseded_drift({("limit", "1.65")},
           {"c.md": "Buy 1, limit $1.65 (Day)"})) == 1)
    # ★ MIXED-CASE LABEL (regression, PROME D2 2026-07-30). A raw-vs-lowered compare
    # made every capitalised label silently inert while still being echoed in the
    # header — the guard advertised coverage it structurally could not deliver.
    ok("MIXED-CASE label still fires (was silently inert)",
       len(check_superseded_drift({("VIX3M/VIX min", "1.0888")},
           {"S.tsv": "VIX3M/VIX min print 1.0888 (never <1.0)"})) == 1)
    ok("MIXED-CASE label respects annotation",
       check_superseded_drift({("VIX3M/VIX min", "1.0888")},
           {"S.tsv": "VIX3M/VIX min print 1.0888 [CORRECTED -> TRUE 1.0683]"}) == [])
    # Every hand-seeded pair must be REACHABLE, or the registry is decorative.
    for _lbl, _tok in MANUAL_SUPERSESSIONS:
        ok(f"registry pair reachable: {_lbl}={_tok}",
           len(check_superseded_drift({(_lbl, _tok)}, {"S.tsv": f"{_lbl} {_tok} asserted"})) == 1)

    # --- extractors on synthetic surface text
    ok("SETUPS.tsv extractor keys on setup_id",
       setups_tsv_states("setup_id\tverdict\tstatus\nTRY-A\tCLEAN\tFIRED\n") == {"TRY-A": "CLEAN || FIRED"})
    ok("INDEX extractor reads id+status",
       index_md_states("| **TRY-A** | 🔴 NO AT THIS PRICE | SCOPE |") == {"TRY-A": "🔴 NO AT THIS PRICE"})
    ok("TRADE_BOOK last row wins",
       trade_book_states(
           "| d | TRY-A x | o | v | w | CONDITIONAL | c |\n"
           "| d | TRY-A y | o | v | w | CLOSED | c |") == {"TRY-A": "CLOSED"})
    ok("card header verdict is the FIRST one",
       cards_from_text("c.md", "**Setup ID:** `TRY-A` ·\n**Terry verdict:** CLEAN\nlater\n"
                               "**Terry verdict (2026-01-01):** CONDITIONAL")[1].startswith("CLEAN"))

    # --- checks F + G (2026-08-04). ⚠️ ACCEPTANCE WAS PRE-REGISTERED WITH WILL
    #     BEFORE THIS WAS BUILT: it must catch (a) the TRADE_BOOK structure drift
    #     and (b) the TRY-FIRE-005 SHELVED defect, tested on REAL historical text —
    #     and if it failed, the checker gets fixed, never the COMPATIBLE set.
    #     Both root causes turned out to be different from what I had recorded.

    # (a) ★ THE REAL 8/4 005 PAIR, verbatim from HEAD 7466191a4~1.
    _005 = {"TRY-FIRE-005": {
        "SETUPS.tsv": "CONDITIONAL || SHELVED",
        "INDEX.md": "🔴 DEAD — 7/10 COT print resolved DENY; never entered, $0 at risk; "
                    "terminal per its own kill rule",
    }}
    ok("★ 005: DEAD now parses (it did not, which is why the defect survived)",
       state_of(_005["TRY-FIRE-005"]["INDEX.md"]) == "DEAD")
    ok("★ 005: SHELVED-vs-DEAD is now a check-A finding (was ZERO findings, printed ✓)",
       len(check_state_agreement(_005)) == 1)

    # (b) ★ THE REAL 8/4 TRADE_BOOK COLUMN BUG — a 6-cell row whose cells[5] is the path.
    _tb6 = ("| 2026-08-04 | TRY-BRENT-USOARM — USO Oct-16-2026 125C/135C call debit spread x1 "
            "| BRENT | CONDITIONAL — leg (b) passes | PENDING — awaiting Will [Approve] "
            "| `setups/BRENT_uso-convex-arm_2026-08-04.md` |")
    ok("★ TRADE_BOOK 6-cell row yields the STATUS, not the file path (silent data loss)",
       "PENDING" in trade_book_states(_tb6)["TRY-BRENT-USOARM"])
    _tb7 = ("| 2026-07-30 | TRY-FIRE-004 x | owner | thesis | verdict | FIRED/ACTIVE "
            "| `setups/f.md` |")
    ok("7-cell row still yields the STATUS (no regression on the majority shape)",
       trade_book_states(_tb7)["TRY-FIRE-004"] == "FIRED/ACTIVE")

    # (c) check F — unparseable must be distinguishable from silent
    ok("★ F: a cell with text but no known state is FLAGGED, not silently skipped",
       len(check_unparseable_claims({"TRY-X": {"INDEX.md": "🔴 ZOMBIFIED — some new word"}})) == 1)
    ok("F: a bare file path is exempt (legitimately carries no state)",
       check_unparseable_claims({"TRY-X": {"TB": "`setups/x.md`"}}) == [])
    ok("F: an empty cell is silent — absence is legitimate, unreadability is not",
       check_unparseable_claims({"TRY-X": {"TB": "   "}}) == [])
    ok("F: a parseable cell is silent",
       check_unparseable_claims({"TRY-X": {"INDEX.md": "🟡 CONDITIONAL — awaiting"}}) == [])

    # (d) check G — the 8/4 structure drift, with the STATE token agreeing on both sides
    _drift = {"TRY-BRENT-USOARM": {
        "TRADE_BOOK.md": "CONDITIONAL — USO Oct-16-2026 125C/135C call debit spread x1 @ $2.50",
        "INDEX.md": "CONDITIONAL — REVISED: `125C/130C ×2` @ LIMIT $1.65",
    }}
    ok("★★ G: catches the REAL 8/4 drift — both surfaces say CONDITIONAL, strikes differ",
       len(check_structure_agreement(_drift)) == 1)
    ok("G: agreeing surfaces are silent",
       check_structure_agreement({"T": {"a": "125C/130C ×2", "b": "the 125/130 spread"}}) == [])
    ok("★ G: NO FP — a cell naming the recommendation AND its alternative uses the FIRST "
       "(headline) structure, which is how both surfaces are written",
       check_structure_agreement({"T": {
           "SETUPS.tsv": "RECOMMENDED: 125C/130C x2 @ $1.50. ALTERNATIVE: 125C/135C x1 @ $3.30",
           "INDEX.md": "`125C/130C ×2` @ LIMIT $1.50. Alternative: `125/135 ×1` @ $3.30"}}) == [])
    ok("★ G: NO FP — a STRUCK superseded structure is history, not a competing claim",
       check_structure_agreement({"T": {
           "a": "~~125C/135C ×1~~ -> 125C/130C ×2", "b": "125C/130C ×2"}}) == [])
    ok("G: expiry drift is caught too",
       len(check_structure_agreement({"T": {"a": "Oct-16-2026 125/130", "b": "Sep-18 125/130"}})) == 1)
    ok("G: silent when only ONE surface asserts a structure (surfaces differ in verbosity)",
       check_structure_agreement({"T": {"a": "125C/130C ×2", "b": "CONDITIONAL, see card"}}) == [])

    # --- check E: future-dated stamps (2026-08-04)
    _now = datetime(2026, 8, 4, 12, 0)          # pinned: never read the real clock in a test
    _d = _now.strftime("%Y-%m-%d")

    ok("★ catches the REAL 8/4 defect — card §9 stamped 12:20 at 11:11 wall clock",
       len(check_future_stamps({"card": f"## 9. UPDATE {_d} ~12:20 ET — BRENT RULED"}, _now)) == 1)
    ok("catches the short-date form used in INDEX/SETUPS ('REVISED 8/4 12:20')",
       len(check_future_stamps({"INDEX.md": "🔴 **REVISED 8/4 12:20 — BRENT RULED**"}, _now)) == 1)
    ok("catches a packet 'Sent:' stamp running ahead (BRENT's +66min)",
       len(check_future_stamps({"pkt": f"**Sent:** {_d} ~12:55 ET · Class: ruling"}, _now)) == 1)
    ok("a stamp in the PAST is silent",
       check_future_stamps({"S": f"**Updated:** {_d} 11:45 ET"}, _now) == [])
    ok("within tolerance is silent (write-lag, not skew)",
       check_future_stamps({"S": f"**Updated:** {_d} 12:01 ET"}, _now) == [])

    # ⚠️ The FP cases. A guard that fires on this desk's normal state stops being
    # read — that has already happened twice here (mark_asof "STALE 10bd",
    # boot.py "0 of 15"). Every line below is real text from live TERRY surfaces.
    ok("★ NO FP: a SCHEDULED future event on today's date is not a stamp",
       check_future_stamps({"S": f"CURRENT STATE — {_d}: leg (a) grades on the close ~16:15"}, _now) == [])
    ok("★ NO FP: a dated obligation on ANOTHER day ('8/7 15:30 COT')",
       check_future_stamps({"S": "⏰ Dated obligations: **8/7 15:30** COT → 007 resolver"}, _now) == [])
    ok("★ NO FP: a future time with no date anchor is skipped by design",
       check_future_stamps({"S": "### D. Live at 16:15 — nothing here fires anything"}, _now) == [])
    ok("★ NO FP: an ordinary prose line that happens to carry a time",
       check_future_stamps({"S": f"{_d}: the 15:30 print is BRENT's to grade"}, _now) == [])
    ok("NO FP: a STRUCK stamp is history, not a live claim",
       check_future_stamps({"S": f"**Updated:** ~~{_d} 12:20 ET~~ -> 11:11"}, _now) == [])
    ok("expiry/resolver wording suppresses even a keyword line",
       check_future_stamps({"S": f"UPDATE {_d}: arm expires 16:15"}, _now) == [])
    # ★ THE LIVE FALSE POSITIVE that the keyword-blacklist version shipped with —
    #   real text from SETUPS.tsv:12 / TRADE_BOOK.md:32. The date sits far from the
    #   time, in a different clause of a long ledger cell. Caught only by running
    #   the guard against the actual ledger, never by the 11 cases above.
    ok("★★ NO FP: the real ledger row that broke the keyword version "
       "('graded' + 'on the close ~16:15', date far away)",
       check_future_stamps({"SETUPS.tsv":
           f"{_d}\tTRY-BRENT-USOARM\tUSO call spread. LEG (a) STILL NOT GRADED BY "
           f"TERRY - BRENT's gate, on the close ~16:15. Chain pulled {_d} 11:34."}, _now) == [])
    ok("adjacency is what does the work: same line, time moved NEXT TO the date, fires",
       len(check_future_stamps({"S": f"Chain pulled {_d} 16:15 ET"}, _now)) == 1)

    # -------- check E ISO-seconds repair (DAEDALUS 2026-11-16). The founding defect:
    # "T20:22:46" was read as 22:46, because the old regex could not start after "T"
    # and so matched the minutes:seconds pair.
    ok("★★ NO FP: an ISO stamp WITH SECONDS in the past is silent (was read as MM:SS)",
       check_future_stamps({"S": f"**Updated:** {_d}T11:22:46 ET"}, _now) == [])
    _iso = check_future_stamps({"S": f"**Updated:** {_d}T12:20:05 ET"}, _now)
    ok("★ an ISO stamp WITH SECONDS in the future fires, and reports the HOUR:MINUTE",
       len(_iso) == 1 and "reads 12:20" in _iso[0])
    ok("an ISO stamp without seconds is read the same way",
       len(check_future_stamps({"S": f"**Updated:** {_d}T12:20 ET"}, _now)) == 1)
    ok("a plain spaced stamp with seconds is read as HH:MM, not MM:SS",
       check_future_stamps({"S": f"**Updated:** {_d} 11:22:46 ET"}, _now) == [])
    ok("an explicit-zone ISO stamp (UTC 'Z') is skipped, not compared to the local clock",
       check_future_stamps({"S": f"**Updated:** {_d}T16:20:05Z"}, _now) == [])
    ok("an explicit-offset ISO stamp ('+00:00') is skipped likewise",
       check_future_stamps({"S": f"**Updated:** {_d}T16:20:05+00:00"}, _now) == [])
    ok("★ a spaced range start still fires: '-12:45' is a range end, not a zone offset",
       len(check_future_stamps({"S": f"**Updated:** {_d} Tue **12:20-12:45 ET**"}, _now)) == 1)
    ok("a time glued to letters stays unmatched, as before ('12:30ET')",
       check_future_stamps({"S": f"**Updated:** {_d} 12:30ET"}, _now) == [])

    # -------- check E token-boundary repair (DAEDALUS 2026-12-10). The founding defect,
    # found by TERRY on 2026-12-03: today's "12/3" matched inside "12/31".
    _n3 = datetime(2026, 12, 3, 10, 33)
    # Verbatim setups/INDEX.md line 68 as it stood on 2026-12-03 (commit 64bea8373e).
    _real_1203 = (
        "| **MGMT-KRE65P-DEC31** | CONDITIONAL — current state declaration; prior dated details follow. "
        "🟡 **MANAGEMENT NOTE, 2026-10-01 — recorded, Will's hand (TRY-COND-KREADD read NO FILL the same day; not re-litigated); "
        "sell-or-roll by Thu 12/31 15:00 ET.** Rolled 9/30 out of the Sep-30 60P (strike 60 → 65). "
        "4.9% OTM at 11:09; 2.00/2.28, OI 83 — work a limit. "
        "| MGMT | KRE Dec-31 65P ×2 (bought 9/30 @ $1.68, $337.33) | Thu 12/31 15:00 ET | REGINALD; Will's hand | `USO150C-KRE65P_roll-management-notes_2026-10-01.md` § B |")
    ok("★★ NO FP: the real 12/03 line - '12/3' must not match inside '12/31' (a time stop)",
       check_future_stamps({"INDEX.md": _real_1203}, _n3) == [])
    ok("NO FP: a short rebuilt line of the same shape ('time stop Thu 12/31 15:00 ET')",
       check_future_stamps({"INDEX.md": "| QQQ-BOUNCE | time stop Thu 12/31 15:00 ET | "
                                        "updated on the trigger log |"}, _n3) == [])
    ok("★ a true future stamp on today's short date still fires ('REVISED 12/3 12:20')",
       len(check_future_stamps({"INDEX.md": "🔴 **REVISED 12/3 12:20 — BRENT RULED**"}, _n3)) == 1)
    ok("NO FP: '12/1' does not match inside '12/10' (every 12/10 to 12/19 line, read on 12/1)",
       check_future_stamps({"S": "updated: order day 12/10 15:55 ET"},
                           datetime(2026, 12, 1, 10, 0)) == [])
    ok("★ NO FP on the LEFT side: '1/15' does not match inside '11/15' (January reads)",
       check_future_stamps({"S": "graded 11/15 16:20 ET"}, datetime(2027, 1, 15, 10, 0)) == [])
    ok("NO FP: the zero-padded token '01/15' does not match inside '01/150'",
       check_future_stamps({"S": "updated: row 01/150 16:20"}, datetime(2027, 1, 15, 10, 0)) == [])
    ok("NO FP: the ISO token does not match inside a longer digit run",
       check_future_stamps({"S": "updated: id 2026-12-031 12:20"}, _n3) == [])
    ok("today's short date followed by a comma still counts ('12/3, 12:20')",
       len(check_future_stamps({"S": "Updated 12/3, 12:20 ET"}, _n3)) == 1)
    ok("today's short date at the start of a line and in parentheses still counts",
       len(check_future_stamps({"S": "12/3 12:20 updated"}, _n3)) == 1
       and len(check_future_stamps({"S": "Updated (12/3 12:20)"}, _n3)) == 1)
    ok("today's date written with slashes and a year still counts ('2026/12/3 12:20')",
       len(check_future_stamps({"S": "Updated 2026/12/3 12:20"}, _n3)) == 1)
    ok("the zero-padded short date still counts ('12/03 12:20')",
       len(check_future_stamps({"S": "Updated 12/03 12:20"}, _n3)) == 1)
    _j5 = datetime(2027, 1, 5, 10, 0)
    ok("the half-padded form '01/5' still counts, as it did before the repair",
       len(check_future_stamps({"S": "Updated 01/5 12:20"}, _j5)) == 1)
    ok("the half-padded form '1/05' counts (new detection: it was missed before the repair)",
       len(check_future_stamps({"S": "Updated 1/05 12:20"}, _j5)) == 1)
    ok("NO FP: on 1/5 neither '11/5' nor '1/50' is today's date, nor '11/05' (guards the new '1/05' form)",
       check_future_stamps({"S": "graded 11/5 16:20 ET"}, _j5) == []
       and check_future_stamps({"S": "updated: row 1/50 16:20"}, _j5) == []
       and check_future_stamps({"S": "graded 11/05 16:20 ET"}, _j5) == [])

    # -------- check H: contract count (added 2026-08-19) — the doctored pre-fix
    # state IS the test: these are the verbatim strings that stood on the live
    # registry from 7/31 to 8/19 while every check printed CLEAN.
    ok("★★ H FIRES on the founding defect — INDEX cell as it stood this morning (30× vs 25 live)",
       len(contract_count_findings("TRY-FIRE-004", 25, {"INDEX.md":
           "| **TRY-FIRE-004** | 🟢 **FIRED LIVE 7/20** (30× 77P @ $0.11, $330 at risk; ~$170 bank dry) | FLOW |"})) == 1)
    ok("★★ H FIRES on pre-fix TRADE_BOOK last row ('APPROVED + FILLED 30× @ $0.11')",
       len(contract_count_findings("TRY-FIRE-004", 25, {"TRADE_BOOK.md(last row)":
           "| **2026-07-20** | **★ TRY-FIRE-004 re-fire** | BOND | CLEAN | **APPROVED + FILLED 30× @ $0.11 = $330 at risk** | FIRED/ACTIVE |"})) == 1)
    ok("H CLEAN on the post-fix INDEX cell (25× live present beside the 30× history)",
       contract_count_findings("TRY-FIRE-004", 25, {"INDEX.md":
           "| **TRY-FIRE-004** | 🟢 **FIRED LIVE 7/20 — 25× live** (filled 30× @ $0.11; 5 harvested 7/31; 25× remain) |"}) == [])
    ok("H CLEAN on the card-header form — fill history and live count coexist ('30× TLT … 25 remain')",
       contract_count_findings("TRY-FIRE-004", 25, {"card": "**Fired:** 2026-07-20 — 30× TLT Sep-30-26 77P @ $0.11. Will sold 5 at 3.23× on 7/31; 25 remain."}) == [])
    ok("★ NO FP: a harvest-gate multiplier is not a count ('harvest ≥3× (≥$0.33) → take half')",
       contract_count_findings("TRY-FIRE-004", 25, {"S": "harvest ≥3× (≥$0.33) → take half"}) == [])
    ok("★ NO FP: realized/trajectory multipliers are not counts ('3.23×', '2.4× → 1.254× → 0.735×', '~17×')",
       contract_count_findings("TRY-FIRE-004", 25, {"S": "realized 3.23× fees-in; gate trajectory 2.4× → 1.254× → 0.735×; TLT 75 ≈ ~17×"}) == [])
    ok("NO FP: struck count is history — '~~30× live~~ → 25× live' reads as 25",
       contract_count_findings("TRY-FIRE-004", 25, {"S": "~~30× live~~ → 25× live"}) == [])
    def _count_row(qty: int, status: str, lane: str) -> str:
        fields = [""] * 20
        fields[1], fields[4] = "TRY-FIRE-004", f"TLT 77P x{qty}"
        fields[12], fields[18] = status, lane
        return "\t".join(fields)

    # Fixtures exercise the reader independently of the real position's expiry.
    # A live-book assertion made this selftest fail once 004 closed in September.
    _count_fixture = "\n".join([
        _count_row(20, "OPEN", "real"), _count_row(5, "OPEN", "real"),
        _count_row(45, "OPEN", "paper"), _count_row(30, "CLOSED", "real"),
    ])
    ok("H sums OPEN real rows and excludes paper would-fires and closed real rows",
       paper_live_counts(_count_fixture) == {"TRY-FIRE-004": 25})
    ok("H has no live count after all real lots close",
       paper_live_counts(_count_row(25, "CLOSED", "real")) == {})

    # ---- CHECK I — inbox-at-closeout. Scope is the ONLY thing that can be wrong here
    # (the check itself just lists files), so every exclusion gets a permanent case.
    # A false positive on WILL/ or processed/ would train the reader to ignore the line,
    # which is the only way an advisory guard dies.
    import tempfile as _tf
    _d = Path(_tf.mkdtemp()) / "inbox"
    _d.mkdir()
    (_d / "processed").mkdir()
    (_d / "WALTER" / "processed").mkdir(parents=True)
    (_d / "WILL").mkdir()
    (_d / "open_top.md").write_text("x")                    # SHOULD fire
    (_d / "WALTER" / "open_sub.md").write_text("x")          # SHOULD fire
    (_d / "processed" / "done.md").write_text("x")           # must NOT
    (_d / "WALTER" / "processed" / "done.md").write_text("x")  # must NOT
    (_d / "WILL" / "raw_drop.md").write_text("x")            # must NOT — Will's own lane
    (_d / "README.md").write_text("x")                       # must NOT
    (_d / ".gitkeep").write_text("x")
    (_d / "readme.md").write_text("x")
    (_d / "open_receipt.json").write_text("{}")
    (_d / "WALTER" / "attachment.txt").write_text("x")
    (_d / "processed" / "done.json").write_text("{}")
    (_d / "WILL" / "raw_receipt.json").write_text("{}")
    _save_inbox, _save_terry = INBOX, TERRY
    try:
        globals()["INBOX"], globals()["TERRY"] = _d, _d.parent
        _got = {r.split("/")[-1] for r, _, _ in open_inbox_packets()}
        _lab = [w for _, w, _ in open_inbox_packets()]
        import boot as _boot
        _save_boot_terry = _boot.TERRY_DIR
        try:
            _boot.TERRY_DIR = _d.parent
            _boot_paths = set(_boot.unprocessed_inbox())
        finally:
            _boot.TERRY_DIR = _save_boot_terry
        _closeout_paths = {r.removeprefix("inbox/") for r, _, _ in open_inbox_packets()}
    finally:
        globals()["INBOX"], globals()["TERRY"] = _save_inbox, _save_terry
    ok("I: fires on an open packet at top level AND in inbox/<AGENT>/",
       _got == {"open_top.md", "open_sub.md", "open_receipt.json", "attachment.txt"})
    ok("I: JSON and attachments are visible at both boot and closeout",
       _boot_paths == _closeout_paths and "open_receipt.json" in _boot_paths
       and "WALTER/attachment.txt" in _boot_paths)
    ok("I: processed and WILL JSON receipts remain excluded",
       "done.json" not in _got and "raw_receipt.json" not in _got)
    ok("I: NO FP on processed/ — at either level (this is the whole point of the lane)",
       "done.md" not in _got)
    ok("I: NO FP on inbox/WILL/ — Will's raw drop zone is not an agent packet lane",
       "raw_drop.md" not in _got)
    ok("I: NO FP on README.md", "README.md" not in _got)
    ok("I: an uncommitted packet is labelled UNCOMMITTED, never given a fake age",
       _lab and all(w == "UNCOMMITTED" for w in _lab))

    # ---- verdict perimeter clause (DAEDALUS F-1, 2026-09-05)
    ok("F-1: only age>=1 counts as an advisory 🔴 — a drain failure, not late mail",
       advisory_red_count([("a", "2026-09-04", 1), ("b", "2026-09-03", 2)]) == 2)
    ok("F-1: an age-0 packet landed AFTER the drain and is NOT a 🔴",
       advisory_red_count([("a", "2026-09-05", 0)]) == 0)
    ok("F-1: UNCOMMITTED/unparseable (age None) is in flight, NOT a 🔴",
       advisory_red_count([("a", "UNCOMMITTED", None)]) == 0)
    ok("F-1: mixed section I counts only the red rows",
       advisory_red_count([("a", "2026-09-04", 1), ("b", "2026-09-05", 0),
                           ("c", "UNCOMMITTED", None)]) == 1)
    ok("F-1: a drained inbox adds no clause at all",
       advisory_red_count([]) == 0)

    print(f"\n  {'SELFTEST PASS' if not fails else f'SELFTEST FAIL ({fails})'}")
    return 1 if fails else 0


# ---------------------------------------------------------------- main

def main() -> int:
    ap = argparse.ArgumentParser(description="TERRY ledger sweep — card/ledger state agreement + superseded-token drift")
    ap.add_argument("--since", default="2 days ago", help="git window for check B (default: '2 days ago')")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--explain", action="store_true")
    args = ap.parse_args()

    if args.explain:
        print(__doc__)
        return 0
    if args.selftest:
        rc = selftest()
        print("\n--- live run ---")
        rc_live = run_live(args.since)
        return rc or rc_live
    return run_live(args.since)


def run_live(since: str) -> int:
    print("TERRY ledger sweep")
    print("==================")
    if not SETUPS_TSV.exists():
        print("  FAIL — run from repo root: (cd \"$(git rev-parse --show-toplevel)\" && python3 AGENTS/TERRY/scripts/ledger_sweep.py)")
        return 1

    claims, cards, surfaces = gather_live()
    a = check_state_agreement(claims)
    c = check_header_vs_body(cards)
    d = check_read_sanity(claims)
    # Learned-from-diff pairs UNION hand-seeded ones. The manual set is what makes
    # check B's "CLEAN" mean what it reads as meaning — see MANUAL_SUPERSESSIONS.
    tokens = struck_tokens_from_diff(recent_diff(since)) | MANUAL_SUPERSESSIONS
    b = check_superseded_drift(tokens, surfaces)

    print(f"\nD. READ SANITY — did every surface actually parse?")
    if d:
        for f in d:
            print(f"  🔴 {f}")
    else:
        print("  ✓ every surface returned rows (a zero here would be a parser defect, not a clean ledger)")

    print(f"\nC. CARD HEADER vs ITS OWN BODY — {len(cards)} card(s)")
    if c:
        for f in c:
            print(f"  🔴 {f}")
    else:
        print("  ✓ every card header matches its latest in-body verdict")

    print(f"\nA. STATE AGREEMENT — {len(claims)} setup_ids across "
          f"{len({s for c in claims.values() for s in c})} surfaces")
    if a:
        for f in a:
            print(f"  🔴 {f}")
    else:
        print("  ✓ all surfaces agree")

    print(f"\nB. SUPERSEDED-VALUE DRIFT — {len(tokens)} corrected value(s) since '{since}'"
          + (f": {', '.join(f'{k}={v}' for k, v in sorted(tokens))}" if tokens else ""))
    if b:
        for f in b:
            print(f"  🔴 {f}")
    else:
        print("  ✓ no naked superseded values" if tokens else "  ✓ nothing corrected in window — nothing to sweep")

    now = datetime.now()
    # ⚠️ E scans the ledgers AND THE CARDS. check B's DRIFT_SURFACES list excludes
    # cards, and the 8/4 skew that motivated this check lived in a card header
    # ("## 9. UPDATE 2026-08-04 ~12:20 ET", written 11:11). Reusing B's list would
    # have shipped a guard blind to its own founding incident.
    stamp_surfaces = dict(surfaces)
    for card in sorted(CARD_DIR.glob("*.md")):
        stamp_surfaces[f"card({card.name})"] = read(card)
    e = check_future_stamps(stamp_surfaces, now)
    print(f"\nE. FUTURE-DATED STAMPS — {len(stamp_surfaces)} surface(s) "
          f"(ledgers + cards), clock now {now.strftime('%Y-%m-%d %H:%M')}")
    if e:
        for f in e:
            print(f"  🔴 {f}")
    else:
        print("  ✓ no stamp claims a time that has not happened yet")

    f = check_unparseable_claims(claims)
    print(f"\nF. UNREADABLE STATE CLAIMS — is a surface silently dropping out of check A?")
    if f:
        for x in f:
            print(f"  🔴 {x}")
    else:
        print("  ✓ every non-empty claim parsed — check A's ✓ means COMPARED, not merely unread")

    g = check_structure_agreement(claims)
    print(f"\nG. STRUCTURE FINGERPRINT — strikes/expiry, where the STATE token agrees but the trade may not")
    if g:
        for x in g:
            print(f"  🔴 {x}")
    else:
        print("  ✓ no surface disagrees with another on strikes or expiry")

    h = check_contract_counts(cards)
    refs = paper_live_counts()
    print(f"\nH. CONTRACT COUNT vs OPEN REAL PAPER ROWS — "
          f"{len(refs)} live reference(s): {', '.join(f'{k}={v}×' for k, v in sorted(refs.items())) or 'none'}")
    if h:
        for x in h:
            print(f"  🔴 {x}")
    else:
        print("  ✓ every registry surface carries the live contract count"
              if refs else "  ✓ no open real paper rows — nothing to validate")

    # ---- CHECK I — advisory only, DELIBERATELY NOT SUMMED INTO `total` (see docstring)
    pk = open_inbox_packets()
    print(f"\nI. INBOX AT CLOSEOUT (advisory — never blocks) — {len(pk)} undrained packet(s)")
    if pk:
        for rel, when, age in pk:
            if age is None:
                tag = f"{when} — a peer wrote it and has not committed; IN FLIGHT"
            elif age == 0:
                tag = f"added {when} (today) — likely landed AFTER the boot drain"
            else:
                tag = (f"added {when} ({age}d) — 🔴 SURVIVED {age} BOOT REPORT(S): "
                       f"this is a DRAIN failure, not late mail")
            print(f"  📬 {rel}\n       {tag}")
        print("  → consume it, or state the disposition in the commit message. "
              "⛔ Do NOT git mv to processed/ just to clear this line — an unread "
              "packet filed as consumed is worse than one left visible.")
    else:
        print("  ✓ 0 undrained (inbox/ + inbox/<AGENT>/, excl. WILL drop zone)")

    total = len(a) + len(b) + len(c) + len(d) + len(e) + len(f) + len(g) + len(h)

    # ---- VERDICT NAMES ITS PERIMETER (DAEDALUS F-1, 2026-09-05)
    # The verdict sums A–H only, which is CORRECT — check I is advisory by design
    # (see its docstring: if I blocked, the cheapest remedy would be `git mv` to
    # processed/ WITHOUT READING, manufacturing a false consumption record). The
    # defect was the WORD: a bare `✅ CLEAN` printed directly beneath a section I
    # holding two 🔴 DRAIN FAILURES, so a skim reader — or anything keyed to the
    # last line — took CLEAN as the whole answer. On 2026-09-05 it did exactly
    # that over two 9/4 PROME packets, one of them a dated grade due 9/11.
    # ⛔ The fix is the perimeter, NOT promoting I to a blocker. Naming the
    # scope of a PASS is the same discipline as
    # `finding_instrument_reports_clean_against_the_wrong_reference`: a clean
    # verdict that does not say what it covers is read as covering everything.
    advisory = advisory_red_count(pk)
    verdict = (f"🔴 {total} FINDING(S) (A–H) — sweep before closeout" if total
               else "✅ CLEAN (A–H)")
    if advisory:
        verdict += f" · {advisory} advisory 🔴 in section I"
    print(f"\n{verdict}")
    return 1 if total else 0


if __name__ == "__main__":
    raise SystemExit(main())
