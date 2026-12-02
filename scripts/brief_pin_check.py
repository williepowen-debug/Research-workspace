#!/usr/bin/env python3
"""NEXUS brief amendment-11 pin check — `pin-follows-STATUS-HEAD`, computed over every brief.

WHY (Prose-Remedy Census #1, 2026-10-08, `AGENTS/DAEDALUS/runs/2026-10-08_PROSE_REMEDY_CENSUS_01.md`):
the brief-vs-STATUS ordering rule was carried as a sentence on 7 desks (CARL 43 sessions, FALCON 48,
LABOR 33, MARCO 32, OTTO 7, ZHAO 5, NEXUS's readers 3) and coded only at VIOLET and SAM, both in the
amendment-10 TIMESTAMP form that amendment 11 superseded on 2026-08-07. Amendment 11
(`AGENTS/NEXUS/templates/NEXUS_BRIEF_SCHEMA.md:164`): "The brief's STATUS commit hash must EQUAL that
agent's STATUS HEAD at the moment the brief is committed." The schema's scope constraint (:165, :175)
says it is a CHECK on an existing obligation and must NOT be added as a closeout step in any desk's
CLAUDE.md — so this is ONE repo-root instrument, run by the reader (NEXUS), not seven desk copies.

USAGE:  python3 scripts/brief_pin_check.py [DESK ...] [--root PATH] [--quiet]   (no DESK = every brief)
        python3 scripts/brief_pin_check.py --selftest

Per brief (AGENTS/<D>/NEXUS_BRIEF.md), with S = the last commit touching AGENTS/<D>/STATUS.md and
B = the last commit touching the brief:
  OK-SAME-COMMIT   B == S (brief folded in the same commit as STATUS — always satisfies A11)
  OK-PINNED        the pin hash in the brief's header equals S (prefix match)
  STALE-PIN        the pin names an older STATUS commit than HEAD and is not STALE-AT-COMMIT: it equalled
                   STATUS HEAD as of the brief's commit, or the brief was folded in the same commit as a
                   STATUS change, or the brief's own history holds no STATUS commit to compare against —
                   ADVISORY since WQ-719 A (Will, 2026-11-18): a brief is rewritten only when a figure,
                   threshold or cross-desk send or wait in it changed, so a lagging pin is expected after a
                   session that changed none of those; reported, never rc 1. When a lag means a raw STATUS
                   read is NEXUS's schema §4.4, not this script
  STALE-AT-COMMIT  the pin was ALREADY older than STATUS HEAD when the brief itself was committed (the
                   brief was written wrong; amendment 11's first sentence, unchanged by WQ-719 A; NEXUS
                   schema-owner answer edcd280634)  ⇒ rc 1. A brief committed in the same commit as a
                   STATUS change satisfies A11 at its commit by construction and is never this class. The
                   commit judged is the desk's own last CONTENT commit of the brief: a mode-only commit or one
                   whose subject names another desk first is skipped (rows 12/13, NEXUS 376a66c550). ONLY
                   those two are skipped. "Names another desk first" = the first word is a tracked folder
                   name under AGENTS/ or AGENTS/_archive/, or PROME, in exact capitals, or in any case when
                   ":" or an arrow ("->", "→") is the next thing after it; and this desk is not named before
                   the first ":" or arrow. Every other subject is the owner's and is judged. If every content
                   commit names another desk, the plain last commit is judged (fail closed). Attribution is
                   by subject only. One lenient case remains: an owner commit whose first word is another
                   desk's name and that does not name itself before the colon is still skipped ("PROME: brief
                   rewrite for SAM"; also a topic word that is a desk name in any case before a colon or
                   arrow, "Labor: payrolls brief rewrite"). Every other unsure case is judged (the blocking
                   side): another desk's commit is judged as the owner's when it
                   leads with no tracked desk name, names the owner before the colon, or names itself only
                   inside a "[tag]"
  PIN-UNRESOLVED   the pin is not a commit that touched STATUS (typo, other file, rebased away)  ⇒ rc 1
  UNPINNED         no hash in the header (prose pointer or no line): A11 cannot be checked; the line
                   reports the A10 fallback (is B at or after S?) — ADVISORY, never rc 1
  DIRTY            STATUS or brief has uncommitted changes (mid-closeout) — reported, not graded
rc: 0 = no STALE-AT-COMMIT / PIN-UNRESOLVED · 1 = at least one · 2 = cannot evaluate (git failed, no
briefs found, unknown desk named). WHAT A PASS DOES NOT PROVE: brief CONTENT matches STATUS (a fresh
pin over a stale body passes — header-over-body is out of reach by construction); UNPINNED desks
are not checked for A11 at all; since WQ-719 A a STALE-PIN no longer distinguishes a session that
changed nothing in the brief from one that changed something and skipped the fold (the cost accepted in
that ruling — NEXUS reads the figures it grades at the owner's STATUS).
"""
import argparse, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HEADER_LINES = 40
PIN_RE = re.compile(r"STATUS commit\W{0,12}([0-9a-f]{7,40})\b", re.I)
BLOCKING = {"STALE-AT-COMMIT", "PIN-UNRESOLVED"}
ADVISORY = {"STALE-PIN", "UNPINNED", "CANNOT-EVALUATE"}  # ⚠️ mark; only CANNOT-EVALUATE moves rc (to 2)


def git(root, *args):
    r = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError((r.stderr or "").strip().split("\n")[0] or f"git {' '.join(args)} rc={r.returncode}")
    return r.stdout.strip()


HISTORICAL_RE = re.compile(r"\bhistorical\b", re.I)


def find_pin(brief_text):
    """First STATUS-commit hash in the header, skipping lines that label themselves historical: BRENT's
    header carries 'Historical October7 catch-up delivery … STATUS commit `88364423e`' as a past-delivery
    note, and reading it as the live pin produced a false STALE-PIN on the first live run (2026-10-08)."""
    for ln in brief_text.splitlines()[:HEADER_LINES]:
        if HISTORICAL_RE.search(ln):
            continue
        m = PIN_RE.search(ln)
        if m:
            return m.group(1).lower()
    return None


def owned_content_commit(root, desk, rel_b):
    """Rows 12 and 13 (pin-check read #2, 2026-11-18; NEXUS amendment 11 added sentence, 376a66c550):
    "a commit that changes no line of the brief, or that another owner makes, is not the desk committing its
    brief". Returns the newest commit that CHANGED the brief's content (blob differs from its parent's) and
    whose subject does NOT name another desk first (optional "[tag] " before it), or None. Skipping a commit
    is the lenient act, so the skip is the narrow side (independent reads 2026-11-30: the first form skipped
    every subject lacking the owner's exact prefix, and an older correct commit was judged instead):
      - known desks = PROME plus the folders TRACKED at HEAD under AGENTS/ and AGENTS/_archive/ (never the
        working tree: an untracked folder must not change a verdict);
      - the subject's first word names another desk when it is a known desk in exact capitals ("PROME sweep"),
        or in any case when ":" or an arrow ("->", "→") is the next thing after it, spaces allowed ("Prome:
        sweep", "sam -> WAL: typo"); a word joined by a hyphen ("PROME-directed fix") is not a desk name,
        an attached arrow ("SAM->WAL:") is; a comma is not a marker ("Red, amber, green: rewrite" is not RED);
      - a subject that names THIS desk anywhere before its first ":" or arrow is the owner's ("CARL, LIQUID:
        joint closeout" on LIQUID's brief; "Otto: rewrite" on OTTO's).
    Known limit, stated in the header: attribution is by subject only. Measured 2026-11-30 on 1,946 brief
    commits since 9/01: 1,944 carry the owner's prefix, 2 are PROME re-points. A None falls back to the plain
    last commit, so a history made only of other desks' commits is graded as before (fail closed)."""
    known = {"PROME"}
    for base in ("AGENTS/", "AGENTS/_archive/"):
        try:
            names = git(root, "ls-tree", "-d", "--name-only", "HEAD", base).splitlines()
        except RuntimeError:
            names = []
        known |= {n.rsplit("/", 1)[-1] for n in names if not n.rsplit("/", 1)[-1].startswith(("_", "."))}
    known_upper = {k.upper() for k in known}
    first_re = re.compile(r"^(?:\[[^\]]*\]\s*)?([A-Za-z][A-Za-z0-9_]*)\b(?!-(?!>))(\s*(?::|->|→))?")
    own_re = re.compile(rf"\b{re.escape(desk)}\b", re.I)

    def foreign(subj):
        m = first_re.match(subj)
        if not m:
            return False
        word, marked = m.group(1), bool(m.group(2))
        if not (word in known or (marked and word.upper() in known_upper)):
            return False
        head = re.split(r":|->|→", subj, 1)[0]
        return not own_re.search(head)

    for line in git(root, "log", "--format=%H%x09%s", "--", rel_b).splitlines():
        c, _, subj = line.partition("\t")
        if foreign(subj):
            continue   # another desk's commit: not the owner committing its brief
        try:
            prev = git(root, "rev-parse", f"{c}^:{rel_b}")
        except RuntimeError:
            return c   # root commit or file added here: content changed by definition
        if git(root, "rev-parse", f"{c}:{rel_b}") != prev:
            return c
    return None


def check_desk(root, desk):
    rel_s, rel_b = f"AGENTS/{desk}/STATUS.md", f"AGENTS/{desk}/NEXUS_BRIEF.md"
    if not (root / "AGENTS" / desk).is_dir():
        return "CANNOT-EVALUATE", f"unknown desk: AGENTS/{desk}/ does not exist (a typo must never read as clean)"
    if not (root / rel_b).is_file():
        return "NO-BRIEF", f"{rel_b} absent"
    if not (root / rel_s).is_file():
        return "CANNOT-EVALUATE", f"{rel_s} absent"
    dirty = git(root, "status", "--porcelain", "--", rel_s, rel_b)
    s = git(root, "log", "-1", "--format=%H", "--", rel_s)
    b = git(root, "log", "-1", "--format=%H", "--", rel_b)
    if not s or not b:
        return "CANNOT-EVALUATE", "no commit history for STATUS or brief"
    pin = find_pin((root / rel_b).read_text(errors="replace"))
    note = " (uncommitted edits present — mid-closeout; graded on committed state)" if dirty else ""
    if b == s:
        return "OK-SAME-COMMIT", f"brief and STATUS last committed together in {s[:9]}{note}"
    if pin:
        if s.startswith(pin):
            return "OK-PINNED", f"pin {pin} = STATUS HEAD{note}"
        status_commits = git(root, "log", "--format=%H", "--", rel_s).split()
        hit = [c for c in status_commits if c.startswith(pin)]
        if hit:
            n_after = status_commits.index(hit[0])
            # #17 split: was the pin already behind when the BRIEF was committed? STATUS HEAD as of the
            # brief's commit = the last STATUS commit reachable from b. A brief commit that itself touched
            # STATUS is a same-commit fold (A11 satisfied at its commit), so it is never graded here.
            # Rows 12/13: judge the desk's own last content commit of the brief, not a mode-only change or
            # another owner's sweep (NEXUS amendment 11, 376a66c550); none attributable → the plain last commit.
            # The pin judged is the one the OWNER wrote at that commit (a later foreign edit may have moved it).
            bo = owned_content_commit(root, desk, rel_b) or b
            pin_bo = pin if bo == b else find_pin(git(root, "show", f"{bo}:{rel_b}"))
            s_at_b = git(root, "log", "-1", "--format=%H", bo, "--", rel_s)
            if pin_bo and s_at_b and s_at_b != bo and not s_at_b.startswith(pin_bo):
                b, pin = bo, pin_bo
                full = next((c for c in status_commits if c.startswith(pin)), None)
                is_anc = bool(full) and subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", full, s_at_b]).returncode == 0
                if is_anc:   # count by ancestry, never by position in a date-ordered log (independent read #2, row 6)
                    n_at = git(root, "rev-list", "--count", f"{full}..{s_at_b}", "--", rel_s)
                    rel = f"is {n_at} STATUS commit(s) older"
                elif not full:   # the owner's pin names no STATUS commit at all (row 6 re-read 2026-12-02, case 6)
                    rel = "is not a commit that touched STATUS"
                else:
                    rel = "is not an ancestor of it (another line of history)"
                return "STALE-AT-COMMIT", (f"brief commit {b[:9]} was made when STATUS HEAD was {s_at_b[:9]}, but "
                                           f"its pin {pin} {rel} — the brief was committed with a pin that did not "
                                           f"equal STATUS HEAD; re-pin to STATUS HEAD {s[:9]} and re-commit{note}")
            return "STALE-PIN", (f"pin {pin} is {n_after} STATUS commit(s) behind HEAD {s[:9]} — advisory (WQ-719 A): "
                                 f"re-pin when the brief is next rewritten{note}")
        return "PIN-UNRESOLVED", f"pin {pin} is not a commit that touched {rel_s} (STATUS HEAD {s[:9]}){note}"
    s_ahead = subprocess.run(["git", "-C", str(root), "merge-base", "--is-ancestor", s, b]).returncode == 0
    return "UNPINNED", (f"no STATUS hash in the first {HEADER_LINES} header lines — A11 not checkable; "
                        f"A10 fallback: brief commit {b[:9]} is {'AFTER' if s_ahead else 'BEFORE'} STATUS HEAD {s[:9]}{note}")


def run(root, desks, quiet=False):
    if not desks:
        desks = sorted(p.parent.name for p in (root / "AGENTS").glob("*/NEXUS_BRIEF.md"))
        if not desks:
            print(f"BRIEF-PIN 2 CANNOT-EVALUATE: 0 briefs found under {root}/AGENTS/*/NEXUS_BRIEF.md — "
                  f"an empty population is not compliance")
            return 2
    out, rc = [], 0
    for d in desks:
        try:
            v, why = check_desk(root, d)
        except RuntimeError as e:
            v, why = "CANNOT-EVALUATE", f"git failed: {e}"
        out.append((d, v, why))
    # precedence: an unresolved pin is actionable (1) even if another desk could not be read; otherwise
    # any CANNOT-EVALUATE means the run cannot certify (2) — never a silent 0 (CHECK_STANDARD §9)
    if any(v in BLOCKING for _, v, _ in out):
        rc = 1
    elif any(v == "CANNOT-EVALUATE" for _, v, _ in out):
        rc = 2
    counts = {}
    for _, v, _ in out:
        counts[v] = counts.get(v, 0) + 1
    head = " · ".join(f"{k} {n}" for k, n in sorted(counts.items()))
    blk = sorted({v for _, v, _ in out if v in BLOCKING})
    tag = f"BRIEF-PIN 1 {' + '.join(blk)}" if rc == 1 else ("BRIEF-PIN 2 CANNOT-EVALUATE" if rc == 2 else "BRIEF-PIN 0 OK")
    print(f"{tag}: {len(out)} brief(s) checked against amendment 11 (pin-follows-STATUS-HEAD) — {head}. "
          f"A PASS proves the pin, never the brief's content; UNPINNED briefs are not A11-checked; "
          f"STALE-PIN is advisory (WQ-719 A).")
    for d, v, why in out:
        if quiet and v in ("OK-SAME-COMMIT", "OK-PINNED", "NO-BRIEF"):
            continue
        mark = "⛔" if v in BLOCKING else ("⚠️" if v in ADVISORY else "✅")
        print(f"  {mark} {d:<9} {v:<15} {why}")
    return rc


def selftest():
    """Frozen git fixtures: every verdict reached on a capable case, and each blocking one shown to block."""
    ok, n = True, 0

    def sh(td, *a):
        subprocess.run(["git", "-C", td, *a], check=True, capture_output=True,
                       env={"GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                            "GIT_COMMITTER_EMAIL": "t@t", "PATH": "/usr/bin:/bin"})

    def commit(td, rel, text, msg):
        p = Path(td) / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text)
        sh(td, "add", rel)
        sh(td, "commit", "-q", "-m", msg)
        return git(Path(td), "rev-parse", "HEAD")

    with tempfile.TemporaryDirectory() as td:
        sh(td, "init", "-q")
        s1 = commit(td, "AGENTS/A/STATUS.md", "s1", "A status 1")
        # A: pinned to s1, brief committed after → OK-PINNED
        commit(td, "AGENTS/A/NEXUS_BRIEF.md", f"**As of:** x | STATUS commit: `{s1[:9]}`\n", "A brief")
        # B: brief + status in one commit → OK-SAME-COMMIT
        p = Path(td) / "AGENTS/B"; p.mkdir(parents=True)
        (p / "STATUS.md").write_text("b"); (p / "NEXUS_BRIEF.md").write_text("STATUS commit: same commit\n")
        sh(td, "add", "AGENTS/B"); sh(td, "commit", "-q", "-m", "B both")
        # C: pinned to c1, then STATUS re-committed → STALE-PIN
        c1 = commit(td, "AGENTS/C/STATUS.md", "c1", "C status 1")
        commit(td, "AGENTS/C/NEXUS_BRIEF.md", f"STATUS commit: {c1[:9]}\n", "C brief")
        commit(td, "AGENTS/C/STATUS.md", "c2", "C status 2 after fold")
        # D: pin is a non-STATUS hash → PIN-UNRESOLVED
        commit(td, "AGENTS/D/STATUS.md", "d1", "D status")
        commit(td, "AGENTS/D/NEXUS_BRIEF.md", f"STATUS commit: `{s1[:9]}`\n", "D brief pinned to A's status")
        # E: no pin line, brief after status → UNPINNED (advisory)
        commit(td, "AGENTS/E/STATUS.md", "e1", "E status")
        commit(td, "AGENTS/E/NEXUS_BRIEF.md", "STATUS commit: see git log\n", "E brief")
        # F: only hash is in a line labelled Historical (BRENT 10/8 shape), STATUS moved on → UNPINNED, not STALE
        f1 = commit(td, "AGENTS/F/STATUS.md", "f1", "F status 1")
        commit(td, "AGENTS/F/NEXUS_BRIEF.md", f"> **Historical delivery — STATUS commit `{f1[:9]}`.**\n", "F brief")
        commit(td, "AGENTS/F/STATUS.md", "f2", "F status 2")
        # G (#17): STATUS g1, g2, then the brief committed on top still pinned to g1 → STALE-AT-COMMIT
        g1 = commit(td, "AGENTS/G/STATUS.md", "g1", "G status 1")
        commit(td, "AGENTS/G/STATUS.md", "g2", "G status 2")
        commit(td, "AGENTS/G/NEXUS_BRIEF.md", f"STATUS commit: {g1[:9]}\n", "G brief, pin already behind")
        # H (#17 false-block guard): brief folded in the SAME commit as a STATUS change, then STATUS moves
        h1 = commit(td, "AGENTS/H/STATUS.md", "h1", "H status 1")
        p = Path(td) / "AGENTS/H"
        (p / "STATUS.md").write_text("h2"); (p / "NEXUS_BRIEF.md").write_text(f"STATUS commit: {h1[:9]}\n")
        sh(td, "add", "AGENTS/H"); sh(td, "commit", "-q", "-m", "H status 2 + brief, same commit")
        commit(td, "AGENTS/H/STATUS.md", "h3", "H status 3")
        # I (row 13): owner brief pinned right, STATUS moves, another desk's sweep edits a header line → STALE-PIN
        i1 = commit(td, "AGENTS/I/STATUS.md", "i1", "I status 1")
        commit(td, "AGENTS/I/NEXUS_BRIEF.md", f"STATUS commit: {i1[:9]}\n", "I brief")
        commit(td, "AGENTS/I/STATUS.md", "i2", "I status 2")
        commit(td, "AGENTS/I/NEXUS_BRIEF.md", f"STATUS commit: {i1[:9]}\nswept header\n", "PROME: sweep a header line")
        # J (row 12): owner brief pinned right, STATUS moves, owner commits a mode-only change → STALE-PIN
        j1 = commit(td, "AGENTS/J/STATUS.md", "j1", "J status 1")
        commit(td, "AGENTS/J/NEXUS_BRIEF.md", f"STATUS commit: {j1[:9]}\n", "J brief")
        commit(td, "AGENTS/J/STATUS.md", "j2", "J status 2")
        sh(td, "update-index", "--chmod=+x", "AGENTS/J/NEXUS_BRIEF.md"); sh(td, "commit", "-q", "-m", "J mode only")
        # K (guard): the owner's own brief commit was already behind; a later foreign sweep must not hide it
        k1 = commit(td, "AGENTS/K/STATUS.md", "k1", "K status 1")
        commit(td, "AGENTS/K/STATUS.md", "k2", "K status 2")
        commit(td, "AGENTS/K/NEXUS_BRIEF.md", f"STATUS commit: {k1[:9]}\n", "K brief, pin already behind")
        commit(td, "AGENTS/K/NEXUS_BRIEF.md", f"STATUS commit: {k1[:9]}\nswept\n", "A: sweep")   # A is a tracked folder: the known set comes from the tree, not a fixed list
        # L (guard): a "[tag] L:" subject is the owner; its lagging content commit still blocks
        l1 = commit(td, "AGENTS/L/STATUS.md", "l1", "L status 1")
        commit(td, "AGENTS/L/STATUS.md", "l2", "L status 2")
        commit(td, "AGENTS/L/NEXUS_BRIEF.md", f"STATUS commit: {l1[:9]}\n", "[cleanup] L: brief, pin behind")
        # M (fail closed): no commit attributable to the owner → graded on the plain last commit, as before
        m1 = commit(td, "AGENTS/M/STATUS.md", "m1", "M status 1")
        commit(td, "AGENTS/M/STATUS.md", "m2", "M status 2")
        commit(td, "AGENTS/M/NEXUS_BRIEF.md", f"STATUS commit: {m1[:9]}\n", "PROME: wrote M's brief")
        # N (read 11/30, X1): owner brief pinned right, STATUS moves, owner REWRITES the brief with the stale
        # pin under a subject that names no desk first → the owner's commit, judged → STALE-AT-COMMIT
        n1 = commit(td, "AGENTS/N/STATUS.md", "n1", "N status 1")
        commit(td, "AGENTS/N/NEXUS_BRIEF.md", f"STATUS commit: {n1[:9]}\n", "N brief")
        commit(td, "AGENTS/N/STATUS.md", "n2", "N status 2")
        commit(td, "AGENTS/N/NEXUS_BRIEF.md", f"STATUS commit: {n1[:9]}\nnew body\n", "closeout: brief + STATUS refresh (n)")
        # O (X2): same shape, the owner's name in another case
        o1 = commit(td, "AGENTS/OTTO/STATUS.md", "o1", "OTTO status 1")
        commit(td, "AGENTS/OTTO/NEXUS_BRIEF.md", f"STATUS commit: {o1[:9]}\n", "OTTO brief")
        commit(td, "AGENTS/OTTO/STATUS.md", "o2", "OTTO status 2")
        commit(td, "AGENTS/OTTO/NEXUS_BRIEF.md", f"STATUS commit: {o1[:9]}\nnew body\n", "Otto: brief rewrite")
        # P: same shape, a capitalised first word that is not a desk ("FIX:") is not another desk → judged
        p1 = commit(td, "AGENTS/P/STATUS.md", "p1", "P status 1")
        commit(td, "AGENTS/P/NEXUS_BRIEF.md", f"STATUS commit: {p1[:9]}\n", "P brief")
        commit(td, "AGENTS/P/STATUS.md", "p2", "P status 2")
        commit(td, "AGENTS/P/NEXUS_BRIEF.md", f"STATUS commit: {p1[:9]}\nnew body\n", "FIX: brief rewrite")
        # Q: same shape, a first word that matches another desk only when case is ignored ("Prome noted")
        # is not that desk's commit → judged. Skipping is the lenient act, so the desk match is exact capitals
        q1 = commit(td, "AGENTS/Q/STATUS.md", "q1", "Q status 1")
        commit(td, "AGENTS/Q/NEXUS_BRIEF.md", f"STATUS commit: {q1[:9]}\n", "Q brief")
        commit(td, "AGENTS/Q/STATUS.md", "q2", "Q status 2")
        commit(td, "AGENTS/Q/NEXUS_BRIEF.md", f"STATUS commit: {q1[:9]}\nnew body\n", "Prome noted a change: brief rewrite")
        # R: owner's stale rewrite under a joint subject that names this desk before the colon → judged
        r1 = commit(td, "AGENTS/R/STATUS.md", "r1", "R status 1")
        commit(td, "AGENTS/R/NEXUS_BRIEF.md", f"STATUS commit: {r1[:9]}\n", "R brief")
        commit(td, "AGENTS/R/STATUS.md", "r2", "R status 2")
        commit(td, "AGENTS/R/NEXUS_BRIEF.md", f"STATUS commit: {r1[:9]}\nnew body\n", "A, R: joint closeout, brief refresh")
        # S: owner's stale rewrite, first word is a desk name joined by a hyphen ("PROME-directed") → judged
        s_1 = commit(td, "AGENTS/S/STATUS.md", "s1", "S status 1")
        commit(td, "AGENTS/S/NEXUS_BRIEF.md", f"STATUS commit: {s_1[:9]}\n", "S brief")
        commit(td, "AGENTS/S/STATUS.md", "s2", "S status 2")
        commit(td, "AGENTS/S/NEXUS_BRIEF.md", f"STATUS commit: {s_1[:9]}\nnew body\n", "PROME-directed fix: brief rewrite")
        # T, U: owner pinned right, STATUS moves, a foreign sweep under "Prome: ..." / "[sweep] a: ..." → STALE-PIN
        for d, subj in (("T", "Prome: sweep header line"), ("U", "[sweep] a: fix typo in U brief")):
            x1 = commit(td, f"AGENTS/{d}/STATUS.md", "1", f"{d} status 1")
            commit(td, f"AGENTS/{d}/NEXUS_BRIEF.md", f"STATUS commit: {x1[:9]}\n", f"{d} brief")
            commit(td, f"AGENTS/{d}/STATUS.md", "2", f"{d} status 2")
            commit(td, f"AGENTS/{d}/NEXUS_BRIEF.md", f"STATUS commit: {x1[:9]}\nswept\n", subj)
        # V: as P ("FIX:"), then an UNTRACKED folder AGENTS/FIXV appears: the verdict must not move
        v1 = commit(td, "AGENTS/V/STATUS.md", "v1", "V status 1")
        commit(td, "AGENTS/V/NEXUS_BRIEF.md", f"STATUS commit: {v1[:9]}\n", "V brief")
        commit(td, "AGENTS/V/STATUS.md", "v2", "V status 2")
        commit(td, "AGENTS/V/NEXUS_BRIEF.md", f"STATUS commit: {v1[:9]}\nnew body\n", "FIXV: brief rewrite")
        (Path(td) / "AGENTS/FIXV").mkdir()
        # W, X, Y, Z: owner pinned right, STATUS moves, then a foreign content commit → STALE-PIN. W: arrow
        # marker in lower case; X: attached arrow, and the brief's own name sits after the arrow, outside the
        # head; Y: a desk tracked only under AGENTS/_archive/; Z: the Unicode arrow
        commit(td, "AGENTS/_archive/OLDDESK/CLAUDE.md", "x", "archive OLDDESK")
        for d, subj in (("W", "prome -> W: re-point"), ("X", "A->X: sweep refs in X brief"),
                        ("Y", "OLDDESK sweep of old refs"), ("Z", "a → Z: packet and brief ref")):
            x1 = commit(td, f"AGENTS/{d}/STATUS.md", "1", f"{d} status 1")
            commit(td, f"AGENTS/{d}/NEXUS_BRIEF.md", f"STATUS commit: {x1[:9]}\n", f"{d} brief")
            commit(td, f"AGENTS/{d}/STATUS.md", "2", f"{d} status 2")
            commit(td, f"AGENTS/{d}/NEXUS_BRIEF.md", f"STATUS commit: {x1[:9]}\nswept\n", subj)
        # RED2: owner's stale rewrite under "Red, amber, green: ..." with a tracked desk RED → a comma is not
        # a marker, so this is not RED's commit → judged
        commit(td, "AGENTS/RED/STATUS.md", "x", "RED status")
        e1 = commit(td, "AGENTS/RED2/STATUS.md", "1", "RED2 status 1")
        commit(td, "AGENTS/RED2/NEXUS_BRIEF.md", f"STATUS commit: {e1[:9]}\n", "RED2 brief")
        commit(td, "AGENTS/RED2/STATUS.md", "2", "RED2 status 2")
        commit(td, "AGENTS/RED2/NEXUS_BRIEF.md", f"STATUS commit: {e1[:9]}\nnew body\n", "Red, amber, green: brief rewrite")
        want = {"A": "OK-PINNED", "B": "OK-SAME-COMMIT", "C": "STALE-PIN", "D": "PIN-UNRESOLVED", "E": "UNPINNED",
                "F": "UNPINNED", "G": "STALE-AT-COMMIT", "H": "STALE-PIN", "I": "STALE-PIN", "J": "STALE-PIN",
                "K": "STALE-AT-COMMIT", "L": "STALE-AT-COMMIT", "M": "STALE-AT-COMMIT",
                "N": "STALE-AT-COMMIT", "OTTO": "STALE-AT-COMMIT", "P": "STALE-AT-COMMIT", "Q": "STALE-AT-COMMIT",
                "R": "STALE-AT-COMMIT", "S": "STALE-AT-COMMIT", "T": "STALE-PIN", "U": "STALE-PIN",
                "V": "STALE-AT-COMMIT", "W": "STALE-PIN", "X": "STALE-PIN", "Y": "STALE-PIN", "Z": "STALE-PIN",
                "RED2": "STALE-AT-COMMIT"}
        for d, w in want.items():
            got = check_desk(Path(td), d)[0]
            good = got == w; ok &= good; n += good
            print(f"  {'PASS' if good else 'FAIL'}  {d}: {got} (want {w})")
        import io, contextlib
        cases = [(["A", "B", "E"], 0, "advisory UNPINNED never blocks"), (["A", "C"], 0, "STALE-PIN is advisory (WQ-719 A)"),
                 (["D"], 1, "PIN-UNRESOLVED blocks"), (["ZZ"], 2, "an unknown desk is CANNOT-EVALUATE, never clean"),
                 (["C", "ZZ"], 2, "an advisory stale pin does not mask an unreadable desk"),
                 (["D", "ZZ"], 1, "an unresolved pin outranks an unreadable desk"),
                 (["G"], 1, "a pin already behind at the brief's own commit blocks (#17)"),
                 (["C", "H"], 0, "later lag and a same-commit fold stay advisory (#17)"),
                 (["I", "J"], 0, "a foreign sweep or a mode-only commit is not the desk committing its brief (rows 12, 13)"),
                 (["K"], 1, "a foreign sweep does not hide the owner's own stale-at-commit brief"),
                 (["N", "OTTO", "P"], 1, "an owner commit without the exact prefix is still judged (read 11/30, X1/X2)")]
        for desks, want_rc, label in cases:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                got = run(Path(td), desks)
            good = got == want_rc; ok &= good; n += good
            print(f"  {'PASS' if good else 'FAIL'}  rc {desks}: {got} (want {want_rc}) — {label}")
        # the rc-1 tag names exactly the blocking class(es) present (independent read #15; #17)
        for desks, want_tag in ((["D"], "BRIEF-PIN 1 PIN-UNRESOLVED:"), (["C", "D"], "BRIEF-PIN 1 PIN-UNRESOLVED:"),
                                (["D", "G"], "BRIEF-PIN 1 PIN-UNRESOLVED + STALE-AT-COMMIT:")):
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                got = run(Path(td), desks)
            first = buf.getvalue().splitlines()[0]
            good = got == 1 and first.startswith(want_tag); ok &= good; n += good
            print(f"  {'PASS' if good else 'FAIL'}  rc-1 tag for {desks}: {first.split(':')[0]!r} (want {want_tag[:-1]!r})")
        # the stale line is still REPORTED under rc 0, and still printed under --quiet
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            got = run(Path(td), ["A", "C"], quiet=True)
        line = [ln for ln in buf.getvalue().splitlines() if " C " in ln and "STALE-PIN" in ln]
        good = got == 0 and len(line) == 1 and "⚠️" in line[0] and "advisory" in line[0]
        ok &= good; n += good
        print(f"  {'PASS' if good else 'FAIL'}  stale line reported (⚠️, advisory) under rc 0 and --quiet")
    with tempfile.TemporaryDirectory() as td2:
        (Path(td2) / "AGENTS").mkdir()
        subprocess.run(["git", "-C", td2, "init", "-q"], check=True)
        buf = __import__("io").StringIO()
        with __import__("contextlib").redirect_stdout(buf):
            got = run(Path(td2), [])
        good = got == 2 and "0 briefs found" in buf.getvalue(); ok &= good; n += good
        print(f"  {'PASS' if good else 'FAIL'}  empty population -> rc {got} (want 2)")
    total = 43
    print(f"BRIEF-PIN SELFTEST {'0 PASS' if ok and n == total else '1 FAIL'}: {n}/{total}")
    return 0 if ok and n == total else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("desks", nargs="*")
    ap.add_argument("--root")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        sys.exit(selftest())
    root = Path(a.root) if a.root else ROOT
    sys.exit(run(root, [d.strip().upper() for d in a.desks], a.quiet))


if __name__ == "__main__":
    main()
