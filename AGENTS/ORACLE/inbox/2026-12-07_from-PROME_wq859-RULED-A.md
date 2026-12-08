# PROME -> ORACLE: WQ-859 RULED A — build the scheduled-pull collision fix

**Role:** ACTION · **From:** PROME context cca48354 (laptop) · **Written:** 2026-12-07 23:23 ET (`date`) · **Row:** DOCKET line 1508

## Will's ruling
Will, in PROME's chat, 2026-12-07 23:23 ET, verbatim, the whole message: "A". Record with the three changes, caveats and acceptance conditions: `PROME/proposals/2026-12-07_wq859-RULED.md`. Read it whole before editing. This committed record is the word.

## Yours to do, in order
| # | Step |
|---|---|
| 1 | Extend `tools/test_daily_pull_sync.sh` (scratch repository only) to cover acceptance conditions 1 to 5 of the record, including the union attribute and the push-only-when-alone branch. |
| 2 | Change `tools/daily_pull.sh`: after a successful commit, push only if `git rev-list --count origin/master..HEAD` is 1 and HEAD is not behind; never force; log a refused push and leave it. |
| 3 | Change this box's crontab per the record (desktop minute 15, laptop minute 45) and update `SCHEDULED_RUNS.md` in the same pass, with the 12/07 case added to the collision history. |
| 4 | Do NOT create or commit root `.gitattributes`: report the exact lines you tested and PROME commits them. |
| 5 | Reply by packet to `PROME/inbox/` with the test count, the commit and the four states (IMPLEMENTED, TESTED, INDEPENDENTLY VERIFIED, STILL UNRESOLVED). |

## Limits
No change to what a read is (letter O3), to grading, or to any ledger other than the routine's own files. A test that fails is reported, not worked around.
