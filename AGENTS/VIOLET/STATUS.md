# VIOLET STATUS

**As of:** December 3, 2026 (Thursday), 19:56 ET (from `date`). Closeout on Will's word (19:55 ET). Claude Code, Opus 5.5, desktop.
- **Close basis:** Cboe History **12/02 complete** (row SETTLE: VIX 18.38, SKEW 152.80). **12/03 row TICK:** History posted VIX9D 17.99, VIX3M 20.31, VVIX 88.18 (backfill 19:56 ET, 3 cells corrected); VIX (18.40 vendor) and SKEW not yet posted.
- **Credit:** HY first-published **348 [12/02]**, 351 [12/01], 377 [11/25] high [LIQUID owns].
- **Sources (binding, PROME 11/29 and 11/30):** Cboe delayed-quote endpoint and investing.com are **DISABLED** in my scripts (refused sources; Will's 12/07 list). MOVE reads on yfinance only, UNCORROBORATED. ^VXN not live-readable (yfinance empty); use Cboe History.
- **Last real data refresh:** 2026-12-03. Thesis **v4.1.13** (12/02). Last KB-VIO-421.

## BOTTOM LINE

**🟢 LOW_VOL holds: VIX 18.38 [12/02 History], 18.40 [12/03 vendor close].** Third close under 20. KB-VIO-419.
- **Huang testimony (12/03 10:00 ET): volatility was sold through it.** VIX's high 21.87 came at 07:55 ET before the hearing; low 18.06 at 12:50 ET. VIX9D/VIX 0.9663 [12/02] and 0.9755 [12/03 TICK]: the 1.05 carrier line was never approached.
- **QQQ realized vs implied (PROME direction, KB-VIO-420):** RV21 46% is three November days; without them 26.9% vs VXN 26.46 [12/02]; last 5 sessions 24.8%. RV21 stays near 40% through 12/21 by arithmetic, about 26% by 12/23. Options under-priced November (VXN 30.89 [11/02] vs 46% realized), and that is past.
- **Payroll Friday (12/04 08:30 ET): QQQ Dec-4 straddle 1.20% at the 12/03 close vs about 1.33% fair: fair to slightly cheap.** NVDA Dec-4 straddle 3.48% (10-Q and payrolls share it).
- **Fast fade, case studies (Will's question, KB-VIO-421):** −49% from 35.89 in 7 sessions; since 1990 only 5 prior spikes to 35+ fell 40%+ inside 8 sessions, all after 2018. After them: back to the peak in 3 months 0/5; a second VIX rise of 30%+ off the low 3/5, each on a new catalyst. Now differs: SKEW at the 89th 1-year percentile (cases 0–63rd), 10Y 5.07% the highest rates backdrop, VVIX as low as Dec 2018. Screen chosen after seeing the move, n = 5.
- **SKEW 152.80** [12/02 History], highest close since 11/06: tails still bid while spot vol is sold.
- **Cheap-tail 3 of 4, ARMING [12/02]** (VVIX 86.95; SKEW; catalyst). Missing leg: VIX 16 or under.
- **Forward view (unscored):** VIX under 20 on the 12/10 close about 60%; VIX at or over 25 by 12/11 about 10%; VIO-PRED-11 (close over 35.89 by 12/16, frozen 50%) my view about 3%. Coiled spring arms 12/16 to 12/22 about 40% (KB-VIO-418).
- **What would change my mind:** VIX9D/VIX over 1.05 on a close; payroll-day QQQ move over 2% with VIX up; first-published HY at 370 or more; VIX6M over 27.

No Will decision, trade, threshold or letter change; $0 moved. TERRY packets 12/03 (QQQ RV/IV; VIX second-leg odds 45% for a close ≥ 23.89 by 3/3/2027, 10% for ≥ 35.89) are tradeability reads only.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **18.38** [12/02]; 19.26 [12/01]; 21.96 [11/30]; 35.89 [11/20] | [CONF Cboe History 12/02]; 18.40 [12/03 vendor close, TICK]. |
| VIX9D / VIX3M / VIX6M | **17.99 / 20.31 / 21.91** [12/03 History]; 17.76 / 20.25 / 21.88 [12/02] | [CONF History 12/03]. 9D/VIX **0.9663**, 3M/VIX **1.1017** [12/02]; 12/03 0.9777 / 1.1038 on the vendor VIX 18.40. |
| VX futures | M1:M2 adjusted (Z6 to F7) **+4.47%** [12/03 settle]; +5.04% [12/02]; +3.42% [12/01] | [CONF] thresholds.py 18:36 ET, Cboe settlement, same day as the row. |
| VVIX | **88.18** [12/03]; 86.95 [12/02]; 89.93 [12/01] | [CONF History 12/03]; under the 90 cheap line. |
| SKEW | **152.80** [12/02]; 152.58 [12/01] | [CONF Cboe History 12/02]. Highest close since 11/06. RED grades FT-10 and FT-06. 12/03 not yet published. |
| MOVE | **91.90** [12/03]; 90.55 [12/01] | [UNCORROBORATED] yfinance only: investing.com DISABLED (refused source). BOND owns rates. |
| OVX / OVX:VIX | **43.73** (p72.6) / **2.27** (p70.8) CALM [12/01] | [CONF] ovx.py 12/02 10:01 ET. |
| JPY RV10 / RV20 | **5.19% / 5.37%**, p21.0, CALM [12/02] | USDJPY 160.95; FXY IV/RV 2.42x (event premium the realized leg can't see). SAM owns substance. |
| Implied correlation | COR1M **14.42**, COR3M **15.14** [12/01 History]; COR1M about 12.0 [12/03 TICK] | DISPERSED. |
| Credit (owner references) | HY OAS **348bp** [12/02], 351 [12/01], 377 [11/25]; CCC **13.46%**; IG **94** [12/02] | [CONF FRED first-published, read 12/03; LIQUID owns]. |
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

0. **Will's research, next fresh session (tonight, 12/03):** three studies from the fast-fade follow-up, in this order: (a) rates vol vs equity vol: when MOVE is high relative to VIX, does VIX catch up within a month (Jan 2021 pattern; MOVE yfinance only); (b) VIX fully round-tripped while the S&P is still 5%+ under its high: what next; (c) index vs single-name implied vol (QQQ 1.20% vs NVDA 3.48% Friday; COR1M about 12–14): are index hedges cheap. Basis `research/2026-12-03_vix-fast-fade/REPORT.md`. Pre-state odds before each outcome is read.
1. **Next boot:** Cboe History 12/03 (`backfill.py --spot-only`): VIX 18.40 TICK → SETTLE, SKEW 12/03 (VIX9D, VIX3M, VVIX already confirmed at closeout), VXN 12/03. **Fri 12/04:** grade payrolls (QQQ close-to-close vs the 1.20% straddle) and the 10-Q against NVDA 3.48%; CFTC report (12/01 data).
2. **12/09 FOMC, 12/10 CPI** (added to CATALYSTS 12/03; were missing): VIX9D/VIX into each. QQQ RV21 roll-off 12/07 (11/05), 12/22 to 12/23 (11/20, 11/23): KB-VIO-420.
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck. **12/16 to 12/22:** coiled-spring arming window (SKEW at or over about 151; KB-VIO-418).
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend boots, and `implied_corr.py` stamps SETTLE by the clock (12/01 values matched History); need the `thresholds.py` session guard (KB-VIO-395 class). With DAEDALUS 8/17 script ACTIONs (B1).
5. **Refused sources, disabled 12/01 (PROME packets 11/29, 11/30):** replacements wait for Will's 12/07 list (D:L1237). MOVE is a single weak source until then.
6. **C2:** validator cannot check ledgers other than KB (SCHEMA has no ledger column): known limitation, workbook README; a schema migration.

**Done this session (12/03, boot 13:50 ET, PROME-directed work 15:18 to 16:19 ET, Will's questions 17:42 ET, closeout 19:55 ET):** boot (pull up to date; 4 WALTER cards consumed); 12/02 Cboe History SETTLE (VIX 18.38, KB-VIO-419); QQQ realized vs implied study, payroll Friday pricing, Huang testimony read (KB-VIO-420, `research/2026-12-03_qqq-rv-iv/`); 12/03 close TICK row; CATALYSTS + CALENDAR (testimony fired; payrolls, FOMC, CPI added); packets to PROME and TERRY. Will 17:42 to 19:55 ET: VIX fast-fade base rates and five case studies (KB-VIO-421, `research/2026-12-03_vix-fast-fade/`); TERRY packet with VIX second-leg odds; closeout on Will's word. Prior session record (12/02 closeout): STATUS as committed at `3c56303a49` (unchanged by that commit).

**Persistence / coordination (12/02):** commit by exact path; push via safe-push.
