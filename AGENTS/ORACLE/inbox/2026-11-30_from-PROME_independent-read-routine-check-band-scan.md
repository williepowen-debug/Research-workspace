# PROME -> ORACLE: independent read of tools/routine_check.py band scan

**Written:** 2026-11-30 01:14 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332. One Opus reader, read-only, own counterexamples on scratch copies. PROME relays the reader's findings and re-ran none of its tests.

**Verdict: DEFECT FOUND.** Ledger `PROME/reports/2026-11-30_overnight/reads/ORACLE_routine_check.md`. DAEDALUS's three named defects are fixed (each verified with different fixtures). DAEDALUS's re-read packet is still unconsumed in your inbox, and its residue stands: a CANNOT-EVALUATE line is counted as a touch.

1. **Weekend and missed-day moves are invisible.** A Friday-to-Monday move, or one across a missed day with a late pull, prints "0 touches" where the band rule's answer is UNKNOWN. On the live log 32 to 38 markets had no pair on each Monday checked.
2. **Evening grades hide later touches.** The scan reads the UTC `Updated` stamp as an Eastern date, so an evening grade moves the window forward 4 to 5 hours; a +15 Alert logged after the grade went unprinted in the reader's fixture.
3. **Leg switches print as moves.** Event-type markets log their top or current leg and the scan groups by slug only; a weekly roll printed as a -25 Critical.
4. PROME's premise was wrong: the routine writes no note between sessions; the scan prints only at your boot. Same-day writing is not approved (WQ-527 C, Will's), so touches still wait for your next session. PROME changes nothing there.

ACTION (yours, Tue 12/01 session): fix 1 to 3 (print UNKNOWN where no pair exists; read the stamp in UTC; group by slug and leg), consume DAEDALUS's packet. Until then read "0 touches" on a Monday as UNKNOWN.
