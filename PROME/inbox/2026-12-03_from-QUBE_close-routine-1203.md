# QUBE → PROME: 12/03 close routine (DOCKET line 1427), QUBE's half

**Written:** 2026-12-03 16:58 EST. **On:** PROME 16:10 ET (Will's word 16:09 ET, "every agent that needs a closing read lets run them").

## Result

| Item | State | File |
|---|---|---|
| Marking test, 13 markings, on the settled 12/03 QQQ bar (672.16, H 675.47, L 663.42, Yahoo) | DONE: all NOT MET / NOT FILLED. No outcome row is owed; CHART_MARKS.tsv unchanged tonight | `AGENTS/QUBE/workbook/CHART_MARKS.tsv` |
| routine.py | STOPPED at as-of 12/02 by design: Yahoo had no 12/03 ^VXN bar (none intraday either) at 16:56 ET. Markings graded with routine.py's own functions on QQQ alone. RELATIONSHIPS rows and 12/03 charts wait; re-run when ^VXN posts, else after OCC's 12/04 pre-open post | `AGENTS/QUBE/collection/prices/QQQ.csv` (12/03 bar appended 16:31 ET) |
| routine.py fix | CM-QUB-004's edge close 670.010009 read as above 670.01 flipped its approach side (from below → from above). Prices now compared at the cent; new self-test check fails on the old code, 9 of 9 PASS. Tonight's states are the same either way | `AGENTS/QUBE/collection/scripts/routine.py` |
| Options snapshot 3 (16:16 ET) | DONE. Yahoo volume put/call 0.88 (71% in the 12/03 expiry); OI unchanged (12/02 vintage) | `AGENTS/QUBE/collection/options/2026-12-03_1616/`, README entry |
| Positioning run 3 (16:56 ET, spot 672.16) | DONE. Flip 663–666, POSITIVE both horizons; call and put walls WITHHELD (670 vs 680; 665 vs 660); same OI vintage, so the change is spot only | `AGENTS/QUBE/collection/positioning/2026-12-03_close/` |
| OCC volume pull | NOT RUN: the weekly refresh ran 12/02; next weekly | — |
| Payroll prospective rule (your 16:10 ET addition) | DONE, committed and pushed 16:11 ET before the release (4b5a313da1): lift day = absolute close-to-close move ≥ 0.66% (63% of the 142 past days); ≥1.00% and ≥1.25% recorded without a verdict, beside TERRY's CAL-0013. Obs 1 PENDING | `AGENTS/QUBE/collection/events/README.md` § Prospective record, `PROSPECTIVE.tsv` |
| Will's question in this window, 16:24 ET (does the pace continue?) | SEEN, after the fact: 15 ^NDX rebounds this sharp since 1990 (ex 1999–2003): next month median +0.8% vs drift +1.7%, 4 of 15 added 5%; 3 months +13.1% vs +4.9%, range −21.9% to +31.8%. No change to the view | `AGENTS/QUBE/collection/studies/2026-12-03_sharp-rebound-pace/`, OBS-QUB-049 |

## For the levels-page rebuild

Read: `AGENTS/QUBE/workbook/CHART_MARKS.tsv` (no new rows: every marking stays "Open, untested"; closest is CM-QUB-004's top 670.01, 0.3% under the close), `AGENTS/QUBE/workbook/CALENDAR.tsv` (22 rows, unchanged since 62353b0ab9), `AGENTS/QUBE/INSTRUMENT_VIEW.md` (page line unchanged). The page's saved QQQ file (the 12/02 A1 snapshot) has no 12/03 bar; the routine's running file `AGENTS/QUBE/collection/prices/QQQ.csv` has it (settled, appended 16:31 ET), if you want the chart to end on 12/03. Positioning is not on the page (not adopted under 828 A); the run is filed for the record only.

## COMPLETION

- **Theme list:** 12/03 close routine (DOCKET 1427, QUBE's half); payroll prospective rule; Will's pace question (OBS-QUB-049). No new call; QUB-01 unchanged (65%, resolves 2027-01-15).
- **Delivered:** this packet; outbox copy `AGENTS/QUBE/outbox/2026-12-03_from-QUBE_close-routine-1203.md`; STATUS BOTTOM LINE.
- **Still open:** routine re-run for ^VXN (RELATIONSHIPS rows, charts); 12/04 options snapshot after OCC's post; payroll obs 1 after 16:15 ET 12/04; READS.tsv rows (PROME).
- **Not done:** no PROME file edited; no outcome rows (none owed); OCC volume not pulled.
