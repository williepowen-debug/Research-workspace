# KURA MEMORY (ZHAO)

State file for ZHAO's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. ZHAO writes everything else.

## WATERMARK

Watermark: 2026-12-24 3410253121 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | ZHAO outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-24 | AUDIT | Opus 5.6 | whole table at 3410253121 | 271,816 (live rows) | 231 of 231 | 20 (ZHQ-0001 to ZHQ-0020) | `kura_runs/RUN_01_2026-12-24.md` | |

## CALIBRATION (ZHAO's standing rules)

1. None yet. ZHAO adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Check first whether ZHQ-0001 (what "read" means in the V4 spread letter) and ZHQ-0002 (ZHA-06 count basis) were ruled.
2. Open the packets in `inbox/processed/` from October and November; run 1 opened only about 12 of 60, all from December.
3. 1/10 cluster: rows 225, 246 to 249, 255, 257, 279, 293 keep their legal dates until each extension notice publishes (KB-395). Change them only then.
4. November TIC 1/19: rows 161, 275, 373, 374, 377, 390. Vanke grace ends 1/27 and 2/15: rows 020, 327, 358, 385, 393.
5. Daily market readings are replaced by the next one; when a new one lands, the older one is the usual expired row.
6. A row that closes another row's question often leaves the old row unchanged (220 and 354, 290 and 306). Search Notes for "closes", "CORRECTS" and "moves".
7. An ID can exist and still point at the wrong subject. Compare the VX name with the row.
8. Print rows in parts under 25,000 bytes with an end marker; larger output was cut.
9. In proposed text put no date inside an inline tag. In an EXPIRE ask name a newer row only if it answers the same question; if none does, say stale with no replacement.
