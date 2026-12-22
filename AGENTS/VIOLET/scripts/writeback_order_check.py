#!/usr/bin/env python3
"""VIOLET write-back ordering contract — the three handoff surfaces may not lag STATUS.

WHY THIS EXISTS (2026-09-04, a session crash)
---------------------------------------------
The 2026-09-04 ~10:0x session graded the post-NFP vol reaction, committed
`STATUS.md` (10:06) and `SIGNAL_INTAKE.md` (10:08) — and then died before the
write-back tail. It left:

    STATUS.md          committed 10:06   <- current
    SCRATCH.md         committed 08:47   <- describes a SUPERSEDED state
    LAST_COMPLETION.md committed 08:47   <- PROME reads this
    NEXUS_BRIEF.md     committed 08:47   <- NEXUS reads this IN PLACE OF STATUS

Nothing detected it. Not `boot.py`, not `closeout_guard.py`, not
`ledger_staleness.py` — all four ran clean at the next boot.

🔑 **The failure is not that the rule was missing. The rule exists and is already
written in CHECKABLE form.** VIOLET's `CLAUDE.md` write-back step 12 states NEXUS
Amendment 10 as: *"the brief's commit timestamp >= the session's last STATUS
commit timestamp."* That is an arithmetic comparison of two integers. **It had
been sitting there as a sentence for 31 days and nothing computed it.**

That is this desk's own named failure class — a ritual is not a mechanism — and
it is the same diagnosis as KB-VIO-165 (enums "validated" by remembering) and
KB-VIO-226/190 (a registered mechanical line inherited as a fresh judgement call).
A rule a human must remember at the end of a session is a rule that fails exactly
when the session ends badly.

⚠️ **WHAT THIS CANNOT SEE — stated so nobody reads a PASS as more than it is.**
It compares VINTAGE, never CONTENT. A brief re-stamped with a fresh `As of:` line
and a stale body passes green: that is `[[finding_header_edit_is_the_edit_most_
mistaken_for_maintenance]]`, and this check is blind to it by construction. It
catches the surface LEFT BEHIND, not the surface REFRESHED BADLY.

HOW A DIRTY FILE IS TREATED, AND WHY
------------------------------------
`closeout_guard.py` runs BEFORE the session's commit, so at that moment the files
being written are dirty and have no new commit timestamp yet. Comparing raw commit
timestamps there would flag every honest closeout — a guard that cries wolf on the
correct path is one you learn to bypass, which is the explicit design warning
already written into `closeout_guard.py`'s docstring about the thesis check.

So the effective vintage of a surface is:

    dirty in the working tree  ->  now   (it is being written this session)
    clean                      ->  its last commit timestamp

This makes the check correct at BOTH ends: at closeout it passes once you have
actually touched the lagging surface, and at boot it fires on a crash that left
one behind.

Exit codes: 0 = ordering holds; 1 = at least one surface lags STATUS.
"""
from __future__ import annotations
import argparse, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent.parent
REPO = AGENT_DIR.parent.parent
REF = "STATUS.md"
# surface -> why it lagging matters (the CONSUMER, which is the whole point).
# A value ending in a repo-relative GLOB tracks the NEWEST match instead of a
# fixed filename — see `resolve()`.
TRACKED = {
    "NEXUS_BRIEF.md": "NEXUS reads this IN PLACE OF raw STATUS (Amendment 10 ordering rule)",
    "SCRATCH.md": "my own next boot reads this as the canonical 'where are we'",
    # ⚠️ RE-POINTED 2026-09-06. This tracked `LAST_COMPLETION.md` until the
    # PROME delivery contract re-keyed (spec 2026-08-13; home fixed to
    # PROME/inbox/ 2026-09-05) from an overwrite-in-place file to a DATED memo.
    # 🔑 Freezing the old file WITHOUT re-pointing here would not have removed a
    # control — it would have inverted one: a frozen file can never catch up to
    # STATUS, so this BLOCKING check would have gone red at every future closeout
    # until someone silenced it. The consumer risk did not disappear when the
    # file moved, it MOVED WITH IT — PROME still reads a surface that can lag.
    # PROME's flag named CLAUDE.md L52/L164 only; a reviewer's citations are a
    # sample, not the population [[finding_verify_recommended_fix_not_just_finding]].
    "PROME/inbox/*_from-VIOLET_*.md": "PROME reads this to update its STATUS/SCRATCH/WILL_QUEUE",
}

# ⚠️ A DELIVERED MEMO DOES NOT STAY IN THE INBOX. PROME consumes its inbox and
# `git mv`s each packet to `PROME/inbox/processed/` — it did exactly that to the
# 2026-09-06 memo within one minute of the commit. A glob on the LIVE inbox alone
# therefore reports MISSING for every successfully delivered memo, i.e. it goes
# red precisely when the recipient is PROMPT. That is the same inversion this
# re-point was made to avoid, arriving from the other side: an always-red guard
# gets silenced, taking its real coverage with it. Delivered-and-filed IS
# delivered, so both locations count.
MEMO_DIRS = ("PROME/inbox", "PROME/inbox/processed")

# ⚖️ WQ-719 A EXEMPTION (Will 2026-11-18; applied 2026-11-21 on PROME prome-77's
# word, the one change asked). NEXUS_BRIEF.md is rewritten only when a figure,
# threshold, or cross-desk send or wait in it changed; otherwise it is left
# untouched with no As-of or pin refresh. So a brief that LAGS STATUS, or pins an
# older STATUS commit, is no longer a breach by itself.
# ⚠️ WHAT THIS CANNOT SEE: whether the session changed a brief figure. That
# judgement is the session's (charter step 12); this check prints it as an
# advisory every time the brief lags, so the exemption is never silent. A pin
# that names NO STATUS revision (WQ-721 A, PIN-UNRESOLVED) still fails closed.
LAG_EXEMPT = {"NEXUS_BRIEF.md"}
EXEMPT_NOTE = ("lags STATUS: permitted by WQ-719 A ONLY if no figure, threshold, or cross-desk "
               "send or wait in the brief changed this session (this check cannot see that)")


def resolve(name: str) -> list[Path]:
    """Tracked-surface name -> every concrete path it names.

    ⚠️ Returns a LIST, and the vintage taken is the NEWEST across it. v1 returned
    `max(..., key=filename)` and that was wrong the same session it shipped: two
    memos can share a date, and lexical order then decides by SLUG — the 10:4x
    `..._addendum-...md` lost to the 10:2x `..._ft10-...md` purely because "a" < "f",
    so the check graded the OLDER delivery. **A date prefix orders days, never the
    packets inside one**, and this desk sends more than one packet a day.

    An empty list means no memo exists — reported as MISSING, the right answer at
    closeout, because a session that wrote none delivered nothing to PROME.
    """
    if "*" not in name:
        return [AGENT_DIR / name]
    pat = name.rsplit("/", 1)[-1]
    return [m for d in MEMO_DIRS for m in (REPO / d).glob(pat)]


def _git(*args: str) -> str:
    r = subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, text=True)
    return r.stdout.strip()


def _rel(name: str) -> str:
    paths = [p for p in resolve(name) if p.exists()]
    return name if not paths else str(paths[0].relative_to(REPO))


def _newest_ts(paths: list[Path]) -> tuple[int, str]:
    """One status and one log over ALL paths: the newest commit touching any of them. Asking per file
    took 91 seconds once the memo folder held about 130 (2026-12-22)."""
    rels = [str(p.relative_to(REPO)) for p in paths]
    if _git("status", "--porcelain", "--", *rels):
        return int(time.time()), "dirty (being written now)"
    out = _git("log", "-1", "--format=%ct|%h|%ad", "--date=format:%m-%d %H:%M", "--", *rels)
    if not out:
        return 0, "never committed"
    ct, sha, when = out.split("|", 2)
    return int(ct), f"committed {when} ({sha})"


def effective_ts(name: str) -> tuple[int, str]:
    """(unix ts, basis) — dirty files count as NOW; see module docstring.

    Across multiple matches the NEWEST wins, graded by COMMIT TIME rather than by
    filename. Commit time is the only ordering that survives two same-day packets,
    and it is not mtime — a git sync restamps mtime and would fail false-fresh.
    """
    paths = [p for p in resolve(name) if p.exists()]
    if not paths:
        return 0, "MISSING"
    return _newest_ts(paths)


def names_status_revision(cited: str, status_rel: str, repo: Path | None = None) -> bool:
    """True iff `cited` resolves to ONE commit, on HEAD's history, that touched STATUS.

    No count window (WQ-712 re-key, 2026-11-25): an unchanged brief may keep an old pin.
    Fails closed on an unknown or ambiguous hash, a commit that did not touch STATUS,
    and a commit not reachable from HEAD.
    """
    g = (lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True,
                                   text=True).stdout.strip()) if repo else _git
    full = g("rev-parse", "--verify", "--quiet", f"{cited}^{{commit}}")
    if not full or len(full) != 40:
        return False
    on_head = subprocess.run(["git", "-C", str(repo or REPO), "merge-base", "--is-ancestor",
                              full, "HEAD"], capture_output=True).returncode == 0
    if not on_head:
        return False
    touched = g("diff-tree", "--no-commit-id", "--name-only", "-r", "-m", "--root", full,
                "--", status_rel)
    return bool(touched)


def brief_provenance() -> list[str]:
    """Check the two provenance stamps the ORDERING rule cannot see.

    Added 2026-09-04 PM after an external review (Codex, routed by Will) found
    both wrong on a brief this very check had just passed green:

      · it cited `ef3e0be9c` as its STATUS commit while the latest STATUS commit
        was `ec5d05b69` — the hash pointed two commits and four hours back
      · it was stamped "~14:3x ET" and committed at 13:56 ET — a stamp from the
        FUTURE relative to its own commit

    The ordering rule compares vintages and is blind to both, exactly as this
    module's docstring warned. That warning was correct and it was not enough:
    a limitation you have written down is still a limitation. These two stamps
    are the part of "content" that IS mechanically checkable, so they are checked.
    """
    out: list[str] = []
    rel = _rel("NEXUS_BRIEF.md")
    if not (AGENT_DIR / "NEXUS_BRIEF.md").exists():
        return out
    # ⚠️ THIRD FAIL-OPEN HOLE, CLOSED 2026-09-04 (external review, second pass).
    # v1 returned early whenever the brief was dirty. This guard is wired into
    # `closeout_guard.py`, and AT CLOSEOUT THE BRIEF IS ALWAYS DIRTY — you have
    # just written it. So the check ran green at boot and was INERT at exactly
    # the moment it was supposed to block. Correct and wired are independent
    # properties [[finding_guard_correctness_and_wiring_are_independent]], and I
    # had tested only the first.
    # Dirty now means: check everything that does not require the commit to
    # exist, and say plainly which single assertion is deferred.
    dirty = bool(_git("status", "--porcelain", "--", rel))
    text = (AGENT_DIR / "NEXUS_BRIEF.md").read_text(encoding="utf-8")

    # ① cited STATUS hash must be the current STATUS head, or the brief's own commit
    # `same-commit` is a legitimate, VERIFIABLE answer to the chicken-and-egg:
    # when the brief and STATUS land in one commit the sha cannot be known while
    # writing. The marker is not a free pass — it asserts something checkable
    # after the fact (that they really did land together) and is RED if they did not.
    m = re.search(r"STATUS commit:\*{0,2}\s*`(same-commit|[0-9a-f]{7,40})`", text)
    latest = _git("log", "-1", "--format=%h", "--", _rel("STATUS.md"))
    brief_commit = _git("log", "-1", "--format=%h", "--", rel)
    if not m:
        out.append("  🔴 NEXUS_BRIEF has no `STATUS commit:` hash — NEXUS cannot tell which "
                   "STATUS this brief stands on.")
    elif m.group(1) == "same-commit":
        if dirty:
            # ⚠️ v1 passed unconditionally while dirty. A BRIEF-ONLY commit could
            # then claim `same-commit` and clear closeout on a false marker, caught
            # only on a later run. If the brief is being written, STATUS must be
            # too — otherwise they are provably NOT landing together.
            if not _git("status", "--porcelain", "--", _rel("STATUS.md")):
                out.append("  🔴 NEXUS_BRIEF claims `same-commit` and is dirty, but STATUS.md "
                           "is CLEAN — they cannot land in the same commit.\n"
                           "     Either this is a brief-only commit (the marker is false) or "
                           "STATUS has not been written yet.")
        elif latest and brief_commit and latest != brief_commit:
            out.append(f"  🔴 NEXUS_BRIEF claims `same-commit` but STATUS's latest commit is "
                       f"`{latest}` while the brief was committed in `{brief_commit}`.\n"
                       f"     They did NOT land together — the marker is false.")
    else:
        cited = m.group(1)
        # ⚠️ HOLE CLOSED 2026-09-04 (external review, second pass): v1 accepted any
        # sha matching the BRIEF's own commit, even a commit that never touched
        # STATUS.md — so a brief could cite a commit unrelated to STATUS and pass.
        # The citation must name a commit that ACTUALLY TOUCHED STATUS.
        # 2026-11-25 RE-KEY (WQ-712 RULED A, PROME D:L1189 class C11): v2 searched only the
        # last 30 STATUS commits, so under WQ-719 A an UNCHANGED brief keeping a valid older
        # pin went red once STATUS had 30 newer commits (~3.5 weeks, NEXUS's inference).
        # The rule is unchanged: a pin that names no STATUS revision still fails closed
        # (WQ-721 A). Acceptance, written before the edit: (A1) a pin naming any STATUS
        # commit on HEAD's history passes, however old; (A2) a commit that did not touch
        # STATUS fails; (A3) an unknown or ambiguous hash fails; (A4) a STATUS commit NOT
        # on HEAD's history (rebased away, other branch) fails, as v2's window implied.
        is_status_commit = names_status_revision(cited, _rel("STATUS.md"))
        is_latest = bool(latest) and (latest.startswith(cited) or cited.startswith(latest))
        if not is_status_commit:
            out.append(f"  🔴 NEXUS_BRIEF cites `{cited}`, which is not a commit on this branch "
                       f"that touched STATUS.md.\n"
                       f"     A hash that names no STATUS revision points NEXUS at nothing.")
        elif not is_latest and not dirty:
            # WQ-719 A: an untouched brief keeps its older pin by rule, so this is an
            # advisory, not a breach (printed by main() beside the lag line).
            pass

    # ② the As-of stamp cannot be later than the commit that published it
    ms = re.search(r"\*\*As of:\*\*\s*(\d{4}-\d{2}-\d{2})\s*\*{0,2}~?(\d{1,2}):(\d{2}|\dx|xx)", text)
    ct = _git("log", "-1", "--format=%ct", "--", rel)
    # ⚠️ HOLE CLOSED 2026-09-04 (external review, second pass): v1 SILENTLY SKIPPED
    # validation when the stamp was missing or malformed — fail-OPEN, so deleting
    # the stamp was the cheapest way to pass this check. A stamp that cannot be
    # parsed is not a stamp. [[finding_silent_blank_evades_review]]
    if not ms:
        out.append("  🔴 NEXUS_BRIEF has no parseable `**As of:** YYYY-MM-DD HH:MM` stamp — "
                   "the freshness claim NEXUS reads cannot be checked at all.\n"
                   "     Absent is not the same as fine; this check fails closed.")
    if ms:
        # "~14:3x" means 14:30-14:39, so the FLOOR is 30, not 0. The first version
        # fell back to 0 on any non-digit, which made this check untrippable on
        # exactly the fuzzy stamps VIOLET actually writes — a guard that cannot
        # fire [[finding_banded_threshold_with_no_metric_surface_is_untrippable]].
        # Floor is the charitable reading: it under-reports drift, never invents it.
        mins = ms.group(3)
        if mins.isdigit():
            mn = int(mins)
        elif len(mins) == 2 and mins[0].isdigit():           # "3x" -> 30
            mn = int(mins[0]) * 10
        else:                                                 # "xx" -> unknown, floor 0
            mn = 0
        try:
            stamped = datetime.strptime(f"{ms.group(1)} {int(ms.group(2)):02d}:{mn:02d}",
                                        "%Y-%m-%d %H:%M")
        except ValueError:
            stamped = None
        if stamped is not None:
            # Reference is the COMMIT when one exists, otherwise NOW — a stamp in
            # the future is wrong either way, and the dirty case is the one that
            # actually matters at closeout.
            ref = datetime.fromtimestamp(int(ct)) if (ct and not dirty) else datetime.now()
            what = "committed at" if (ct and not dirty) else "checked at"
            drift = (stamped - ref).total_seconds() / 60.0
            if drift > 5:
                out.append(f"  🔴 NEXUS_BRIEF is stamped {stamped:%H:%M} but was {what} "
                           f"{ref:%H:%M} — a stamp {drift:.0f} min in its own FUTURE.\n"
                           f"     Write timestamps from the clock, not from the narrative "
                           f"[[finding_write_timestamps_from_the_clock_not_the_narrative]].")
    return out


# ⚠️ #4 (external review): the stamp check covered NEXUS_BRIEF only, so a future
# timestamp reappeared on STATUS and CANARY_MAP within one commit of the last fix.
# A check scoped to one surface teaches the defect to move to the others.
STAMPED = {
    "STATUS.md": re.compile(r"Last write-back:\s*(\d{4}-\d{2}-\d{2})\s*~?(\d{1,2}):(\d{2}|\dx|xx)"),
    "CANARY_MAP.md": re.compile(r"Last refreshed:\s*\*{0,2}(\d{4}-\d{2}-\d{2})\*{0,2}\s*~?(\d{1,2}):(\d{2}|\dx|xx)"),
}


def _floor_minute(mins: str) -> int:
    if mins.isdigit():
        return int(mins)
    if len(mins) == 2 and mins[0].isdigit():
        return int(mins[0]) * 10
    return 0


def stamp_futures() -> list[str]:
    """No surface may carry an as-of stamp later than the clock that reads it."""
    out = []
    now = datetime.now()
    for name, rx in STAMPED.items():
        f = AGENT_DIR / name
        if not f.exists():
            continue
        mo = rx.search(f.read_text(encoding="utf-8"))
        if not mo:
            continue
        try:
            stamped = datetime.strptime(
                f"{mo.group(1)} {int(mo.group(2)):02d}:{_floor_minute(mo.group(3)):02d}",
                "%Y-%m-%d %H:%M")
        except ValueError:
            continue
        drift = (stamped - now).total_seconds() / 60.0
        if drift > 5:
            out.append(f"  🔴 {name} is stamped {stamped:%H:%M} but it is {now:%H:%M} — "
                       f"a stamp {drift:.0f} min in the FUTURE.\n"
                       f"     Run `date` before every stamp; do not write the hour you "
                       f"expect to finish in.")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()

    ref_ts, ref_basis = effective_ts(REF)
    if ref_ts == 0:
        print(f"  ⚠️  {REF} {ref_basis} — cannot evaluate ordering, failing closed.")
        return 1

    lagging = []
    exempt_shown = False
    lines = [f"  reference  {REF:<20} {ref_basis}"]
    for name, consumer in TRACKED.items():
        ts, basis = effective_ts(name)
        lag_min = (ref_ts - ts) / 60.0
        if ts < ref_ts and name in LAG_EXEMPT:
            lines.append(f"  ⚠️  EXEMPT  {name:<20} {basis}  — {EXEMPT_NOTE}")
            exempt_shown = True
        elif ts < ref_ts:
            lagging.append((name, lag_min, basis, consumer))
            # A MISSING surface has ts=0, so "minutes behind" would render as a
            # ~29,800,000-minute figure measured from the epoch. That is not a
            # small number, it is a NON-measurement wearing the shape of one
            # [[finding_output_shape_implies_more_than_the_measurement]] — the
            # surface was never written, so no interval exists to report.
            tail = "never written" if basis == "MISSING" else f"{lag_min:,.0f} min behind {REF}"
            lines.append(f"  🔴 LAGS    {name:<20} {basis}  — {tail}")
        else:
            lines.append(f"  ✓          {name:<20} {basis}")

    if lagging or exempt_shown or not a.quiet:
        print("\n".join(lines))

    prov = brief_provenance() + stamp_futures()
    if prov:
        print("\n  🔴 BRIEF PROVENANCE:")
        for line in prov:
            print(line)

    if lagging or prov:
        if not lagging:
            print(f"\n  🔴 {len(prov)} brief-provenance problem(s) — the ordering half is fine, "
                  f"the stamps are not.")
            return 1
    if lagging:
        print(f"\n  🔴 WRITE-BACK ORDERING BREACH — {len(lagging)} surface(s) lag {REF}.")
        print("     Each of these is read by someone who is NOT me:")
        for name, lag_min, _, consumer in lagging:
            print(f"       · {name} — {consumer}")
        print("     Fix: finish the write-back tail (CLAUDE.md steps 11, 11a, 12) before committing.")
        print("     ⚠️  A PASS here means FRESH, never CORRECT — this check cannot read content.")
        return 1
    if not a.quiet:
        print(f"\n  ✓ Write-back ordering holds — no surface lags {REF}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
