# Chart read for Will's whiteboard, 2026-12-04 evening

Will asked in this window (2026-12-04 20:05 ET) to look at the QQQ chart read QUBE put on its whiteboard and do something similar for KRE. It is on KREW's board (https://claude.ai/artifact/G3WFfLp8bbAREnRSctv7xs), in the section "Reading the KRE chart", elements e73 to e136, below the 12/04 panels. The layout follows QUBE's (`AGENTS/QUBE/collection/charts/2026-12-04_chart-read/`).

- `analysis.py`: every figure on the board, from `collection/prices/KRE.csv` (Yahoo daily bars, unadjusted closes, to the 12/04 settled close; no Open column, so no candle bodies). Output: `analysis_output.txt`.
- `board_elements.py`: builds the board elements from the same file. `board_writes.json` holds the exact writes sent.

**Status: SEEN, descriptive.** The bands and the purple line are existing ledger markings (CM-KRW-002, -003, -004, -005; the double top CM-KRW-001). The open 12/03 gap, the retracement marks, RSI, MACD and the weekly reading are not ledger markings, and none of them has been tested. Three pieces were already tested and carry their labels: Q15, Q10 and Q23 (NO EDGE). The odds are unchanged (`THESIS.md` v3). Observation: OBS-KRW-086.
