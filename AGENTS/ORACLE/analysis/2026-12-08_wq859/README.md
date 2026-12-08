# WQ-859 A build — candidate, test, results (ORACLE, 2026-12-08)

Ruling: Will 2026-12-07 23:23 ET, "A" (`PROME/proposals/2026-12-07_wq859-RULED.md`). **Nothing here is installed.** The live `tools/daily_pull.sh` and `tools/test_daily_pull_sync.sh` are unchanged; this folder holds the candidates for PROME's read.

| File | What |
|---|---|
| `daily_pull.candidate.sh` | Live script plus change 3: after its commit, `push_if_alone` re-fetches and pushes `<own sha>:refs/heads/master` only if on `master`, no rebase/merge in progress, ahead exactly 1, behind 0, and HEAD is its own commit. Never forces. Every other outcome prints one `NO PUSH` / `PUSH REFUSED` line to the cron log and exits 0 (the read is committed; carried by the next closeout as today). |
| `test_daily_pull_sync.candidate.sh` | The 11/09 suite (26 checks) with two checks revised (2b, 8; marked REVISED) plus cases 10 to 19 (24 checks). `NEW_SCRIPT` can be overridden to test a candidate. Kalshi stub runs `$RACE` mid-read to simulate events during a read. |
| `run1.out` | First run: 48 passed, 1 failed (case 17: my fixture wrote byte-identical rows on both boxes, which Git keeps once; fixed by tagging stub rows per box; the collapse is now its own check, 17b). |
| `run2.out`, `run_final.out` | New candidate: **50 passed, 0 failed** (run_final from this folder, 10:19 ET). |
| `run_old.out` | Same suite against the live (old) script: 36 passed, 14 failed (every push check), so the suite discriminates. |

**Acceptance conditions (record):** AC1 MET (cases 16, 17). AC2 MET (16, 17). AC3 MET (10, 11, 12; neighbours 13 non-ff refused, 14 rebase in progress). AC4 MET (15). **AC5 NOT MET AS WRITTEN:** the unmodified 26 checks give 24 passed, 2 failed against the candidate (2b, 8 assert the read commit stays one ahead of `origin/master`; change 3 pushes it). Revised form in the candidate suite; acceptance is PROME's/Will's call.

**Attribute lines tested** (seeded as a root `.gitattributes` in the scratch repo; PROME commits the real one):
```
AGENTS/ORACLE/workbook/ODDS_LOG.tsv merge=union
AGENTS/ORACLE/workbook/KALSHI_ODDS_LOG.tsv merge=union
AGENTS/ORACLE/workbook/DISRUPTION_SUPPLY_SPREAD.tsv merge=union
AGENTS/ORACLE/workbook/ROUTINE_RUNS.tsv merge=union
```

**Behaviours found (not defects of the build; they travel with change 1):**
- A row both sides EDIT differently is kept twice, silently (case 18): union cannot tell an edit from an append.
- A row both sides add byte-identically is kept once (17b).
- A last line with no newline gets the next row glued on and is duplicated (19). All four live logs end in a newline (checked 12/08). `DISRUPTION_SUPPLY_SPREAD.tsv` has mixed endings (58 of 68 lines CRLF); CRLF rows survive union unchanged (16).
- Union puts upstream rows first; after a cross-day collision the last ODDS_LOG row may not be the latest day, and `read_today` keys on the last row.
- Two reads in one slot still leave two row sets at one timestamp (the 12/03 objection: doubled 48h pairs on those slugs) until one is removed by hand.

**Change 2 (cron):** this box is the desktop and already runs minute 15; no change here. The laptop line moves to minute 45 at the next laptop session.
