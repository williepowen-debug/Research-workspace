# BOND — Status

**Agent:** BOND · **Domain:** US bond-market structure. **Last session update:** 2026-12-07 13:40 ET, Monday due-row session on PROME's wave (D:L1321), Claude Code `claude-opus-5-5`, spawned by PROME (prome-01): **3Y `91282CSB8` 12/07 REGISTERED CLEAN on bars frozen 11/29: indirect 70.21% vs I′ 56.92, dealer 7.90%, cover 2.74 (above its trailing-12 max 2.72); clean-nominal counter 1 → 2; auction health held 3 (KB-BND-652). HY 355 [12/04] (FRED, first published), one close above 350, so VX-BND-02 returns 3 → 4 under WQ-761 A as written; composite 17 → 18 of 35 (KB-BND-653). Payroll day widened credit (HY +7, CCC +8) while Treasuries rallied and VIX rose to 21.67. Closeout-runner repair (D:L1321) NOT done: the tree is not quiet (WALTER, QUBE, PROME and three sibling desks committing). Inbox 1 → 0. No prediction, gate, token or position moved.** Prior header (12/05) → `archive/2026-12-07_STATUS_rotation.md`; earlier → `archive/2026-12-05_STATUS_rotation.md`. **Last real data refresh: 2026-12-07.**

Frontiers: Treasury par/real CSV **12/04** (read 21:44 ET 12/05, new endpoints, KB-BND-646) · H.15 via FRED **12/03** · ICE credit via FRED **12/04** (first published, read 13:37 ET 12/07) · VIX FRED **12/04** 21.67 · ACM **12/04** · KW **11/27** · fed funds strip **12/04 vendor bars** (captured 21:43 ET 12/05, not settlement) · 5Y5Y and 10Y breakeven FRED **12/04** · PMMS **12/03** 7.21 · FR2004 as-of **11/25** · custody WMTSECL1 **12/02** · TreasuryDirect auctions through **12/07** (3Y) · buyback ops through **12/02** · SRF **12/02** · SOFR **11/24** (not re-read) · FHLB CFR **9/30/2026** · ECB AAA 10Y **11/24** · Bund 10Y **11/27**. Evidence: `analysis/2026-12-07_due-row/`; `analysis/2026-12-05_catchup/`.

## Current judgment

**Payroll day (12/04) rallied the curve almost in parallel; the long end stayed on the path (KB-BND-646).** Treasury par 2Y/5Y/10Y/20Y/30Y 4.79/4.85/5.01/5.42/5.37 (−7/−7/−7/−5/−5bp); real 10Y 2.90 (−5), 10Y breakeven 2.11 (−2); 2s10s 22bp unchanged, 5s30s 50 → 52. Payrolls −6K with −78K of revisions (WALTER 001) was a cold print. Against BOND's unscored cold-print odds (path flattening 35 / soft-jobs steepening 55 / long end breaks 10) the day fell closest to soft-jobs steepening in direction, but small, and the 30Y rallied, so the long end did not break. Fed funds futures moved little: December −0.3bp, Oct-2027 −6bp to 4.700 (+81bp over EFFR 3.89); 12/9 still +25.4bp priced (vendor bars, a size not odds; odds are ORACLE's: about 98 total hike, KB-BND-651). Real 10Y touched 2.95 on 12/03, equal to its 2026 high [10/05], before the rally. One day cannot separate the payroll miss from a haven bid.

**Credit went back up a notch on the 12/04 cell; payroll day widened credit while Treasuries rallied (KB-BND-653).** HY 348 [12/03] → **355 [12/04]**; CCC 1350 → 1358; IG 93 → 94; VIX 18.46 → 21.67 (FRED, first published). VX-BND-02's red (WQ-761 A) is one ICE market-session close above 350, and WQ-832 B added only the step-down, so the score returns **3 → 4**; composite 18/35. It stepped down on 12/05 and back up on the next cell: three sessions, 2 to 5bp either side of the line. VX-BND-07 holds 2: the in-band run 11/30 to 12/04 was entered from above (368 [11/27]) and VIX was above 20 on 12/04. Credit and equity sold off together on the jobs miss; credit did not lead. A fresh warning would be HY above 360 while VIX stays under 20.

**The December refunding opened strong at the front end (KB-BND-652).** 3Y `91282CSB8` $58B, high yield 4.819%: indirect 70.21% of competitive (median 62.55), dealers 7.90% (near the trailing-12 low 7.74), cover 2.74, the highest in its trailing 12. One month after the same tenor fired I′ (11/9, 55.48%). Counter 1 → 2; auction health stays 3 (no written rule moves it below 3). Read it with the backdrop: a haven bid on a risk-off day (NVDA about −8% at the open per ORACLE) favours a 3-year note; it says little about the 10Y and 30Y reopenings, where the demand question lives.

**Dealers rebuilt long-end inventory the week of the 11/24 5Y (KB-BND-642).** FR2004 long end $153.8B [as-of 11/25], +$13.8B, one build, not a record (series max $175.739B [2/25]); VX-BND-04 holds 2; a second build at as-of 12/2 (about 12/10) fires its upgrade leg. BND-36 (≥$156.8B on as-of 12/9) is $3.0B short. The WQ-291 dealer leg for the 11/24 5Y was NOT MET (+$3.119B vs +$8.6B, KB-BND-641); funding window UNGRADED; sleeve flat. The long-end build meets one leg of BOND's SRF reopening test by its letter: a question for LIQUID's funding verdict, not a verdict (KB-BND-619, 642).

**Japan, BOND's custody leg (KB-BND-648):** Fed custody Treasuries for foreign official accounts $2,528.067B [12/02], −$15.474B w/w, +$3.9B over three weeks; no operation reported in the window, and a $15B week is ordinary. This is the baseline for the day Tokyo acts; next read H.4.1 Thu 12/10. No leg names a country; MOF's month-end total (about 12/30) confirms.

**Treasury curve links (KB-BND-647):** the old `daily-treasury-rates.csv/2026/all?type=…` form answered HTTP 200 for nominal and real at 21:44 ET 12/05, but its newest row was 12/03 while the new endpoints had 12/04. BOND's 12/01 "retired (404)" is corrected to "unreliable (404 on 12/01, a day stale on 12/05)"; use the new endpoints.

## Regime and capital record
<!-- bond-state: thesis=v1.2.13; regime=C-36-TWO-PART@2026-09-01; gate_a=MET@2026-09-10; rearm=MET@2026-09-23; add=DECLINED@WQ-280; kill=MET-REC@2026-10-01; posture=FLAT@2026-10-30 -->
C-36 TWO-PART unchanged; THESIS v1.2.13. **Position FLAT since 10/30** (FORGE 10/30 reconcile, TBT ×10 sold). ⚠️ Book truth: last broker capture 10/30 intraday; FORGE is a stale mirror. WQ280 NO-ADD stands; WQ-592 declined 11/4. Any new expression is a new TERRY card on Will's word. No trade executed or proposed by BOND (TERRY told no card, 11/29 packet); no expiry reminders.

## Current dashboard

| Metric | Dated observation | Source / basis |
|---|---|---|
| Official 2Y/5Y/10Y/20Y/30Y | **4.79 / 4.85 / 5.01 / 5.42 / 5.37% [12/04]** (−7/−7/−7/−5/−5bp); 4.86 / 4.92 / 5.08 / 5.47 / 5.42 [12/03]; 4.86 / 4.91 / 5.07 / 5.46 / 5.42 [12/02]; 4.84 / 4.89 / 5.06 / 5.46 / 5.41 [12/01]; 2s10s 22bp, 5s30s 52bp [12/04] | [CONF PRIMARY Treasury par CSV, new endpoints, read 21:44 ET 12/05] |
| Official real 5Y/10Y/30Y | **2.73 / 2.90 / 3.26% [12/04]** (−4/−5/−4); 2.77 / 2.95 / 3.30 [12/03] (real 10Y equals the 2026 high 2.95 [10/05]); 2.72 / 2.91 / 3.28 [12/02]; 10Y breakeven 2.11 [12/04] | [CONF PRIMARY Treasury real CSV, read 21:44 ET 12/05] |
| 5Y5Y forward / 10Y breakeven | 2.10 / 2.11% [12/04] | [CONF MIRROR FRED T5YIFR/T10YIE]; 40bp below 2.50 |
| ACM 10Y TP / KW 10Y TP | **0.6295% [12/04]** (−2.1bp; −4.4bp over 5 obs); 0.6507 [12/03] / KW 0.8733% [11/27] | [EST PRIMARY NY Fed / MIRROR FRED]; different models |
| Fed path | **12/07 evolving bar (13:36 ET): December 4.070, unchanged; Oct-2027 4.700 still the strip peak (+81.0bp).** 12/04 vendor bars: December −0.3bp, 12/9 +25.4bp in-month; Oct-2027 4.700 (−6.0, strip peak, +81.0bp vs EFFR 3.89)**; ORACLE 12/04: total December hike about 98, January +25 55 to 58 (KB-BND-651) | [EST CBOT vendor bars, captured 21:43 ET 12/05, not settlement]; odds are ORACLE's (WQ-671) |
| SRF | **12/02 $2.604B (Treasury about $2.5B) [WALTER 026, KB-BND-628]**; 12/01 $34.010B (Treasury 22.353); 11/30 $41.668B (MBS 80.3%) | [CONF PRIMARY NY Fed via WALTER/LIQUID]; LIQUID owns the verdict (plumbing) |
| HY/CCC/IG OAS | **355 / 1358 / 94bp [12/04]**; 348 / 1350 / 93 [12/03]; 348 / 1346 / 94 [12/02]; 351 / 1353 / 95 [12/01]; 360 / 1371 / 96 [11/30]; 368 / 1409 / 97 [11/27]; 377 / 1417 / 99 [11/25] (2026 high) | [CONF MIRROR-WALLED ICE via FRED, first published, read 13:37 ET 12/07]; 11/26 cell = holiday carry |
| HY vs 350 | 355 [12/04]: one close above 350 after 348 [12/02] and 348 [12/03]; VX-BND-02 4 under WQ-761 A (3 from 12/05 to 12/07 under WQ-832 B) | [EST] |
| HY primary | week to 11/20 more than $7B; November more than $19B through 11/19; no pulled deal named | [EST CAM/Bloomberg repost]; GAP, not zero |
| VIX | **21.67 [12/04]** (FRED), 18.46 [12/03], 18.38 [12/02] | [EST FRED VIXCLS]; VIOLET owns the close |
| SOFR / EFFR / IORB | 3.94 / 3.88 / 3.90% [11/24]; EFFR 3.89 [12/03] (rates_context anchor) | [CONF PRIMARY NY Fed via FRED]; SOFR not re-read |
| FR2004 stock | Long end $153.8B [as-of 11/25] (+13.8); 7–11Y 33.5, 11–21Y 73.4, >21Y 46.9; 3–6Y $49.050B (+3.119) | [CONF PRIMARY NY Fed, fr2004_fetch 1dp; 3–6Y 3dp] |
| Custody (WMTSECL1) | **$2,528.067B [12/02]**, −$15.474B w/w; $2,543.541B [11/25]; $2,524.189B [11/11] | [CONF MIRROR FRED, first published 12/03] |
| PMMS spread (matched basis) | 7.21 [12/03] − 5.07 [12/02] = 214bp, inside 180–230. BND-37 needs ≤6.97 by 12/31 | [CONF PRIMARY; EST]; WQ-699 A; boot_recompute |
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

No tail is computed: Treasury publishes no when-issued yield. **December refunding bars:** 3Y `91282CSB8` 12/7 graded CLEAN on its 11/29 bars (row above). **10Y-R `91282CRX1` 12/8 ($39B) FROZEN 12/3** (I′ 64.34, OLD 61.23/13.38, cover 2.39; `registry/auction_bars/2026-12-08_91282CRX1.json`, grader-accepted) · **30Y-R `912810UY2` 12/10 ($22B) FROZEN 12/3** (I′ 63.89, OLD 59.95/14.74, cover 2.30; `registry/auction_bars/2026-12-10_912810UY2.json`, grader-accepted). Frozen after the 12/3 announcement; same as the 11/29 preview (KB-BND-605). The remaining two grade REGISTERED.

## Gates and derived statistics

| Existing gate | Dated state |
|---|---|
| Real 10Y ≥2.50 sustain | MET; 2.95 [12/03 H.15], 45bp through; 2.90 [12/04 Treasury real CSV] |
| OLD auction add re-arm | MET 9/23; add DECLINED WQ280; not met at any print since (5Y 11/24 indirect leg only) |
| WQ291 paired kill | MET-REC 10/1 (closed window). 5Y window (11/24 fire): dealer leg **NOT MET** 12/3 (KB-BND-641); funding window UNGRADED; position flat |
| Inflation anchoring | T5YIFR 2.10 [12/04], 40bp below 2.50 |
| HY marker / 350 line | HY 355 [12/04] above 350: VX-BND-02 3 → 4 under WQ-761 A (KB-BND-653); it had stepped 4 → 3 on 348 [12/02] and 348 [12/03] under WQ-832 B (KB-BND-645) |
| Credit-equity upgrade (WQ-814 A) | NOT MET: the in-band run (11/30–12/04) was entered from above (368 [11/27]); VIX 21.67 [12/04] above 20. Rule in matrix row 7. |
| CCC escalation | 1358 [12/04] >1200; high 1417 [11/25] |
| 30Y ≥5.00 | 120 of 231 2026 sessions, run 104 [DGS30 through 12/03, maximal trailing run, boot_recompute]; 30Y 5.37 [12/04 Treasury file] keeps it |
| WQ400 Bund disorderly | NOT MET at the 11/27 read (0 of 36 windows; KB-BND-609); not re-read |
| F2 buyback carrier | Nine of nine OFF-THE-RUN through 12/2; next 20–30Y 12/8, 10–20Y 12/22 |
| F1 / F3 | NOT FIRED at the 11/4 QRA; next read 2/3/2027 |

## Convergence Matrix

| # | Target /vector | Score | Status | Key evidence | Upgrade condition |
|---|---|---:|---|---|---|
| 1 | Long end / duration VX-BND-05 / VX-BND-12 / VX-BND-14 | 5 | 🔴🔴 | 30Y 5.37 [12/04], run 104 ≥5.00; 10Y 5.01; real 10Y 2.90 (2.95 [12/03] = 2026 high); ACM 0.6507 [12/03] | Existing top score |
| 2 | Treasury auction health VX-BND-01 / VX-BND-08 / VX-BND-13 | 3 | 🟠 | 3Y 12/7 registered clean (indirect 70.21, cover 2.74) after 2Y and 5Y I′ fires and 7Y clean; counter 2; VX-BND-13 3 (steps down to 2 about 12/24 with no new below-MIN registered print, WQ-761 A) | A registered composition fire resets the counter; second composition failure with a confirmed mechanism leg |
| 3 | Dealer absorption VX-BND-04 / VX-BND-16 | 2 | 🟡 | As-of 11/25 $153.8B, +13.8 (one build) | Two consecutive builds again; red = fresh long-end record + composition failure |
| 4 | HY function VX-BND-02 / VX-BND-11 | 4 | 🔴 | HY 355 [12/04], one close above 350, so 3 → 4 under WQ-761 A (graded 12/07; KB-BND-653); it was 3 from 12/05 on 348 [12/02] and 348 [12/03] (WQ-832 B); CCC 1358; primary open (no freeze shown) | 4 = HY above 350 at an ICE market-session close (WQ-761 A); 5 = that AND a shown freeze (pulled-deal cluster under the 9/28 definition, or HY weekly issuance under $3B for 2 consecutive weeks). Step-down 4 → 3 after two consecutive closes at or below 350 (WQ-832 B, Will 2026-12-04) |
| 5 | IG function VX-BND-03 / VX-BND-10 | 1 | ⚪ | IG 94 [12/04] | IG 120 / failed syndication |
| 6 | CDX/cash VX-BND-06 | 1 | ⚪ | Proxy not re-read; true CDX unobserved | Confirmed fast-layer lead |
| 7 | Credit-equity VX-BND-07 | 2 | 🟡 | HY 351 / 348 / 348 / 355 [12/01–12/04] in band; VIX 21.67 [12/04] above 20 and the run was entered from above, so NOT MET; credit and equity widened together on 12/04, credit not leading | Upgrade to 3 (WQ-814 A, Will 2026-12-02): two consecutive published sessions with ICE BofA US HY OAS (FRED BAMLH0A0HYM2, as first published) from 335 to 360bp inclusive (Band 335 to 360 bp, fixed by Will, WILL_QUEUE 818, 2026-12-02; built as 75 to 100 bp above the 2026 low of 260 bp (8/28); it does not move with a later low or a new year without a new ruling.) and VIOLET's VIX close under 20 on both, with HY rising into the band: the unbroken run of in-band HY closes that contains both sessions began on a session whose previous published HY close was below 335bp, i.e. the band was entered from below, not from above. 'Rising' sentence cleared by PROME 12/2. |

**Composite 18/35 = 5+3+2+4+1+1+2** (12/07: VX-BND-02 3 → 4 on HY 355 [12/04] under WQ-761 A; it was 17 of 35 from 12/05, 18/35 from 11/25): one 5, one 4, one 3, two 2, two 1. **Clean-auction counter = 2** (WQ-536 A; 3Y 12/7 clean). Outside composite: VX-BND-13=3, VX-BND-15=2, VX-BND-16=4, VX-BND-17=1, VX-BND-18=2, VX-BND-19=3, VX-BND-20=2. WQ-761 A (Will 2026-11-29) encoded 11/29 in `workbook/VX.tsv`; WQ-832 B encoded 12/05 in the same row (KB-BND-645); graded back to 4 on 12/07 (KB-BND-653).

## Exit / falsification

WQ157/WQ291 recommendation MET and executed: the sleeve is flat (TBT sold 10/30). 5Y WQ-291 dealer leg NOT MET 12/3 (KB-BND-641); funding window UNGRADED. Thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding: not met (5.01 / 5.37 [12/04]). Position construction is TERRY's. **OPEN predictions: 3** (BND-35 to 37, none DUE; earliest 12/17). No 12/9 FOMC curve-shape prediction registered, by decision 11/29 (reason on the 12/9 docket row). VX-BND-09 auction tails remain retired.

## Immediate Catalysts (same event set as docket/CATALYSTS.tsv)

| Date | Obligation |
|---|---|
| 12/7 Mon ✅ | 3Y `91282CSB8` REGISTERED CLEAN (KB-BND-652); ICE 12/4 HY 355: VX-BND-02 → 4 (KB-BND-653). **Closeout-runner repair (DOCKET line 1321)**: NOT done 12/05 or 12/07 (tree not quiet both days); the two defects (splitlines separators; startswith over-match) stay open, CATO's 12/05 reproduce script is the acceptance check |
| 12/8 Tue | 10Y-R `91282CRX1` $39B (I′ 64.34) · 20–30Y buyback op · JGB 30Y auction (SAM) |
| 12/9 Wed | December FOMC + SEP, 2:00 PM ET |
| 12/10 Thu | 30Y-R `912810UY2` $22B (I′ 63.89) · H.4.1 as-of 12/09: custody vs $2,528.067B · about 12/10 FR2004 as-of 12/2 (a second long-end build fires VX-BND-04's upgrade leg) |
| 12/17 | BND-36 resolves on FR2004 as-of 12/9 · ECB decision · BoJ 12/17–12/18 · freeze 20Y-R 12/22 and 5Y TIPS-R 12/23 bars after the 12/17 announcement |
| 12/22, 12/23, 12/28, 12/29 | 20Y-R `912810UZ9` · 5Y TIPS-R `91282CRR4` and FRN-R · 2Y and 5Y · 7Y (Treasury tentative schedule, read 12/2) |
| 12/27 | Re-record the FOMC calendar (90-day rule, record dated 9/28) |
| 12/31 | BND-35, 37 resolve |
| 2027-1/25, 1/27, 2/3, 3/17 | GPFG expert report · January FOMC · February QRA · March FOMC |

Docket check 12/05 21:43 ET: rc 0, coupons verified by CUSIP through 12/15; blind span 12/16–12/26 hand-checked 12/2 against Treasury's Tentative Auction Schedule PDF (20Y-R 12/22, FRN-R and 5Y TIPS-R 12/23, announced 12/17; dated rows exist).

## BOTTOM LINE

Treasury's 3-year auction on 12/07 went well: investors bidding through banks (mostly foreign and fund money) took 70% of it, dealers had to take only 8%, and demand was the strongest of the past year for that maturity. That is the second clean auction in a row on BOND's counter, but a safe-haven day (stocks falling) helps a short note, so it says little yet about the 10-year and 30-year sales on 12/08 and 12/10. Junk-bond spreads rose to 3.55 points on Friday 12/04, back over the 3.50 line, so the high-yield score returns from 3 to 4 and BOND's overall score from 17 to 18 of 35; credit widened while Treasuries rallied on the weak jobs report. BOND holds no position. Next tests: the 10-year and 30-year auctions against locked bars, the Fed on 12/09 (a quarter-point rise almost fully priced), and the 12/10 dealer-inventory data.
