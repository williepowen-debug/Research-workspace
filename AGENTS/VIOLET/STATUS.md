# VIOLET STATUS

**As of:** December 1, 2026 (Tuesday), 18:40 ET (from `date`). Closeout (Will 18:36 ET). Claude Code, Opus 5.5, desktop.
- **Close basis:** Cboe History posted **12/01 for VIX9D, VIX3M, VIX6M, VVIX, COR1M, COR3M** (`backfill.py` 18:22 ET: 4 cells of the 12/01 row corrected). **VIX and SKEW 12/01 NOT POSTED** at 18:38 ET: those two cells are the vendor close (yfinance), row basis TICK.
- **Credit:** HY first-published **360 [11/30]**, 368 [11/27] [LIQUID owns; 12/01 posts 12/02].
- **Sources (binding, PROME 11/29 and 11/30):** Cboe delayed-quote endpoint and investing.com are **DISABLED** in my scripts (refused sources; Will's 12/07 list). MOVE reads on yfinance only, UNCORROBORATED.
- **Last real data refresh:** 2026-12-01. Thesis **v4.1.12** (bump owed on the History confirm). Last KB-VIO-416.

## BOTTOM LINE

**🟠 VIX closed 19.26 on 12/01 (vendor close; Cboe's VIX archive row not posted at 18:38 ET): RISING_VOL → LOW_VOL, the first close under 20 since 11/12 (19.30). PROVISIONAL until the archive posts; 0.74 under the line.**
- **Faster-fade marker (my 11/29 test): MET.** VIX 19.26 (vendor), COR1M **14.42** [12/01 History], HY **360** [11/30; 12/01 posts 12/02].
- **Speed:** 35.89 [11/20] to under 20 in 6 sessions ties the fastest on History since 1990 (Aug 2024: 6; Feb 2018: 7; Dec 2018: 10). None of those 3 closed at 25 or more in the next 20 sessions (highest 22.47). n=3.
- **Curve back in contango:** VIX3M/VIX **1.0789**, M1:M2 adjusted **+3.42%** [12/01 settle]. VIX9D/VIX **1.0078**: the event premium into Thursday is small (line 1.05).
- **SKEW 152.58** (vendor), highest close since 11/06, while VIX fell 12.3%: tail cover is being bid as spot vol is sold. RED grades.
- **Cheap-tail 3 of 4, ARMING** on my computation (VVIX 89.93 under 90 by 0.07; SKEW; catalyst in 2 days). Missing leg: VIX 16 or under.
- **Forward view (unscored):** second leg over 28 by 12/04 about **6%** (was 10%); VIO-PRED-11 (close over 35.89 by 12/16, registered 50%, frozen) my view about **4%** (was 7%). Carriers left: Huang Senate testimony Thu 12/03 10:00 ET (CONFIRMED), Nvidia 10-Q about 12/04, 10Y 5.05.
- **What would change my mind:** first-published HY back at 370 or more with VIX over 25; VIX9D/VIX over 1.05 on a close; VIX6M over 27.

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **19.26** [12/01, vendor close]; 21.96 [11/30]; 23.81 [11/27]; 35.89 [11/20] | 12/01 Cboe archive row pending; History through 11/30. |
| VIX9D / VIX3M / VIX6M | **19.41 / 20.78 / 22.34** [12/01]; 22.89 / 22.63 / 23.97 [11/30] | [CONF History 12/01]. 9D/VIX **1.0078**, 3M/VIX **1.0789** (on the vendor VIX). |
| VX futures | M1:M2 adjusted (Z6 to F7) **+3.42%** [12/01 settle]; +0.97% [11/30] | [CONF] thresholds.py 18:36 ET, Cboe settlement, same day as the row. |
| VVIX | **89.93** [12/01]; 100.91 [11/30] | [CONF History]; under the 90 cheap line by 0.07. |
| SKEW | **152.58** [12/01, vendor]; 148.46 [11/30] | Archive pending. Highest close since 11/06. RED grades FT-10 and FT-06. |
| MOVE | **90.55** [12/01]; 94.37 [11/30] | [UNCORROBORATED] yfinance only: investing.com DISABLED (refused source). BOND owns rates. |
| OVX / OVX:VIX | **43.45** (p72.1) / **1.98** (p53.0) CALM [11/30] | [CONF] ovx.py; 12/01 waits on the VIX archive. |
| JPY RV10 / RV20 | **4.79% / 5.27%**, p16.7, CALM [12/01] | USDJPY 160.73. IV leg is off-hours quotes. SAM owns substance. |
| Implied correlation | COR1M **14.42**, COR3M **15.14** [12/01 History]; 18.25 [11/30] | DISPERSED. Constituent-vol estimate 50.7 (direction only). |
| Credit (owner references) | HY OAS **360bp** [11/30], 368 [11/27], 377 [11/25]; CCC **13.71%**; IG **96** [11/30] | [CONF FRED first-published; LIQUID owns]. HYG 76.62 → 76.24 on 12/01 (vendor): watch the 12/01 cell. |
| SPX | HENRY owns; 7,404.20 [12/01 vendor close] context only | |
| CFTC VIX futures | Report **11/24**: lev-money net **−54,477**, p17.3, **ELEVATED_SHORT** | [CONF] cftc_cot.py. Next report Fri 12/04 (12/01 data). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE, one close) | **FIRED 11/20 (35.89)**; not re-fired | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | 11/17 MET stands; NOT MET since | VIX falling. |
| VIX3M/VIX cash inversion | **NOT MET** since 11/27 (1.0004 → 1.0305 → 1.0789) | 🔴 LIQUID, HENRY on a new inversion only. |
| Thesis prediction 2' | **FAILED 11/27** | Resolved (D:L1293). |
| VVIX 120 daily | NOT MET since 11/20 | |
| RED-FT-10 / FT-06 / RED-29 | **RED-owned** | My SKEW read above. |
| Regime-shift outbound row | **🟠 RISING_VOL → LOW_VOL on the 12/01 vendor close (19.26), PROVISIONAL**; sent to all desks in NEXUS_BRIEF 12/01 | Confirm or withdraw on the Cboe VIX archive row (a close under 20.00). |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | Vol led, credit followed. |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **ARMING 3/4 on my computation [12/01]**; script row DORMANT 2/4 [11/30] | Missing VIX 16 or under. OPEN (4/4) is Will's decision via TERRY. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.71% [11/30] ≥ 9.55. |

## CONVERGENCE MATRIX

**Convergence Score: 29/50** (10 vectors × 5), re-scored 12/01 on 12/01 History plus the vendor VIX and SKEW (KB-VIO-416): credit 4→3, implied correlation 2→1, VVIX 3→2, front curve 3→2. Was 33/50 on 11/27 History (KB-VIO-413).

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 90.55 [12/01, UNCORROBORATED], F1 line 72.41 breached by 18. |
| Credit | 🟠 **3** | HY 360 [11/30], 17bp off the 377 high [11/25], under 370. |
| SKEW / tail pricing | 🔴 **4** | SKEW 152.58 [12/01 vendor], up while VIX fell. |
| Oil vol | 🟠 **3** | OVX 43.45 [11/30], p72.1; ratio 1.98 CALM. |
| Positioning | 🟠 **3** | CFTC 11/24 lev-money net −54,477, p17.3 ELEVATED_SHORT. |
| Implied correlation | ⚪ **1** | COR1M 14.42 [12/01 History], dispersed. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟡 **2** | 89.93 [12/01 History], at the cheap line. |
| Front curve | 🟡 **2** | 3M/VIX 1.0789, M1:M2 +3.42%, 9D/VIX 1.0078 [12/01]. |
| JPY carry | ⚪ **1** | RV10 4.79%, p16.7 CALM [12/01]. |

## REGIME STATUS AND DRIFT

**LOW_VOL on the 12/01 vendor close (19.26), PROVISIONAL; RISING_VOL 11/23 to 11/30 on History.** Path: 19.30 [11/12] → 35.89 [11/20] → 26.62 → 26.36 → 28.29 → 23.81 → 21.96 → 19.26.
- Carriers through 11/25: Nvidia governance and accounting, the chip selloff, proposed Section 301 tariffs, core PCE 3.3%. **No single cause established** (WALTER).
- **Vol led, credit followed, and both have now faded:** HY 377 → 360 in three sessions; VIX −46% from its 11/20 close.
- **What has not faded:** SKEW 152.58 and rates (10Y 5.05, BOND KB-BND-618; MOVE 90.55, still 18 over F1).

**Dealer gamma (HENRY-owned, context only):** not refreshed by me since HENRY's 11/21 rebuild.

**Second leg needs:** VIX9D/VIX over 1.05 into the testimony or the 10-Q; HY 380 or more.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No quantities copied. **$0 moved.** TERRY packets 11/21 to 11/29 (2' failed; two-sided, no structure). TERRY's VIX leg: NO BUILD, graded NOT MET on HY 360 (TERRY STATUS 12/01).

## RESEARCH QUEUE AND OPERATING LIMITS

1. **Cboe VIX and SKEW 12/01 archive rows:** confirm or withdraw the LOW_VOL shift (close under 20.00), stamp the VX_DAILY row SETTLE (`backfill.py --spot-only`), run `cheap_tail.py` for the 12/01 grade, then thesis v4.1.13 + CHANGELOG (regime classification change). **12/02 morning:** HY 12/01 cell (fade marker's credit leg).
2. **Thu 12/03 10:00 ET:** Huang Senate Banking testimony (CONFIRMED, VULCAN). **About 12/04:** Nvidia 10-Q (VULCAN owns). Carrier test: VIX9D/VIX over 1.05 on a close.
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck.
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend boots, and `implied_corr.py` stamps SETTLE by the clock (12/01 values matched History); need the `thresholds.py` session guard (KB-VIO-395 class). With DAEDALUS 8/17 script ACTIONs (B1).
5. **Refused sources, disabled 12/01 (PROME packets 11/29, 11/30):** replacements wait for Will's 12/07 list (D:L1237). MOVE is a single weak source until then.
6. **C2:** validator cannot check ledgers other than KB (SCHEMA has no ledger column): known limitation, workbook README; a schema migration.

**Done this session (12/01):** boot checkpoint 14:18 ET (refused sources disabled, vix_options NaN crash fixed, 11/30 backfilled, inbox 3 → 0, corrections receipted); VULCAN Huang 12/03 confirmation applied and acknowledged; closeout 18:40 ET: 12/01 History read, VX_DAILY row superseded, matrix 33 → 29, MAINTENANCE rotated under its cap, both Artifacts refreshed. Prior session record: `research/2026-11-29_sunday-night/GRADE.md`.

**Persistence / coordination (12/01):** commit by exact path; push via safe-push.
