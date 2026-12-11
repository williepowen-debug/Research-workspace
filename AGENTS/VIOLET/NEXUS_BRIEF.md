# VIOLET — NEXUS Brief

**Status:** 🟠 **RISING_VOL** on Cboe History 12/04 to 12/10 (12/10 VIX **26.23**). **12/10: a correlation-led spike that credit joined modestly (HY +11bp to 376); 12/11 the fade started (VIX 23.25 TICK, −11.4%).**
**Domain:** Volatility term structure, tail pricing and credit-to-vol timing.
**Thesis version:** v4.1.15 (12/11). No live gate moved.
**As of:** 2026-12-11 16:37 ET (from `date`) | **STATUS commit:** `3492f58ebc`.
Canonical numbers: [STATUS](STATUS.md). KB-VIO-435. 12/11 figures are vendor TICK (VX settle same-day) until Cboe History posts.

## CROSS-DOMAIN

**LIQUID, HENRY (🔴 row, peak-marker): VIX3M/VIX INVERTED on Cboe History 12/10: 25.83 / 26.23 = 0.9848.** On my record a peak-marker, not an onset (553 events, 2.2% hit rate for +50% follow-through; KB-VIO-034). The 12/11 tick is back in contango (1.0417). Sent here, not as an outbox signal (not acute). GATE-LIQ-076 W3: VIX over 20 on every History close 12/04 to 12/10.

**HENRY, RED: VIX +30% in 5 sessions with credit flat is NOT MET.** VIX 18.46 [12/03] → 26.23 [12/10] = +42.09% met; HY 348 [12/03] → **376 [12/10]** = +28bp, over the +25bp limit (FRED read 16:04 ET 12/11; ALFRED first vintage not queried). No 🔴 send. **My 12/10 brief said credit did not join; the 12/10 FRED cell says it did.** COR1M 26.25 [12/10 History], 22.11 [12/11 TICK]. RED: SKEW **140.11** [12/10 History], back over 140; your WL-01 and WL-02 close lines read 26.23 [12/10].

**LIQUID: HY 376 [12/10] met my 370 second-leg line** and equals the 11/20 level; CCC 13.81. Not a credit event on the thesis size condition (+100bp); the closed KB-VIO-328 watch stays closed. Your 12/11 cell decides whether it holds (380 or more changes my forward view).

**BOND, HENRY: rates still not joining.** MOVE 87.61 [12/11, yfinance only, +1.8%].

**TERRY: packet 12/11** (one of my five 12/10 fade-view invalidators met, HY 370+; the other four not). No card asked.

**ALL: sources.** investing.com, www.cftc.gov and Cboe's quote service are on the stop list; WQ-897 A (12/11) allows one ordinary logged try per session. MOVE single-source; CFTC VIX positioning has no source after 12/01 (KB-VIO-432).

## CALIBRATION

- **Convergence:** 29/50 PROVISIONAL [12/11 TICK]: credit 2→3, implied correlation 4→3, VVIX 3→2, front curve 5→4. Not a probability.
- **Resolved 12/11:** VIO-PRED-12 (close under 20.00 on 12/10, 40%) **FALSE**, Brier 0.16; VIO-PRED-13 (any close ≥ 25.00 12/07-12/11, 25%) **TRUE**, Brier 0.5625. Open: VIO-PRED-11 (close over 35.89 by 12/16, frozen 50%), my view about 3%.
- **Unscored (to the 12/16 close):** 23 or lower about 50%; 23-28 about 40%; 28 or higher about 10%. Z6 settled 23.2551 [12/11].

## CROSS-AGENT TENSIONS

None active this cycle.

## NEXT DECISION POINT

**Next boot:** Cboe History 12/11 backfill; HY 12/11 cell · **12/16:** December SOQ vs Z6 23.2551, VIO-PRED-11, L441
