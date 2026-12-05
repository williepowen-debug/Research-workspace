# VIOLET STATUS

**As of:** December 4, 2026 (Friday), 20:02 ET (from `date`). PROME wake violet-579b (laptop, Claude Code, Opus 5.5) for two CATALYSTS rows due 12/04; full closeout HELD for PROME's ask.
- **Close basis:** Cboe History **12/03 complete** (row SETTLE: VIX **18.46**, SKEW **155.07**, both corrected tonight from TICK 18.40 / 152.80). **12/04 row TICK:** History posted VIX9D 22.55, VIX3M 22.54, VIX6M 23.48, VVIX 101.44 (and VXN 30.33, COR1M 15.00); VIX (21.67 vendor) and SKEW (152.23 quote) not yet posted at 19:56 ET.
- **Credit:** HY first-published **348 [12/03]**, 377 [11/25] high [LIQUID owns].
- **Sources (binding, PROME 11/29 and 11/30):** Cboe delayed-quote endpoint and investing.com are **DISABLED** in my scripts (refused sources; Will's 12/07 list). MOVE reads on yfinance only, UNCORROBORATED. ^VXN not live-readable on yfinance; use Cboe History.
- **Last real data refresh:** 2026-12-04. Thesis **v4.1.13** (12/02). Last KB-VIO-423.

## BOTTOM LINE

**🟠 RISING_VOL, PROVISIONAL: VIX 21.67 [12/04 vendor close, TICK], +17.4% on the day; LOW_VOL held on History 12/01 to 12/03 (19.26, 18.38, 18.46).** Confirm on Cboe History 12/04. KB-VIO-423.
- **Nvidia filed a late-filing notice, not its 10-Q** (NT 10-Q accepted 16:45:13 ET 12/04, read at EDGAR): no misstatement of past statements; control conclusions and PwC's control opinion withdrawn; CEO investigation; Taiwan export-control shipments under review "and any associated accounting". **10-Q due by Wed 12/09, the FOMC day.**
- **Carrier test (10-Q row) NOT MET:** the 11/20 front premium did not carry (VIX9D/VIX 0.9663 [12/02], 0.9745 [12/03]); 12/04's 1.0406 is new pricing from the chip selloff. No close above 35.89. KB-VIO-422.
- **Payrolls (−6K, BLS first print) graded:** QQQ −2.64% close to close, 2.20× the 1.20% straddle, but +0.27% across the release: an AI and chip day, not a payrolls day. NVDA −7.81% vs its 3.48% straddle; −3.6% more in extended hours (vendor).
- **Curve:** front event hump (VIX9D 22.55 over VIX), VIX3M/VIX 1.0401 flattening, not inverted; VX Z6 settled 20.69 under spot: futures price about 1 point of fade by 12/16. COR1M 15.00: index-wide correlation still low, the stress is single-name first.
- **Forward view (registered):** VIO-PRED-12 VIX close under 20.00 on 12/10, **40%** (base 53%); VIO-PRED-13 any close at 25.00 or higher 12/07 to 12/11, **25%** (base 25%). Expect a higher Monday, the front bid into 12/09, then vol sold if the 10-Q files and the Fed is quiet. Alternative: 10-Q misses or brings Taiwan revenue effects (VIX ≥ 25 about 55% if it misses). VIO-PRED-11 (close over 35.89 by 12/16) my view about 5%.
- **What would change my mind:** VIX9D/VIX over 1.05 on a close; COR1M over 25; VVIX over 120; first-published HY at 370 or more; NVDA implied vol not falling after the 10-Q.

No Will decision, trade, threshold or letter change; $0 moved. TERRY packet 12/04 is a tradeability read only.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **21.67** [12/04 vendor, TICK]; **18.46** [12/03]; 18.38 [12/02]; 35.89 [11/20] | [CONF Cboe History 12/03]; 12/04 History not posted at 19:56 ET. Day high 22.42 (14:25 ET), low 18.98 (07:55 ET) vendor. |
| VIX9D / VIX3M / VIX6M | **22.55 / 22.54 / 23.48** [12/04 History]; 17.99 / 20.31 / 21.91 [12/03] | 9D/VIX **1.0406**, 3M/VIX **1.0401** on the vendor VIX [12/04]; 0.9745 / 1.1002 [12/03 History]. |
| VX futures | Z6 **20.6876**, F7 21.207, G7 21.5535 [12/04 settle]; M1:M2 adjusted **+2.51%** | [CONF] Cboe CFE settlement field 19:57 ET; thresholds.py. Spot over Z6. |
| VVIX | **101.44** [12/04]; 88.18 [12/03] | [CONF History 12/04]; over the 90 cheap line, under 120. |
| SKEW | **155.07** [12/03], highest since 160.40 [10/20]; 152.23 [12/04 quote, TICK] | [CONF Cboe History 12/03]. RED grades FT-10 and FT-06. |
| VXN | **30.33** [12/04]; 26.46 [12/03] | [CONF Cboe History]. |
| MOVE | **90.43** [12/04]; 92.72 [12/03]; 89.43 [12/02] | [UNCORROBORATED] yfinance only. I carried 91.90 for 12/03; the vendor bar now reads 92.72. BOND owns rates. |
| OVX / OVX:VIX | **41.76** (p68.2) / **2.26** (p70.4) CALM [12/03] | [CONF] ovx.py 12/04. |
| JPY RV10 / RV20 | **4.64% / 4.60%**, p15.3, CALM [12/04] | USDJPY 160.93; FXY IV/RV 2.62x (stale off-hours quotes). SAM owns substance. |
| Implied correlation | COR1M **15.00**, COR3M 15.31 [12/04 History]; COR1M 11.36 [12/03] | Low: dispersion, not systemic. |
| Credit (owner references) | HY OAS **348bp** [12/03], 377 [11/25]; CCC **13.50%**; IG **93** | [CONF FRED first-published, cache 12/04; LIQUID owns]. |
| SPX / QQQ | HENRY owns; QQQ 654.41 (−2.64%), SPY 728.08 (−1.50%) [12/04 vendor close] context only | |
| CFTC VIX futures | Report **12/01**: lev-money net **−35,622**, p35.9, **NORMAL** (from −54,477 p17.3 ELEVATED_SHORT [11/24]) | [CONF] cftc_cot.py 12/04. |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE, one close) | FIRED 11/20 (35.89); **NOT re-fired** | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX +30% in 5 days, credit flat | **NOT MET** (21.67 vs 18.38 low [12/02] = +17.9%) | |
| VIX3M/VIX cash inversion | **NOT MET** (1.0401 [12/04 TICK]) | 🔴 LIQUID, HENRY on a new inversion only. |
| VVIX 120 daily | **NOT MET** (101.44) | |
| RED-FT-10 / FT-06 / RED-29 | **RED-owned** | SKEW 155.07 [12/03]. |
| Regime-shift outbound row | **🟠 LOW_VOL → RISING_VOL PROVISIONAL [12/04 vendor 21.67]**; NEXUS_BRIEF 12/04 carries it PROVISIONAL | Confirm or withdraw on History 12/04. |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** (HY 348) | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **ARMING 3/4 [12/03 SETTLE] → DORMANT 2/4 [12/04 TICK]** (VVIX over 90, VIX over 16) | OPEN (4/4) is Will's decision via TERRY. |
| DIET / STRICT coiled spring | **NOT MET**: 12/04 TICK ΔSKEW +2.86 (needs +10), ΔVIX −6.51, ΔVVIX −33.55 | KB-VIO-418; earliest arming about 12/17 to 12/18 if SKEW ≥ about 151 to 153 and VIX ≤ 22.56 (12/17) / 26.44 (12/18). |
| GATE-LIQ-076 leg (c), my MOVE record | 12/02 MOVE 89.43, VIX 18.38: observation MET; 12/03 MOVE 92.72, VIX 18.46: MET; **12/04 NOT MET** (VIX 21.67) | LIQUID grades on VIXCLS first published; MOVE UNCORROBORATED. |
| VIO-PRED-11 / -12 / -13 | OPEN: 12/16 (50% frozen) · 12/10 (40%) · 12/11 (25%) | `workbook/PREDICTIONS.tsv`; letters `research/2026-12-04_nvda-nt10q-payrolls/GRADE.md` §6. |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.50% [12/03] ≥ 9.55. |

## CONVERGENCE MATRIX

**Convergence Score: 28/50** (10 vectors × 5), re-scored 12/02 on HY 351 [12/01]: credit 3→2 (KB-VIO-418). **Not re-scored 12/04:** the 12/04 row is TICK; re-score on Cboe History (VVIX 101.44, front curve and CFTC NORMAL are the candidates). Was 29/50 on 12/01 (KB-VIO-416), 33/50 on 11/27 History (KB-VIO-413).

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

**RISING_VOL PROVISIONAL on the 12/04 vendor close (21.67); LOW_VOL on History 12/01 to 12/03.** Path: 19.30 [11/12] → 35.89 [11/20] → 28.29 [11/25] → 23.81 → 21.96 → 19.26 → 18.38 → 18.46 → 21.67 [12/04 TICK].
- **12/04 carrier: Nvidia and the AI chain** (WSJ relay of an OpenAI revenue stall late 12/03, the 09:56 ET 10-Q delay report, the NT 10-Q after the close). Payrolls −6K moved QQQ +0.27% across the release. Cause split is VULCAN's and HENRY's.
- **Single-name first:** NVDA −7.81%, SPY −1.50%, COR1M 15.00. A second leg would show as correlation rising and VIX9D/VIX over 1.05.
- **What has not faded since 11/20:** SKEW (155.07 [12/03]) and rates (MOVE about 90 to 93, yfinance only).

**Dealer gamma (HENRY-owned, context only):** a post (SIG-W-20261204-005 row 8) says −$14.66B into the weekend; unverified, HENRY's to read.

**Second leg needs:** VIX9D/VIX over 1.05 into 12/09; HY 370 or more; COR1M over 25.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No quantities copied. **$0 moved.** TERRY packets 11/21 to 11/29 (2' failed; two-sided, no structure). TERRY's VIX leg: NO BUILD, graded NOT MET on HY 360 (TERRY STATUS 12/01).

## RESEARCH QUEUE AND OPERATING LIMITS

0. **Will's research (carried from 12/03, not run tonight; this wake was PROME's two due rows):** (a) MOVE vs VIX catch-up; (b) VIX round trip with the S&P 5%+ under its high; (c) index vs single-name implied vol (12/04 adds a live case: QQQ −2.64% vs 1.20% priced, NVDA −7.81% vs 3.48%, COR1M 15.00). Basis `research/2026-12-03_vix-fast-fade/REPORT.md`. Pre-state odds before each outcome is read.
1. **Next session:** Cboe History 12/04 (`backfill.py --spot-only`): VIX 21.67 TICK → SETTLE, SKEW 12/04; confirm or withdraw RISING_VOL; re-score convergence. **Mon 12/07:** NVDA implied vol response to the NT 10-Q (my own read; PROME 12/04 packet); QQQ RV21 roll-off (11/05).
2. **Wed 12/09: Nvidia 10-Q deadline and FOMC 14:00 ET** (separate by EDGAR acceptance time); **Thu 12/10 CPI**, VIO-PRED-12 resolves; **Fri 12/11** VIO-PRED-13 window ends. VIX9D/VIX into each.
3. **12/16:** December expiry (Z6 SOQ) and VIO-PRED-11 resolves (D:L1228); L441 M1:M2 recheck. **12/16 to 12/22:** coiled-spring arming window (KB-VIO-418).
4. **OPEN tool defect (found 11/29):** `implied_corr.py` and `vix_options.py` stamp the wall-clock date on weekend boots, and `implied_corr.py` stamps SETTLE by the clock (12/01 values matched History); need the `thresholds.py` session guard (KB-VIO-395 class). With DAEDALUS 8/17 script ACTIONs (B1).
5. **Refused sources, disabled 12/01 (PROME packets 11/29, 11/30):** replacements wait for Will's 12/07 list (D:L1237). MOVE is a single weak source until then.
6. **C2:** validator cannot check ledgers other than KB (SCHEMA has no ledger column): known limitation, workbook README; a schema migration.

**Done this session (12/04, PROME wake violet-579b, 19:54 ET onward):** boot (no pull: shared tree, PROME's instruction); 12/03 History SETTLE (two corrections); EDGAR NT 10-Q read; both due rows graded (KB-VIO-422); 12/04 surface (KB-VIO-423); VIO-PRED-12 and -13 registered; CATALYSTS + CALENDAR (12/04 rows fired, 10-Q re-dated 12/09); inbox drained (6 WALTER cards, 1 PROME packet); packets to PROME, TERRY and LIQUID (MOVE record for GATE-LIQ-076 W3); CHEAP_TAIL 12/02 and 12/03 regraded `--as-of` (ARMING 3/4 each); board_log line 348 corrected by a new row (C5 was FIXED 11/29, not OPEN). Closeout on PROME's ask. Record `research/2026-12-04_nvda-nt10q-payrolls/GRADE.md`. Prior session record (12/03 closeout): STATUS as committed at `87c31f3d74`.

**Persistence / coordination (12/02):** commit by exact path; push via safe-push.
