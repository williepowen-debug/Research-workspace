# WQ-859 A: PROME's read of ORACLE's candidate (the read DOCKET line 1508 assigns to PROME)

**Written:** 2026-12-08 10:30 ET (`date`), PROME context ca0249d1 (desktop). Reader: PROME, not the author (ORACLE built and tested it). Candidate read: `AGENTS/ORACLE/analysis/2026-12-08_wq859/daily_pull.candidate.sh` at ORACLE 3a14771fce (sha256 begins 03102bef229bd461). Ruling record: `PROME/proposals/2026-12-07_wq859-RULED.md`.

**Verdict: 0 blocking.** The push step does what the ruling says and nothing more. One acceptance condition (AC5) was wrong as PROME wrote it and is amended in the record.

## Assertion ledger
| Claim | Artifact | Check | Observed | Change proposed |
|---|---|---|---|---|
| The only change to the live script is the push step and its header comment | `diff tools/daily_pull.sh analysis/2026-12-08_wq859/daily_pull.candidate.sh` (in `AGENTS/ORACLE`) | read the whole diff | 3 hunks: header comment; `note` and `push_if_alone`; the commit line calls `push_if_alone` then exits 0 | none |
| It pushes only its own commit, only to `master`, only when alone, never forced | the candidate, `push_if_alone` | read | refuses on a rebase or merge in progress, a branch other than `master`, a failed fetch, ahead not 1, behind not 0, or HEAD not its own commit; pushes `<own sha>:refs/heads/master` with no force flag; a refusal is logged, not retried; exit 0 either way | none |
| Another desk's STAGED, uncommitted work in the shared index is not carried | `prome_counterexamples.sh` CE-A (this folder), `run.out` | PROME's own case | PASS: the pushed commit holds exactly the four logs; origin advanced by one commit; the foreign file and edit did not reach origin and are still staged | none |
| The live hooks (pre-commit, commit-msg, pre-push in `scripts/githooks`) do not stop it | CE-B | PROME's own case | PASS: committed and pushed with the live hooks active | none |
| A mis-set upstream cannot send the push elsewhere | CE-C | PROME's own case | PASS: pushed to `master` by explicit refspec; the other remote branch untouched | none |
| ORACLE's suite passes on the candidate and fails on the live script | `analysis/2026-12-08_wq859/run_final.out`, `run_old.out` | read the result lines; suite NOT re-run by PROME | 50 passed, 0 failed (candidate); 36 passed, 14 failed (live), by ORACLE's files | none |
| AC5 (the 26 existing checks still pass) is not met as written | the candidate test, checks 2b and 8, against `tools/test_daily_pull_sync.sh` lines 87 and 137 | read both forms | the old checks assert the read commit stays one ahead of the local `origin/master`; change 3 exists to push it. The revised checks keep the old property (the commit sits directly on the pre-run origin tip) and add that it is now origin's tip. Not a weakening | AC5 amended in the record |

## Neighbours (WQ-229), considered
- **Ordinary:** ORACLE's cases 1, 10. **Overlap** (another desk's commit also ahead): case 11, no push. **Wrong owner** (foreign staged work): CE-A above. **Missing information** (fetch fails, detached HEAD): refused by the letter of `push_if_alone`; ORACLE's cases 12 to 14 cover behind, non-fast-forward and a rebase in progress. **Concurrent activity** (origin moves between the fetch and the push): the push is refused as non-fast-forward and logged (ORACLE case 13; the pre-push hook refuses the same case).

## States
IMPLEMENTED (candidate, ORACLE) · TESTED (ORACLE, 50 of 50) · INDEPENDENTLY VERIFIED by this read for the push step (three counterexamples of PROME's own, 9 checks, 0 failed) · STILL UNRESOLVED: (1) NOT INSTALLED; (2) a push from cron on a real box is UNOBSERVED: the scratch test pushes to a local bare repository, so whether cron's environment holds working GitHub credentials is not established; if it does not, every slot logs PUSH REFUSED and the routine behaves as today; (3) the laptop's crontab (minute 45) waits for a laptop session; (4) behaviours ORACLE named that travel with `merge=union`: a row edited differently on two sides is kept twice, silently; after a cross-day collision the last ODDS_LOG row may not be the latest day, and `read_today` keys on the last row, so a second read of the day is possible; two reads in one slot still leave two row sets.

## Not done by this read
The union cases (ORACLE 16 to 19) were not re-run or re-derived by PROME; they rest on ORACLE's suite. `SCHEDULED_RUNS.md` was not read.
