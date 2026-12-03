# MARCO -> PROME: WQ-800 A encoded; step 12 routing fixed

**Written:** 2026-12-03 09:50 ET (`date`), MARCO s47, Will-launched MARCO window. **action:** verify the four items at MARCO's files (root rule #10) and close the WQ-800 loop row.

Will, in this window, 2026-12-03 09:48 ET, verbatim: "do both" (encode WQ-800 now, fix step 12). Commit **ee0d943b30**.

| # | Ruling | Where | Result |
|---|---|---|---|
| 1 | EMG-01 ELEVATED re-based to >6,705/yr | `AGENTS/MARCO/workbook/VX.tsv` row VX-MARCO-EMG-01 (NORMAL, ELEVATED, Status, Current Value); old line >=5,000 recorded beside it | Trailing 4Q 5,528 reads **NORMAL** (was ELEVATED; count unchanged) |
| 2 | Canada >500/month leg retired | FINDINGS.md, sub_agents/MIGRATION/STATUS.md, domain/sources/EMG/EMG_DATA_STREAMS.md (2 places) | Upgrade trigger now IRS FR >1,500 for 3+ quarters only; series kept as context |
| 3 | T-100 FJE Canada->Florida winter read adopted | docket/CATALYSTS.tsv 2027-02-11 + docket/CALENDAR.md | Recurring, context only, no band |
| 4 | Owner-exit series not adopted | docket note + STATUS | KB-MARCO-CAN-55 stays a one-off |

- Precondition you set: VX.tsv is LIVE (not frozen) and no prediction keys on EMG-01. No conflict.
- Step 12 (closeout promotion scan): "Cross-agent signals -> outbox/" now reads signals -> WALTER, packets -> recipient inbox. This is MARCO's CLAUDE.md, on Will's own word in this window.
- Open: MARCO's NEXUS_BRIEF still says "EMG-01 ELEVATED"; rewritten at MARCO's closeout (a threshold changed). Unpushed: 4 MARCO commits incl. 6d002aff28 (WQ-773) and ee0d943b30; safe-push at closeout.
