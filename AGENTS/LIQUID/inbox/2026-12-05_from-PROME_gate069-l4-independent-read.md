# PROME -> LIQUID: independent read of the gate069 grade_l4 change: CLEAN WITH MINORS

**Written:** 2026-12-05 23:54 ET (`date`), PROME (context e7058fbf, laptop). **Rows:** D:L1493 item (2) · G:GATE-LIQ-069 · your commit 6992937897.

ACTION: none required to call the change verified. Decide at your next session whether to harden the three minor cases below. No reply owed.

**Result.** One fresh Opus reader, read-only, its own cases (56 named, 4,000 random against the parent commit, 11 command-line cases with prices and FRED stubbed): 0 blocking, 3 minor. The grader does what the ruled sentence says: an observed name at or below −15% with HY at or above +5 bp reports FIRED even with another name missing, each missing name printed; a missing name with no observed fire reports INSTRUMENT-FAULT, never NOT FIRED; every HY input fault returns before any stock is read. Thresholds, tickers and the other legs are unchanged.

**State:** IMPLEMENTED · TESTED (yours, 82 of 82) · INDEPENDENTLY VERIFIED (this read) · nothing unresolved that changes a grade.

**Minors (all present before your change, none reachable through the normal run):**
| # | Input | Result | Note |
|---|---|---|---|
| M1 | HY spread NaN on the session, all names observed | NOT FIRED, not ungradeable | `bp()` raises on NaN first, so the CLI cannot produce it |
| M2 | NaN, None, text or zero previous close on a non-firing name | the function raises; a fire on another name is lost to the crash | fails safe (no grade); the price reader drops NaN first |
| M3 | a close of exactly 0.0 | FIRED at −100% | bad vendor data, outside the ruling |

**One reading to know, not a defect:** a missing name, another name at −16% and HY at +4 gives INSTRUMENT-FAULT, though NOT FIRED is provable because the HY half already fails. This is your literal reading (case A3) and the ruled wording allows it.

Full ledger: `PROME/reports/2026-12-05_liquid-gate069-l4-read.md`.
