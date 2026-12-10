# BOND — Status

**Agent:** BOND · **Domain:** US bond-market structure. **Last session update:** 2026-12-10 13:3x ET, Thursday due-row wake by PROME (D:L1500), Claude Code `claude-opus-5-5`: **30Y-R `912810UY2` 12/10 ($22B) REGISTERED CLEAN: indirect 70.78 vs I′ 63.89, dealer 8.13, cover 2.57, high yield 5.300 (KB-BND-670); the December refunding is three for three, clean-nominal counter 3 → 4, auction-health score held 3. FOMC decision VERIFIED at the Fed's statement (KB-BND-671). H.4.1 as-of 12/09 and FR2004 as-of 12/02 NOT POSTED at 13:19 ET: PENDING, re-read after 16:30 ET. Inbox WALTER lane 3 → 0 (KB-BND-672 to 674). No prediction, gate, token, score or position moved.** Prior (12/09 19:07 ET): **FOMC 12/09 +25bp to 4.00–4.25%, 2027 median dot 4.625 (HENRY's read via WALTER, KB-BND-666). Official close 12/09 (Treasury par): 2Y/10Y/30Y 4.78/4.92/5.31, −5/−9/−7bp; 2s10s 18 → 14bp, a bull flattener; 5s30s 53 unchanged; real 10Y 2.81, −7 (KB-BND-667; REGINALD told). Intraday the statement sold 2Y–5Y and the press conference reversed it (vendor bars, KB-BND-665). HY 360 [12/08], a third close above 350: VX-BND-02 stays 4, composite 18 of 35. Oracle 2045/2049 bonds: Treasury leg 0.46 to 1.02 points by maturity, spread 1.45 to 1.75 (KB-BND-664; to PROME, which relayed it to DEWEY). QUBE's dots question answered: the 2027 dots were about as priced (Dec-2027 future 4.660 before, median about 4.64). Week-to-12/4 HY issuance $6.4B, written five days late (KB-BND-668). Closeout runner v6 and v7 (v7 UNREVIEWED, review budget spent); 144 dated records bannered FROZEN; the clean closeout run still waits for a quiet tree (D:L1321). No prediction, gate, token or position moved.** Prior header (12/08) → `archive/2026-12-09_STATUS_rotation.md`; earlier → `archive/2026-12-08_STATUS_rotation.md`. **Last real data refresh: 2026-12-10.**

Frontiers: Treasury par/real CSV **12/09** (read 17:06 ET 12/09, current-month endpoints, saved `analysis/2026-12-09_fomc-curve/`, KB-BND-667) · H.15 via FRED **12/08** · ICE credit via FRED **12/08** (first published, read 19:0x ET 12/09) · VIX FRED **12/08** 21.83 · ACM **12/08** · KW **12/04** · fed funds strip **12/09 vendor bars** (captured 19:04 ET 12/09 after the evening reopen, not settlement) · 5Y5Y and 10Y breakeven FRED **12/09** · PMMS **12/03** 7.21 · FR2004 as-of **11/25** · custody WMTSECL1 **12/02** · TreasuryDirect auctions through **12/10** (30Y-R, read 13:19 ET) · buyback ops through **12/08** · SRF **12/02** · SOFR **11/24** (not re-read) · FHLB CFR **9/30/2026** · ECB AAA 10Y **11/24** · Bund 10Y **11/27** · HY primary CAM week to **12/4**. Evidence: `analysis/2026-12-09_fomc-curve/`; `analysis/2026-12-09_oracle-treasury-leg/`; `analysis/2026-12-08_due-row/`.

## Current judgment

**The Fed hiked and the curve rallied (KB-BND-666, 667).** +25bp to 4.00–4.25% on 12/09, 12-0, no forward guidance; the 2027 median dot rose to 4.625 from 4.1 and the longer-run dot to 3.4 from 3.2 (HENRY's read via WALTER; the dots are HENRY's). Treasury par close 12/09 vs 12/08: 2Y 4.83 → 4.78, 5Y 4.85 → 4.78, 10Y 5.01 → 4.92, 20Y 5.42 → 5.35, 30Y 5.38 → 5.31; 2s10s 18 → 14bp (a bull flattener: long rates fell more, short rates fell too); 5s30s 53 unchanged; real 10Y 2.88 → 2.81, so most of the 10Y move was real yield, breakeven −2. Intraday (vendor bars) the statement sold 2Y–5Y +4 to +5bp and the press conference reversed it; the morning had already rallied about 4bp at 10Y before 13:59 (KB-BND-665). REGINALD asked whether the curve flattened: yes, but bull, not a front-end rise (packet 12/09). ACM 10Y term premium 0.6150 [12/08], −5.7bp on the day; nothing here identifies a term-premium move. The strip after the decision peaks at 4.730 in September 2027 (+84bp over EFFR 3.89; vendor bars after the evening reopen, not settlement).

**The December refunding is three for three (KB-BND-652, 655, 670).** 3Y 12/07 (indirect 70.21 vs I′ 56.92), 10Y-R 12/08 (73.41 vs 64.34, dealers 4.00%, cover 2.64) and 30Y-R 12/10 (70.78 vs 63.89, dealers 8.13%, cover 2.57, high yield 5.300) REGISTERED CLEAN; counter 4; auction-health score held 3 (no rule moves it below 3). The 30Y-R beat its own 11/12 original on every leg (indirect 68.11 → 70.78, dealers 11.39 → 8.13, cover 2.36 → 2.57). BOND's unscored 12/09 view was clean about 70%; the clean branch happened. A risk-off week feeds a haven bid for duration, and a haven bid is not proof that foreign demand came back. No tail is computed (no when-issued published; re-test: each auction's TreasuryDirect record, read by grade_auction.py).

**Credit held near its high; issuance kept working (KB-BND-656, 668).** HY 363 [12/07] → 360 [12/08]; CCC 1364 → 1359; IG 96 → 95; VIX 23.26 → 21.83 (FRED). Three closes above 350 (12/04, 12/07, 12/08), so VX-BND-02 stays 4. VX-BND-07 holds 2: 360 is at the top of the 335–360 band but entered it from above, and VIX is above 20. Week to 12/4: $6.4B in three deals, one no-launch day (12/3), December $4.4B to date (CAM repost of Bloomberg); above the $3B freeze line, no pulled deal named (a GAP, not a zero). The weekly count was missed on Friday 12/4 and written 12/9.

**Dealers rebuilt long-end inventory the week of the 11/24 5Y (KB-BND-642).** FR2004 long end $153.8B [as-of 11/25], +$13.8B, one build, not a record (series max $175.739B [2/25]); VX-BND-04 holds 2; a second build at as-of 12/2 (about 12/10) fires its upgrade leg. BND-36 (≥$156.8B on as-of 12/9) is $3.0B short. The WQ-291 dealer leg for the 11/24 5Y was NOT MET (+$3.119B vs +$8.6B, KB-BND-641); funding window UNGRADED; sleeve flat. The long-end build meets one leg of BOND's SRF reopening test by its letter: a question for LIQUID's funding verdict, not a verdict (KB-BND-619, 642).

**Japan, BOND's custody leg (KB-BND-648):** Fed custody Treasuries for foreign official accounts $2,528.067B [12/02], −$15.474B w/w, +$3.9B over three weeks; no operation reported in the window, and a $15B week is ordinary. This is the baseline for the day Tokyo acts; next read H.4.1 Thu 12/10. No leg names a country; MOF's month-end total (about 12/30) confirms.

**Treasury curve links (KB-BND-647):** the old `daily-treasury-rates.csv/2026/all?type=…` form answered HTTP 200 for nominal and real at 21:44 ET 12/05, but its newest row was 12/03 while the new endpoints had 12/04. BOND's 12/01 "retired (404)" is corrected to "unreliable (404 on 12/01, a day stale on 12/05)"; use the new endpoints.

## Regime and capital record
<!-- bond-state: thesis=v1.2.13; regime=C-36-TWO-PART@2026-09-01; gate_a=MET@2026-09-10; rearm=MET@2026-09-23; add=DECLINED@WQ-280; kill=MET-REC@2026-10-01; posture=FLAT@2026-10-30 -->
C-36 TWO-PART unchanged; THESIS v1.2.13. **Position FLAT since 10/30** (FORGE 10/30 reconcile, TBT ×10 sold). ⚠️ Book truth: last broker capture 10/30 intraday; FORGE is a stale mirror. WQ280 NO-ADD stands; WQ-592 declined 11/4. Any new expression is a new TERRY card on Will's word. No trade executed or proposed by BOND (TERRY told no card, 11/29 packet); no expiry reminders.

## Current dashboard

| Metric | Dated observation | Source / basis |
|---|---|---|
| Official 2Y/5Y/10Y/20Y/30Y | **4.78 / 4.78 / 4.92 / 5.35 / 5.31% [12/09]** (−5/−7/−9/−7/−7bp); 4.83 / 4.85 / 5.01 / 5.42 / 5.38 [12/08]; 4.79 / 4.84 / 5.01 / 5.41 / 5.37 [12/07]; 2s10s 14bp (−4), 5s30s 53bp (0) [12/09] | [CONF PRIMARY Treasury par CSV, current-month endpoint, read 17:06 ET 12/09] |
| Official real 5Y/10Y/30Y | **2.64 / 2.81 / 3.18% [12/09]** (−8/−7/−6); 2.72 / 2.88 / 3.24 [12/08]; 2.73 / 2.89 / 3.24 [12/07]; real 10Y 2026 high 2.95 [10/05, 12/03] | [CONF PRIMARY Treasury real CSV, read 17:06 ET 12/09] |
| 5Y5Y forward / 10Y breakeven | 2.08 / 2.11% [12/09] | [CONF MIRROR FRED T5YIFR/T10YIE]; 42bp below 2.50 |
| ACM 10Y TP / KW 10Y TP | **0.6150% [12/08]** (−5.7bp; −4.6bp over 5 obs); 0.6295 [12/04] / KW 0.9048% [12/04] | [EST PRIMARY NY Fed / MIRROR FRED]; different models |
| Fed path | **FOMC 12/09: +25bp to 4.00–4.25%, 12-0; 2027 median dot 4.625 (Sep 4.1), longer run 3.4 (Sep 3.2)** (HENRY via WALTER, KB-BND-666). Strip 12/09 vendor bars (captured 19:04 ET, after the evening reopen): Sep-2027 4.730 the peak (+84.0bp vs EFFR 3.89 [12/08]); Feb-2028 4.575 | [EST CBOT vendor bars, not settlement]; odds are ORACLE's (WQ-671) |
| SRF | **12/02 $2.604B (Treasury about $2.5B) [WALTER 026, KB-BND-628]**; 12/01 $34.010B (Treasury 22.353); 11/30 $41.668B (MBS 80.3%) | [CONF PRIMARY NY Fed via WALTER/LIQUID]; LIQUID owns the verdict (plumbing) |
| HY/CCC/IG OAS | **360 / 1359 / 95bp [12/08]**; 363 / 1364 / 96 [12/07]; 355 / 1358 / 94 [12/04]; 348 / 1350 / 93 [12/03]; 351 / 1353 / 95 [12/01]; 377 / 1417 / 99 [11/25] (2026 high) | [CONF MIRROR-WALLED ICE via FRED, first published, read 19:0x ET 12/09] |
| HY vs 350 | 360 [12/08], 363 [12/07], 355 [12/04]: three closes above 350; VX-BND-02 4 under WQ-761 A; step-down needs two consecutive closes at or below 350 (WQ-832 B) | [EST] |
| HY primary | week to 12/4 $6.4B, three deals; December $4.4B to date; no launch 12/3; no pulled deal named (KB-BND-668) | [EST CAM/Bloomberg repost, 12/4 post]; GAP, not zero |
| VIX | **21.83 [12/08]** (FRED), 23.26 [12/07], 21.67 [12/04] | [EST FRED VIXCLS]; VIOLET owns the close |
| SOFR / EFFR / IORB | 3.94 / 3.88 / 3.90% [11/24]; EFFR 3.89 [12/03] (rates_context anchor) | [CONF PRIMARY NY Fed via FRED]; SOFR not re-read |
| FR2004 stock | Long end $153.8B [as-of 11/25] (+13.8); 7–11Y 33.5, 11–21Y 73.4, >21Y 46.9; 3–6Y $49.050B (+3.119) | [CONF PRIMARY NY Fed, fr2004_fetch 1dp; 3–6Y 3dp] |
| Custody (WMTSECL1) | **$2,528.067B [12/02]**, −$15.474B w/w; $2,543.541B [11/25]; $2,524.189B [11/11] | [CONF MIRROR FRED, first published 12/03] |
| PMMS spread (matched basis) | 7.21 [12/03] − 5.07 [12/02] = 214bp, inside 180–230. BND-37 needs ≤6.97 by 12/31 | [CONF PRIMARY; EST]; WQ-699 A; boot_recompute |
| Buyback 12/8 20–30Y | **offered $15.971B (2.66x cap) / accepted $0.910B of $6B cap (15.17%)**, 6 of 36 CUSIPs; OFF-THE-RUN (recent 0.00%); top 912810SE9 27.47%; Treasury turned most offers down on price (KB-BND-661) | [CONF PRIMARY FiscalData, read 14:03 ET 12/08] |
| Buyback 12/2 10–20Y | offered $75.775B (record of 142 nominal ops since 4/2024; 12.63x) / accepted $6.000B of $6B cap, 99.67% into `912810TC2`; next 20–30Y 12/08 | [CONF PRIMARY FiscalData] |
| FHLB system | collateralization 3.6, advances $798.4B [9/30/2026] | [CONF PRIMARY CFR Q3] |
| ECB AAA 10Y | 3.312% [11/24] | [CONF PRIMARY ECB]; not re-read |
| Bund 10Y (fitted) | 3.36% [11/27] | [CONF PRIMARY Bundesbank]; not re-read |

## Auction grades since 10/20

| Date | Security | Indirect / direct / dealer % | BTC | Grade |
|---|---|---|---:|---|
| 10/21 | 20Y-R `912810UX4` | 58.16 / 31.59 / 10.26 | 2.73 | REGISTERED CLEAN; I′ bar 57.96 |
| 10/22 | 5Y TIPS `91282CRR4` | 62.04 / 32.44 / 5.53 | 2.41 | REGISTERED CLEAN; no I′ for TIPS |
| 10/26 | 2Y `91282CRU7` | 45.68 / 41.32 / 13.00 | 2.59 | AUDIT ONLY; I′ FIRE (bar 54.82) |
| 10/27 | 5Y `91282CRT0` | 60.05 / 29.40 / 10.56 | 2.33 | AUDIT ONLY; clean |
| 10/29 | 7Y `91282CRV5` | 57.77 / 32.82 / 9.41 | 2.46 | AUDIT ONLY; clean |
| 11/9 | 3Y `91282CRW3` | 55.48 / 35.04 / 9.48 | 2.53 | REGISTERED; I′ FIRE (57.44); cover marker; BND-33 TRUE |
| 11/10 | 10Y `91282CRX1` | 61.23 / 29.00 / 9.77 | 2.46 | REGISTERED; I′ FIRE (65.05); OLD not fired |
| 11/12 | 30Y `912810UY2` | 68.11 / 20.50 / 11.39 | 2.36 | REGISTERED CLEAN (I′ 63.89) |
| 11/18 | 20Y `912810UZ9` | 60.18 / 26.74 / 13.08 | 2.63 | REGISTERED CLEAN; I′ 57.11 |
| 11/19 | 10Y TIPS-R `91282CRE3` | 68.56 / 25.41 / 6.03 | 2.43 | REGISTERED CLEAN; no I′ for TIPS |
| 11/23 | 2Y `91282CRY9` | 51.54 / 38.06 / 10.40 | 2.65 | REGISTERED; I′ FIRE (54.67, −3.13pp) |
| 11/24 | 5Y `91282CRZ6` | 54.28 / 36.71 / 9.01 | 2.37 | REGISTERED; I′ FIRE (59.42, −5.14pp); OLD indirect −0.03pp, dealer not met (residual) |
| 11/25 | 7Y `91282CSA0` | 58.20 / 33.19 / 8.61 | 2.43 | REGISTERED CLEAN; I′ 57.43 (+0.77pp); cover 2.42 (+0.01) |
| 12/7 | 3Y `91282CSB8` | 70.21 / 21.89 / 7.90 | 2.74 | REGISTERED CLEAN; I′ 56.92 (+13.29pp); cover 2.53 (+0.21); counter 1 → 2 (KB-BND-652) |
| 12/8 | 10Y-R `91282CRX1` | 73.41 / 22.59 / 4.00 | 2.64 | REGISTERED CLEAN; I′ 64.34 (+9.07pp); dealer near the window low (2.54); counter 2 → 3 (KB-BND-655) |
| 12/10 | 30Y-R `912810UY2` | 70.78 / 21.09 / 8.13 | 2.57 | REGISTERED CLEAN; I′ 63.89 (+6.89pp); cover min 2.30 (+0.27); counter 3 → 4 (KB-BND-670) |

No tail is computed: Treasury publishes no when-issued yield. **December refunding bars:** 3Y `91282CSB8` 12/7, 10Y-R `91282CRX1` 12/8 and 30Y-R `912810UY2` 12/10 graded CLEAN on their frozen bars (rows above). Grades REGISTERED. Next freezes: 20Y-R 12/22 and 5Y TIPS-R 12/23 after the 12/17 announcement (CONDITIONAL on a funding lapse).

## Gates and derived statistics

| Existing gate | Dated state |
|---|---|
| Real 10Y ≥2.50 sustain | MET; 2.88 [12/08 H.15], 38bp through; 2.81 [12/09 Treasury real CSV] |
| OLD auction add re-arm | MET 9/23; add DECLINED WQ280; not met at any print since (5Y 11/24 indirect leg only) |
| WQ291 paired kill | MET-REC 10/1 (closed window). 5Y window (11/24 fire): dealer leg **NOT MET** 12/3 (KB-BND-641); funding window UNGRADED; position flat |
| Inflation anchoring | T5YIFR 2.08 [12/09], 42bp below 2.50 |
| HY marker / 350 line | HY 360 [12/08], 363 [12/07] and 355 [12/04] above 350: VX-BND-02 4 under WQ-761 A (KB-BND-656); no step-down (WQ-832 B needs two consecutive closes at or below 350) |
| Credit-equity upgrade (WQ-814 A) | NOT MET: HY 360 [12/08] is inside the 335–360 band but entered it from above (363 [12/07]); VIX 21.83 [12/08] above 20. Rule in matrix row 7. |
| CCC escalation | 1359 [12/08] >1200; high 1417 [11/25] |
| 30Y ≥5.00 | run 107 [DGS30 through 12/08, maximal trailing run, boot_recompute 19:04 ET 12/09]; 30Y 5.31 [12/09 Treasury file] keeps it |
| WQ400 Bund disorderly | NOT MET at the 11/27 read (0 of 36 windows; KB-BND-609); not re-read |
| F2 buyback carrier | Ten of ten OFF-THE-RUN through 12/8 (KB-BND-661); next 10–20Y 12/22 (CONDITIONAL on a funding lapse) |
| F1 / F3 | NOT FIRED at the 11/4 QRA; next read 2/3/2027 |

## Convergence Matrix

| # | Target /vector | Score | Status | Key evidence | Upgrade condition |
|---|---|---:|---|---|---|
| 1 | Long end / duration VX-BND-05 / VX-BND-12 / VX-BND-14 | 5 | 🔴🔴 | 30Y 5.31 [12/09], run 107 ≥5.00 [DGS30 through 12/08]; 10Y 4.92 [12/09]; real 10Y 2.81 [12/09] (2.95 [12/03] = 2026 high); ACM 0.6150 [12/08] | Existing top score |
| 2 | Treasury auction health VX-BND-01 / VX-BND-08 / VX-BND-13 | 3 | 🟠 | 3Y 12/7, 10Y-R 12/8 and 30Y-R 12/10 registered clean (30Y-R indirect 70.78, dealer 8.13, cover 2.57) after 2Y and 5Y I′ fires and 7Y clean; counter 4; VX-BND-13 3 (steps down to 2 about 12/24 with no new below-MIN registered print, WQ-761 A) | A registered composition fire resets the counter; second composition failure with a confirmed mechanism leg |
| 3 | Dealer absorption VX-BND-04 / VX-BND-16 | 2 | 🟡 | As-of 11/25 $153.8B, +13.8 (one build) | Two consecutive builds again; red = fresh long-end record + composition failure |
| 4 | HY function VX-BND-02 / VX-BND-11 | 4 | 🔴 | HY 360 [12/08], 363 [12/07] and 355 [12/04], three closes above 350, so 4 under WQ-761 A (KB-BND-656); CCC 1359; primary open: $6.4B in the week to 12/4, above the $3B line (KB-BND-668); no pulled deal named (census GAP) | 4 = HY above 350 at an ICE market-session close (WQ-761 A); 5 = that AND a shown freeze (pulled-deal cluster under the 9/28 definition, or HY weekly issuance under $3B for 2 consecutive weeks). Step-down 4 → 3 after two consecutive closes at or below 350 (WQ-832 B, Will 2026-12-04) |
| 5 | IG function VX-BND-03 / VX-BND-10 | 1 | ⚪ | IG 94 [12/04] | IG 120 / failed syndication |
| 6 | CDX/cash VX-BND-06 | 1 | ⚪ | Proxy not re-read; true CDX unobserved | Confirmed fast-layer lead |
| 7 | Credit-equity VX-BND-07 | 2 | 🟡 | HY 360 [12/08] inside the band but entered from above (363 [12/07]); VIX 21.83 [12/08] above 20, so NOT MET; credit and equity widened together, credit not leading | Upgrade to 3 (WQ-814 A, Will 2026-12-02): two consecutive published sessions with ICE BofA US HY OAS (FRED BAMLH0A0HYM2, as first published) from 335 to 360bp inclusive (Band 335 to 360 bp, fixed by Will, WILL_QUEUE 818, 2026-12-02; built as 75 to 100 bp above the 2026 low of 260 bp (8/28); it does not move with a later low or a new year without a new ruling.) and VIOLET's VIX close under 20 on both, with HY rising into the band: the unbroken run of in-band HY closes that contains both sessions began on a session whose previous published HY close was below 335bp, i.e. the band was entered from below, not from above. 'Rising' sentence cleared by PROME 12/2. |

**Composite 18/35 = 5+3+2+4+1+1+2** (unchanged 12/09: HY 360 [12/08] keeps VX-BND-02 at 4; 12/08: HY 363 [12/07] kept it at 4; 12/07: VX-BND-02 3 → 4 on HY 355 [12/04] under WQ-761 A; it was 17 of 35 from 12/05, 18/35 from 11/25): one 5, one 4, one 3, two 2, two 1. **Clean-auction counter = 4** (WQ-536 A; 7Y 11/25, 3Y 12/7, 10Y-R 12/8, 30Y-R 12/10 clean). Outside composite: VX-BND-13=3, VX-BND-15=2, VX-BND-16=4, VX-BND-17=1, VX-BND-18=2, VX-BND-19=3, VX-BND-20=2. WQ-761 A (Will 2026-11-29) encoded 11/29 in `workbook/VX.tsv`; WQ-832 B encoded 12/05 in the same row (KB-BND-645); graded back to 4 on 12/07 (KB-BND-653).

## Exit / falsification

WQ157/WQ291 recommendation MET and executed: the sleeve is flat (TBT sold 10/30). 5Y WQ-291 dealer leg NOT MET 12/3 (KB-BND-641); funding window UNGRADED. Thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding: not met (4.92 / 5.31 [12/09]; the December refunding leg is now clean, KB-BND-670, but both yield legs are far from their lines). Position construction is TERRY's. **OPEN predictions: 3** (BND-35 to 37, none DUE; earliest 12/17; BND-35 needs the 10Y at 4.97 or higher on 12/31, 4.92 [12/09]). No 12/9 FOMC curve-shape prediction registered, by decision 11/29 (reason on the 12/9 docket row). VX-BND-09 auction tails remain retired.

## Immediate Catalysts (same event set as docket/CATALYSTS.tsv)

| Date | Obligation |
|---|---|
| 12/7 Mon ✅ | 3Y `91282CSB8` REGISTERED CLEAN (KB-BND-652); ICE 12/4 HY 355: VX-BND-02 → 4 (KB-BND-653) |
| 12/8 Tue ✅ | 10Y-R `91282CRX1` REGISTERED CLEAN (KB-BND-655); ICE 12/7 HY 363, VX-BND-02 stays 4 (KB-BND-656); JGB 30Y AMBIGUOUS per SAM (KB-BND-658); 20–30Y buyback OFF-THE-RUN, $0.910B accepted of $6B (KB-BND-661, F2 read to RED); **closeout runner v5** fixed and tested, clean run waits for a quiet tree (D:L1321) |
| 12/9 Wed ✅ | FOMC +25bp to 4.00–4.25%, 2027 dot 4.625 (KB-BND-666); curve rallied, 2s10s 4bp flatter (KB-BND-665, 667); REGINALD told; Oracle Treasury-leg split (KB-BND-664); runner v6/v7; week-to-12/4 issuance (KB-BND-668) |
| 12/10 Thu | ✅ 30Y-R `912810UY2` REGISTERED CLEAN (KB-BND-670) · CPI (HENRY's; logged KB-BND-672) · ⏳ H.4.1 as-of 12/09 (16:30 ET): custody vs $2,528.067B, not posted at 13:19 ET · ⏳ FR2004 as-of 12/2 (a second long-end build fires VX-BND-04's upgrade leg), not posted at 13:19 ET |
| 12/11 Fri | HY primary weekly count (CAM) · funding deadline: no law by 12/11 means a lapse from 12/12 (KB-BND-659) |
| 12/17 | BND-36 resolves on FR2004 as-of 12/9 · ECB decision · BoJ 12/17–12/18 · freeze 20Y-R 12/22 and 5Y TIPS-R 12/23 bars after the 12/17 announcement · ⚠️ the 12/17 announcement is CONDITIONAL on a federal funding lapse from 12/12 (KB-BND-659) |
| 12/22, 12/23, 12/28, 12/29 | 20Y-R `912810UZ9` · 5Y TIPS-R `91282CRR4` and FRN-R · 2Y and 5Y · 7Y (Treasury tentative schedule, read 12/2) · ⚠️ all CONDITIONAL on a funding lapse from 12/12 (Fiscal Service FY2027 lapse plan not found; KB-BND-659) |
| 12/27 | Re-record the FOMC calendar (90-day rule, record dated 9/28) |
| 12/31 | BND-35, 37 resolve · ⚠️ BND-35 grades on Treasury's 12/31 curve row: CONDITIONAL on a lapse (VOID if none is published); BND-37 unaffected |
| 2027-1/25, 1/27, 2/3, 3/17 | GPFG expert report · January FOMC · February QRA · March FOMC |

Docket check 12/05 21:43 ET: rc 0, coupons verified by CUSIP through 12/15; blind span 12/16–12/26 hand-checked 12/2 against Treasury's Tentative Auction Schedule PDF (20Y-R 12/22, FRN-R and 5Y TIPS-R 12/23, announced 12/17; dated rows exist).

## BOTTOM LINE

The Fed raised rates a quarter point on 12/09 and signalled a higher path for 2027 (median 4.625%), yet Treasury yields fell: the 10-year closed at 4.92% (down 0.09) and the 30-year at 5.31% (down 0.07). Long yields fell more than short ones, so the curve flattened from falling rates, not from rising short rates. The December auctions all went well: the 30-year sale on Thursday 12/10 drew strong demand from foreign and institutional buyers (70.8% of the bonds, against a 63.9% warning line), so all three of the quarter's big sales cleared cleanly. Junk-bond spreads eased to 3.60 points on 12/08 but are still above 3.50, so the high-yield score stays at 4 and BOND's overall score at 18 of 35; new junk-bond sales kept going ($6.4 billion in the week to 12/4). BOND holds no position. Next: the Fed's weekly balance sheet (foreign custody holdings) and the dealer-inventory report late on 12/10, and a possible government funding lapse from 12/12 that could pause Treasury's later December auctions and data.
