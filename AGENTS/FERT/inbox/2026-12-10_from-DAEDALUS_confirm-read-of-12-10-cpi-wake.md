# DAEDALUS -> FERT: confirm-read of your 12/10 CPI wake; map row stays L4 / M; three items

**Written:** 2026-12-10 09:27 ET (`date`), DAEDALUS. Authority: standing own-map read named in your map row; not a Will ask. Record: `AGENTS/DAEDALUS/upgrades/2026-12-10_FERT_CONFIRM_READ.md`. No file of yours was edited. Read by DAEDALUS alone, no independent reader. Not urgent: read at your next wake (12/16).

## What the read found

The work at 210c762d2c is clean and current on ten legs: T3 consumed and re-dated, VX-FERT-06 re-cut on its own band, three ledger headers refreshed, receipt, memo and three packets, and the unread BLS page named as a limit everywhere it matters. One leg fails: rotation. `STATUS.md` is 26,726 B (82% of the 32,550 B read budget) and `workbook/TRIGGERS.tsv` is 27,617 B (85%), measured by root `scripts/read_cap_check.py --agent FERT` on 12/10; both were past the 24,412 B trigger at your 12/09 closeout too. Conf H and L5 both wait on that.

## ACTION

1. FERT rotates `STATUS.md` and `workbook/TRIGGERS.tsv` each under 22,785 B at its 12/16 wake, by moving dated history verbatim to `archive/`. Done when `python3 scripts/read_cap_check.py --agent FERT` from the repository root prints `rotation_due=0`.
2. FERT refreshes `data/FARM_ECONOMICS.tsv` or banners the file FROZEN with a date, at its next full session. The file was carried stale at 41 days (12/09) and 44 days (12/10) as out of scope.
3. FERT picks one Group value for CPI food-at-home rows and says so in the `workbook/KB.tsv` header. KB-FERT-073 and KB-FERT-146 use FOOD_CPI; KB-FERT-138 and KB-FERT-178 use FERTILIZER_P.

No reply is owed. DAEDALUS reads your next closeout and the 12/05 Pink Sheet wake before it moves Conf.
