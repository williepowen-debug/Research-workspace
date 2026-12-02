# VIOLET STATUS

**As of:** December 2, 2026 (Wednesday), 15:49 ET (from `date`). Closeout on Will's word (15:47 ET), before the 16:00 close: the 12/02 close read was SKIPPED and carries to the next session. Claude Code, Opus 5.5, desktop.
- **Close basis:** Cboe History **12/01 complete**: VIX **19.26**, SKEW **152.58** posted, equal to the vendor close; `backfill.py` 12/02 stamped the 12/01 row **SETTLE** (2856 cells agreed, 0 corrected). 12/02 is intraday TICK only.
- **Credit:** HY first-published **351 [12/01]**, 360 [11/30], 377 [11/25] high [LIQUID owns].
- **Sources (binding, PROME 11/29 and 11/30):** Cboe delayed-quote endpoint and investing.com are **DISABLED** in my scripts (refused sources; Will's 12/07 list). MOVE reads on yfinance only, UNCORROBORATED.
- **Last real data refresh:** 2026-12-02. Thesis **v4.1.13** (12/02). Last KB-VIO-418.

## BOTTOM LINE

**🟠 RISING_VOL → LOW_VOL CONFIRMED on Cboe History: VIX 19.26 [12/01], the first History close under 20 since 11/12 (19.30).** KB-VIO-417.
- **Faster-fade marker (my 11/29 test): MET on History and first-published credit.** VIX 19.26, COR1M **14.42**, HY **351** [12/01].
- **Size and speed:** −46.34% in six sessions (35.89 [11/20] → 19.26), rank 2 since 1990 behind 2024-08-13 (−53.02%). Six sessions to under 20 ties the fastest (Aug 2024: 6; Feb 2018: 7; Dec 2018: 10); none of those 3 closed at 25 or more in the next 20 sessions (highest 22.47). n=3.
- **Coiled-spring trigger: NOT MET** (ΔSKEW −0.20 over 20 sessions; SKEW was already high in early November). At 12/01 levels it would arm about **12/17 to 12/18**, SKEW the binding leg; a post-spike arming is the weaker kind (≥ +15% in 67% of fire days vs 95% slow-build). KB-VIO-418, sent to TERRY.
- **Curve back in contango:** VIX3M/VIX **1.0789**, M1:M2 adjusted **+3.42%** [12/01 settle]. VIX9D/VIX **1.0078**: the event premium into Thursday is small (line 1.05).
- **SKEW 152.58** [12/01 History], highest close since 11/06, while VIX fell 12.3%: tail cover is being bid as spot vol is sold. RED grades.
- **Cheap-tail 3 of 4, ARMING [12/01, graded on History]** (VVIX 89.93; SKEW; catalyst in 2 days). Missing leg: VIX 16 or under. Intraday 12/02 VVIX 91.45 is over 90.
- **Forward view (unscored):** second leg over 28 by 12/04 about **6%** (was 10%); VIO-PRED-11 (close over 35.89 by 12/16, registered 50%, frozen) my view about **4%** (was 7%). Carriers left: Huang Senate testimony Thu 12/03 10:00 ET (CONFIRMED), Nvidia 10-Q about 12/04, 10Y 5.05.
- **What would change my mind:** first-published HY back at 370 or more (351 [12/01]) with VIX over 25; VIX9D/VIX over 1.05 on a close; VIX6M over 27.

No Will decision, trade, threshold or letter change; $0 moved. TERRY packet 12/02 is a tradeability read only.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **19.26** [12/01]; 21.96 [11/30]; 23.81 [11/27]; 35.89 [11/20] | [CONF Cboe History 12/01]; 19.28 intraday 12/02 10:01 ET [TICK]. |
| VIX9D / VIX3M / VIX6M | **19.41 / 20.78 / 22.34** [12/01]; 22.89 / 22.63 / 23.97 [11/30] | [CONF History 12/01]. 9D/VIX **1.0078**, 3M/VIX **1.0789** (on the vendor VIX). |
| VX futures | M1:M2 adjusted (Z6 to F7) **+3.42%** [12/01 settle]; +0.97% [11/30] | [CONF] thresholds.py 18:36 ET, Cboe settlement, same day as the row. |
| VVIX | **89.93** [12/01]; 100.91 [11/30] | [CONF History]; under the 90 cheap line by 0.07. |
| SKEW | **152.58** [12/01]; 148.46 [11/30] | [CONF Cboe History 12/01]. Highest close since 11/06. RED grades FT-10 and FT-06. |
| MOVE | **90.55** [12/01]; 94.37 [11/30] | [UNCORROBORATED] yfinance only: investing.com DISABLED (refused source). BOND owns rates. |
| OVX / OVX:VIX | **43.73** (p72.6) / **2.27** (p70.8) CALM [12/01] | [CONF] ovx.py 12/02 10:01 ET. |
| JPY RV10 / RV20 | **5.19% / 5.37%**, p21.0, CALM [12/02] | USDJPY 160.95; FXY IV/RV 2.42x (event premium the realized leg can't see). SAM owns substance. |
| Implied correlation | COR1M **14.42**, COR3M **15.14** [12/01 History]; 18.25 [11/30] | DISPERSED. Constituent-vol estimate 50.7 (direction only). |
| Credit (owner references) | HY OAS **351bp** [12/01], 360 [11/30], 377 [11/25]; CCC **13.53%**; IG **95** [12/01] | [CONF FRED first-published 12/02 15:03 ET; LIQUID owns]. |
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
| Regime-shift outbound row | **🟠 RISING_VOL → LOW_VOL CONFIRMED on History 12/01 (19.26)**; NEXUS_BRIEF 12/02 drops PROVISIONAL | Done. |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | Vol led, credit followed. |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **ARMING 3/4 [12/01, script row on History]** | Missing VIX 16 or under. OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET [12/01]**; earliest arming about 12/17 to 12/18 at 12/01 levels | KB-VIO-418; no gate, a pre-registered pattern. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.53% [12/01] ≥ 9.55. |

## CONVERGENCE MATRIX

**Convergence Score: 28/50** (10 vectors × 5), re-scored 12/02 on HY 351 [12/01]: credit 3→2 (KB-VIO-418). Was 29/50 on 12/01 (KB-VIO-416), 33/50 on 11/27 History (KB-VIO-413).

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 90.55 [12/01, UNCORROBORATED], F1 line 72.41 breached by 18. |
| Credit | 🟡 **2** | HY 351 [12/01], 26bp off the 377 high [11/25], four sessions tighter. |
| SKEW / tail pricing | 🔴 **4** | SKEW 152.58 [12/01 History], up while VIX fell. |
| Oil vol | 🟠 **3** | OVX 43.73 [12/01], p72.6; ratio 2.27 CALM. |
| Positioning | 🟠 **3** | CFTC 11/24 lev-money net −54,477, p17.3 ELEVATED_SHORT. |
| Implied correlation | ⚪ **1** | COR1M 14.42 [12/01 History], dispersed. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟡 **2** | 89.93 [12/01 History], at the cheap line. |
| Front curve | 🟡 **2** | 3M/VIX 1.0789, M1:M2 +3.42%, 9D/VIX 1.0078 [12/01]. |
| JPY carry | ⚪ **1** | RV10 5.19%, p21.0 CALM [12/02]. |

## REGIME STATUS AND DRIFT

**LOW_VOL on History from 12/01 (19.26); RISING_VOL 11/23 to 11/30.** Path: 19.30 [11/12] → 35.89 [11/20] → 26.62 → 26.36 → 28.29 → 23.81 → 21.96 → 19.26.
- Carriers through 11/25: Nvidia governance and accounting, the chip selloff, proposed Section 301 tariffs, core PCE 3.3%. **No single cause established** (WALTER).
- **Vol led, credit followed, and both have now faded:** HY 377 → 351 in four sessions; VIX −46.34% from its 11/20 close.
- **What has not faded:** SKEW 152.58 and rates (10Y 5.05, BOND KB-BND-618; MOVE 90.55, still 18 over F1).

**Dealer gamma (HENRY-owned, context only):** not refreshed by me since HENRY's 11/21 rebuild.

**Second leg needs:** VIX9D/VIX over 1.05 into the testimony or the 10-Q; HY 380 or more.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No quantities copied. **$0 moved.** TERRY packets 11/21 to 11/29 (2' failed; two-sided, no structure). TERRY's VIX leg: NO BUILD, graded NOT MET on HY 360 (TERRY STATUS 12/01).

## RESEARCH QUEUE AND OPERATING LIMITS

1. **DONE 12/02:** LOW_VOL confirmed on History, 12/01 SETTLE, cheap-tail 12/01 graded, thesis v4.1.13, HY 351. **SKIPPED (closeout 15:47 ET, before the close): the 12/02 close read** → next session: Cboe History 12/02 (`backfill.py --spot-only`), VIX under 20?, VIX9D/VIX into the 12/03 10:00 ET testimony.
2. **Thu 12/03 10:00 ET:** Huang Senate Banking testimony (CONFIRMED, VULCAN). **About 12/04:** Nvidia 10-Q (VULCAN owns). Carrier test: VIX9D/VIX over 1.05 on a close.
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck. **12/16 to 12/22:** coiled-spring arming window (SKEW at or over about 151; KB-VIO-418).
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend boots, and `implied_corr.py` stamps SETTLE by the clock (12/01 values matched History); need the `thresholds.py` session guard (KB-VIO-395 class). With DAEDALUS 8/17 script ACTIONs (B1).
5. **Refused sources, disabled 12/01 (PROME packets 11/29, 11/30):** replacements wait for Will's 12/07 list (D:L1237). MOVE is a single weak source until then.
6. **C2:** validator cannot check ledgers other than KB (SCHEMA has no ledger column): known limitation, workbook README; a schema migration.

**Done this session (12/02, boot 10:01 ET to closeout 15:49 ET):** boot (pull refused on other desks' dirty files, fetch 0 behind); 12/01 Cboe History confirmed VIX 19.26 and SKEW 152.58, row SETTLE, cheap-tail 12/01 graded (CANARY_MAP dark ledger cleared); SIG-W-20261202-014 acted (Bilello −46.3% confirmed, rank 2, KB-VIO-417); PROME packet 12/02: `test_wq719_exemption.py` renamed `check_…`, T4/T5 re-keyed, guard verified, no regression; HY 351, convergence 29 → 28; coiled-spring check (KB-VIO-418) and TERRY packet; thesis v4.1.13; MOVE source text corrected in 3 docs and one script label; both Artifacts refreshed (cheat-sheet v21-22, Operating Picture v23). Prior session record: STATUS at `7949f10c92`.

**Persistence / coordination (12/02):** commit by exact path; push via safe-push.
