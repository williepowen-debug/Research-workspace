#!/usr/bin/env python3
"""spawn_list.py — the SPAWN-DRIVER instrument (WQ-184 L1). Read-only.

STATUS: LIVE under WQ-184 — Will 2026-09-05 21:42 ET, verbatim "approve WQ-184 with your recs"
(record PROME/proposals/2026-09-05_spawn-driver-RULED.md). Wired into `prome_gate.py boot` (horizon 0)
and `closeout` (horizon 1 weekday / 3 Fri-Sat). The RULE it serves (L0, PROME/CLAUDE.md spawn block):
a registered dated row with a dark owner is a Tier-1 spawn at the first PROME boot on/after its date —
no nod; no count cap since WQ-667 B (2026-11-10), memory measured before each launch; ACTIVE owner ⇒ consumer read at the owner's artifact first; Will-owned ⇒ queue.
Review sitting 2026-09-19 (DOCKET).

QUESTION IT ANSWERS: which registered dated rows have arrived (or arrive before the next boot) whose
OWNER has no session to run them? Detection already exists in three places (desk boot.py checks,
prome_gate's DOCKET overdue / lands-today checks, docket_view) — none names a spawn candidate. This
does, and only this. It never spawns, never edits.

METHOD (every leg verifiable at the artifact):
  rows      PROME/DOCKET.tsv (key D:L<line>, physical line = the citation key, WQ-138). Live = state_kind
            PENDING per scripts/docket_view.py (PENDING / ★ / RE-DATED / SLID lead tokens); COVERED in state
            or notes = already dispositioned (check_docket_today's convention) → excluded. Undated rows are
            not this instrument's.
            + PROME/GATES.tsv LIVE rows at their review_by (key G:<gate_id>) — prome_gate already BLOCKS on a
            passed INSTRUMENT review_by; this names WHO runs the review, INSTRUMENT and JUDGEMENT alike.
  due       DOCKET date cell end-of-range, or the leading YYYY-MM-DD of GATES review_by, <= today + HORIZON.
            Overdue rows always listed.
  owner     FIRST desk token of the owner cell ("HANS (owner) / PROME (consumer read)" → HANS).
            PROME-owned → PROME does it; Will-owned → WILL_QUEUE, never a spawn.
  liveness  proxy = the owner's newest SELF-COMMIT: newest commit whose SUBJECT begins "<OWNER>:" or
            "<OWNER> ->" (never a path-scoped log — [[finding_path_scoped_git_log_measures_inbound_traffic]]:
            AGENTS/X/ receives other desks' mail). The second leg — harness `ListAgents` in the SAME MINUTE —
            is done in-session by PROME (a script cannot call it): a live desk is DOORBELLED, never spawned
            (PROME/CLAUDE.md desk-spawn preflight, WQ-178).
  class     DARK        owner's last self-commit is BEFORE the row's start date  → Tier-1 due-row spawn candidate
            ACTIVE      owner committed on/after the row's start date           → consumer read at the OWNER's
                        artifact FIRST (the L115 receipt-gap class: graded 8/7, coordinator row PENDING 29d)
            LANDS-IN-k  not yet due; printed with the owner's last-commit age so closeout can SLATE what lands
                        in the gap to the next boot (the spawn waits for the first boot on/after the date)
            PROME-OWNED / WILL-OWNED as above.
  cadence   NOT modelled in v1 — the Class 8 DESK cadence column (STATE_VOCABULARY, Will-approved 8/21,
            "instrument = fleet_triage.py, PROME applies the column") was UNBUILT at 2026-09-05 (VERIFIED:
            no cadence column in PROME/ROSTER.md; fleet_triage.py absent from PROME/tools, scripts,
            AGENTS/DAEDALUS/scripts) — commissioned as WQ-184 leg ⑥ (DOCKET, 2026-09-19). A WEEKLY desk whose
            row lands on its own day reads DARK here; the in-session ListAgents leg and the owner's STATUS
            "next boot" line are the v1 corrective. When the column lands, DARK requires last-commit older
            than the declared cadence.

EXIT: 1 when any DARK candidate exists (the gate prints them as ⚠️ lines), else 0. --selftest: 0 pass / 1 fail.
USAGE: python3 PROME/tools/spawn_list.py [--horizon N] [--tsv] [--as-of YYYY-MM-DD] [--docket PATH|REV:PATH] [--selftest]
"""
import argparse, datetime as dt, hashlib, json, re, subprocess, sys
from typing import NamedTuple
from pathlib import Path

ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip())
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


# ⛔ ONE interpretation of "is this row still open", imported — never re-implemented here.
# scripts/docket_view.py is the declared authority (this file's own docstring already said so)
# and this module used to carry a SECOND copy of the rule. The two copies happened to agree on
# all 368 live rows when checked 2026-09-13, which is exactly why a divergence would have been
# invisible. The real incident was neither copy: PROME prepared a spawn brief from an ad-hoc
# `$4 ~ /PENDING/` SUBSTRING match, which matches the word PENDING inside TERMINAL rows'
# "prior:" history chains — 77 terminal rows matched, a backlog was fabricated from it, and a
# false premise about a Will-ruled retirement reached a desk. Fixing that with care alone does
# not work; the fix is that the shared reading is the ONLY reading and is easy to call
# (see --open below). (Will, 2026-09-13.)
_DV = ROOT / "scripts"
if str(_DV) not in sys.path:
    sys.path.insert(0, str(_DV))
from docket_view import state_kind, owner_names   # noqa: E402  — fail LOUD if either moves; never fall back to a local copy


COVERED_SELF = re.compile(r"COVERED:[^·|]*\bPROME\b[^·|]*\b(?:L0 SPAWN|SPAWN|SLATED|SLATE)\b", re.I)   # legacy form, kept for the record; coverage() below is the predicate

# ── coverage predicate (DOCKET L368 redesign, 2026-10-30; acceptance PROME/tools/tests/ACCEPTANCE_spawn_list_covered_L368_2026-10-30.md)
# The old predicate was `"COVERED" in cell.upper()` — a SUBSTRING. It read "recovered" (L800, the day's
# position-facing row), "Not COVERED" (L40 · L263), prose "covered by" (L565 · L734 · L812), PROME's own
# slate in any wording but the one regex (L317 HANS), and a lapsed promise (L440 · L445, sitting 10/25)
# as live coverage — and hid them without a count. Rules, in the order they fire:
#   form      : uppercase whole-word COVERED immediately followed by ':' or '(' — else NOT an annotation
#   negation  : NOT/Not/never COVERED, or UNCOVERED — NOT an annotation
#   self-slate: the clause names PROME and a slate/spawn/wake word, either order — the driver's own job
#   lapsed    : a promise date (sitting-YYYY-MM-DD, or by/to/until/through/before/at/on-after <date>) before
#               today — the promise has passed; dates inside an "… ET)" parenthetical are stamps, not promises
#   history   : the annotation sits in the state cell's HISTORY, not its current part (2026-12-23, see _in_history)
#   covered   : everything else that is a form-valid annotation — suppressed, but PRINTED (render → covered_rows)
_COV_FORM = re.compile(r"\bCOVERED\s*[:(](?![`'\"])")   # a quoted/backticked `COVERED:` is prose ABOUT the form (L368's own cell), not an annotation
_COV_NEG = re.compile(r"\b(?:NOT|Not|never)\s+COVERED\b|\bUNCOVERED\b")
# self-slate: PROME is the SUBJECT of the slate (PROME spawns/wakes/slates it, it sits on PROME's or Will's slate, or
# PROME reads it at its own boot). A bare slate word anywhere in the clause is NOT enough — "calendar spawn suppressed"
# (L198) and an annotation stamp "by PROME" (every cell) would otherwise collide (found at the first fixture run).
_COV_SELF = re.compile(
    r"\bPROME\s+(?:re-?)?(?:spawns?|wakes?|slates?|slated|dispatch(?:es)?|L0-?spawns?)\b"          # PROME spawns / PROME slated
    r"|\bPROME\s+(?:will|to|then|would)\s+(?:re-?)?(?:spawn|wake|slate|dispatch)\b"               # PROME will wake …
    r"|\b(?:re-?spawned|spawned|woken|waked|slated|dispatched)\s+by\s+PROME\b"                     # spawned by PROME (passive)
    r"|\bslated\s+(?:for|at|tonight|today)\b|\bon\s+Will[\u2019']?s\s+slate\b|\bboot\s+slate\b"  # slated for …; on Will's slate
    r"|\bL0[\s-]spawn\w*|\bWQ-184\s+(?:wake|driver|spawn)\b"                                      # L0 spawn(ed); WQ-184 wake
    r"|\b(?:next\s+)?PROME(?:[\u2019']s)?\s+(?:next\s+)?boots?\b", re.I)                             # PROME boot / next PROME boots / PROME's next boot
_COV_STAMP = re.compile(r"\([^()]*\bET\b[^()]*\)")
_COV_PROMISE = re.compile(r"sitting-(\d{4}-\d{2}-\d{2})|\b(?:by|to|until|through|before|at|on/after)\s+(\d{4}-\d{2}-\d{2}|\d{1,2}/\d{1,2})\b", re.I)

# history (acceptance ACCEPTANCE_spawn_list_covered_history_2026-12-23.md, as amended): a state cell is written newest
# first, so an annotation after one of these literal markers (was: · prior: · earlier: · history: · superseded:, each
# optionally followed by state/cell/status) is an EARLIER state's and does not hide the row. Not read: "it stood:",
# "dated state:", "before that:" (declared in the acceptance file); a current annotation goes at the FRONT of the cell.
# "PRIOR STATE, verbatim:" is NOT a marker: DOCKET L140 and L198 quote a state that still stands and stay suppressed.
_COV_HIST = re.compile(r"\b(?:was|prior|earlier|history|superseded)(?:\s+(?:state|cell|status))?\s*:", re.I)


def _in_history(before: str) -> bool:
    """`before` = the state cell up to its first annotation."""
    return bool(_COV_HIST.search(before))


def _promise_dates(clause: str, today):
    text = _COV_STAMP.sub(" ", clause)
    out = []
    for m in _COV_PROMISE.finditer(text):
        tok = m.group(1) or m.group(2)
        try:
            if "-" in tok:
                out.append(dt.date.fromisoformat(tok))
            else:
                mo, da = tok.split("/")
                # M/D has no year: take the candidate nearest today (±183 d) so "by 12/31" read on Jan 2 and
                # "by 1/5" read on Dec 30 both resolve to the promise the writer meant (reader ❌2, 2026-10-30)
                cands = []
                for y in (today.year - 1, today.year, today.year + 1):
                    try:
                        cands.append(dt.date(y, int(mo), int(da)))
                    except ValueError:
                        continue
                if cands:
                    out.append(min(cands, key=lambda d: abs((d - today).days)))
        except ValueError:
            continue
    return out


def coverage(state_cell: str, notes_cell: str, today=None):
    """(suppressed, reason, clause). reason ∈ {"", "NOT-AN-ANNOTATION", "NEGATED", "SELF-SLATE", "LAPSED <date>",
    "HISTORY", "COVERED"}; only "COVERED" suppresses. HISTORY = it would have suppressed, but it is an earlier state's
    annotation; the notes cell is then not consulted, so this rule can only un-hide a row. `today` defaults to the wall clock (callers on frozen vintages pass it)."""
    today = today or dt.date.today()
    s = state_cell + " " + notes_cell
    m = _COV_FORM.search(s)
    if not m:
        return (False, "NOT-AN-ANNOTATION", "") if re.search(r"covered", s, re.I) else (False, "", "")
    # the clause: from the annotation to the next ' · ' or '|' (the cell's own separators)
    rest = s[m.start():]
    cut = re.search(r"\s·\s|\|", rest)
    clause = rest[:cut.start()] if cut else rest
    pre = s[max(0, m.start() - 12):m.start() + 8]
    if _COV_NEG.search(pre) or _COV_NEG.search(clause[:12]):
        return False, "NEGATED", clause
    if _COV_SELF.search(_COV_STAMP.sub(" ", clause)):
        return False, "SELF-SLATE", clause
    pd = _promise_dates(clause, today)
    if pd and max(pd) < today:
        return False, f"LAPSED {max(pd).isoformat()}", clause
    if m.start() < len(state_cell) and _in_history(state_cell[:m.start()]):
        return False, "HISTORY", clause
    return True, "COVERED", clause


def covered(state_cell: str, notes_cell: str, today=None) -> bool:
    """Spawn-candidate suppression. Signature kept (open_records · collect); see coverage() for the reasons.
    History: the 9/11 self-slate carve-out (L319 · L323 · L311 · L320 · L124) is now the SELF-SLATE rule, either order."""
    return coverage(state_cell, notes_cell, today)[0]


def covered_rows(docket_text: str, today, horizon_days: int):
    """Every PENDING row inside the horizon that coverage() SUPPRESSES — printed by render so suppression is never
    silent (acceptance A6). Not part of collect()'s rows: the slate's conservation count and Row's shape are untouched."""
    horizon = today + dt.timedelta(days=horizon_days)
    out = []
    for ln, raw in enumerate(docket_text.split("\n"), start=1):
        if not raw or raw.startswith("#"):
            continue
        c = raw.split("\t")
        if len(c) < 4 or state_kind(c[3]) != "PENDING":
            continue
        end_s = c[0].split("..")[-1].strip()
        if not DATE.fullmatch(end_s) or dt.date.fromisoformat(end_s) > horizon:
            continue
        sup, reason, clause = coverage(c[3], c[5] if len(c) > 5 else "", today)
        if sup:
            out.append((f"D:L{ln}", end_s, owner_token(c[2]), reason, re.sub(r"\s+", " ", clause)[:90] or "(empty clause)"))
    return out


def owner_token(cell: str) -> str:
    c = cell.strip()
    if c.lower().startswith("will"):
        return "WILL"
    m = re.match(r"\**([A-Z][A-Z0-9\-]{2,})", c)
    return m.group(1) if m else "?"


def read_text(spec: str) -> str:
    """PATH, or REV:PATH (a git object — the selftest's frozen vintage)."""
    if re.match(r"^[0-9a-f]{7,40}:", spec):
        return subprocess.run(["git", "-C", str(ROOT), "show", spec], capture_output=True, text=True, check=True).stdout
    p = Path(spec)
    return (p if p.is_absolute() else ROOT / p).read_text(encoding="utf-8")


SUBJECT_TAIL = r"(?=$|[^A-Za-z0-9_])"          # the desk name ends at a word boundary: `WAL` never matches `WALTER:`
_PROME_PERIMETER = ("PROME/", "FORGE/", "HEARTBEAT.md", "CLAUDE.md", "AGENTS.md", "USER.md", "KERNEL/", "MESSAGING/", "AGENTS/_",
                    ".claude/", "docs/", "BOARD/", "reviews/")            # L455 reader ❌3: root/shared dirs a desk never owns (scripts/ is NOT here — DAEDALUS's grant)
_PACKET = re.compile(r"^(AGENTS/[^/]+|PROME)/inbox/(?!processed/)[^/]+(/[^/]+)?$")   # a delivered packet (top level or a lane), never processed/
_SHARED_LOGS = ("AGENTS/SIGNALS.md", "AGENTS/WALTER/registry/CORRECTIONS.tsv", "AGENTS/SELF_RULINGS.tsv")   # carve-out ② rows (self-authored)
STRONG = lambda desk: re.compile(rf"^{re.escape(desk)}( ->|:)")   # the fleet's authorship convention (`<YOU> -> <RECIPIENT>: …`, `<YOU>: …`)


def subject_pattern(desk: str):
    return re.compile(rf"^{re.escape(desk)}{SUBJECT_TAIL}")


def grep_pattern(desk: str) -> str:
    """The git --extended-regexp prefilter (matches ANY message line; the subject is re-checked in Python)."""
    return f"^{re.escape(desk)}([^A-Za-z0-9_]|$)"


def attributed(desk: str, subject: str, paths) -> bool:
    """Is this commit the DESK's own? Subject = the candidate filter; PATHS decide (root CLAUDE.md Git Protocol:
    a desk commits inside its own directory, plus carve-outs ① packets into other inboxes, ③ memory/auto/, and
    scripts/-class grants that sit under no desk's home). DOCKET L455 (2026-09-25):
      · any path under the desk's home ⇒ its own;
      · the convention form `DESK:` / `DESK ->` ⇒ its own by subject (pre-L455 behaviour preserved, old-only = 0);
      · loose forms: a path under ANOTHER desk's home (outside a delivered packet / carve-out ② log) ⇒ NOT its own (MIDAS's `ZHAO refuted …`);
      · a path in PROME's perimeter — PROME/ incl. inbox/processed/ moves, FORGE/, root docs, AGENTS/_*.md — ⇒ NOT
        a domain desk's (PROME's `BOND … packet -> processed`, `YURI registered on the shared routing surfaces`);
      · only packets / memory/auto/ / un-homed paths / no paths at all ⇒ its own (nothing on the path side refutes it).
    Ambiguity fails toward DARK (a spurious spawn is visible; a missed one is not)."""
    if STRONG(desk).match(subject):
        return True          # the convention form is the author's word — the pre-L455 behaviour, kept exactly (old-only = 0)
    if not subject_pattern(desk).match(subject):
        return False
    # loose forms (`DESK closeout …`, `DESK <date>`, `DESK packet -> processed`) need the PATHS to corroborate
    if any(p.startswith('"') for p in paths):
        return False         # L455 reader ❌2: core.quotePath renders a non-ASCII path quoted; it matches no prefix — refuse, never fall through
    home = "PROME/" if desk == "PROME" else f"AGENTS/{desk}/"
    # L455 reader ❌1: mail INTO the desk's own inbox is the SENDER's act — home evidence is a home path that is not a packet
    if any(p.startswith(home) and not _PACKET.match(p) for p in paths):
        return True
    if paths and all(_PACKET.match(p) and p.startswith(home) for p in paths):
        return False         # only packets into its own inbox ⇒ somebody else's delivery
    for p in paths:
        if _PACKET.match(p) or p.startswith("memory/auto/") or p in _SHARED_LOGS:
            continue
        if p.startswith("AGENTS/") and not p.startswith("AGENTS/_"):
            return False
        if desk != "PROME" and p.startswith(_PROME_PERIMETER):
            return False
    return True


def parse_log_records(stdout: str):
    """Records from `git log --format=%x1e<hdr> --name-only`: yields (header_line, [paths])."""
    for rec in stdout.split("\x1e"):
        if not rec.strip():
            continue
        lines = rec.split("\n")
        yield lines[0], [l for l in lines[1:] if l.strip()]


class Liveness:
    def __init__(self, until: str | None):
        self.until, self._c = until, {}

    def last_self_commit(self, desk: str):
        """(date, sha) of the newest commit (optionally --until) that is the desk's OWN — subject starts with the
        desk's name at a word boundary AND the touched paths are the desk's (`attributed`, L455) — or None.
        `--grep` matches anywhere in the message (a PROME closeout body line "MIDAS: …" false-matched as a MIDAS
        commit on the 9/5 vintage — caught by the selftest), so the subject is re-checked in Python."""
        if desk not in self._c:
            cmd = ["git", "-C", str(ROOT), "log", "-n", "40", "--no-merges", "--format=%x1e%cs\t%h\t%s", "--name-only",
                   "--extended-regexp", f"--grep={grep_pattern(desk)}"]
            if self.until:
                cmd.append(f"--until={self.until}")
            hit = None
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                # FAIL CLOSED. An unread returncode made a failed `git log` indistinguishable from
                # "no commits", and DARK at a due row IS the WQ-184 Tier-1 spawn trigger — so a git
                # failure authorised spawning every owner. Realistic trigger: index.lock contention
                # on the shared .git while several desks commit. (DAEDALUS, L294 sweep, 2026-09-12.)
                hit = ("!ERR", (r.stderr or "").strip().split("\n")[0][:120] or f"git log rc={r.returncode}")
            else:
                for header, paths in parse_log_records(r.stdout):
                    parts = header.split("\t", 2)
                    if len(parts) == 3 and attributed(desk, parts[2], paths):
                        hit = (parts[0], parts[1]); break
            self._c[desk] = hit
        return self._c[desk]


# ── DESK CADENCE (WQ-269, Will-ruled 2026-09-19 "wire it now"; spec
# AGENTS/DAEDALUS/design/2026-09-08_DESK_CADENCE_SPEC.md) ────────────────────
# ⛔ ANNOTATION ONLY. Cadence NEVER changes a row's class, never suppresses a due
# row, and never touches the exit-code contract (spec §3, §5, §6). It answers
# "is this desk's quiet PLANNED?" beside — never instead of — "is there a due
# obligation?". Planned quiet is not a completed grade.
CADENCE_TOKENS = {"DAILY", "WEEKLY", "MONTHLY", "EVENT-DRIVEN", "ON-DEMAND", "UNDECLARED"}
NO_CLOCK = {"EVENT-DRIVEN", "ON-DEMAND", "UNDECLARED"}


def read_cadence(roster_text: str):
    """ROSTER § DESK CADENCE -> {desk: token}. Duplicates and unknown tokens are
    kept as CANNOT-EVALUATE causes rather than resolved — a duplicate roster
    identity must not silently pick one (spec §5)."""
    out, dupes, bad = {}, set(), {}
    sect = roster_text.split("## DESK CADENCE", 1)
    if len(sect) < 2:
        return out, dupes, bad, False
    body = sect[1].split("\n## ", 1)[0]
    for raw in body.split("\n"):
        c = [x.strip() for x in raw.split("|")]
        if len(c) < 4 or not c[1] or c[1].startswith("-") or c[1].startswith("*"):
            continue
        desk, tok = c[1].strip("`* "), c[2].strip("`* ").upper()
        if desk in ("Agent", "Token") or not desk:
            continue
        if desk in out or desk in dupes:
            # ⛔ REMOVE the first pick, do not merely record the clash. Leaving it
            # meant the map silently resolved a duplicate identity while the
            # annotation said CANNOT-EVALUATE — two paths agreeing today and
            # diverging for any future caller (DOCKET L442). Found by the drill.
            out.pop(desk, None); dupes.add(desk); continue
        if tok not in CADENCE_TOKENS:
            bad[desk] = tok; continue
        out[desk] = tok
    return out, dupes, bad, True


def _month_later(d: dt.date) -> dt.date:
    """Same day next calendar month, clamped to that month's last day. Never a
    30-day constant — Jan 31 -> Feb 28/29 (spec acceptance case)."""
    y, m = (d.year + 1, 1) if d.month == 12 else (d.year, d.month + 1)
    import calendar
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def cadence_note(owner, cad_map, dupes, bad, present, last_date, today):
    """Return a short annotation. ⛔ Every non-evaluable path is NAMED, never a
    silent pass (spec §5)."""
    if owner in ("PROME", "WILL", "?"):
        return "n/a"
    if not present:
        return "CANNOT-EVALUATE (no ROSTER cadence section)"
    if owner in dupes:
        return "CANNOT-EVALUATE (duplicate ROSTER identity)"
    if owner in bad:
        return f"CANNOT-EVALUATE (unknown token {bad[owner]!r})"
    tok = cad_map.get(owner)
    if tok is None:
        return "CANNOT-EVALUATE (desk absent from ROSTER cadence)"
    if tok == "UNDECLARED":
        return "UNDECLARED — CANNOT-EVALUATE (no cadence declared); the due row governs"
    if tok in NO_CLOCK:
        return f"{tok} — no age clock; the due row governs"
    if last_date is None:
        return f"{tok} — CANNOT-EVALUATE (no qualifying owner commit)"
    age = (today - last_date).days
    if tok == "DAILY":
        late = age > 1
    elif tok == "WEEKLY":
        late = age > 7                      # exactly 7 is WITHIN cadence
    else:                                   # MONTHLY
        late = today > _month_later(last_date)
    return f"{tok} — {'REVIEW HINT, past cadence' if late else 'within cadence'} ({age}d)"


def classify(owner, start, due, today, live: Liveness):
    delta = (today - due).days                    # >0 overdue, 0 today, <0 lands in |delta| days
    if owner == "PROME":
        return delta, "PROME-OWNED", "do it, never spawn"
    if owner == "WILL":
        return delta, "WILL-OWNED", "WILL_QUEUE / re-present, never spawn"
    if owner == "?":
        # An unparseable owner cell is a PARSE failure, not a liveness verdict. Letting it fall
        # through would grep for "?", find nothing legitimately, and read DARK — the same fail-open.
        return delta, "UNKNOWN", "owner cell unparseable — cannot resolve a desk; NOT a spawn candidate"
    lsc = live.last_self_commit(owner)
    if lsc is not None and lsc[0] == "!ERR":
        return delta, "UNKNOWN", f"git log FAILED, liveness not established ({lsc[1]}) — NOT a spawn candidate"
    if lsc is None:
        return delta, ("DARK" if delta >= 0 else f"LANDS-IN-{-delta}d"), "no self-commit found in history"
    lsc_date = dt.date.fromisoformat(lsc[0])
    age = (today - lsc_date).days
    if delta >= 0:
        cls = "ACTIVE" if lsc_date >= start else "DARK"
        return delta, cls, f"last self-commit {lsc[0]} ({age}d ago, {lsc[1]}) {'≥' if cls == 'ACTIVE' else '<'} row start {start}"
    return delta, f"LANDS-IN-{-delta}d", f"owner last self-commit {lsc[0]} ({age}d ago, {lsc[1]})"


class Row(NamedTuple):
    """One due obligation. Named access is the contract; index access is grandfathered.

    ⛔ APPEND new fields at the END and NEVER positionally unpack the whole row downstream.
    ⚠️ The rule is stated because it was BROKEN, not because it was followed: on 2026-09-19
    `40aed8915` INSERTED `cadence` at index 6, displacing `catalyst` from 6 to 7, and
    session_presence.py — which unpacked 7 positionally — crashed at every boot for the ~4h38m
    until the next one. An insertion breaks index readers that an append would not.
    Acceptance conditions: PROME/tools/tests/ACCEPTANCE_presence_reader_contract_2026-09-19.md"""
    key: str
    due: str
    delta: int
    owner: str
    cls: str
    basis: str
    cadence: str
    catalyst: str


def collect(docket_text: str, gates_text: str, today: dt.date, horizon_days: int, live: Liveness, roster_text: str = ""):
    horizon = today + dt.timedelta(days=horizon_days)
    cad_map, dupes, bad, present = read_cadence(roster_text)
    def _note(owner):
        lsc = live.last_self_commit(owner) if owner not in ("PROME", "WILL", "?") else None
        ld = dt.date.fromisoformat(lsc[0]) if (lsc and lsc[0] != "!ERR") else None
        return cadence_note(owner, cad_map, dupes, bad, present, ld, today)
    rows = []
    for ln, raw in enumerate(docket_text.split("\n"), start=1):
        if not raw or raw.startswith("#"):
            continue
        c = raw.split("\t")
        if len(c) < 4 or state_kind(c[3]) != "PENDING":
            continue
        start_s, end_s = c[0].split("..")[0].strip(), c[0].split("..")[-1].strip()
        if not DATE.fullmatch(end_s):
            continue
        due = dt.date.fromisoformat(end_s)
        if due > horizon or covered(c[3], c[5] if len(c) > 5 else "", today):
            continue
        start = dt.date.fromisoformat(start_s) if DATE.fullmatch(start_s) else due
        owner = owner_token(c[2])
        delta, cls, basis = classify(owner, start, due, today, live)
        rows.append(Row(f"D:L{ln}", end_s, delta, owner, cls, basis, _note(owner), re.sub(r"\s+", " ", c[1])[:72]))
    hdr = None
    for raw in gates_text.split("\n"):
        if not raw or raw.startswith("#"):
            continue
        c = raw.split("\t")
        if hdr is None:
            hdr = [h.strip() for h in c]
            continue
        g = dict(zip(hdr, c))
        if not g.get("state", "").strip().upper().startswith("LIVE"):
            continue
        m = DATE.match(g.get("review_by", "").strip())
        if not m:
            continue
        due = dt.date.fromisoformat(m.group(0))
        if due > horizon:
            continue
        owner = owner_token(g.get("owner", ""))
        reg = g.get("registered", "").strip()
        start = dt.date.fromisoformat(reg[:10]) if DATE.match(reg) else due
        delta, cls, basis = classify(owner, start, due, today, live)
        scan = (g.get("scannable", "").split(" ")[0] or "unclassed")
        rows.append(Row(f"G:{g['gate_id']}", m.group(0), delta, owner, cls, basis, _note(owner),
                        f"review_by [{scan}] — {re.sub(chr(9), ' ', g.get('condition', ''))[:56]}"))
    order = {"UNKNOWN": 0, "DARK": 1, "ACTIVE": 2, "PROME-OWNED": 3, "WILL-OWNED": 4}
    rows.sort(key=lambda r: (order.get(r[4], 4), -r[2], r[0]))
    return rows


COVERED_ROWS = None   # set by main() before render(): the suppressed rows, printed for visibility (A6)


def render(rows, today, horizon_days, tsv: bool) -> int:
    n = {k: sum(1 for r in rows if r[4] == k) for k in ("UNKNOWN", "DARK", "ACTIVE", "PROME-OWNED", "WILL-OWNED")}
    lands = sum(1 for r in rows if r[4].startswith("LANDS"))
    cne = sum(1 for r in rows if str(r[6]).startswith("CANNOT-EVALUATE"))
    print(f"spawn_list · as-of {today} · horizon +{horizon_days}d · {len(rows)} row(s): DARK {n['DARK']} · ACTIVE {n['ACTIVE']} · "
          f"lands-ahead {lands} · PROME {n['PROME-OWNED']} · WILL {n['WILL-OWNED']}"
          + (f" · \u26d4 UNKNOWN {n['UNKNOWN']} (liveness NOT established — never a spawn)" if n["UNKNOWN"] else ""))
    print("key\tdue\tΔd\towner\tclass\tbasis\tcadence\tcatalyst")
    for r in rows:
        line = "\t".join(str(x) for x in r)
        print(("\u26d4 " if r[4] == "UNKNOWN" else "⚠️ " if r[4] == "DARK" else "") + line)
    if COVERED_ROWS is not None:
        print(f"covered-suppressed {len(COVERED_ROWS)}: " + (" · ".join(f"{k} {o} [{r}] {cl}" for k, _d, o, r, cl in COVERED_ROWS) if COVERED_ROWS else "none")
              + "  — form-valid COVERED annotations with no self-slate, no negation, no lapsed promise date (L368 A6: visible, never a candidate)")
    if not tsv:
        print(f"\nREAD (WQ-184 L0): DARK = Tier-1 due-row spawn after an in-session ListAgents check (live desk ⇒ doorbell); "
              f"no count cap (WQ-667 B), memory measured before each launch. ACTIVE = read the owner's artifact FIRST — the row may already "
              "be graded (receipt gap). \u26d4 CADENCE IS AN ANNOTATION ONLY — it never changes a class, never hides a due "
              "row and never moves the exit code; PLANNED QUIET IS NOT A COMPLETED GRADE, and CANNOT-EVALUATE is not a pass.")
    if n["UNKNOWN"]:
        print(f"\n\u26d4 {n['UNKNOWN']} row(s) UNKNOWN: liveness could not be established (failed git log, or an "
              "unparseable owner cell). \u26d4 NEVER spawn on UNKNOWN \u2014 fix the read, then re-run. A failed check is "
              "not evidence a desk is dark.")
    return 2 if n["UNKNOWN"] else (1 if n["DARK"] else 0)


def selftest() -> int:
    """Frozen vintage: DOCKET at 9d2fa3f1b (2026-09-05 18:53 ET, before the 19:4x spawns), liveness bounded to
    2026-09-05 19:40. Expected at horizon 0: exactly one DARK (D:L280 MIDAS-08, due 9/4 — the row Will's word ran
    that night); D:L239 (DAEDALUS, committed earlier 9/5) ACTIVE; D:L264/L265 (BRENT) ABSENT because COVERED; D:L17 WILL.
    At horizon 3: D:L283 (FERT T11, dated 9/8) and G:GATE-FALCON-001 (review_by 9/8) LAND — TERRY's L115 (dated 9/11)
    appears at neither. The selftest caught the first proxy defect (body-line false match) on its first run."""
    today = dt.date(2026, 9, 5)
    live = Liveness(until="2026-09-05 19:40 -0400")
    d = read_text("9d2fa3f1b:PROME/DOCKET.tsv")
    g = read_text("9d2fa3f1b:PROME/GATES.tsv")
    r0 = {r[0]: r[4] for r in collect(d, g, today, 0, live)}
    r3 = {r[0]: r[4] for r in collect(d, g, today, 3, live)}
    checks = [
        ("horizon-0 DARK set == {D:L280} (MIDAS's last SUBJECT-commit before 19:40 was 8/31)", {k for k, v in r0.items() if v == "DARK"} == {"D:L280"}),
        ("D:L239 ACTIVE (DAEDALUS committed 9/5 before 19:40)", r0.get("D:L239") == "ACTIVE"),
        ("D:L264 + D:L265 ABSENT — COVERED-annotated (consumer read registered), not spawn candidates", "D:L264" not in r0 and "D:L265" not in r0),
        ("D:L17 WILL-OWNED", r0.get("D:L17") == "WILL-OWNED"),
        ("D:L283 LANDS-IN-3d at horizon 3 (FERT's DOCKET row is dated 9/8; the desk clock said 9/4)", r3.get("D:L283") == "LANDS-IN-3d"),
        ("D:L115 (dated 9/11) absent at horizon 3", "D:L115" not in r3),
        ("GATES leg: G:GATE-FALCON-001 (review_by 9/8, JUDGEMENT) LANDS-IN-3d; none at horizon 0",
         r3.get("G:GATE-FALCON-001") == "LANDS-IN-3d" and not any(k.startswith("G:") for k in r0)),
    ]
    # Second frozen vintage: DOCKET at ffe54ea19 (the 2026-09-11 01:3x closeout, pushed 09:32), liveness bounded to
    # 2026-09-11 10:00 — the rows the closeout SLATED carry "COVERED: PROME 9/11 boot slate … L0 spawn" and must
    # still be candidates (the 11:5x finding); rows COVERED by a consumer read (L264/L265 class) stay absent.
    today2 = dt.date(2026, 9, 11)
    live2 = Liveness(until="2026-09-11 10:00 -0400")
    d2 = read_text("ffe54ea19:PROME/DOCKET.tsv"); g2 = read_text("ffe54ea19:PROME/GATES.tsv")
    q0 = {r[0]: r[4] for r in collect(d2, g2, today2, 0, live2)}
    checks += [
        ("9/11 vintage: D:L319 (WATT) present — 'COVERED: PROME … L0 spawn (SLATED …)' is the driver's own slate, not coverage", "D:L319" in q0),
        ("9/11 vintage: D:L323 (VULCAN) present for the same reason", "D:L323" in q0),
        ("9/11 vintage: D:L319 + D:L323 read DARK (owners' last self-commit before the row's 9/11 start)", q0.get("D:L319") == "DARK" and q0.get("D:L323") == "DARK"),
        ("9/11 vintage: D:L260 (BROCK) still DARK", q0.get("D:L260") == "DARK"),
    ]
    ok = True
    for name, passed in checks:
        print(("✅ " if passed else "❌ ") + name)
        ok &= passed
    print(f"selftest {'PASS' if ok else 'FAIL'} {sum(p for _, p in checks)}/{len(checks)}")
    return 0 if ok else 1



def cadence_selftest() -> int:
    """DAEDALUS's acceptance cases (spec § 'Acceptance cases for PROME's implementation'),
    implemented as drills rather than re-described. Written by the DESIGNER before the
    implementation existed, which is the WQ-229 shape — the conditions are not the author's own."""
    ok = True
    def chk(name, got, want):
        nonlocal ok
        good = (want in got) if isinstance(want, str) else want(got)
        ok &= good
        print(f"  {'OK  ' if good else 'FAIL'} {name}\n        -> {got}")
    R = ("## DESK CADENCE\n| Agent | Cadence | x |\n|---|---|---|\n"
         "| ALPHA | WEEKLY | - |\n| BETA | MONTHLY | - |\n| GAMMA | EVENT-DRIVEN | - |\n"
         "| DELTA | ON-DEMAND | - |\n| EPS | UNDECLARED | - |\n| ZETA | HOURLY | - |\n"
         "| DUP | WEEKLY | - |\n| DUP | DAILY | - |\n\n## NEXT\n")
    cm, du, bad, pres = read_cadence(R)
    chk("roster parses; duplicate REMOVED from the map, not silently resolved",
        f"map={sorted(cm)} dupes={sorted(du)} bad={bad}",
        lambda g: "DUP" not in g.split("dupes=")[0] and "DUP" in g and "HOURLY" in g)
    T = dt.date(2026, 3, 10)
    chk("WEEKLY at exactly 7d is WITHIN cadence",
        cadence_note("ALPHA", cm, du, bad, pres, T - dt.timedelta(days=7), T), "within cadence")
    chk("WEEKLY at 8d is a REVIEW HINT",
        cadence_note("ALPHA", cm, du, bad, pres, T - dt.timedelta(days=8), T), "REVIEW HINT")
    chk("MONTHLY Jan 31 -> Feb 28 clamp, not a 30-day constant",
        cadence_note("BETA", cm, du, bad, pres, dt.date(2026, 1, 31), dt.date(2026, 2, 28)), "within cadence")
    chk("MONTHLY Jan 31 -> Mar 1 is past cadence",
        cadence_note("BETA", cm, du, bad, pres, dt.date(2026, 1, 31), dt.date(2026, 3, 1)), "REVIEW HINT")
    chk("EVENT-DRIVEN makes NO age claim",
        cadence_note("GAMMA", cm, du, bad, pres, T - dt.timedelta(days=400), T), "no age clock")
    chk("ON-DEMAND makes NO age claim",
        cadence_note("DELTA", cm, du, bad, pres, T - dt.timedelta(days=400), T), "no age clock")
    chk("UNDECLARED is named CANNOT-EVALUATE, matching ROSTER's own wording",
        cadence_note("EPS", cm, du, bad, pres, T, T), "CANNOT-EVALUATE")
    chk("unknown token -> named CANNOT-EVALUATE",
        cadence_note("ZETA", cm, du, bad, pres, T, T), "CANNOT-EVALUATE")
    chk("duplicate identity -> named CANNOT-EVALUATE, no silent pick",
        cadence_note("DUP", cm, du, bad, pres, T, T), "duplicate")
    chk("desk absent from roster -> named CANNOT-EVALUATE",
        cadence_note("NOBODY", cm, du, bad, pres, T, T), "CANNOT-EVALUATE")
    chk("no cadence section at all -> named CANNOT-EVALUATE",
        cadence_note("ALPHA", *read_cadence("## OTHER\n"), None, T), "no ROSTER cadence section")
    chk("no qualifying owner commit -> CANNOT-EVALUATE, never 'within'",
        cadence_note("ALPHA", cm, du, bad, pres, None, T), "CANNOT-EVALUATE")
    chk("PROME/WILL rows are n/a, not evaluated",
        cadence_note("PROME", cm, du, bad, pres, None, T), "n/a")
    print("cadence selftest", "PASS" if ok else "FAIL")
    return 0 if ok else 1


OPEN_SCHEMA, OPEN_VERSION = "spawn_list.open", 1
OPEN_SCOPE = "DOCKET only — GATES rows are not in this export; 'open' is the shared state_kind reading, no spawn-candidacy filter"
OPEN_FIELDS = ("key", "line", "date_cell", "due", "approx", "status", "owner_cell", "owner_names", "owner_token",
               "will_owned", "prome_owned", "state_cell", "covered", "coverage", "spawn_suppressed", "catalyst", "notes")
_COVERAGE = re.compile(r"COVERED\s*:?\s*([^\u00b7|]*)", re.I)


def open_records(docket_text, today):
    """Every DOCKET row still OPEN by the SHARED lead-token reading, as full records (contract v1,
    acceptance PROME/tools/tests/ACCEPTANCE_spawn_list_open_export_2026-10-29.md). Nothing is filtered
    by coverage or owner — those are FIELDS. `due` = the LAST YYYY-MM-DD in the date cell (a range's END);
    `status` partitions against `today`: overdue < today == today < future, else undated."""
    out = []
    for i, line in enumerate(docket_text.split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        c = line.split("\t")
        if len(c) < 4:
            continue
        if state_kind(c[3]) != "PENDING":
            continue
        c += [""] * (6 - len(c))
        m = DATE.findall(c[0])
        due = m[-1] if m else ""                      # a range's END is the operative date
        t = today.isoformat()
        status = "undated" if not due else "overdue" if due < t else "today" if due == t else "future"
        tok = owner_token(c[2])
        cov = _COVERAGE.search(c[3] + " " + c[5])
        out.append({"key": f"D:L{i}", "line": i, "date_cell": c[0], "due": due,
                    "approx": c[0].lstrip().startswith("~"), "status": status,
                    "owner_cell": c[2], "owner_names": owner_names(c[2]), "owner_token": tok,
                    "will_owned": tok == "WILL", "prome_owned": tok == "PROME",
                    "state_cell": c[3], "covered": cov is not None,
                    "coverage": cov.group(1).strip() if cov else "",
                    "spawn_suppressed": covered(c[3], c[5], today), "catalyst": c[1], "notes": c[5]})
    return out


def list_open(docket_text, today):
    """Every DOCKET row still OPEN by the SHARED lead-token reading — no spawn-candidacy filter.

    This exists because "what is still owed" and "what should PROME spawn" are different
    questions, and answering the first with the second's machinery is what hid three due rows
    on 2026-09-13 (DOCKET L368). It is also the query to reach for when preparing a brief:
    the alternative PROME actually reached for was an ad-hoc substring match that read 77
    TERMINAL rows as open and put a false premise into a desk's instructions.

    Returns (line_no, date_cell, owner, overdue, description) for open rows only — a projection
    of open_records(); one reading, two shapes.
    """
    return [(r["line"], r["date_cell"], r["owner_cell"], r["status"] in ("overdue", "today"), r["catalyst"])
            for r in open_records(docket_text, today)]


def _cell(v):
    return "true" if v is True else "false" if v is False else str(v)


def export_open(docket_spec: str, today, fmt: str) -> int:
    """fmt in {'json','tsv','human'}. rc 0 = a successful read (a zero-row result is still rc 0);
    rc 2 = the docket could not be read — UNKNOWN, printed as an error object (json) or to stderr."""
    try:
        text = read_text(docket_spec)
    except BaseException as e:                      # includes a failed `git show` and a missing file
        err = f"docket unreadable ({docket_spec}: {type(e).__name__}: {e})"
        if fmt == "json":
            print(json.dumps({"schema": OPEN_SCHEMA, "version": OPEN_VERSION, "as_of": today.isoformat(),
                              "source": docket_spec, "error": err}, ensure_ascii=False))
        else:
            print("\u26d4 UNKNOWN — " + err, file=sys.stderr)
        return 2
    rows = open_records(text, today)
    if fmt == "json":
        print(json.dumps({"schema": OPEN_SCHEMA, "version": OPEN_VERSION, "as_of": today.isoformat(),
                          "source": docket_spec, "source_sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                          "scope": OPEN_SCOPE, "count": len(rows), "rows": rows}, ensure_ascii=False))
        return 0
    if fmt == "tsv":
        print("\t".join(OPEN_FIELDS))
        for r in rows:
            print("\t".join(_cell(r[f]) for f in OPEN_FIELDS))
        return 0
    overdue = sum(1 for r in rows if r["status"] in ("overdue", "today"))
    print(f"DOCKET open rows (shared lead-token reading) · as-of {today} · "
          f"{len(rows)} open · {overdue} due or overdue")
    print("\u26a0\ufe0f  NOT a spawn list — no COVERED filtering. 'Owed' != 'PROME should spawn it'.")
    for r in rows:
        print(f"  {'DUE ' if r['status'] in ('overdue', 'today') else '    '}L{r['line']:<4} {r['date_cell']:<24.24} "
              f"{r['owner_cell'][:26]:<26.26} {r['catalyst'][:64]}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--horizon", type=int, default=0, help="days ahead (boot 0; closeout 1 weekday / 3 Fri-Sat)")
    ap.add_argument("--tsv", action="store_true", help="tab-separated rows (with --open: the v1 export, header row first)")
    ap.add_argument("--json", action="store_true",
                    help="with --open: the versioned export object (schema spawn_list.open v1); rc 2 + an error object if the docket is unreadable")
    ap.add_argument("--as-of", help="YYYY-MM-DD: sets today AND bounds the liveness git log (--until)")
    ap.add_argument("--docket", default="PROME/DOCKET.tsv", help="PATH or REV:PATH")
    ap.add_argument("--gates", default="PROME/GATES.tsv", help="PATH or REV:PATH")
    ap.add_argument("--roster", default="PROME/ROSTER.md", help="PATH or REV:PATH — owner-declared cadence")
    ap.add_argument("--open", action="store_true",
                    help="list every DOCKET row still OPEN by the shared lead-token reading, with no "
                         "spawn-candidacy filtering. USE THIS WHEN PREPARING A BRIEF. It answers 'what is "
                         "still owed', which is a DIFFERENT question from 'what should PROME spawn' — the "
                         "COVERED suppression that governs the latter is wrong for the former and hides "
                         "assigned work that has not happened yet (DOCKET L368).")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--cadence-selftest", action="store_true",
                    help="DAEDALUS's delivered acceptance cases for the cadence reader (WQ-269)")
    a = ap.parse_args()
    if a.cadence_selftest:
        sys.exit(cadence_selftest())
    if a.selftest:
        return selftest()
    today = dt.date.fromisoformat(a.as_of) if a.as_of else dt.date.today()
    if a.open:
        return export_open(a.docket, today, "json" if a.json else "tsv" if a.tsv else "human")
    live = Liveness(until=(a.as_of + " 23:59") if a.as_of else None)
    # ⛔ THE CADENCE READ MUST NEVER BE ABLE TO KILL THE READER. Found by the failure-path
    # check the spec demands (§5, "preserve the reader's existing exit-code contract"): an
    # unreadable ROSTER took read_text() down with it, printing ZERO due rows and moving rc
    # 0 -> 1. A missing ANNOTATION source was suppressing the OBLIGATIONS it annotates —
    # a clean-looking board with every due row gone, which is the worst possible direction.
    # Degrade to "no cadence section" (-> named CANNOT-EVALUATE) and render the rows.
    try:
        roster_text = read_text(a.roster)
    except BaseException as e:
        roster_text = ""
        print(f"\u26a0\ufe0f  cadence source unreadable ({a.roster}: {type(e).__name__}) — "
              "every row below reads CANNOT-EVALUATE for cadence; due rows are UNAFFECTED", file=sys.stderr)
    docket_text = read_text(a.docket)
    rows = collect(docket_text, read_text(a.gates), today, a.horizon, live, roster_text)
    global COVERED_ROWS
    COVERED_ROWS = covered_rows(docket_text, today, a.horizon)
    return render(rows, today, a.horizon, a.tsv)


if __name__ == "__main__":
    sys.exit(main())
