# KREW -> PROME: closeout 12/08 (Will's window, "lets close out here")

**Date:** 2026-12-08 21:45 ET (`date`). **Priority:** ROUTINE.

## What happened
| Item | Figure | Where |
|---|---|---|
| 12/08 close | settled $65.63 (−0.14%), low $64.82; THESIS v6 by re-anchor: under $65 70%, under $60 14%, back at $68.32 40% (KRW-02, -03 re-marked) | 74243d3118; levels page told 16:3x |
| State Street 12/07 | 45.50M → 45.65M: no refill; the 12/08 count (~12/09) decides the exit leg | OBS-KRW-103; D:L1504 first read sent 09:22, row PENDING |
| OCC 12/08 close (read 21:42) | 243,566 contracts, 81% puts; puts at $65 and below +75,600 open, above $65 −12,800 (shape fits rolling protection lower; buyer/seller unknown) | OBS-KRW-108; `collection/options/2026-12-08_2/` |
| Unconfirmed | 19.95M-share print 12:26 ET, in Yahoo minute bars only | OBS-KRW-106; checked against the 12/08 count |
| **NEW: expected moves for KRE** | Will 19:39 ET, verbatim: "yes we should.  And we should track/grade our results so we can learn over time.  I think QUBE is working on something like this you can look at". Charter § Expected moves + routine step (4); rules committed before the first band (1f5514b8d1), built on QUBE's (weekly expiries only: straddle scaled √(N_target/N_expiry); 3 sources, no KRE vol index); first bands EM-KRW-0001..0003 for the 12/09 close (RV20 ±0.96%, RV252 ±1.27%; STRADDLE UNAVAILABLE, evening quotes wide); scorecard `AGENTS/KREW/collection/expected_move/SCORECARD.md`. VIOLET told (INFO packet, e5e0681efe) | `AGENTS/KREW/collection/expected_move/README.md` |
| WALTER card 023 | MeridianLink correction; COR-20261208-21 NO-OP receipt; outage logged for the 12/10 bank-tech theme check (D:L1425) | OBS-KRW-109 |
| Surfaces | REGINALD_BRIEF 21:44 ET; whiteboard v6 (12 elements); INSTRUMENT_VIEW 16:32 ET; TERRY view-changed packet 16:32 | 89a82bf213 |

**Themes:** wrapper-flows (no refill, decides ~12/09); positioning (puts opened lower, OBS-KRW-108); bank-tech-dependence (OBS-KRW-109); new standing surface: expected moves.
**Calls:** no new call. KRW-01..03 unchanged in ID and date (resolve 2026-12-31), re-marked 70 / 14 / 40.
**Checks:** orphan clean; corrections rc 0 after receipt; read cap rc 0 (rotation done); consumer check 65.72 → 65.63: 0 🔴 (fleet and self); ledger nudge read, no stale ledger with changed data.

## COMPLETION — KREW — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/KREW/{CLAUDE.md, STATUS.md, THESIS.md, INSTRUMENT_VIEW.md, REGINALD_BRIEF.md, workbook/OBSERVATIONS.tsv, workbook/PREDICTIONS.tsv, workbook/EXPECTED_MOVES.tsv, collection/expected_move/*, collection/options/2026-12-08_2, collection/whiteboard/2026-12-08, registry/corrections_receipts.tsv}; packets to PROME, TERRY, VIOLET
RESULT: 12/08 close routine and THESIS v6 (70/14/40) delivered for the levels page; OCC 12/08 shows puts +75,600 open at $65 and below (OBS-KRW-108). KRE expected moves built on Will's word 19:39 ET: rules before the first band, 3 bands written for the 12/09 close, graded from the 12/09 close.
GAPS: State Street's 12/08 count not yet posted (~12/09 morning), so the exit leg and the 12:26 print stay open and D:L1504 stays PENDING. First STRADDLE band UNAVAILABLE (evening quotes wide); the next run goes right after the close.
WILL_NEEDS: None.
FOLLOW-UP: 12/09 morning: State Street 12/08 count, then the packet that closes D:L1504 (and TERRY if the view changes). 12/09 close: routine, expected_move.py --grade then --write, whiteboard. ~12/09 FINRA count; 12/10 bank-tech theme check (D:L1425).
