# VIOLET STATUS

**As of:** December 9, 2026 (Wednesday), 16:5x ET (from `date` 16:43 at start of write). Desk-launched by Will (desktop, Claude Code, Opus 5.5); PROME packet `inbox/processed/2026-12-09_from-PROME_owed-today-and-this-week.md`. FOMC day and Nvidia 10-Q day.
- **Close basis:** Cboe History **12/08 complete** (VIX **21.83**, VIX9D/VIX **1.0705**, SKEW **145.27**; 12/07 VIX 23.26, 9D/VIX 1.0911). **12/09 figures are vendor TICK** (1m bars to 15:57 ET, options 15:4x-15:56 ET); tonight's History decides them.
- **Cboe revised four VIX closes after posting** (11/27 23.81→23.76, 11/30 21.96→21.85, 12/01 19.26→19.08, 12/02 18.38→18.21; FRED VIXCLS carries the new values). No grade flips here or at LIQUID 076 W3 (KB-VIO-429).
- **Credit:** HY first-published **363 [12/07], 360 [12/08]** (FRED) [LIQUID owns].
- **Sources:** ⛔ **investing.com and www.cftc.gov are fleet stops** (`PROME/registry/SITE_STOPS.md`); permanent stop files in `workbook/`. MOVE is **yfinance only, UNCORROBORATED** from 12/09; CFTC VIX positioning has **no source** after the 12/01 report (KB-VIO-432).
- **Last real data refresh:** 2026-12-09 (intraday TICK; last Cboe History close 12/08). Thesis **v4.1.14** (12/05). Last KB-VIO-432.

## BOTTOM LINE

**Fed 12/09 (+25bp, 98% priced; 2027 median dot 4.625, guidance dropped [HENRY]): index vol bid for 90 minutes, then sold in a late rally** (KB-VIO-431, [read](research/2026-12-09_fomc-10q-day/CATCHUP.md)):
- VIX 21.38 (13:55) → **22.75** (14:30) → **22.80** (15:30, SPY low) → **21.08** (15:57), **−3.4%** vs 21.83 [12/08 History]. VIX9D peak 25.02 → 22.47; VVIX high 108.58 → 100.59. SPY +1.04% in the last 30 minutes. Dealers short gamma (HENRY S&P flip about 7,355; QUBE QQQ flip about 662) amplified both legs.
- **FOMC premium out; 10-Q and CPI premium still in:** VIX9D/VIX about 1.066 at the close (12/08 History 1.0705); NVDA 12/11 straddle **±7.20%** unchanged all day; QQQ 12/11 ±2.42%.
- **MOVE 93.51 [12/08] → 88.88 [12/09, yfinance only]:** rates vol sold on the decision.

**Nvidia 10-Q filed 16:41:29 ET** (EDGAR 0001045810-26-000101; 8-K Item 5.02 at 16:39:34 ET, event date 12/07; content VULCAN's). After hours: low 123.00 (−7.5%), high 135.67 (+2.0%) within minutes; **134.00 (+0.8%) at 16:43** vs 132.96. **Content (WALTER SIG-W-20261209-008, KB-VIO-433; VULCAN owns):** material weaknesses in internal control, FY2026 ICFR conclusion and PwC's ICFR opinion withdrawn from reliance, **no restatement**; revenue $115.8B. **NVDA 134.76 (+1.35%) at 17:31 ET** on 13M shares after hours: the restatement tail did not come. Options re-price at the 12/10 open; CPI 08:30 ET shares the session.

**Skew (25-delta put minus call IV, 12/11):** NVDA 8.3 (12:58) → **10.8** (close); QQQ 8.1 → 7.3 (dip to 4.9 at 14:10). Downside for the 10-Q window got dearer late; QQQ's did not build. First reads; no stored history (QUBE packets).

**Forward view (unscored):** VIO-PRED-12 (close under 20.00 on 12/10) **about 35%** (30% at the close; raised 17:3x ET on the no-restatement 10-Q and +1.35% after hours); VIO-PRED-13 (any close 25.00 or higher 12/07 to 12/11) **about 20%** (was 30%). If the after-hours move holds near flat and CPI prints at the centre, the front premium comes out and VIX 19.5 to 21 by the 12/10 close is the likeliest branch (about 55%); a weak 10-Q read overnight or core CPI 0.4 points to 23 to 25 (about 25%).

**What would change my mind:** COR1M over 25 (17.07 [12/08 History]); VVIX over 120; first-published HY at 370 or more; NVDA's 12/11 move not falling at the open; OVX/VIX toward 2.95 (1.77 [12/08]).

No Will decision, trade, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **21.08** [12/09 TICK 15:57]; **21.83** [12/08]; 23.26 [12/07]; 21.67 [12/04] | [CONF Cboe History through 12/08]. 12/09 high 23.33, low 20.61. |
| VIX9D / VIX3M / VIX6M | 22.47 / 22.31 / — [12/09 TICK]; **23.37 / 22.82 / 23.69** [12/08] | 9D/VIX **1.0705** [12/08], 1.0911 [12/07]: over the 1.05 line on two closes; 3M/VIX 1.0454 [12/08]. |
| VX futures | Z6 **20.9049**, F7 21.3035 [12/08 settle]; Z6 21.50 (14:26 ET quote) | M1:M2 adj +1.907% [12/08 settle, thresholds.py]. |
| VVIX | 100.59 [12/09 TICK]; **100.78** [12/08]; 105.57 [12/07] | [CONF History]; p72.9; 12/09 high 108.58. |
| SKEW | **145.27** [12/08]; 146.93 [12/07]; 152.23 [12/04] | [CONF History]; p87.9, falling from 155.07 [12/03]. |
| MOVE | **88.88** [12/09, yfinance only]; 93.51 [12/08]; 94.25 [12/07] | 12/07-12/08 investing.com and yfinance agree; 12/09 UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | **38.65** (p59.7) / **1.77** (p35.9) CALM [12/08] | ovx.py on History. |
| JPY RV10 / FXY IV/RV | RV10 4.65%, CALM; FXY IV/RV **2.76x** [12/09]; USD/JPY 161.17 | Options price an event the realized leg does not show; SAM owns substance. |
| Implied correlation | COR1M **17.07** [12/08 History], 18.40 [12/07]; 16.99 [12/09 TICK] | Low: dispersion, not systemic. |
| Credit (owner refs) | HY **360** [12/08], 363 [12/07]; CCC 13.59%; IG 95 | [CONF FRED first-published; LIQUID owns]. |
| SPY / QQQ / NVDA | 724.63 / 653.81 / 132.96 [12/09 15:59 vendor] | HENRY owns index; context only. |
| CFTC VIX futures | Report **12/01**: lev-money net −35,622, p35.9, NORMAL | ⛔ cftc.gov stopped; no newer report readable (KB-VIO-432). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **NOT MET** (23.26 [12/07] vs 18.21 [12/02 revised] = +27.7%; HY +12bp over the window) | |
| VIX3M/VIX cash inversion | **NOT MET** (1.0454 [12/08 History]) | 🔴 LIQUID, HENRY on a new inversion only. |
| VVIX 120 daily | **NOT MET** (100.78 [12/08]; 12/09 high 108.58) | |
| RED-FT-10 / FT-06 / RED-29 | **RED-owned** | SKEW 145.27 [12/08]. |
| Regime-shift outbound row | **🟠 RISING_VOL since 12/04 History**; unchanged | |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** (HY 360) | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **DORMANT 2/4** [12/04, 12/07, 12/08 regraded `--as-of`] | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET** | KB-VIO-418; earliest arming about 12/17 to 12/18. |
| GATE-LIQ-076 leg W3, my MOVE record | 12/01, 12/02 MET on revised VIX (19.08, 18.21); 12/04 to 12/08 NOT MET (VIX over 20) | LIQUID grades; MOVE from 12/09 yfinance only. |
| VIO-PRED-11 / -12 / -13 | OPEN: 12/16 (50% frozen) · **12/10** (40%) · 12/11 (25%) | `workbook/PREDICTIONS.tsv`; letters `research/2026-12-04_nvda-nt10q-payrolls/GRADE.md` §6. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.59% [12/08] ≥ 9.55. |

## CONVERGENCE MATRIX

**Convergence Score: 28/50** (10 vectors × 5), re-scored 12/09 on Cboe History 12/08: SKEW 4→3, front curve 3→4, oil vol 3→2. Was 29/50 [12/05].

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 93.51 [12/08], 88.88 [12/09 yfinance only]; F1 line 72.41 breached by 16. |
| Credit | 🟡 **2** | HY 360 [12/08], 17 off the 377 high [11/25]. |
| SKEW / tail pricing | 🟠 **3** | SKEW 145.27 [12/08], p87.9, down from 155.07 [12/03]. |
| Oil vol | 🟡 **2** | OVX/VIX 1.77 p35.9 CALM [12/08]; Gulf attacks (Riyadh, Umm Slal) not transmitting. |
| Positioning | 🟡 **2** | CFTC 12/01 NORMAL; ⚠️ STALE from the next report date (source stopped). |
| Implied correlation | ⚪ **1** | COR1M 17.07 [12/08 History]. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | 🟠 **3** | 100.78 [12/08], p72.9; 108.58 intraday 12/09. |
| Front curve | 🔴 **4** | VIX9D/VIX over 1.05 on two History closes (1.0911 [12/07], 1.0705 [12/08]); event hump into 10-Q and CPI. |
| JPY carry | ⚪ **1** | RV10 CALM; FXY IV/RV 2.76x and USD/JPY 161 noted, not scored. |

## REGIME STATUS AND DRIFT

**RISING_VOL on Cboe History 12/04, 12/07, 12/08** (21.67, 23.26, 21.83); 12/09 TICK 21.08. Path: 35.89 [11/20] → 23.76 [11/27] → 18.21 [12/02] → 21.67 [12/04] → 23.26 [12/07] → 21.83 [12/08].
- **Carrier: scheduled events, not a second leg.** Three events inside nine days (FOMC, 10-Q, CPI) hold VIX9D over VIX; correlation stayed low (COR1M 17-18), credit flat (HY 360).
- **What has faded:** SKEW 155 → 145; MOVE 94 → 89. **What has not:** front premium (9D/VIX 1.07).
- **Second leg needs:** COR1M over 25; HY 370 or more; VVIX over 120; an oil shock carried into equity vol.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror (12/02 intraday captures) and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/09). **$0 moved.** TERRY holds an approved, unfilled QQQ put card (Will 12/08 22:01 ET); nothing asked of VIOLET on it.

## RESEARCH QUEUE AND OPERATING LIMITS

1. **12/10 (next session):** Cboe History 12/09 (VIX close vs the TICK 21.08; 9D/VIX; COR1M; OVX); backfill so the 12/09 row is SETTLE. **NVDA 12/11 and 12/18 straddles and skew at the open** vs ±7.20% and RR 10.8 (10-Q reaction plus CPI 08:30). **Grade VIO-PRED-12 on History 12/10 (D:L1463).** Huang classified hearing same day.
2. **12/11:** grade VIO-PRED-13 (D:L1464). Funding lapses 00:00 12/12 (PPI 12/15 exposed).
3. **12/16:** December expiry (Z6 SOQ), VIO-PRED-11 resolves (D:L1228), L441 M1:M2 recheck. **12/16 to 12/22:** coiled-spring arming window (KB-VIO-418).
4. **Sources owed (KB-VIO-432):** a second MOVE source (CNBC quote page an untried candidate; check `PROME/registry/SITE_STOPS.md` first); a CFTC VIX positioning replacement. Name both in the next PROME memo.
5. **Will's three studies from 12/03, carried:** MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high; index vs single-name implied vol (12/09 adds a same-day skew series for NVDA, QQQ, SPY). Basis `research/2026-12-03_vix-fast-fade/REPORT.md`.
6. **OPEN tool defect:** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend and pre-open boots (KB-VIO-395 class). `cftc_cot.py` encodes a Tuesday-report calendar rule against KB-VIO-243 (now moot while stopped).
7. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/09:** boot (pull, explicit reads under WQ-822 A); 12/07-12/08 History rows; Cboe revision found (KB-VIO-429); inbox 5 drained (KB-VIO-430); COR-20261207-05 APPLIED; pre-FOMC catch-up; QQQ/NVDA skew to QUBE (two packets); FOMC read (KB-VIO-431); MOVE and CFTC stopped for good (KB-VIO-432); cheap-tail regrade; charter line 118 on Will's yes; 10-Q filing time read at EDGAR.
