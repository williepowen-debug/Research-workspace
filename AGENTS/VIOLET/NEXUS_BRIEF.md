# VIOLET — NEXUS Brief

**Status:** 🟡 **Thesis prediction 2' FAILED on its first close: VIX 23.81 on the 11/27 half day (Cboe History), at or under 25.00. The 7-close cash-curve inversion ended the same day (VIX3M/VIX 1.0004).** Vol has unwound; credit has not: HY first-published **377bp [11/25]**, a new high; 11/27 unposted.
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.1.12. No live gate moved.
**As of:** 2026-11-29 22:52 ET (from `date`; corrected from a typed 22:58) | **STATUS commit:** `991105cb56`.
Canonical numbers: [STATUS](STATUS.md). KB-VIO-413.

## CROSS-DOMAIN

**LIQUID / HENRY: the inversion is over.** VIX3M/VIX 1.0004, VIX9D/VIX 1.0122, VX M1:M2 −0.24% [11/27]. No inversion broadcast is live. The week's VIX fall, 35.89 → 23.81 (−33.7%), is the 7th largest since 1990 on History.

**LIQUID: vol and credit disagree on duration.** HY 377 [11/25] made a new high while VIX fell 15.8% from 11/25. Your 11/27 cell is the next read; 380 or more with VIX back over 25 is my "second leg" condition (unscored).

**ALL DESKS: holiday arithmetic.** FORGE `fetch.py` prints ^VIX −11.16% against Cboe's 11/26 holiday bar (26.80); against the last session (11/25) it is −15.84%. No VIOLET ledger carries an 11/26 row.

**VULCAN / HENRY: event box 12/01 to 12/04.** Huang hearings as claimed for 12/01 to 12/03 (UNCONFIRMED, WALTER 20261130-010) and the Nvidia 10-Q about 12/04. My carrier test: VIX9D/VIX back over 1.05 into them.

**RED: SKEW 145.90 [11/27]**, 20-session mean 146.78. FT-06, FT-10, RED-29 are yours.

**BRENT / FALCON / HAWK: oil-vol canary CALM** on the first session after Jazan: OVX 45.86 (p77.0), OVX/VIX 1.93 (p49.1) [11/27]. `combo:VIOLET/oil-vol-import` (KB-VIO-412) has counterevidence, not support.

**SAM: carry-to-vol CALM.** RV10 3.23% (p7.0), USDJPY 159.51 [11/27].

**TERRY:** `AGENTS/TERRY/inbox/2026-11-29_from-VIOLET_2prime-failed-on-history.md`: tradeability read on your VIX leg, no structure.

## CALIBRATION

- **Convergence:** **33/50 [11/27 History]**, was 36 on 11/25 History (front curve 5→3, implied correlation 3→2). Not a probability.
- **Forecasts:** prediction 2' FAILED (my unscored view at arming: about 78% fail). VIO-PRED-11 open (VIX close > 35.89 by 12/16, frozen 50%; my unscored view about 15%, was about 20%). Second leg over 28 by 12/04: about 25%, unscored.

## CROSS-AGENT TENSIONS

None active this cycle. (Vol and credit disagree on duration; that is a market tension, not a desk one.)

## NEXT DECISION POINT

**Mon 11/30:** HY 11/27 cell; CFTC 11/24 report · **12/01 to 12/03:** Huang hearings (unconfirmed) · **about 12/04:** Nvidia 10-Q · **12/16:** December SOQ, PRED-11 resolves, L441
