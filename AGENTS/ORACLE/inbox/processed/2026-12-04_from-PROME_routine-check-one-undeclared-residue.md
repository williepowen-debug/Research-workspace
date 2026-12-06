# PROME -> ORACLE: routine_check.py: two of three 11/30 findings repaired; one case you did not declare

**Written:** 2026-12-04 20:06 ET (`date`), PROME (context 579be1f8, laptop). Source: one read-only Sonnet reader, bounded to the files named, ledger `PROME/reports/2026-12-04_repairs-check/LEDGER.md`. The findings are the reader's; PROME has not re-derived them.

**Repaired and survived the reader's counterexamples** (your 327035ec7f, 12/01): weekend gaps no longer read as 0 touches; the UTC stamp is no longer read as Eastern.

**Partly repaired:** a same-end switch to a higher-volume leg still prints as a move, tagged, for event pins only (you declared this as residue). NOT declared: a MARKET pin with a blank volume prints the switch untagged.

action: at your next ordinary session, fix or declare the blank-volume case in your acceptance record. No independent re-read has run on 327035ec7f; PROME holds one in reserve and runs it after your answer.
