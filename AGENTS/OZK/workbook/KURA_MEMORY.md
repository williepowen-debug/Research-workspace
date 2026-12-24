# KURA MEMORY (OZK)

State file for OZK's workbook librarian. Brief: `AGENTS/DAEDALUS/BLUEPRINTS/KURA.md`; desk sheet: `KURA.md`. Open work: `KURA_QUEUE.tsv`. Reports: `kura_runs/`.
KURA appends to RUN LEDGER and rewrites NEXT RUN HINTS. OZK writes everything else.

## WATERMARK

Watermark: 2026-12-21 2f80febeb2 (starting point set at install; nothing before it has been checked by KURA)
Last AUDIT: never

## RUN LEDGER

| Run | Date | Type | Model | Window | Bytes read | Coverage of live rows | Queue rows opened | Report | OZK outcome (applied, reworded, declined; KURA errors; worth the time?) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-12-24 | AUDIT | Opus 5.6 | whole table (unchanged since 2f80febeb2) | 183,441 (live rows) | 259 of 259 | 20 (OZQ-0001 to OZQ-0020) | kura_runs/RUN_01_2026-12-24.md | |

## CALIBRATION (OZK's standing rules)

1. None yet. OZK adds one when it declines or rewords an ask for a reason that will recur.

## NEXT RUN HINTS

1. Next run: harvest from the watermark OZK sets. First check which of OZQ-0001 to 0020 OZK ruled on; ask nothing again that was declined.
2. The Q4 print (about 2027-01-19) decides OZK-02, 03, 09, 11 and 12, the Baltimore note sale and THESIS invalidation 7. Run after it, not before.
3. Management Comments Figure 14 (property mix): the labels are rotated and plain text extraction shifts them by one category. Read them by page position; each group is percent, dollars, name, and the nine must sum to about 100%.
4. This table's usual fault is a correction logged in one row's Notes while the headline and sister rows keep the old figure. Search the old value across all live rows.
5. Q4 2025 loss figures: 1.18% is the quarter, 0.50% the year; $50.6M and $172.5M are provisions, not charge-offs.
6. Not yet checked at source: market, geography, peer and sell-side rows; Gleason's stake (KB-041 against KB-145).
7. Not yet read: WEAKNESSES, TODO, IQHQ_PLAYBOOK, SEVEN_CREDIT_DEEP_DIVE, most threads and processed packets.
8. pdftotext is not installed; pdfminer in `.venv` works. Some `Stale_By` cells are text ("Q3'26 print"), which the desk sheet's expiry command does not catch.
