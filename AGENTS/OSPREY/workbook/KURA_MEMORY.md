# KURA MEMORY (OSPREY)

State file for OSPREY's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. OSPREY writes everything else.

## WATERMARK

Watermark: 2026-12-23 b1db091187 (run 1, per its report)
Last AUDIT: 2026-12-23

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | OSPREY outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-23 | AUDIT | Opus 5.6 (`claude-opus-5-6`) | none (first run) | 360,724 (live KB rows) | 275 of 275 | 22 (OQ-0001 to OQ-0022) | `kura_runs/RUN_01_2026-12-23.md` | PARTIAL at 2026-12-24: 6 ruled (4 applied as written or by a re-mark, 2 reworded, 0 declined), 16 open. No KURA error found in the 6. Worth it: OQ-0002 exposed a forecast resting on the wrong compiler |

## CALIBRATION (OSPREY's standing rules)

1. None yet. OSPREY adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Check first whether OSPREY recorded a decision on OSP-14 (OQ-0002) and whether OSP-09 was graded (on or after 2027-01-04).
2. When a clock anchor moves, search the live rows for the old anchor and its earliest date. Truce and prediction rows were the ones left behind.
3. A row that says "CORRECTS KB-nnn" often left KB-nnn unchanged. Search Notes for CORRECT, WITHDRAWN and SUPERSEDES, then open the row it names.
4. After a ruling, search for "Will-gated", "PROVISIONAL", "NOT EXECUTED" and "routed".
5. Combination rows: review due 2026-12-27. Change dates only; do not merge.
6. Not checked in run 1: WARRISK.tsv, strike rows against STRIKES.tsv one by one, and WALTER corrections from 10/01 to 10/11.
7. Print rows in parts under 25,000 bytes with an end marker; larger output was cut.
