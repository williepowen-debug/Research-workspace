# BOND — Status

**Agent:** BOND · **Domain:** US bond-market structure. **Last session update:** 2026-12-17 12:58 ET Thursday, PROME due-row wake (prome-8fb, D:L1612 and D:L1321), Claude Code `claude-opus-5-5`: **BND-36 is still OPEN: the NY Fed had not posted dealer positions as of 12/09 when read at 12:55 ET (newest is 12/02); usual time about 16:15 ET. Frozen today, before the auctions: 20Y-R (12/22) and 5Y TIPS-R (12/23). Mortgage spread 225bp, back under its 230 line: VX-BND-17 2 → 1. HY 391 [12/15] is a new 2026 high, 389 [12/16]. Composite 18/35, counter 4, position FLAT: all unchanged.** Prior header (12/14) and the 12/14 judgment → `archive/2026-12-17_STATUS_rotation.md`. **Last real data refresh: 2026-12-17.**

Frontiers: Treasury par/real CSV **12/16** (read 12:54 ET 12/17, saved `analysis/2026-12-17_due-row/`, KB-BND-689) · H.15 via FRED **12/15** · ICE credit via FRED **12/16** · VIX FRED **12/16** 23.77 · ACM **12/16** · KW **12/11** · fed funds strip **12/17 vendor bars** (12:54 ET, not settlement) · 5Y5Y and 10Y breakeven FRED **12/16** · PMMS **12/17** 7.15 · FR2004 as-of **12/02** (12/09 not posted 12:55 ET 12/17) · custody WMTSECL1 **12/09** · TreasuryDirect auctions through **12/10**, announcements through **12/17** · buyback ops through **12/08** · SRF **12/02** · SOFR **12/16** 4.18 · EFFR **12/16** 4.14 · IORB **12/17** 4.15 · FHLB CFR **9/30/2026** · ECB AAA 10Y **12/16** · Bund 10Y (Bundesbank fitted) **11/27** · HY primary CAM week to **12/11**. Evidence: `analysis/2026-12-17_due-row/READS.md`; `analysis/2026-12-14_hike-odds/READS.md`; `analysis/2026-12-13_readiness/READS.md`.

## Current judgment

**Thursday 12/17: yields are back where they were before the 12/10 stock fall, and stocks are rising with them (KB-BND-689).** Official 10Y 4.84 [12/15] → 4.90 [12/16], 30Y 5.24 → 5.30; vendor midday 12/17 (about 12:55 ET, not a close) 10Y 4.98, 30Y 5.37, with the S&P 500 up 2.9%. Fed funds futures put the move in later hikes: December 2027 up 10.5bp in implied rate on the day, February 2027 up 1.5bp, so January is not what changed (vendor bars; January about 86% on the tool's hold-or-hike reading; odds are ORACLE's). The ACM model puts all of 12/16's 6bp in term premium (+6.3bp, a model); 12/17 has no reading yet. Stocks and yields have moved the same way every day from 12/14 to 12/17. German and British 10-year yields each rose about 9bp today too, with the Bank of England on hold, so the driver looks shared, not American (HANS 12/17, intraday secondary quotes, not decomposed). Cause not established.

**12/14 read, still standing:** the January hike repricing was timed by stock rallies, not by a release or an auction; cause CANDIDATE (KB-BND-687, `analysis/2026-12-14_hike-odds/READS.md`).

**Forward view (unscored, not registered; horizon to the 20Y-R on 12/22).** The 12/10 to 12/14 split was 55% a range with the 10Y at 4.80 to 5.00, 30% back to 5.00 or higher, 15% a credit-led rally. The second branch is now nearly met intraday. **New split for the 12/22 official close:** about 50% 10Y 4.85 to 5.00; about 40% above 5.00; about 10% below 4.85 on a new stock fall. Why: this week's yield rise came with the stock recovery, the Fed's 2027 projection (4.625%) supports it, and $13B of 20-year supply arrives 12/22 in a thin week. 20Y-R: about 70% clean on its frozen bars (indirect bidders above 57.11%); higher yields going in help the bid. What would change my mind: stocks giving back today's gain, or HY above 400 with pulled deals (toward the rally branch). BND-35 (10Y 4.97 or higher on 12/31) stands at its registered 42%; on today's level I would put it nearer even, unregistered.

**The December refunding is three for three (KB-BND-652, 655, 670).** 3Y 12/07 (indirect 70.21 vs I′ 56.92), 10Y-R 12/08 (73.41 vs 64.34, dealers 4.00%, cover 2.64) and 30Y-R 12/10 (70.78 vs 63.89, dealers 8.13%, cover 2.57, high yield 5.300) REGISTERED CLEAN; counter 4; auction-health score held 3 (no rule moves it below 3). The 30Y-R beat its own 11/12 original on every leg (indirect 68.11 → 70.78, dealers 11.39 → 8.13, cover 2.36 → 2.57). BOND's unscored 12/09 view was clean about 70%; the clean branch happened. A risk-off week feeds a haven bid for duration, and a haven bid is not proof that foreign demand came back. No tail is computed (no when-issued published; re-test: each auction's TreasuryDirect record, read by grade_auction.py).

**Credit is widening with stocks, and the widening is not in the weakest names (KB-BND-690).** HY 376 [12/10] → 380 → 385 → **391 [12/15]**, a new 2026 high and the widest since 4/30/2025, then 389 [12/16]; nine straight closes above 350. From 12/10 to 12/16 BB rose 12bp, single-B 20bp and IG 6bp while CCC fell 11bp. HY widened on the two days stocks fell and narrowed on the day they rose, so the 12/11 divergence did not repeat. LIQUID owns the tier read. VX-BND-02 stays 4; 5 needs a shown freeze: week to 12/4 $6.4B, week to 12/11 nearly $8B (KB-BND-668, 685); the week to 12/18 is read Friday; no pulled deal named (a census GAP, not a zero). VX-BND-07 stays 2. ⚠️ CCC reads through year-end carry Brightspeed (Chapter 11, 12/15): about 10bp of noise to 12/30, then a one-time fall of about 5 to 9bp, or 12 to 21bp if the Embarq notes are members, when it leaves the index at the 12/31 rebalance (LIQUID's estimates, WALTER 20261216-012). That fall would be index mechanics, not relief.

**Dealers did not build twice (KB-BND-675).** FR2004 long end $148.9B [as-of 12/02], −$4.9B from $153.8B [11/25] (7–11Y 32.9, 11–21Y 70.7, >21Y 45.4; the two-bucket sum 116.1, −4.2). By VX-BND-04's rule, quoted: *"two consecutive weekly BUILDS on long-end TOTAL"*: one build then a fall, NOT MET, held 2. Falling stock beside three clean December auctions is the benign-distribution branch of DEALER_CAPACITY's discriminator. BND-36 (≥$156.8B at as-of 12/9) needs +$7.9B in one week; NOT POSTED at 12:55 ET 12/17 (KB-BND-693), due about 16:15 ET. VX-BND-04's measure is the three-bucket sum in words as in practice (WQ-895 A, Will 12/12; KB-BND-683); the two-bucket sum would have differed at the 9/4 and 11/2 grades, not since.

**Japan, BOND's custody leg (KB-BND-676):** foreign official custody Treasuries $2,522.420B [12/09], −$5.647B w/w against the $2,528.067B [12/02] baseline; −$21.121B over two weeks from 11/25. Ordinary: since 2023, 41% of weeks and 24% of two-week spans fell at least as much. No leg names a country; SAM owns whether Tokyo acted; MOF's month-end total (about 12/30) confirms. As-of 12/16 posts 16:30 ET today; not out at 12:55 ET.

## Regime and capital record
<!-- bond-state: thesis=v1.2.13; regime=C-36-TWO-PART@2026-09-01; gate_a=MET@2026-09-10; rearm=MET@2026-09-23; add=DECLINED@WQ-280; kill=MET-REC@2026-10-01; posture=FLAT@2026-10-30 -->
C-36 TWO-PART unchanged; THESIS v1.2.13. **Position FLAT since 10/30** (FORGE 10/30 reconcile, TBT ×10 sold). ⚠️ Book truth: last broker capture 10/30 intraday; FORGE is a stale mirror. WQ280 NO-ADD stands; WQ-592 declined 11/4. Any new expression is a new TERRY card on Will's word. No trade executed or proposed by BOND (TERRY told no card, 11/29 packet); no expiry reminders.

## Current dashboard

| Metric | Dated observation | Source / basis |
|---|---|---|
| Official 2Y/5Y/10Y/20Y/30Y | **4.71 / 4.73 / 4.90 / 5.33 / 5.30% [12/16]** (+4/+7/+6/+6/+6bp); 4.67 / 4.66 / 4.84 / 5.27 / 5.24 [12/15]; 4.72 / 4.70 / 4.86 / 5.28 / 5.24 [12/14]; 2s10s 19bp, 5s30s 57bp [12/16] | [CONF PRIMARY Treasury par CSV, read 12:54 ET 12/17] |
| Official real 5Y/10Y/30Y | **2.66 / 2.81 / 3.19% [12/16]** (+3/+4/+3); 2.63 / 2.77 / 3.16 [12/15]; real 10Y 2026 high 2.95 [10/05, 12/03] | [CONF PRIMARY Treasury real CSV, read 12:54 ET 12/17] |
| 5Y5Y forward / 10Y breakeven | **2.11 / 2.09% [12/16]** | [CONF MIRROR FRED T5YIFR/T10YIE, boot_recompute 12:53 ET 12/17]; 39bp below 2.50 |
| ACM 10Y TP / KW 10Y TP | **0.6078% [12/16]** (+6.3bp; +1.3bp over 5 obs) / KW 0.8474% [12/11] | [EST PRIMARY NY Fed / MIRROR FRED]; different models |
| Fed path | FOMC 12/09: +25bp to 4.00–4.25%, 12-0; 2027 median dot 4.625, longer run 3.4 (HENRY via WALTER, KB-BND-666). EFFR 4.14 [12/16]. Strip 12/17 vendor bars (12:54 ET): Feb 4.355 (+21.5bp over EFFR), Jun 4.670, Aug 4.705 (peak), Dec 4.635 (+10.5bp on the day) (KB-BND-689). January hike: ORACLE 80 Kalshi / 80.5 Polymarket at 15:14–15:15Z 12/14, futures about 87% (KB-ORC-233); 66 / 67.5 at 10:15 ET 12/11 | [EST CBOT vendor bars, not settlement]; odds are ORACLE's (WQ-671) |
| SRF | **12/02 $2.604B (Treasury about $2.5B) [WALTER 026, KB-BND-628]**; 12/01 $34.010B (Treasury 22.353); 11/30 $41.668B (MBS 80.3%) | [CONF PRIMARY NY Fed via WALTER/LIQUID]; LIQUID owns the verdict (plumbing) |
| HY/CCC/IG OAS | **389 / 1370 / 103bp [12/16]**; 391 / 1370 / 103 [12/15] (2026 HY high); 385 / 1374 / 101 [12/14]; 380 / 1380 / 99 [12/11]; 376 / 1381 / 97 [12/10]; CCC high 1417 [11/25]. BB 239, single-B 437 [12/16] | [CONF MIRROR-WALLED ICE via FRED, read 12:55 ET 12/17] |
| HY vs 350 | nine closes above 350, 12/04 to 12/16; VX-BND-02 4 under WQ-761 A; step-down needs two consecutive closes at or below 350 (WQ-832 B) | [EST] |
| HY primary | **week to 12/11 nearly $8B, five deals; December to date just over $12B (KB-BND-685)**; week to 12/4 $6.4B, three deals (KB-BND-668); no pulled deal named | [EST CAM/Bloomberg repost, read 21:01 ET 12/13]; census GAP, not zero |
| VIX | **23.77 [12/16]** (FRED), 25.40 [12/15], 24.61 [12/14], 26.23 [12/10]; about 20.6 vendor midday 12/17 | [EST FRED VIXCLS]; VIOLET owns the close |
| SOFR / EFFR / IORB | **4.18 / 4.14 / 4.15% [12/16]**; SOFR 4.20 [12/15, tax date], 4.14 [12/14]; SOFR − IORB +3bp | [CONF PRIMARY NY Fed via FRED]; LIQUID owns plumbing |
| FR2004 stock | Long end **$148.9B [as-of 12/02]** (−4.9); 7–11Y 32.9, 11–21Y 70.7, >21Y 45.4; 3–6Y $50.564B (+1.514, WALTER 3dp) | [CONF PRIMARY NY Fed, fr2004_fetch 1dp, read 11:15 ET 12/11] |
| Custody (WMTSECL1) | **$2,522.420B [12/09]**, −$5.647B w/w; $2,528.067B [12/02]; $2,543.541B [11/25] | [CONF MIRROR FRED, read 11:15 ET 12/11] |
| PMMS spread (matched basis) | 7.15 [12/17] − 4.90 [12/16] = **225bp**, under 230: VX-BND-17 2 → 1 (KB-BND-691). BND-37 needs ≤6.97 by 12/31 | [CONF PRIMARY Freddie Mac CSV; EST]; WQ-699 A |
| Buyback 12/8 20–30Y | **offered $15.971B (2.66x cap) / accepted $0.910B of $6B cap (15.17%)**, 6 of 36 CUSIPs; OFF-THE-RUN (recent 0.00%); top 912810SE9 27.47%; Treasury turned most offers down on price (KB-BND-661) | [CONF PRIMARY FiscalData, read 14:03 ET 12/08] |
| Buyback 12/2 10–20Y | offered $75.775B (record of 142 nominal ops since 4/2024; 12.63x) / accepted $6.000B of $6B cap, 99.67% into `912810TC2`; next 20–30Y 12/08 | [CONF PRIMARY FiscalData] |
| FHLB system | collateralization 3.6, advances $798.4B [9/30/2026] | [CONF PRIMARY CFR Q3] |
| ECB AAA 10Y | 3.152% [12/16] (before the 12/17 hike to 2.75%) | [CONF PRIMARY ECB data API, read 12:55 ET 12/17] |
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

No tail is computed: Treasury publishes no when-issued yield. December refunding graded CLEAN on frozen bars (rows above). **Frozen 12/17 (KB-BND-692):** 20Y-R `912810UZ9`, 12/22, $13B: I′ indirect below **57.11%**; OLD indirect below 52.47% AND dealers above 17.59%; cover marker below 2.36. 5Y TIPS-R `91282CRR4`, 12/23, $24B: OLD indirect below 51.43% AND dealers above 25.42%; cover below 2.10; no I′. 2Y FRN-R 12/23 is not graded.

## Gates and derived statistics

| Existing gate | Dated state |
|---|---|
| Real 10Y ≥2.50 sustain | MET; 2.81 [12/16 Treasury real CSV], 31bp through |
| OLD auction add re-arm | MET 9/23; add DECLINED WQ280; not met at any print since (5Y 11/24 indirect leg only) |
| WQ291 paired kill | MET-REC 10/1 (closed window). 5Y window (11/24 fire): dealer leg **NOT MET** 12/3 (KB-BND-641); funding window UNGRADED; position flat |
| Inflation anchoring | T5YIFR 2.11 [12/16], 39bp below 2.50 |
| HY marker / 350 line | HY 389 [12/16], nine closes above 350: VX-BND-02 4 under WQ-761 A (KB-BND-690); no step-down |
| Credit-equity upgrade (WQ-814 A) | NOT MET: HY 389 [12/16] is above the 335–360 band; VIX 23.77 [12/16] above 20. Rule in matrix row 7. |
| CCC escalation | 1370 [12/16] >1200; high 1417 [11/25] |
| 30Y ≥5.00 | run 112 [DGS30 through 12/15, maximal trailing run, boot_recompute 12:53 ET 12/17]; 30Y 5.30 [12/16 Treasury file] keeps it |
| WQ400 Bund disorderly | NOT MET at the 11/27 read (0 of 36 windows; KB-BND-609); not re-read |
| F2 buyback carrier | Ten of ten OFF-THE-RUN through 12/8 (KB-BND-661); next 10–20Y 12/22 |
| F1 / F3 | NOT FIRED at the 11/4 QRA; next read 2/3/2027 |

## Convergence Matrix

| # | Target /vector | Score | Status | Key evidence | Upgrade condition |
|---|---|---:|---|---|---|
| 1 | Long end / duration VX-BND-05 / VX-BND-12 / VX-BND-14 | 5 | 🔴🔴 | 30Y 5.30 [12/16], run 112 ≥5.00 [DGS30 through 12/15]; 10Y 4.90; real 10Y 2.81 (2.95 [12/03] = 2026 high); ACM 0.6078 [12/16] | Existing top score |
| 2 | Treasury auction health VX-BND-01 / VX-BND-08 / VX-BND-13 | 3 | 🟠 | 3Y 12/7, 10Y-R 12/8 and 30Y-R 12/10 registered clean (30Y-R indirect 70.78, dealer 8.13, cover 2.57) after 2Y and 5Y I′ fires and 7Y clean; counter 4; VX-BND-13 3 (steps down to 2 about 12/24 with no new below-MIN registered print, WQ-761 A) | A registered composition fire resets the counter; second composition failure with a confirmed mechanism leg |
| 3 | Dealer absorption VX-BND-04 / VX-BND-16 | 2 | 🟡 | As-of 12/02 $148.9B, −4.9 after one build to 153.8 [11/25]: no second build (KB-BND-675) | Two consecutive builds again; red = fresh long-end record + composition failure |
| 4 | HY function VX-BND-02 / VX-BND-11 | 4 | 🔴 | HY 389 [12/16], nine closes above 350, 2026 high 391 [12/15], so 4 under WQ-761 A (KB-BND-690); CCC 1370; primary open: $6.4B in the week to 12/4 and nearly $8B in the week to 12/11, both above the $3B line (KB-BND-668, 685); no pulled deal named (census GAP) | 4 = HY above 350 at an ICE market-session close (WQ-761 A); 5 = that AND a shown freeze (pulled-deal cluster under the 9/28 definition, or HY weekly issuance under $3B for 2 consecutive weeks). Step-down 4 → 3 after two consecutive closes at or below 350 (WQ-832 B, Will 2026-12-04) |
| 5 | IG function VX-BND-03 / VX-BND-10 | 1 | ⚪ | IG 103 [12/16], 17bp under the 120 line | IG 120 / failed syndication |
| 6 | CDX/cash VX-BND-06 | 1 | ⚪ | Proxy not re-read; true CDX unobserved | Confirmed fast-layer lead |
| 7 | Credit-equity VX-BND-07 | 2 | 🟡 | HY 389 [12/16] above the band; VIX 23.77 [12/16] above 20, so NOT MET; credit moved with stocks on 12/14, 12/15 and 12/16, not ahead (KB-BND-690) | Upgrade to 3 (WQ-814 A, Will 2026-12-02): two consecutive published sessions with ICE BofA US HY OAS (FRED BAMLH0A0HYM2, as first published) from 335 to 360bp inclusive (Band 335 to 360 bp, fixed by Will, WILL_QUEUE 818, 2026-12-02; built as 75 to 100 bp above the 2026 low of 260 bp (8/28); it does not move with a later low or a new year without a new ruling.) and VIOLET's VIX close under 20 on both, with HY rising into the band: the unbroken run of in-band HY closes that contains both sessions began on a session whose previous published HY close was below 335bp, i.e. the band was entered from below, not from above. 'Rising' sentence cleared by PROME 12/2. |

**Composite 18/35 = 5+3+2+4+1+1+2** (unchanged 12/17: HY 389 [12/16] keeps VX-BND-02 at 4; VX-BND-04 held 2, no new FR2004 print; last change 12/07, 17 → 18): one 5, one 4, one 3, two 2, two 1. **Clean-auction counter = 4** (WQ-536 A; 7Y 11/25, 3Y 12/7, 10Y-R 12/8, 30Y-R 12/10 clean). Outside composite: VX-BND-13=3, VX-BND-15=2, VX-BND-16=4, VX-BND-17=1 (2 → 1 on 12/17, PMMS spread 225bp, KB-BND-691), VX-BND-18=2, VX-BND-19=3, VX-BND-20=2. WQ-761 A (Will 2026-11-29) encoded 11/29 in `workbook/VX.tsv`; WQ-832 B encoded 12/05 in the same row (KB-BND-645); graded back to 4 on 12/07 (KB-BND-653).

## Exit / falsification

WQ157/WQ291 recommendation MET and executed: the sleeve is flat (TBT sold 10/30). 5Y WQ-291 dealer leg NOT MET 12/3 (KB-BND-641); funding window UNGRADED. Thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding: not met (4.90 / 5.30 [12/16]; the December refunding leg is now clean, KB-BND-670, but both yield legs are far from their lines). Position construction is TERRY's. **OPEN predictions: 3** (BND-35 to 37; BND-35 needs the 10Y at 4.97 or higher on 12/31, 4.90 [12/16]; BND-36 needs ≥$156.8B at as-of 12/9, NOT POSTED at 12:55 ET 12/17, ceiling 12/31 17:00 ET; BND-37 needs PMMS ≤6.97, 7.15 [12/17], prints left 12/24 and 12/31). No 12/9 FOMC curve-shape prediction registered, by decision 11/29 (reason on the 12/9 docket row). VX-BND-09 auction tails remain retired.

## Immediate Catalysts (same event set as docket/CATALYSTS.tsv)

| Date | Obligation |
|---|---|
| 12/9 Wed ✅ | FOMC +25bp to 4.00–4.25%, 2027 dot 4.625 (KB-BND-666); curve rallied, 2s10s 4bp flatter (KB-BND-665, 667); REGINALD told; Oracle Treasury-leg split (KB-BND-664); runner v6/v7; week-to-12/4 issuance (KB-BND-668) |
| 12/10 Thu ✅ | 30Y-R `912810UY2` REGISTERED CLEAN (KB-BND-670) · CPI (HENRY's; KB-BND-672) · H.4.1 as-of 12/09 custody $2,522.420B, −$5.647B (read 12/11, KB-BND-676) · FR2004 as-of 12/02 $148.9B, no second build, VX-BND-04 held 2 (read 12/11, KB-BND-675) |
| 12/11 Fri ✅ | HY primary week to 12/11 nearly $8B, five deals (read 12/13, KB-BND-685) · curve 10Y 4.88, 30Y 5.26 (KB-BND-686) · funding: stopgap signed 2026-12-12, through 3/19/2027 (KB-BND-684); HAWK owns the lapse-odds grade (D:L1507) |
| 12/14 Mon ✅ | FRED ICE 12/11: HY 380, new 2026 high (KB-BND-688) · January hike odds cause read for PROME: timed by equity rallies, cause CANDIDATE (KB-BND-687) · FRED H.15 12/11 not yet posted at 10:27 ET (Treasury's own 12/11 curve is KB-BND-686) · NY Fed bill purchases begin (LIQUID's) |
| 12/15 Tue ✅ | PPI −0.1% headline, +0.4% ex food, energy and trade (HENRY's print, WALTER 20261215-004): 2Y fell 5bp to 4.67 and 10Y 2bp to 4.84 [12/15 official] · SOFR 4.20, 5bp over IORB, on the tax date (LIQUID's) |
| 12/17 Thu | ✅ announcement read, 20Y-R and 5Y TIPS-R bars frozen (KB-BND-692) · ✅ PMMS 7.15: BND-37 not met (KB-BND-691) · ✅ ECB to 2.75% (HANS grades) · **PENDING about 16:15 ET: FR2004 as-of 12/9 (BND-36 needs ≥$156.8B; after the 12/02 fall one build cannot meet VX-BND-04's two-build leg)** · **PENDING 16:30 ET: H.4.1 custody as-of 12/16, against $2,522.420B** · BoJ 12/17–12/18 |
| 12/18 Fri | HY primary weekly count (CAM) · BoJ decision (SAM's) |
| 12/22, 12/23, 12/28, 12/29 | 20Y-R `912810UZ9` · 5Y TIPS-R `91282CRR4` and FRN-R · 2Y and 5Y · 7Y (Treasury tentative schedule, read 12/2) |
| 12/27 | Re-record the FOMC calendar (90-day rule, record dated 9/28) |
| 12/31 | BND-35, 37 resolve · BND-35 grades on Treasury's 12/31 curve row (VOID if none is published; the lapse risk cleared 12/12, KB-BND-684) |
| 2027-1/25, 1/27, 2/3, 3/17 | GPFG expert report · January FOMC · February QRA · March FOMC |

Docket check 12/17 12:53 ET: rc 0, coupons verified by CUSIP through 12/23; blind span 12/24–1/7: 2Y and 5Y 12/28 and 7Y 12/29 rows exist (hand-checked 12/2 against Treasury's Tentative Auction Schedule); January dates are not checked. Freeze the 2Y, 5Y and 7Y bars once announced (about 12/23).

## BOTTOM LINE

The question due today, whether bond dealers built up a large stock of long-term Treasuries, is still open. The New York Fed usually releases the figures about 16:15 ET and BOND looked at 12:55 ET; it is the first read of the next session. Long-term yields are climbing back: the 10-year was near 4.98% at midday, against 4.84% on Tuesday, and stocks were rising with it. Junk-bond spreads reached 3.91 points on Tuesday, the widest since April 2025, then eased slightly; they are moving with stocks, not warning ahead of them, and companies could still sell new bonds last week. BOND's overall score stays 18 of 35 and BOND holds no position. The next real test is Tuesday 12/22, when Treasury sells $13 billion of 20-year bonds; the pass marks were fixed today, before the sale.
