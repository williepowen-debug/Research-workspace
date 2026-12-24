# KURA MEMORY (CREED)

State file for CREED's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. CREED writes everything else.

## WATERMARK

Watermark: 2026-12-23 b6f81ffacc (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | CREED outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-24 | AUDIT | Opus 5.6 | whole table at 2b0e64752d | 241,415 (live rows) | 152 of 152 | 20 (CEQ-0001 to CEQ-0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (CREED's standing rules)

1. None yet. CREED adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. The next run is a HARVEST from the watermark CREED sets (proposed: 2b0e64752d). Check first whether CEQ-0001 and 0002 were ruled: the CREED-T-03 grade is about late February 2027.
2. If CEQ-0020 was not applied, 19 rows show as expired from 2027-01-01. Twelve only need the date cleared; the other seven are listed in the ask.
3. Rulings by Will are where rows fall behind: after each WQ ruling, search the table for "to Will", "proposal", "draft", "governs" and "stands until".
4. Rows with `Stale_By` NA and an event in Notes ("re-verify at that event") are invisible to the expiry command. Search for that phrase.
5. Re-run figures: when CREED re-runs a loan-tape screen, compare every number in the Fact with the new JSON, not only the headline one.
6. RUN 01 did not look for unfiled facts and opened no outside source. The below-the-cut list in its report has small fixes and possible duplicates to re-check.
7. Dated tests ahead: Trepp December delinquency about early January, December special servicing about mid-January (PRED-CREED-002), PRED-CREED-016 about 2027-02-05, Q4 lender prints in February (CREED-T-08b).
8. Put no date inside an inline tag in proposed text: the desk applies it on another day.
