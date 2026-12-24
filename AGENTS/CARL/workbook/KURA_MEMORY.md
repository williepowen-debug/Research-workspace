# KURA MEMORY (CARL)

State file for CARL's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. CARL writes everything else.

## WATERMARK

Watermark: 2026-12-23 65131d926c (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | CARL outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| RUN_01 | 2026-12-24 | AUDIT | Opus 5.6 | all live rows; corrections since 2026-10-01 in part | about 342,950 (live rows) plus STATUS, SCRATCH, TRADE and parts of other files | 324 of 324, whole | 20 (CAQ-0001 to CAQ-0020) | `kura_runs/RUN_01_2026-12-24.md` |  |

## CALIBRATION (CARL's standing rules)

1. None yet. CARL adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Next run is a HARVEST from the watermark CARL sets. Check first which of CAQ-0001 to CAQ-0020 were applied; do not raise a declined one again.
2. Read what these dates settled: 12/28 gasoline (V5), 12/30 Exeter and Santander November filings (V2), 12/31 PHAN and other sub-desk grades and claims, 2027-01-08 payrolls (V16), 01-13 CPI (CRL-10), 01-20 Ally (CRL-35). Look for rows those grades overturn.
3. 34 live rows fall due 12/29 to 12/31; run 01 gave them no disposition. For 487, 488, 501 and 568, start from 708.
4. The commonest fault: a later row says "corrects KB-N", but KB-N was never changed. Search new rows for "correct", "supersede" and "replace", then open the row they name.
5. Not read in run 01: `workbook/VX.tsv`, `thesis/THESIS.md` as a whole, the middle of `thesis/CHANGELOG.md`, and most packets in `inbox/processed/`.
6. Put no date inside an inline tag in proposed text. In an EXPIRE ask, name a newer row only if it answers the same question.
7. Not queued, listed under "Uncertain" in run 01: merging 383 into 392; the parents of 394 and 502; the Synchrony line in 244.
8. The scratchpad is shared with other desks' helpers: work in a private subfolder.
