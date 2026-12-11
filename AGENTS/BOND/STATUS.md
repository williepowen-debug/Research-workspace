# BOND — Status

**Agent:** BOND · **Domain:** US bond-market structure. **Last session update:** 2026-12-11 11:23 ET, Friday due-row wake by PROME (D:L1598), Claude Code `claude-opus-5-5`: **FR2004 as-of 12/02: long end $148.9B, −$4.9B, NO second build, so VX-BND-04's upgrade leg is NOT MET and it holds 2 (KB-BND-675). Foreign official custody $2,522.420B [12/09], −$5.647B against the $2,528.067B baseline, an ordinary week (KB-BND-676). HY 376 [12/10], 1bp under the 2026 high, fifth close above 350: VX-BND-02 stays 4, composite 18/35 (KB-BND-677). Official curve unmoved on the 12/10 equity fall (10Y 4.93, 30Y 5.30); intraday 12/11 rally led by the policy path (KB-BND-678). VX-BND-17 1 → 2 on PMMS 231bp, outside the composite (KB-BND-679). HY weekly count PENDING (CAM not posted at 11:14 ET). Funding outcome is HAWK's, owed after midnight (KB-BND-680). Inbox WALTER lane 3 → 0 (KB-BND-681, 682). No prediction, gate, token or position moved.** Prior header (12/10) → `archive/2026-12-11_STATUS_rotation.md`; earlier → `archive/2026-12-09_STATUS_rotation.md`. **Last real data refresh: 2026-12-11.**

Frontiers: Treasury par/real CSV **12/10** (read 11:13 ET 12/11, current-month endpoints, saved `analysis/2026-12-11_due-row/`, KB-BND-678) · H.15 via FRED **12/09** · ICE credit via FRED **12/10** (read 11:15 ET 12/11) · VIX FRED **12/10** 26.23 · ACM **12/09** · KW **12/04** · fed funds strip **12/11 evolving vendor bar** (11:12 ET, not settlement) · 5Y5Y and 10Y breakeven FRED **12/10** · PMMS **12/10** 7.23 · FR2004 as-of **12/02** · custody WMTSECL1 **12/09** · TreasuryDirect auctions through **12/10** · buyback ops through **12/08** · SRF **12/02** · SOFR **12/10** 4.15 · EFFR **12/10** 4.14 · IORB **12/11** 4.15 (FRED, read 11:25 ET 12/11) · FHLB CFR **9/30/2026** · ECB AAA 10Y **11/24** · Bund 10Y **11/27** · HY primary CAM week to **12/4** (CAM had posted nothing for the week to 12/11 at 11:14 ET). Evidence: `analysis/2026-12-11_due-row/READS.md`; `analysis/2026-12-10_auction-day/`; `analysis/2026-12-09_fomc-curve/`.

## Current judgment

**Two days after the 30-year sale: stocks fell, the long end did not move (KB-BND-678).** The 30Y-R 12/10 was graded the same day: REGISTERED CLEAN (KB-BND-670). On 12/10 the S&P 500 fell 2.91% (vendor close 7,046.57) and the official curve barely moved: 2Y 4.78 unchanged, 10Y 4.92 → 4.93, 30Y 5.31 → 5.30; 2s10s 14 → 15bp, 5s30s 53 → 52bp; real 10Y 2.80, breakeven 2.13. Duration did not act as an equity hedge that day. Today (vendor, about 11:13 ET, not a close) 5Y and 10Y are about 5 to 6bp lower (^FVX 4.72, ^TNX 4.87) and the 30Y about 4bp lower (^TYX 5.26), while futures took 4 to 7bp of 2027 hikes out (peak 4.655 Aug-2027, from 4.730 Sep-2027 on 12/09; January about 76% of a hike, EFFR 4.14 [12/10]). The rally is led by the policy path; ACM 10Y TP 0.5948 [12/09] (−2.0bp) identifies no term-premium move. TLT 82.11 intraday (81.55 close 12/10); MOVE 89.57 intraday (86.09 12/10; Yahoo only, uncorroborated).

**Forward view (unscored, not registered; horizon to the 20Y-R on 12/22, about two weeks).** Expected, about 55%: a range at the official close, 10Y 4.80 to 5.00 and 30Y 5.20 to 5.40. Why: the Fed has just signalled 4.625% for 2027, so the front end resists a deep rally, and 12/10 showed the long end is not being bought as an equity hedge at these yields; equity stress shows up first as hikes priced out of the front and belly, a mild bull steepening of 5s30s. Meaningful alternative, about 30%: stocks settle, the haven bid that helped December's auctions leaves, the front end re-prices the dots and the 10Y returns to 5.00 or higher (the BND-35 question, 4.97 on 12/31; its registered 42% from 11/5 stands as written). Tail, about 15%: credit leads, HY through 400 with pulled deals, and the curve rallies and steepens faster. What would change my mind: HY above 400 with a pulled-deal cluster (toward the tail), or a weak 20Y-R on 12/22 (an I′ fire with dealers above their max: the long end cheapens on supply). A funding lapse from 12/12 moves this little directly; it can stop Treasury's daily curve and delay the 12/17 announcement (KB-BND-659).

**The December refunding is three for three (KB-BND-652, 655, 670).** 3Y 12/07 (indirect 70.21 vs I′ 56.92), 10Y-R 12/08 (73.41 vs 64.34, dealers 4.00%, cover 2.64) and 30Y-R 12/10 (70.78 vs 63.89, dealers 8.13%, cover 2.57, high yield 5.300) REGISTERED CLEAN; counter 4; auction-health score held 3 (no rule moves it below 3). The 30Y-R beat its own 11/12 original on every leg (indirect 68.11 → 70.78, dealers 11.39 → 8.13, cover 2.36 → 2.57). BOND's unscored 12/09 view was clean about 70%; the clean branch happened. A risk-off week feeds a haven bid for duration, and a haven bid is not proof that foreign demand came back. No tail is computed (no when-issued published; re-test: each auction's TreasuryDirect record, read by grade_auction.py).

**Credit widened with stocks; it did not lead (KB-BND-677).** HY 360 [12/08] → 365 [12/09] → 376 [12/10], 1bp under the 2026 high 377 [11/25]; five consecutive ICE closes above 350; CCC 1381, IG 97; VIX 20.73 → 26.23 [12/10] (FRED). VX-BND-02 stays 4; 5 needs a shown freeze, and the last read week (to 12/4) was $6.4B, above the $3B line (KB-BND-668). The week to 12/11 count is PENDING: CAM had not posted at 11:14 ET (last week posted 13:33 ET Friday); one news search found no figure; not a zero. VX-BND-07 stays 2: HY is above the 335–360 band and VIX above 20, and the two moved together.

**Dealers did not build twice (KB-BND-675).** FR2004 long end $148.9B [as-of 12/02], −$4.9B from $153.8B [11/25] (7–11Y 32.9, 11–21Y 70.7, >21Y 45.4; the two-bucket sum 116.1, −4.2). By VX-BND-04's rule, quoted: *"two consecutive weekly BUILDS on long-end TOTAL"*: one build then a fall, NOT MET, held 2. Falling stock beside three clean December auctions is the benign-distribution branch of DEALER_CAPACITY's discriminator. BND-36 (≥$156.8B at as-of 12/9, about 12/17) needs +$7.9B in one week. ⚠️ The VX-BND-04 instrument cell names two buckets in words and the 7–11Y key; grades have used the three-bucket column since 8/20 (question to PROME; both readings fall today).

**Japan, BOND's custody leg (KB-BND-676):** foreign official custody Treasuries $2,522.420B [12/09], −$5.647B w/w against the $2,528.067B [12/02] baseline; −$21.121B over two weeks from 11/25. Ordinary: since 2023, 41% of weeks and 24% of two-week spans fell at least as much. No leg names a country; SAM owns whether Tokyo acted; MOF's month-end total (about 12/30) confirms. Next H.4.1 Thu 12/17 (as-of 12/16).

**Treasury curve links (KB-BND-647):** the old `daily-treasury-rates.csv/2026/all?type=…` form answered HTTP 200 for nominal and real at 21:44 ET 12/05, but its newest row was 12/03 while the new endpoints had 12/04. BOND's 12/01 "retired (404)" is corrected to "unreliable (404 on 12/01, a day stale on 12/05)"; use the new endpoints.

## Regime and capital record
<!-- bond-state: thesis=v1.2.13; regime=C-36-TWO-PART@2026-09-01; gate_a=MET@2026-09-10; rearm=MET@2026-09-23; add=DECLINED@WQ-280; kill=MET-REC@2026-10-01; posture=FLAT@2026-10-30 -->
C-36 TWO-PART unchanged; THESIS v1.2.13. **Position FLAT since 10/30** (FORGE 10/30 reconcile, TBT ×10 sold). ⚠️ Book truth: last broker capture 10/30 intraday; FORGE is a stale mirror. WQ280 NO-ADD stands; WQ-592 declined 11/4. Any new expression is a new TERRY card on Will's word. No trade executed or proposed by BOND (TERRY told no card, 11/29 packet); no expiry reminders.

## Current dashboard

| Metric | Dated observation | Source / basis |
|---|---|---|
| Official 2Y/5Y/10Y/20Y/30Y | **4.78 / 4.78 / 4.93 / 5.35 / 5.30% [12/10]** (0/0/+1/0/−1bp); 4.78 / 4.78 / 4.92 / 5.35 / 5.31 [12/09]; 4.83 / 4.85 / 5.01 / 5.42 / 5.38 [12/08]; 2s10s 15bp (+1), 5s30s 52bp (−1) [12/10]. Intraday 12/11 about 11:13 ET (vendor, not par): ^FVX 4.72, ^TNX 4.87, ^TYX 5.26 | [CONF PRIMARY Treasury par CSV, current-month endpoint, read 11:13 ET 12/11]; vendor [EST] |
| Official real 5Y/10Y/30Y | **2.64 / 2.80 / 3.18% [12/10]** (0/−1/0); 2.64 / 2.81 / 3.18 [12/09]; 2.72 / 2.88 / 3.24 [12/08]; real 10Y 2026 high 2.95 [10/05, 12/03] | [CONF PRIMARY Treasury real CSV, read 11:13 ET 12/11] |
| 5Y5Y forward / 10Y breakeven | 2.12 / 2.13% [12/10] | [CONF MIRROR FRED T5YIFR/T10YIE]; 38bp below 2.50 |
| ACM 10Y TP / KW 10Y TP | **0.5948% [12/09]** (−2.0bp; −5.6bp over 5 obs); 0.6150 [12/08] / KW 0.9048% [12/04] | [EST PRIMARY NY Fed / MIRROR FRED]; different models |
| Fed path | FOMC 12/09: +25bp to 4.00–4.25%, 12-0; 2027 median dot 4.625, longer run 3.4 (HENRY via WALTER, KB-BND-666). EFFR 4.14 [12/10]. Strip 12/11 evolving vendor bar (11:12 ET): peak 4.655 Aug-2027 (+51.5bp vs EFFR); 4.730 Sep-2027 on 12/09; mid-2027 to early-2028 −4 to −7.5bp on the day; January about 76% of a 25bp hike. Kalshi January hike 66 (ORACLE 10:15 ET) | [EST CBOT vendor bars, not settlement]; odds are ORACLE's (WQ-671) |
| SRF | **12/02 $2.604B (Treasury about $2.5B) [WALTER 026, KB-BND-628]**; 12/01 $34.010B (Treasury 22.353); 11/30 $41.668B (MBS 80.3%) | [CONF PRIMARY NY Fed via WALTER/LIQUID]; LIQUID owns the verdict (plumbing) |
| HY/CCC/IG OAS | **376 / 1381 / 97bp [12/10]**; 365 / 1369 / 95 [12/09]; 360 / 1359 / 95 [12/08]; 363 / 1364 / 96 [12/07]; 355 / 1358 / 94 [12/04]; 377 / 1417 / 99 [11/25] (2026 high) | [CONF MIRROR-WALLED ICE via FRED, read 11:15 ET 12/11] |
| HY vs 350 | 376 [12/10], 365 [12/09], 360 [12/08], 363 [12/07], 355 [12/04]: five closes above 350; VX-BND-02 4 under WQ-761 A; step-down needs two consecutive closes at or below 350 (WQ-832 B) | [EST] |
| HY primary | week to 12/4 $6.4B, three deals (KB-BND-668); **week to 12/11 PENDING** (CAM not posted at 11:14 ET); no pulled deal named | [EST CAM/Bloomberg repost]; GAP, not zero |
| VIX | **26.23 [12/10]** (FRED), 20.73 [12/09], 21.83 [12/08]; 23.9 intraday 12/11 (vendor) | [EST FRED VIXCLS]; VIOLET owns the close |
| SOFR / EFFR / IORB | **4.15 / 4.14 / 4.15% [12/10]** after the 12/09 hike (SOFR 3.91, EFFR 3.89 [12/09]); SOFR − IORB 0bp | [CONF PRIMARY NY Fed via FRED]; LIQUID owns plumbing |
| FR2004 stock | Long end **$148.9B [as-of 12/02]** (−4.9); 7–11Y 32.9, 11–21Y 70.7, >21Y 45.4; 3–6Y $50.564B (+1.514, WALTER 3dp) | [CONF PRIMARY NY Fed, fr2004_fetch 1dp, read 11:15 ET 12/11] |
| Custody (WMTSECL1) | **$2,522.420B [12/09]**, −$5.647B w/w; $2,528.067B [12/02]; $2,543.541B [11/25] | [CONF MIRROR FRED, read 11:15 ET 12/11] |
| PMMS spread (matched basis) | 7.23 [12/10] − 4.92 [12/09] = **231bp**, above 230: VX-BND-17 1 → 2 (KB-BND-679). BND-37 needs ≤6.97 by 12/31 | [CONF PRIMARY; EST]; WQ-699 A; boot_recompute |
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
| Real 10Y ≥2.50 sustain | MET; 2.81 [12/09 H.15], 31bp through; 2.80 [12/10 Treasury real CSV] |
| OLD auction add re-arm | MET 9/23; add DECLINED WQ280; not met at any print since (5Y 11/24 indirect leg only) |
| WQ291 paired kill | MET-REC 10/1 (closed window). 5Y window (11/24 fire): dealer leg **NOT MET** 12/3 (KB-BND-641); funding window UNGRADED; position flat |
| Inflation anchoring | T5YIFR 2.12 [12/10], 38bp below 2.50 |
| HY marker / 350 line | HY 376 [12/10], five closes above 350: VX-BND-02 4 under WQ-761 A (KB-BND-677); no step-down (WQ-832 B needs two consecutive closes at or below 350) |
| Credit-equity upgrade (WQ-814 A) | NOT MET: HY 376 [12/10] is above the 335–360 band; VIX 26.23 [12/10] above 20. Rule in matrix row 7. |
| CCC escalation | 1381 [12/10] >1200; high 1417 [11/25] |
| 30Y ≥5.00 | run 108 [DGS30 through 12/09, maximal trailing run, boot_recompute 11:12 ET 12/11]; 30Y 5.30 [12/10 Treasury file] keeps it |
| WQ400 Bund disorderly | NOT MET at the 11/27 read (0 of 36 windows; KB-BND-609); not re-read |
| F2 buyback carrier | Ten of ten OFF-THE-RUN through 12/8 (KB-BND-661); next 10–20Y 12/22 (CONDITIONAL on a funding lapse) |
| F1 / F3 | NOT FIRED at the 11/4 QRA; next read 2/3/2027 |

## Convergence Matrix

| # | Target /vector | Score | Status | Key evidence | Upgrade condition |
|---|---|---:|---|---|---|
| 1 | Long end / duration VX-BND-05 / VX-BND-12 / VX-BND-14 | 5 | 🔴🔴 | 30Y 5.30 [12/10], run 108 ≥5.00 [DGS30 through 12/09]; 10Y 4.93 [12/10]; real 10Y 2.80 [12/10] (2.95 [12/03] = 2026 high); ACM 0.5948 [12/09] | Existing top score |
| 2 | Treasury auction health VX-BND-01 / VX-BND-08 / VX-BND-13 | 3 | 🟠 | 3Y 12/7, 10Y-R 12/8 and 30Y-R 12/10 registered clean (30Y-R indirect 70.78, dealer 8.13, cover 2.57) after 2Y and 5Y I′ fires and 7Y clean; counter 4; VX-BND-13 3 (steps down to 2 about 12/24 with no new below-MIN registered print, WQ-761 A) | A registered composition fire resets the counter; second composition failure with a confirmed mechanism leg |
| 3 | Dealer absorption VX-BND-04 / VX-BND-16 | 2 | 🟡 | As-of 12/02 $148.9B, −4.9 after one build to 153.8 [11/25]: no second build (KB-BND-675) | Two consecutive builds again; red = fresh long-end record + composition failure |
| 4 | HY function VX-BND-02 / VX-BND-11 | 4 | 🔴 | HY 376 [12/10], five closes above 350, 1bp under the 2026 high, so 4 under WQ-761 A (KB-BND-677); CCC 1381; primary open: $6.4B in the week to 12/4, above the $3B line (KB-BND-668); week to 12/11 PENDING; no pulled deal named (census GAP) | 4 = HY above 350 at an ICE market-session close (WQ-761 A); 5 = that AND a shown freeze (pulled-deal cluster under the 9/28 definition, or HY weekly issuance under $3B for 2 consecutive weeks). Step-down 4 → 3 after two consecutive closes at or below 350 (WQ-832 B, Will 2026-12-04) |
| 5 | IG function VX-BND-03 / VX-BND-10 | 1 | ⚪ | IG 94 [12/04] | IG 120 / failed syndication |
| 6 | CDX/cash VX-BND-06 | 1 | ⚪ | Proxy not re-read; true CDX unobserved | Confirmed fast-layer lead |
| 7 | Credit-equity VX-BND-07 | 2 | 🟡 | HY 376 [12/10] above the band; VIX 26.23 [12/10] above 20, so NOT MET; on 12/10 credit and equity widened together (S&P −2.91%, HY +11bp), credit not leading | Upgrade to 3 (WQ-814 A, Will 2026-12-02): two consecutive published sessions with ICE BofA US HY OAS (FRED BAMLH0A0HYM2, as first published) from 335 to 360bp inclusive (Band 335 to 360 bp, fixed by Will, WILL_QUEUE 818, 2026-12-02; built as 75 to 100 bp above the 2026 low of 260 bp (8/28); it does not move with a later low or a new year without a new ruling.) and VIOLET's VIX close under 20 on both, with HY rising into the band: the unbroken run of in-band HY closes that contains both sessions began on a session whose previous published HY close was below 335bp, i.e. the band was entered from below, not from above. 'Rising' sentence cleared by PROME 12/2. |

**Composite 18/35 = 5+3+2+4+1+1+2** (unchanged 12/11: HY 376 [12/10] keeps VX-BND-02 at 4, VX-BND-04 held 2 on no second build; 12/09: HY 360 [12/08] kept VX-BND-02 at 4; 12/08: HY 363 [12/07] kept it at 4; 12/07: VX-BND-02 3 → 4 on HY 355 [12/04] under WQ-761 A; it was 17 of 35 from 12/05, 18/35 from 11/25): one 5, one 4, one 3, two 2, two 1. **Clean-auction counter = 4** (WQ-536 A; 7Y 11/25, 3Y 12/7, 10Y-R 12/8, 30Y-R 12/10 clean). Outside composite: VX-BND-13=3, VX-BND-15=2, VX-BND-16=4, VX-BND-17=2 (1 → 2 on 12/11, PMMS spread 231bp over its 230 line, KB-BND-679), VX-BND-18=2, VX-BND-19=3, VX-BND-20=2. WQ-761 A (Will 2026-11-29) encoded 11/29 in `workbook/VX.tsv`; WQ-832 B encoded 12/05 in the same row (KB-BND-645); graded back to 4 on 12/07 (KB-BND-653).

## Exit / falsification

WQ157/WQ291 recommendation MET and executed: the sleeve is flat (TBT sold 10/30). 5Y WQ-291 dealer leg NOT MET 12/3 (KB-BND-641); funding window UNGRADED. Thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding: not met (4.93 / 5.30 [12/10]; the December refunding leg is now clean, KB-BND-670, but both yield legs are far from their lines). Position construction is TERRY's. **OPEN predictions: 3** (BND-35 to 37, none DUE; earliest 12/17; BND-35 needs the 10Y at 4.97 or higher on 12/31, 4.93 [12/10]; BND-36 needs ≥$156.8B at as-of 12/9, $148.9B [as-of 12/02]; BND-37 needs PMMS ≤6.97, 7.23 [12/10]). No 12/9 FOMC curve-shape prediction registered, by decision 11/29 (reason on the 12/9 docket row). VX-BND-09 auction tails remain retired.

## Immediate Catalysts (same event set as docket/CATALYSTS.tsv)

| Date | Obligation |
|---|---|
| 12/7 Mon ✅ | 3Y `91282CSB8` REGISTERED CLEAN (KB-BND-652); ICE 12/4 HY 355: VX-BND-02 → 4 (KB-BND-653) |
| 12/8 Tue ✅ | 10Y-R `91282CRX1` REGISTERED CLEAN (KB-BND-655); ICE 12/7 HY 363, VX-BND-02 stays 4 (KB-BND-656); JGB 30Y AMBIGUOUS per SAM (KB-BND-658); 20–30Y buyback OFF-THE-RUN, $0.910B accepted of $6B (KB-BND-661, F2 read to RED); **closeout runner v5** fixed and tested, clean run waits for a quiet tree (D:L1321) |
| 12/9 Wed ✅ | FOMC +25bp to 4.00–4.25%, 2027 dot 4.625 (KB-BND-666); curve rallied, 2s10s 4bp flatter (KB-BND-665, 667); REGINALD told; Oracle Treasury-leg split (KB-BND-664); runner v6/v7; week-to-12/4 issuance (KB-BND-668) |
| 12/10 Thu ✅ | 30Y-R `912810UY2` REGISTERED CLEAN (KB-BND-670) · CPI (HENRY's; KB-BND-672) · H.4.1 as-of 12/09 custody $2,522.420B, −$5.647B (read 12/11, KB-BND-676) · FR2004 as-of 12/02 $148.9B, no second build, VX-BND-04 held 2 (read 12/11, KB-BND-675) |
| 12/11 Fri | ⏳ HY primary weekly count (CAM, not posted at 11:14 ET) · funding deadline midnight: no law means a lapse from 12/12; Senate cloture on the House stopgap scheduled about 11:45 ET (WALTER 12/11, KB-BND-682); HAWK owns the outcome (D:L1507; KB-BND-659, 680) |
| 12/17 | BND-36 resolves on FR2004 as-of 12/9 · ECB decision · BoJ 12/17–12/18 · freeze 20Y-R 12/22 and 5Y TIPS-R 12/23 bars after the 12/17 announcement · ⚠️ the 12/17 announcement is CONDITIONAL on a federal funding lapse from 12/12 (KB-BND-659) |
| 12/22, 12/23, 12/28, 12/29 | 20Y-R `912810UZ9` · 5Y TIPS-R `91282CRR4` and FRN-R · 2Y and 5Y · 7Y (Treasury tentative schedule, read 12/2) · ⚠️ all CONDITIONAL on a funding lapse from 12/12 (Fiscal Service FY2027 lapse plan not found; KB-BND-659) |
| 12/27 | Re-record the FOMC calendar (90-day rule, record dated 9/28) |
| 12/31 | BND-35, 37 resolve · ⚠️ BND-35 grades on Treasury's 12/31 curve row: CONDITIONAL on a lapse (VOID if none is published); BND-37 unaffected |
| 2027-1/25, 1/27, 2/3, 3/17 | GPFG expert report · January FOMC · February QRA · March FOMC |

Docket check 12/05 21:43 ET: rc 0, coupons verified by CUSIP through 12/15; blind span 12/16–12/26 hand-checked 12/2 against Treasury's Tentative Auction Schedule PDF (20Y-R 12/22, FRN-R and 5Y TIPS-R 12/23, announced 12/17; dated rows exist).

## BOTTOM LINE

Bond yields barely moved when stocks fell about 3% on Thursday 12/10 (10-year 4.93%, 30-year 5.30% at Treasury's close), and this morning they are a few hundredths lower as traders price fewer Fed hikes for 2027. Bond dealers did not keep adding to their long-term Treasury holdings (down $4.9 billion to $148.9 billion in the week to 12/02), so BOND's dealer score stays at 2; foreign central banks' Treasury holdings at the Fed dipped $5.6 billion, an ordinary week. Junk-bond spreads widened with stocks to 3.76 points on 12/10, one hundredth below their 2026 high, so the high-yield score stays at 4 and BOND's overall score at 18 of 35; this week's new junk-bond sales count is not posted yet, and only a freeze in those sales would move the score to 5. BOND holds no position. My working view for the next two weeks: yields stay in a range (10-year 4.80 to 5.00%), with the alternative a move back above 5% if stocks settle. Next: the funding deadline at midnight (HAWK's call), the dealer report and BND-36 on 12/17, and the 20-year sale on 12/22.
