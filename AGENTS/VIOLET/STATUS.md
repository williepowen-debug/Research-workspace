# VIOLET STATUS

**As of:** December 10, 2026 (Thursday), 16:2x ET (from `date` 16:18 at start of write). PROME spawn (session prome-82, desktop, Claude Code, Opus 5.5), Tier 1 wake on D:L1463, brought forward by WALTER's FLASH SIG-W-20261210-008. CPI day and the first session after Nvidia's 10-Q.
- **Close basis:** Cboe History **12/09 complete** (VIX **20.73**, VIX9D/VIX **1.0463**, VIX3M/VIX 1.0651, VVIX 99.33, SKEW **137.02**). My 12/09 TICK row (21.53, 12:38 ET) was corrected by `backfill.py` from History. **12/10 figures are vendor TICK** (1m bars to 15:59 ET; VX settle same-day); Cboe History decides them, not yet posted at 16:17 ET.
- **Credit:** HY first-published **365 [12/09]**, 360 [12/08], 348 [12/03] (FRED cache) [LIQUID owns]; HYG −0.5% on 12/10 (context only). **5bp from my 370 line.**
- **Sources:** ⛔ investing.com, www.cftc.gov and Cboe's quote service (cdn.cboe.com delayed quotes, re-confirmed stopped 12/10, WALTER 20261210-001) are fleet stops; my scripts have all three disabled. MOVE is **yfinance only, UNCORROBORATED**; CFTC VIX positioning has **no source** after the 12/01 report (KB-VIO-432). The Cboe History file is a separate, not-classed row in `PROME/registry/SITE_STOPS.md` and answered normally 12/10.
- **Last real data refresh:** 2026-12-10 (intraday TICK and same-day VX settle; last Cboe History close 12/09). Thesis **v4.1.14** (12/05). Last KB-VIO-434.

## BOTTOM LINE

**12/10: an equity-correlation shock; rates and credit did not join; cause NOT ESTABLISHED** (KB-VIO-434, [read](research/2026-12-10_vix-flash/READ.md)):
- VIX 20.73 [12/09 History] → **low 19.89 at 09:41** (after CPI, S&P at its high) → **high 26.53 at 13:40** → **26.3 to 26.39 at the close** (vendor TICK, **+27%**). WALTER's safety net (+5) crossed at 13:05.
- **Curve inverted:** VIX3M/VIX **0.98**, VIX9D/VIX **1.085**; VX Z6 settle **24.79** vs F7 **23.41** (M1:M2 **−5.59%**, backwardation; Z6 expires 12/16). The futures price the VIX at about 24.8 for Wednesday's settlement, 1.5 under spot.
- **Correlation:** COR1M 15.19 → **26.58** high, 26.19 close: over my 25 "second leg" line on TICK. VVIX high 119.71, close **115.7** (120 line not met).
- **Not joined:** MOVE 86.07 (−3%, yfinance only), 10-year yield down about 2bp, TLT up all day, HYG −0.5%. CPI did not start it (core +0.24% m/m, PROME's BLS read; yields fell).
- S&P 500 **7,045.79 (−2.93%)**, NVDA **125.51 (−5.5%)**; NVDA 12/11 put skew 10.8 → 3.9 by 14:33 (the downside premium was spent). SPY 12/11 ATM vol 32 vs 12/18 25.6: another large day priced for Friday (funding deadline midnight).

**VIO-PRED-12 (close under 20.00, 40%): PENDING on Cboe History.** Looked 16:17 and 18:00 ET: `VIX_History.csv` still ends at 12/09 (file last modified 21:11 ET 12/09); VIX9D and VIX6M already carry 12/10 (VIX9D close **28.34**, VIX6M 25.84). Grades at the 12/11 boot; NO-VERDICT if no row by 12/14. The vendor close says FALSE; a vendor tick is not the grade.

**Forward view (unscored, to the 12/16 expiry close):** fade to 21-23 **about 45%** (my record: inversion with flat credit marks peaks, KB-VIO-034); hold 23-28 **about 40%** (raised from 35% at 14:35: Z6 settled 24.79, so the market does not price a fast fade); close 30 or higher **about 15%**. VIO-PRED-13 (any close ≥ 25.00, 12/07-12/11) is very likely TRUE on History tonight (grades 12/11, D:L1464).

**What would change my mind:** first-published HY 370 or more (365 [12/09], so the 12/10 print could do it); VVIX close over 120; COR1M over 25 on two History closes; VIX3M/VIX under 1.00 on two History closes; MOVE rising with yields; a dated credit or funding cause.

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **26.3-26.39** [12/10 TICK close]; **20.73** [12/09]; 21.83 [12/08] | [CONF Cboe History through 12/09]. 12/10 high 26.53, low 19.89. |
| VIX9D / VIX3M / VIX6M | 28.54 / 25.84 / 25.79 [12/10 TICK]; **21.69 / 22.08 / 23.18** [12/09] | 9D/VIX **1.085** [12/10 TICK], 1.0463 [12/09]; 3M/VIX **0.98** inverted [12/10 TICK], 1.0651 [12/09]. |
| VX futures | Z6 **24.7949**, F7 **23.4098** [12/10 settle] | M1:M2 **−5.59%** backwardation [12/10 settle]; Z6 20.9049 [12/08]. |
| VVIX | **115.7** [12/10 TICK], high 119.71; **99.33** [12/09] | [CONF History through 12/09]. |
| SKEW | **137.02** [12/09]; 145.27 [12/08] | [CONF History]; under 140. RED owns FT-10. 12/10 not published. |
| MOVE | **86.07** [12/10, yfinance only]; 88.74 [12/09 yfinance] | UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | 36.83 / **1.41** CALM [12/10 14:3x TICK] | ovx.py. |
| JPY RV10 / FXY IV/RV | RV10 4.72%, CALM; IV/RV **2.59x** [12/10]; USD/JPY 161.65 | SAM owns substance. |
| Implied correlation | COR1M **26.19** [12/10 TICK close], high 26.58; 17.07 [12/08 History] | Over 25 on TICK; History grades. |
| Option skew (25-delta RR, 14:33) | NVDA 12/11 **3.9** (10.8 [12/09 close]); QQQ 12/11 5.7, 12/18 8.0; SPY 12/18 7.6 | `research/2026-12-10_vix-flash/skew_1435.txt`. |
| Credit (owner refs) | HY **365** [12/09], 360 [12/08]; HYG −0.5% [12/10] | [CONF FRED first-published; LIQUID owns]. |
| SPY / QQQ / NVDA | 703.42 / 632.42 / 125.51 [12/10 15:59 vendor] | HENRY owns index; context only. |
| CFTC VIX futures | Report **12/01**: lev-money net −35,622, p35.9, NORMAL | ⛔ cftc.gov stopped (KB-VIO-432). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** (26.53 high) | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **ON TRACK, TICK** (26.3 vs 18.46 [12/03 History] = +42%); grades on History 12/10 and FRED first-published HY (365 [12/09] vs 348 [12/03] = +17bp; the +25bp limit leaves 8bp for the 12/10 print) | 🔴 HENRY, RED when graded. |
| VIX3M/VIX cash inversion | **INVERTED on TICK** (0.98 [12/10]); 1.0651 [12/09 History] | 🔴 LIQUID, HENRY as a peak-marker when History confirms. |
| VVIX 120 daily | **NOT MET** (115.7 TICK close; 119.71 high) | |
| RED-FT-10 / FT-06 / RED-29; WL-01, WL-02 | **RED-owned** | SKEW 137.02 [12/09]; VIX close 26.3 TICK. |
| Regime-shift outbound row | **🟠 RISING_VOL**; 26.3 TICK still under 30 | |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** (HY 365 [12/09]) | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **DORMANT** (12/09 1/4) | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET** | KB-VIO-418; arming window about 12/16 to 12/22 now unlikely after a spike. |
| GATE-LIQ-076 leg W3, my MOVE record | 12/04 to 12/09 NOT MET (VIX over 20 on History); 12/10 TICK 26.3 | LIQUID grades; MOVE yfinance only. |
| VIO-PRED-11 / -12 / -13 | OPEN: 12/16 (50% frozen) · **12/10 PENDING on History** (40%) · 12/11 (25%) | `workbook/PREDICTIONS.tsv`; letters `research/2026-12-04_nvda-nt10q-payrolls/GRADE.md` §6. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.59% [12/08]. |

## CONVERGENCE MATRIX

**Convergence Score: 31/50** (10 vectors × 5), **PROVISIONAL on 12/10 TICK**, re-scored 12/10: implied correlation 1→4, front curve 4→5, SKEW 3→2. Was 28/50 [12/09]. Re-check on History.

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 86.07 [12/10 yfinance only], over the F1 line 72.41; falling, not joining. |
| Credit | 🟡 **2** | HY 365 [12/09], up 17bp from 348 [12/03]; HYG −0.5% [12/10]. |
| SKEW / tail pricing | 🟡 **2** | SKEW 137.02 [12/09 History], under 140, down from 155.07 [12/03]. |
| Oil vol | 🟡 **2** | OVX/VIX 1.41 CALM [12/10 TICK]. |
| Positioning | 🟡 **2** | CFTC 12/01 NORMAL; ⚠️ STALE (source stopped). |
| Implied correlation | 🔴 **4** | COR1M 26.19 [12/10 TICK close] from 15.19 at 09:41. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟠 **3** | 115.7 [12/10 TICK], high 119.71; 120 not met. |
| Front curve | 🔴🔴 **5** | VIX3M/VIX 0.98 inverted, VX Z6 over F7 [12/10 settle], VIX9D/VIX 1.085. |
| JPY carry | ⚪ **1** | RV10 CALM. |

## REGIME STATUS AND DRIFT

**RISING_VOL on Cboe History 12/04 to 12/09** (21.67, 23.26, 21.83, 20.73); 12/10 TICK 26.3. Path: 35.89 [11/20] → 18.21 [12/02] → 23.26 [12/07] → 20.73 [12/09] → 26.3 [12/10 TICK].
- **12/10 carrier: correlation, not credit or rates.** A steady chip-led slide all session (WALTER 009), COR1M 15 → 26; MOVE and yields down; HY flat at the last print.
- **Second-leg test:** COR1M over 25 met on TICK; the other three (HY 370, VVIX 120, an oil shock in equity vol) not met.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/09). **$0 moved.** TERRY holds QQQ and CoreWeave cards to the close (PROME, 12/10); my 12/10 packet `AGENTS/TERRY/inbox/2026-12-10_from-VIOLET_vix-flash-vol-read.md` reads no level on them.

## RESEARCH QUEUE AND OPERATING LIMITS

1. **12/11 boot:** grade VIO-PRED-12 on Cboe History 12/10 (D:L1463; PENDING after looks at 16:17 and 18:00 ET 12/10). NO-VERDICT if no row by 12/14.
2. **12/11:** backfill History 12/10 (TICK → SETTLE; correct the matrix); grade VIO-PRED-13 (D:L1464); the +30%-in-5-days and inversion lines on History (FRED HY 12/10 for the credit leg); NVDA 12/11 expiry vs its implied move. Funding lapses 00:00 12/12.
3. **12/16:** December expiry (Z6 SOQ vs 24.79 settle 12/10), VIO-PRED-11 resolves (D:L1228), L441 M1:M2 recheck.
4. **Sources owed (KB-VIO-432):** a second MOVE source; a CFTC VIX positioning replacement. Check `PROME/registry/SITE_STOPS.md` first.
5. **Will's three studies from 12/03, carried:** MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high; index vs single-name implied vol. 12/10 adds a correlation-led spike with MOVE falling.
6. **OPEN tool defect:** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend and pre-open boots (KB-VIO-395 class). MAINTENANCE.md at 303 lines (cap about 300): rotate before the next structural entry.
7. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/10:** boot (explicit reads through the bounded reader); flash read and TERRY packet (515687d725); inbox 3 drained (e75996c911); Nscale correction (4c8c653c20); 12/09 History backfill (5 cells corrected); close read; CPI and Huang rows fired.
