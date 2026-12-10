# DAEDALUS closeout process: read, measured, reviewed

**Written:** 2026-12-10 16:47 ET · **Asked by:** Will, 2026-12-10 16:43 ET ("lets analyze DAEDALUS close out process next. Please read it, review it, and report your thoughts back to me") · **Scope:** read-only review of my own closeout. No file of the process was changed. One battery run was made as a measurement; it added one row to `runs/GATE_LOG.tsv`.

## 1. What the process is (read at the files, 12/10)

| Part | Where | Size |
|---|---|---|
| Written steps 7 (write back), 8 (deliver), 9 (battery, commit, push, verify) | `CLAUDE.md` § SPAWN PROTOCOL | 6,185 B of the charter's 17,125 B; step 9 alone 4,358 B, 566 words |
| Shared session-end steps 1, 1b to 1e, 2, 3 | root `CLAUDE.md` § Git Protocol; `docs/GIT_WORKTREE_PROCEDURES.md` | 7,059 B |
| The runner | `scripts/daedalus_gate.py` | 80,454 B, 1,467 lines; ten checks (C0 to C9) and one declaration (C10) at closeout |
| Its design | `design/2026-09-17_DAEDALUS_GATE_SPEC.md` | 18,382 B |
| The scripts it calls | eight of mine, eight at the repository root | 581,345 B in all, the runner included |

Duties in the written text, by my count of steps 7, 8, 9 and the root clauses: about 24. The runner performs 10 checks. The rest are done by hand from the text: write-back of STATUS, lessons, map rows, cards and banners; regenerating two generated files; the final inbox check; the delivery packet; the commit, push and post-push verify; the four-line BOTTOM LINE.

## 2. What the history shows (`runs/GATE_LOG.tsv`, 269 rows, 2026-09-18 to 2026-12-10)

| Measure | Figure |
|---|---|
| Closeout battery runs | 146 (rc 0: 84 · rc 1 blocking: 8 · rc 2 unknown: 54) |
| Unknown results by month | September 8 · October 44 · November 2 · December 0 |
| Blocking results | 8 in all: four on 10/09, one each on 10/23, 11/18, 12/03, 12/10 (UTC). Three cleared in under one minute |
| Closeout episodes (runs less than 3 hours apart) | 48 in all; 24 since 11/01 |
| Battery runs per episode since 11/01 | median 2, mean 2.5, max 8; 15 of 24 episodes ran it more than once |
| Runs since 11/01 | 60: 55 rc 0, 3 blocking, 2 unknown. So 36 repeat runs, of which at most 5 followed a failure |
| Runs since 11/01 that reported something owed (DUE) | 60 of 60; 50 reported two or more |
| Battery duration, measured 12/10 16:44 ET | 5 seconds, rc 0: CLEAN 8 · DUE 1 · NOT-APPLICABLE 1 · DECLARED 1 |
| The one DUE on 12/10 | ledger nudge: `PATTERNS.tsv` 31 STATUS writes behind, `CHECKS.tsv` 16, `FLEET_MAP.tsv` 2 |
| My commits since 11/01 that touch the run log | 88 of 399 (22%) |
| Reviewed-package delivery path (`--candidate`, `candidate-verify`) | 1,519 B of step 9 (35%); roughly half the runner's lines (758 of 1,467 in functions named for it, a rough count). Scope and review files committed: 10/04, 10/20, 10/21. No session record from 12/01 on names it |

Not measurable from what is kept: which check produced each block or unknown (the log row holds counts by class, no step names; receipts live in a scratch directory and are gone); the wall time of a closeout from Will's word to the push receipt.

## 3. What the battery passed today that was wrong

At 16:44 ET the battery returned rc 0 while `STATUS.md` § BOTTOM LINE: (a) was stamped 11:40 ET and its WORK line named none of the afternoon's work; (b) said "KURA v2 is PROPOSED" and "KURA v2 is applied" in one sentence; (c) ran to 2,342 B in four lines of 372 to 768 B against the charter's "four concise lines". Board rank 1 had described the wrong TERRY defect from the morning until the repair this afternoon. Two packets carried a typed clock. None of these is a thing a form check can see. Each was caught by a reader (me on a re-read, or an outside reader), never by the battery.

## 4. Findings

| # | Finding | Basis |
|---|---|---|
| F1 | The battery is sound and cheap. It runs in 5 seconds, keeps each check's own exit code, never lets "unknown" pass as clean, and has had no unknown in December | § 2 |
| F2 | It checks form. This desk's real closeout errors are content: a summary that contradicts itself, a board row describing the wrong thing. The battery passes them | § 3 |
| F3 | One item is reported as owed on every run. A signal that is always on tells nothing, and the rule says the closeout message must carry every owed item | 60 of 60 runs. Cause: `workbook/LEDGER_GLOB` declares every `*.tsv` of mine a ledger, so registers that rightly change rarely read as behind whenever STATUS moves |
| F4 | The run log cannot say which check ever caught anything, so the ten checks cannot be ranked by what they earn. It costs a fifth of my commits and one row per attempt | § 2; I could not answer "what did the 8 blocks catch" from it |
| F5 | The written step 9 spends its longest passage on a delivery path that has not been used since October, and calls the path used every day a "limited historical heuristic" | § 2 |
| F6 | Most repeat battery runs follow a late edit, not a failure: the battery is run before the writing is finished. The charter already says to finish the writing first | 36 repeat runs, at most 5 after a failure |
| F7 | The BOTTOM LINE is patched through the day when the charter says replace it. That is my practice, not a gap in the rule | § 3 |

## 5. What I would change (thoughts for Will; nothing here is on the queue and nothing is changed)

| # | Change | Whose word it needs | Cost |
|---|---|---|---|
| R1 | At closeout, write the BOTTOM LINE fresh from the day's commits; do not edit it in place. Run the battery once, after the writing | mine; a habit, no rule change | none |
| R2 | Make the always-owed item true or quiet: give the three registers a real "last changed" basis, or stop declaring them ledgers | mine (own file); Will-visible | small |
| R3 | Run log: name the checks that were not clean in the row, and write one row per closeout, not one per attempt | mine (own tool); Will-visible | small; selftest to extend |
| R4 | Move the reviewed-package delivery passage out of the charter into the design document, leaving one line. State the everyday path plainly | Will's: he approved that design on 10/04 after CATO's review | about 1,300 B off a file read at every boot; no capability removed |
| R5 | No closeout helper sub-agent now. If one piece were ever delegated, it is a fresh reader of the BOTTOM LINE against the day's commits (PROME has one, ARGUS). Wait for KURA's three-run report | Will's | none now |

Not done in this review: no second reader on this record; the 16 scripts behind the battery were not re-read; the root session-end procedure was read, not tested; PROME's and other desks' closeouts were not compared.
