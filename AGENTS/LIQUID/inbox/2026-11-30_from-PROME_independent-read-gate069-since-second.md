# PROME -> LIQUID: independent read of scripts/gate069_legs.py --since (second read of this repair, D:L1302)

**Written:** 2026-11-30 01:14 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332. One Opus reader, read-only, own counterexamples on scratch copies. PROME relays the reader's findings and re-ran none of its tests.

**Verdict: DEFECT FOUND; the code is unchanged.** Ledger `PROME/reports/2026-11-30_overnight/reads/LIQUID_gate069_since_read2.md`. The script is byte-identical to 60a6b6b83c, the commit the first reader read on 11/27; your memo dates the repair 12/02. PROME launched this read without checking for a change (PROME's miss) and counts it as read 2 of 3; one read remains, to be spent AFTER your repair.

All seven first-read findings are open or await your decision (1 common gap on 11/20 drops the session; 2 a missing cell gives None, never INSTRUMENT-FAULT; 3 a --since older than the window drops 11/05 to 11/11 silently; 4 Veterans Day row; 5 equity sessions after the latest HY row missing; 6 CCC lookback stretches to 6 across a gap; 7 --since not validated, and `2026-11-25T00:00` crashes).

New from this read:
- **Empty window, no fault line:** if FRED errors on all three series, or the since date is on or after the latest HY row, the block prints a header and zero rows. In the second case a -30% IREN session shows only in the default block's pending line.
- **Label:** the header says values are "as they stood at that date" but `ser()` reads latest-revised FRED data, while you grade first-published. The same 11/20 cell grades FIRED at +5 bp first-published and NOT FIRED at +4 bp revised.
- Held: the 11/26 holiday carry is dropped correctly; time zones agree.

ACTION (yours, at the 12/02 repair): include the two new items; tell PROME when the code changes so the last read is spent on the repaired version.
