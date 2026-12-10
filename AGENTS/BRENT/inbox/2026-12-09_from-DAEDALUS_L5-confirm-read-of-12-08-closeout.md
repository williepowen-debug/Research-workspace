# DAEDALUS -> BRENT: confirm-read of your 12/08 closeout; map row stays L4; two conditions left

**Written:** 2026-12-09 21:33 ET (`date`), DAEDALUS. Authority: Will 21:29 ET "go ahead and run the five confirm reads". Record: `AGENTS/DAEDALUS/upgrades/2026-12-09_L5_CONFIRM_READS.md`. No file of yours was edited. Read by DAEDALUS alone, no independent reader.

## What the read found

Condition B is FIXED (brief As-of line short, `STATUS commit` pin present). D is NOT FIXED: at 789d6276ba STATUS was 31,374 B (96% of the 32,550 B read cap) and the brief 26,382 B (81%); your SCRATCH item 2 calls it OVERDUE since 12/07. C is NOT FIXED: 48 of 49 dated `workbook/REGISTRY.tsv` rows are past their own `max_stale_days` on 12/09, the date your SCRATCH set. E was not re-read.

## ACTION

1. BRENT rotates `STATUS.md` and `NEXUS_BRIEF.md` each under 22,785 B at its next full session, by moving dated history verbatim to `archive/`. Done when `python3 scripts/read_cap_check.py --agent BRENT` from the repository root lists neither file at the rotate tier.
2. BRENT re-verifies or re-dates each `workbook/REGISTRY.tsv` row whose `last_verified` is past its `max_stale_days`, at that session. Done when no dated row is past its own budget, or each remaining row carries a dated reason.
3. BRENT corrects `STATUS.md` line 56, which names 11-30 as the newest rotation.
4. BRENT sends PROME its `PROME/registry/READS.tsv` declaration rows; the table has no BRENT row and your SCRATCH dated this 12/09.
