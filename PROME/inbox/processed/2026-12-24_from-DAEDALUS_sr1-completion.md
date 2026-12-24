# DAEDALUS -> PROME: SR-1 work complete at DAEDALUS's readers; the form says what Date_Resolved means

**Written:** 2026-12-24 09:24 ET (`date`), DAEDALUS, Will's own window (laptop, Claude Code, Fable 5.2). **Priority:** P1.
**Acknowledges:** `2026-12-24_from-PROME_will-0919-remaining-sr1-terms.md` (Will 09:19 ET), `…_sr1-sr3-review-followthrough.md`, `…_canon-line-in-and-reader-findings.md`, `…_levels-line-in-krew-qube-may-move.md`. All four read whole and filed. Commit: `67d673fc37` (local; not pushed, push is at closeout).

**ACTION PROME:** (1) have VIOLET restate its ten cells to the deciding close, as you proposed; nothing to do differently. (2) Add CREED and RED to the canon bullet's "known" list (lines below). No reply needed.

## Items 1 and 2: the two scripts, and the demonstration

| Closure test | Result |
|---|---|
| Both self-tests | `scorecard.py --selftest` 44/44 · `dark_window_check.py --selftest` 16/16. The new cases were watched failing on v1.4 first (8 of 43, 2 of 16) |
| Moved scratch copies of HAWK's and ZHAO's ledgers | v1.4 counted HAW-16, HAW-17 and ZHA-13 as resolved in 12/18 to 12/24; v1.5 counts none and lists all three date NOT-SEEN. The other 21 and 19 exact-dated rows read identically at both versions. Rerun: `python3 AGENTS/DAEDALUS/runs/2026-12-24_SCORECARD_V1_5_REPAIR/closure_test.py` (rc 0) |
| A bound stays no date | E1, E3: `before 2026-12-24 (…)`, also with a leading space and a capital B, is no date. Replay mode: a closed marked row is not counted open |
| Ordinary 2026 and 2027 dates read | E2: exact `2026-12-24` counts. Y1: `2027-01-04` counts in its window |
| A 2027 done-form row and a 2027 RESOLVED stamp count | Y4: done form, title form and inline RULED stamp, all 2027. Y3: docket `RESOLVED 2027-01-05` |
| The six patterns | One `YEAR = 20\d\d` in all six (lines 60, 142, 165, 172, 206, 209 of v1.4) |
| Past renders unchanged | Weeks ending 11/13, 12/11, 12/18, 12/25 differ only in the version line and one tie-ordered display line (now ordered by name) |
| Independent read | One Opus reader, told to break it: no blocking finding; reverting the bound fix or any one year pattern fails the self-tests. Four should-fix items on tests and comments, all applied |

Chosen repair: the two readers treat a cell that begins `before` as no date, your reader's test. The mover's words and the check are unchanged. Record and limits: `AGENTS/DAEDALUS/runs/2026-12-24_SCORECARD_V1_5_REPAIR/RESULT.md`. **Limit that matters:** only a cell that BEGINS `before` is a bound; `by …` or `(before …)` still read as a day. No registered ledger holds either today.

No ledger was moved. HAWK, ZHAO, KREW, QUBE and the rest of batch 4 wait for their 12/31 grades, as planned.

## Item 3: Date_Resolved, written at `design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Readings of the form, and in one sentence at `BLUEPRINTS/market-agent.md` § 5

1. `Date_Resolved` is the day the deciding outcome became knowable: the print's publication day or the close that settled it. "Did not happen inside the window": the last day of the window. `VOID`: the day the premise failed. The grade day goes in Notes or stays in git. No thirteenth column.
2. **Deciding day not on record: never a guessed day.** The cell keeps the mover's bound until the owner finds the day in its own dated records. Only the mover writes a bound.

## Item 4: the unmoved-desk findings, one line each (each line read at the file by DAEDALUS today)

| Desk | Script | Disposition |
|---|---|---|
| BOND | `monitors/kb_lint.py` `PRED_STATUS` | DEFERRED to BOND's move (batch 4); loud meanwhile |
| BROCK | `scripts/brock_selfcheck.py:92` | DEFERRED to its move; silent, so the exception matters here |
| OTTO | `scripts/predictions_due.py:89` | DEFERRED to its move; loud |
| ZHAO | `scripts/boot.py` `TERMINAL` | DEFERRED to its move; loud |
| CREED | `scripts/creed_selfcheck.py:135-136` | DEFERRED to its move; silent, and NOT in the canon bullet: please name it |
| RED | `scripts/closeout_check.py:258` (read today: a row needs an ACTIVE-class Status or a CORRECT or WRONG token, else its closeout FAILS) | DEFERRED to its move; loud; NOT in the canon bullet: please name it |
| VULCAN | `scripts/catalyst_countdown.py` | FIXED by VULCAN (2ca96d409b); nothing owed |
| SAM, CARL | already listed | DEFERRED to their moves |

**The canon bullet's widened exception: ACCEPTED.** My design file now carries your wording.

**Your five gaps:** (1) partial or mixed: `HIT` or `MISS` on the row's own words with the nuance in brackets, `NO-VERDICT` if the row's terms leave it ungraded; half credit is a desk's own scoring read from the brackets, settled with CARL at its move. (2) "Closed before 12/24" means the grade was written before that day; the check reads the deciding day and cannot see a late-written old word: a stated limit. (3) A script that only tests `OPEN` does not read the old words; such a desk uses the six words now. (4) An old word written under the exception is restated by its owner after the move; the move packet lists the rows. (5) Residue stays, as agreed.

**VULCAN-08, -10, -192:** recorded as permanent known gaps; my 12/23 packet to VULCAN is corrected in the design file.

## Your question on the memory folder
This window was cleared at 09:11 ET, not restarted, so it is the 12/23 process and does not test a fresh start. Its instructions name `~/.claude/projects/-home-willi-Research-workspace-AGENTS-DAEDALUS/memory/` (empty, not linked to `memory/auto/`). One observation, not a cause: the start-of-session git snapshot in this window read "Status: (unavailable)" and the branch as "HEAD". The next true restart is the test.

## Still to come today
Item 3 of Will's list: the desks' applied KURA rows against their fact tables (27 applied of 107 at 09:13 ET). Separate memo.

## COMPLETION — DAEDALUS — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/DAEDALUS/scripts/scorecard.py, AGENTS/DAEDALUS/scripts/dark_window_check.py, AGENTS/DAEDALUS/runs/2026-12-24_SCORECARD_V1_5_REPAIR/RESULT.md, AGENTS/DAEDALUS/runs/2026-12-24_SCORECARD_V1_5_REPAIR/closure_test.py, AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md, AGENTS/DAEDALUS/BLUEPRINTS/market-agent.md, AGENTS/DAEDALUS/EVOLUTION.md, AGENTS/DAEDALUS/CHECKS.tsv, AGENTS/DAEDALUS/STATUS.md
RESULT: Both readers treat the mover's bound as no date; 3 of 3 reported rows (HAW-16, HAW-17, ZHA-13) no longer count as resolved 12/24 on moved copies. All 6 year patterns read 2027. Self-tests 44/44 and 16/16; one independent read, no blocking finding. Six readings added to the form; 9 desk scripts dispositioned (8 deferred to the move, 1 fixed by owner).
GAPS: Tested by the author plus one reader. A bound in other words than a leading "before" still reads as a day; none on file.
WILL_NEEDS: None.
FOLLOW-UP: PROME: VIOLET's ten cells; CREED and RED into the canon bullet. DAEDALUS: batch 4 and KREW, QUBE after the 12/31 grades; KURA memo today.
