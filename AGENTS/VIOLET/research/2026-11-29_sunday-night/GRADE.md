# 11/27 close on Cboe History: thesis prediction 2' FAILED on close 1; matrix re-scored; weekend ledger rows repaired

**Written:** 2026-11-29 (Sunday), 22:46 ET (from `date`). PROME prome-54 Sunday-night drain (Will 22:37 ET). Claude Code, Opus 5.5, laptop. No pull, no push tonight (brief).

## 1. The 11/27 close on Cboe History

Pulled 22:42 ET 11/29 from `cdn.cboe.com/api/global/us_indices/daily_prices/{X}_History.csv`. The host now answers 307 to `cdn-api.cboe.com` (same path, plain host move, no challenge); followed with `curl -L`. `backfill.py --spot-only` 22:43 ET followed the same redirect.

| Series | 11/24 | 11/25 | 11/26 | **11/27 (half day)** |
|---|---:|---:|---:|---:|
| VIX | 26.36 | 28.29 | 26.80 (orphan, no session) | **23.81** (open 24.89, high 27.52, low 23.81) |
| VIX9D | 26.68 | 29.61 | none | **24.10** |
| VIX3M | 25.47 | 26.29 | none | **23.82** |
| VIX6M | 26.19 | 26.89 | none | **25.02** |
| VVIX | 114.07 | 115.38 | none | **107.84** |
| SKEW | 139.16 | 142.06 | none | **145.90** |
| COR1M | 24.62 | 25.45 | none | **19.96** |
| OVX | 49.39 | 48.04 | none | **45.86** |
| VIX3M/VIX | 0.9662 | 0.9293 | n/a | **1.0004** (flat; not inverted) |
| VIX9D/VIX | 1.0121 | 1.0467 | n/a | **1.0122** |

- `backfill.py --spot-only`: 2,838 cells agreed, 1 blank filled, **5 CORRECTED** (the 11/27 10:00 ET TICK row: VIX 26.97 → 23.81, VIX9D 28.27 → 24.10, VIX3M 25.64 → 23.82, VIX6M 26.16 → 25.02, VVIX 113.63 → 107.84), the 11/27 row stamped **SETTLE**.
- The vendor print the boot read at 22:41 ET (VIX 23.81, VIX3M 23.82, VVIX 107.84) matches History. `fetch.py` shows ^VIX **−11.16%**: that is against the 11/26 holiday bar (26.80); against the last true session (11/25, 28.29) it is **−15.84%**.
- VX M1:M2 adjusted (Z6 to F7) **−0.24%** on the 11/27 settle (boot, thresholds.py), from −2.932% [11/25]: the futures front is almost flat.

## 2. Thesis prediction 2': FAILED on close 1 of 10

Rule (thesis row 2', armed on History 11/27, KB-VIO-411): after VIX3M/VIX under 1.0 on 7 consecutive closes (11/17 to 11/25), VIX sustains above 25 on each of the next 10 closes, 11/27 to 12/10; **the first close at 25.00 or under fails it.**

- Close 1, 11/27: VIX **23.81** on Cboe History, ≤ 25.00. **2' FAILED** (scoring rule "FAILED = prediction fired and outcome did not follow"). Graded by its own written rule; no level, operator, instrument or consequence changed (class C10).
- Closes 2 to 10 no longer grade anything. D:L1293 (12/10 window end) is resolved early; D:L1299's close-1 and close-2 grades are done.
- My unscored view at arming was that 2' fails: about 88% (11/25), about 75% (11/25 evening), about 78% (11/27). The near-match History base (VIX 27 to 29.5, inverted, peak 1.2x higher in the prior 5 sessions) failed by close 2 to 5 in 4 of 4 (2015-08, 2018-02, 2018-12, 2024-08); the live case failed on close 1. This is one case and confirms the base's direction; it is not a calibration of the unscored numbers.
- Sustained inversion of 7 or more closes is again **not** a lasting-vol signal in this case, the same result as KB-VIO-034 (the original row 2 falsified: inversion marks peaks).

## 3. Other lines on the 11/27 close

| Line | State |
|---|---|
| VIX3M/VIX cash inversion | **NOT MET** (1.0004): the 7-close streak 11/17 to 11/25 ended. No broadcast (the row fires on an inversion, not on its end). |
| VIX regime line 30 / 40 | Not re-fired / NOT FIRED. Regime RISING_VOL (23.81, between 20 and 30). |
| VIX +30% in 5 days, credit flat | NOT MET (VIX falling). |
| VVIX 120 | NOT MET, fourth close under (107.84). |
| Regime-shift row | No shift (RISING_VOL since 11/23). |
| Cheap-tail alert | DORMANT 2/4 [11/27]: VVIX 107.84 (p82.5) and VIX 23.81 (p79.3) fail the cheap legs; SKEW 145.90 (p88.8) and the event box (Nvidia 10-Q about 12/04) pass. |
| OVX / OVX:VIX | 45.86 (p77.0) / 1.93 (p49.1) CALM: the first session after the Jazan refinery hit lowered oil vol; equity vol fell faster. KB-VIO-412 counterevidence strengthened. |
| MOVE | 95.30 [11/27] (investing.com, yfinance agrees), from 97.54. BOND owns rates. |

## 4. Credit (LIQUID owns; my FRED pull 22:41 ET)

HY OAS **377bp [11/25]** (new high over 376 [11/20]); 11/26 = 377 is a Thanksgiving carry, not a session; **11/27 UNPOSTED**. CCC 14.17% [11/25], IG 99bp [11/25]. Vol fell 15.8% while HY made a new high: credit remains stickier than vol (KB-VIO-410), the condition my 11/25 study found predicts a slower fade, not a second leg.

## 5. Convergence matrix, re-scored on 11/27 History

Forced by the 11/27 History print (section 1), on the charter's existing scale; sum by `scripts/convergence_score.py`. **36/50 [11/25] → 33/50 [11/27].**

| Vector | 11/25 | 11/27 | Basis |
|---|---:|---:|---|
| Front curve | 5 | **3** | VIX3M/VIX 1.0004 (inversion ended), VIX9D/VIX 1.0122 (front week still dearest), M1:M2 −0.24%. Elevated, no longer firing. |
| Implied correlation | 3 | **2** | COR1M 19.96, under the 11/17 base (20.13) that scored 3. Watch. |
| All other eight | | unchanged | Rates vol 5 (MOVE 95.30), credit 4 (HY 377 new high), SKEW 4 (145.90; 20-session mean 146.78), oil vol 3, positioning 3 (no new CFTC report), equity concentration 5 (HENRY, not re-read), VVIX 3 (107.84, p82.5), JPY 1. |

## 6. Weekend ledger rows (defect found and repaired tonight)

A Sunday boot (22:41 ET) stamped the wall-clock date on two ledgers: `IMPLIED_CORR.tsv` appended a row dated **2026-11-29** holding the 11/27 close (COR1M 19.96 = History 11/27), and `VIX_OPTIONS.tsv` appended six rows dated 2026-11-29 with blank open interest (the options script FAILED in the boot summary). `thresholds.py` skips weekends and orphan holiday bars (KB-VIO-395); `implied_corr.py` and `vix_options.py` do not.
- Repaired: the IMPLIED_CORR row re-dated to 11/27, superseding the 11/27 10:00 ET TICK row (COR1M 23.97), with a note in the row; the six VIX_OPTIONS rows discarded before commit (the 11/27 10:00 ET snapshot stands).
- **Script fix NOT made tonight** (OPEN): both writers need the session guard `thresholds.py` uses. Until then a weekend or holiday boot can write a non-session row. Next weekday VIOLET session.

## 7. Small items (inbox, logging is not scoring)

- **VIX weekly fall, verified on Cboe History:** 35.89 [11/20] → 23.81 [11/27] = **−33.7%**, the **7th largest** week-end-to-week-end fall since 1990 (1,925 weeks; the 11/26 orphan excluded). The video's rank (WALTER 20261130-010) is CONFIRMED; its forward-return figures are S&P and HENRY's.
- NDX futures positioning short-leaning (Goldman chart via Kobeissi, WALTER 20261127-021) sits beside the CFTC VIX lev-money net short (−72,916, p10.9 [11/17]): `combo:VIOLET/positioning`.
- Tail-hedge backtest (WALTER 20261130-007, -008): the variant buying only when VIX is under 20 is the same idea as my cheap-tail alert (buy protection when vol is cheap); with VIX 23.81 it would not buy. `combo:VIOLET/tail-hedge-timing`. TERRY owns the tradeability read.

## 8. Forward view (unscored)

- **What I expect:** VIX holds roughly 20 to 26 into 12/04, with HY sticky near 375 to 380. Why: the curve has flattened to parity (no front stress left to unwind), credit has not faded, and the event box is full (Huang hearings reported for 12/01 to 12/03, schedule unconfirmed; the Nvidia 10-Q about 12/04, 12/09 with a late notice).
- **Meaningful alternative (about 25%):** a second leg from the Nvidia filing or hearings, VIX back over 28 by 12/04, led by VIX9D/VIX back over 1.05.
- **VIO-PRED-11** (VIX close over 35.89 by 12/16, registered 50%, frozen): my view about 15%, was about 20%. Basis: new highs within 20 sessions in 3 of 18 sticky-credit spikes (KB-VIO-410), 13 sessions left (11/30 to 12/16), and the bar is 51% above the 11/27 close.
- **What would change my mind:** a first-published HY cell at 380 or more with VIX back over 25; VIX9D/VIX over 1.05 on a close; VIX6M over 27.
