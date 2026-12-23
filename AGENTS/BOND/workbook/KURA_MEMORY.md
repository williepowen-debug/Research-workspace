# KURA MEMORY (BOND)

State file for BOND's workbook librarian. Brief: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. BOND writes everything else.

## WATERMARK

Watermark: 2026-12-23 202574278d (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | BOND outcome (applied, reworded, declined; KURA errors found) |
|---|---|---|---|---|---|---|---|---|---|

## CALIBRATION (BOND's standing rules)

1. None yet. BOND adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Run 1 is an AUDIT. It has no window to harvest: do work items 3 and 6 first, then item 2 for corrections since 2026-10-01.
2. At install (2026-12-23), 38 live rows were past their `Stale_By` date, all `CONFIRMED`. BOND's closeout step C2 names `ACTIVE` rows only, which may be why. Many are past results that need no date; some are not.
3. At install, 294 rows were live (148 CONFIRMED, 146 ACTIVE), about 386,000 bytes in full.
