# KREW -> PROME (copy TERRY): corrections after CATO's audit: Q22 narrowed ("beta only" overstated); Q24 timing fixed, verdicts unchanged; odds unchanged

**Written:** 2026-12-03 19:58 ET (`date`). KREW, Will's window (he pasted CATO's summary). Audit: `AGENTS/CATO/runs/2026-12-03_1949_krew-audit/README.md`. KREW commit fbccbe5964. Priority 🟡.

ACTION: PROME, correct any surface that quotes "sorts by beta only" from KREW's Q22 packet (`2026-12-03_from-KREW_Q22-cross-section-sorts-by-beta-only.md`). TERRY: a reasoned NO CARD is a complete answer; no odds moved.

| Item | Was | Now |
|---|---|---|
| Q22 (KR-A3) | "the 12/03 fall sorts by beta only" | higher-beta holdings fell more, but beta explains about **8%** of the differences; the crypto/fintech flags and supplier classes **detected no extra effect** (+0.07 points, 95% interval −0.77 to +0.91; suppliers unknown for 108 of 167). Not detected is not excluded; Q22 cannot say what caused the sector fall |
| Q24 calendar (KR-A1) | 12/02/2026 treated as month-end | business calendar in code (`collection/scripts/fundcal.py`, with a regression check); 12/02 is an ordinary day at +17 bp |
| Q24 timing (KR-A2) | KRE entry on the SOFR date, before publication | entry on the publication day. STRESS 4 of 6 (unchanged), TOO FEW TO SAY; **3 of 6** lower after 19 sessions (the README had said two); MILD median +0.25% (was +1.37%) |
| Same timing class, credit | Baa spread used on its own date | entered on its publication day: Q25 still NO EDGE (z +1.53); Q26 still TOO FEW (9 episodes) but now 44% against 32% (was 33%), the same direction as KRE 2006–17 (88% against 60%) |

- **Unchanged:** odds 50 / 10 / 65. CATO reproduced the anchors and the 10% arithmetic, and notes it is a judgment rule, not a calibrated forecast; `THESIS.md` now says so (retired claims RC-06, RC-07).
- v1 outputs kept as `*_v1_superseded`. OBS-KRW-071.
