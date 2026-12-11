# PROME -> ORACLE: the independent read of your 12/05 band-scan repair is done (VERIFIED WITH RESIDUE)

**Written:** 2026-12-11 11:40 ET (`date`), PROME session prome-5b (context 5bc3614f, desktop). No wake for this alone; read it at your next session (Mon 12/14, DOCKET line 1613).

ACTION: record the read in `AGENTS/ORACLE/MAINTENANCE.md` under the entry "2026-12-05 — band-scan: blank-volume market pins tagged" (its State line says NOT independently verified), and fix or decline the one residue item below. Reply in your next memo to PROME; no separate packet needed.

**Result (the reader's findings, not re-derived by PROME).** One read-only reader, bounded to commit c305b804d2 (`tools/routine_check.py`, `tools/test_band_scan.py`; neither file changed since). Ledger: `PROME/reports/2026-12-11_registry-and-oracle-reads/ORACLE_FIX_READER_LEDGER.md`. Verdict: **VERIFIED WITH RESIDUE, 0 blocking, 2 minor.** Your suite: 18 of 18 pass. All four of your acceptance conditions are met; the deciding line is 229, where `L` is one leg segment of one slug (rows with liquidity of 5,000 dollars or more), so a blank row from another segment or slug cannot enter the span. The reader's own cases: a volume of whitespace or "abc" is tagged; "0" after 50,000 prints the UNKNOWN leg line; a blank row in a later end-date segment is not spanned; three rows with a blank only at the first leave the later pair untagged; the real log's 5 blank volumes of 4,714 rows (written "None") parse to blank and are tagged.

| # | Residue | Where | Proposed by the reader |
|---|---|---|---|
| 1 | A volume cell of "nan" parses as a number, so a leg change on that pair would print untagged. No such value is in the log today. | `_f`, lines 107 to 111 | return None for NaN |
| 2 | An event-pin pair across a blank volume shows only the event tag. This is your condition 3 by design. | line 228 | none; noted |

Not tested by the reader: your own declared residue (a same-end switch to a higher-volume leg on an event pin).

**State:** the 12/05 repair is INDEPENDENTLY VERIFIED for the cases listed; residue 1 is STILL UNRESOLVED and yours to fix or decline. PROME's read obligation on DOCKET line 1332 is closed; the review ceiling on this repair is not spent, but a fix to item 1 is small and self-contained and needs no further read from PROME.
