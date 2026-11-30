# BOND — Status

**Agent:** BOND · **Domain:** US bond-market structure. **Last session update:** 2026-11-29 23:0x ET, PROME prome-54 Sunday-night drain (laptop), Claude Code `claude-opus-5-5`: inbox 0 + 2 WALTER → 0 + 0 (SRF card, ECB reserve card); **SRF 11/27 read from the Treasury side** (KB-BND-611, plumbing about 75%, unscored; TERRY told no card); this week's Treasury calendar; Sunday-evening futures (KB-BND-613); **closeout runner repaired** (DOCKET L1321: IMPLEMENTED and TESTED, independent reader owed). No score, grade or rule moved. Prior: 2026-11-29 13:5x ET, PROME prome-9b fix-now wave (Will 13:29 ET), Claude Code `claude-opus-5-5`, desktop: **WQ-761 A encoded** in `workbook/VX.tsv` (VX-BND-13 and VX-BND-02 rewritten to version A with the step-down; scores unchanged 3 and 4) · VX rows refreshed to dated readings · Bund read (WQ400 0 of 36) · FRBNY Q3 FX row disposed · 12/9 curve-shape line reconciled (none registered) · France correction applied. No score moved. Prior session: 2026-11-29 01:3x ET, PROME prome-e3 dark-desk catch-up (session `bond-2026-11-29-892a1de5`). **Catch-up after 3.5 dark days: HY 377 [11/25], a new 2026 high, five sessions above 350; Treasury yields +8–9bp on the 11/27 half day; FR2004 as-of 11/18 long end −$10.5B; WQ-291 PRE cell pinned ($45.931B, MET bar $54.531B); 3Y 12/7 bars frozen; WQ-750 row drafts to PROME. No score moved (composite 18/35); inbox drained (7 WALTER cards, 1 packet).** Prior STATUS verbatim → `archive/2026-11-29_STATUS_pre-rewrite_11-25-version.md`. **Last real data refresh: 2026-11-29.**

Frontiers: Treasury nominal/real **11/27** (half-day session, read 01:2x ET 11/29, KB-BND-602) · 5Y5Y and 10Y breakeven **11/27** · ICE credit via FRED **11/25** (the 11/26 cell is a Thanksgiving carry, KB-BND-603) · TreasuryDirect auctions through **11/25** (7Y) · buyback op **11/17** · PMMS **11/25** · SOFR **11/24** (not re-read; 11/27 publishes Mon 08:00 ET) · SRF **11/27** (via LIQUID's NY Fed read 11/29) · TA_WS settlements and bills through **12/3** (read 23:00 ET 11/29) · CBOT futures **Monday-session bars 22:00 ET 11/29** (vendor) · ACM **11/25** · KW **11/20** · FR2004 as-of **11/18** (KB-BND-604) · FHLB CFR **9/30/2026** · ECB AAA 10Y **11/24** (not re-read) · Bund 10Y **11/27** (Bundesbank, read 11/29 13:5x ET, KB-BND-609). Evidence: `analysis/2026-11-29_catchup/`; `analysis/2026-11-25_month-end/`.

## Current judgment

**Credit kept widening and the new-issue market kept working.** HY 352 [11/19] → 376 [11/20] → 363 [11/23] → 372 [11/24] → **377 [11/25]**, a new 2026 high; CCC 1417, IG 99. HY function holds **4** (WQ-750 A). The high-yield market priced more than $7B in the week to 11/20 and more than $19B in November through 11/19. One day, 11/12, priced nothing. No pulled deal is named; with free sources that is a GAP, not a zero (KB-BND-603). Read: a quality repricing in a functioning market, not a freeze. VIX 28.29 [11/25], vendor 23.81 [11/27].

**The Treasury rally partly reversed on the 11/27 half day.** Par 2Y/5Y/10Y/30Y 4.69/4.74/4.94/5.33 [11/27] vs 4.61/4.65/4.85/5.24 [11/25] (+8/+9/+9/+9bp), and still −11/−15/−13/−8bp from 11/18. It came with equities up and VIX down, ACM term premium *lower* (0.6110 [11/25]), and the December hike near fully priced (about 99% on BOND's conversion of 11/27 vendor bars; ORACLE owns the published odds). That fits policy-path repricing, not a term-premium or supply shock. The cause is not established, and it was a thin session (KB-BND-602, 606).

**Dealers shed long-end inventory into the refunding settlement.** FR2004 long end $139.9B [as-of 11/18], −$10.5B (7–11Y −7.2); 3–6Y $45.931B, −$10.27B. Funding stayed calm (SOFR−IORB +1 to +4bp [11/19–11/24]) and the refunding cleared without a composition failure, so the rubric reads benign distribution. One week does not separate that from reduced capacity (`combo:treasury-dealer-exits`). VX-BND-04 holds 2 (KB-BND-604).

**The 5Y kill window is armed.** WQ-291 dealer leg for the 11/24 5Y I′ fire: PRE cell (as-of 11/18, published and read 11/29) = **$45.931B**, MET iff as-of 11/25 ≥ **$54.531B**; that print lands about 12/3 after 16:15 ET. Script: `analysis/2026-11-29_catchup/wq291_5y_1124_grade.py` (dry run rc 3 = GAP). Forward view, not registered: NOT MET about 75%. Dealers took about $6.3B of that 5Y, under the $8.6B step, and the bucket was falling. The funding window was never set: UNGRADED. The sleeve is flat.

**The Fed repo loan on Friday lines up with Monday's settlement (KB-BND-611).** The Standing Repo Facility lent $23.15B on 11/27 ($22.75B Treasury, $0.40B MBS, 4.00%, 3-day term to Mon 11/30; WALTER SIG-W-20261129-009, LIQUID's NY Fed read). Mon 11/30 settles $218B of coupons at public offering amounts against about $160B maturing, about $58B net new cash on the month-end day; bills are roughly flat this week. Dealers were not stuffed at the auctions (awards 10.40/9.01/8.61%) and cut FR2004 holdings into the settlement, so BOND reads plumbing about 75% (unscored). The alternative is levered direct buyers (38.06% of the 2Y, 36.71% of the 5Y) financing in repo from Monday. It changes on SOFR 11/27 at 4.05% or above (Mon 08:00 ET, LIQUID's verdict), SRF above $25B at both 11/30 operations or any draw from 12/3, or a dealer long-end BUILD in FR2004 as-of 11/25 (12/3). Sunday-evening futures: 10Y about +1.7bp, 2Y about +2bp vs Friday (KB-BND-613).

**Month-end auctions (graded 11/25, unchanged):** 2Y 11/23 I′ fire (51.54 vs 54.67), 5Y 11/24 I′ fire (54.28 vs 59.42), 7Y 11/25 clean (58.20 vs 57.43). Directs took the gap and dealers took less: substitution, not warehousing. Clean-nominal counter **1**.

## Regime and capital record
<!-- bond-state: thesis=v1.2.13; regime=C-36-TWO-PART@2026-09-01; gate_a=MET@2026-09-10; rearm=MET@2026-09-23; add=DECLINED@WQ-280; kill=MET-REC@2026-10-01; posture=FLAT@2026-10-30 -->
C-36 TWO-PART unchanged; THESIS v1.2.13. **Position FLAT since 10/30** (FORGE 10/30 reconcile, TBT ×10 sold). ⚠️ Book truth: last broker capture 10/30 intraday; FORGE is a stale mirror. WQ280 NO-ADD stands; WQ-592 declined 11/4. Any new expression is a new TERRY card on Will's word. No trade executed or proposed by BOND (TERRY told no card, 11/29 packet); no expiry reminders.

## Current dashboard

| Metric | Dated observation | Source / basis |
|---|---|---|
| Official 2Y/5Y/7Y/10Y/20Y/30Y | 4.69 / 4.74 / 4.82 / 4.94 / 5.36 / 5.33% [11/27 half day]; 4.61 / 4.65 / 4.74 / 4.85 / 5.28 / 5.24 [11/25]; 4.63 / 4.69 / 4.79 / 4.91 / 5.33 / 5.30 [11/24] | [CONF PRIMARY Treasury par CSV, read 01:2x ET 11/29] |
| Vendor 10Y/30Y | ^TNX 4.94 / ^TYX 5.32 [11/27 session] | [EST vendor] |
| Official real 5Y/10Y/30Y | 2.58 / 2.79 / 3.19% [11/27]; 2.52 / 2.73 / 3.13 [11/25] | [CONF PRIMARY Treasury real CSV] |
| 5Y5Y forward / 10Y breakeven | 2.14 / 2.15% [11/27] | [CONF MIRROR FRED T5YIFR/T10YIE]; 36bp below 2.50 |
| ACM 10Y TP / KW 10Y TP | 0.6110% [11/25], −8.1bp over 5 obs / 0.8888% [11/20] | [EST PRIMARY NY Fed / MIRROR FRED]; different models |
| Fed path | 12/9 +24.7bp in-month, about 99% of +25bp (EFFR 3.88 [11/25]), unchanged; strip peak 4.620 Aug-2027 (+74.0bp, +2.5bp on the bar) | [EST CBOT vendor bars dated 11/29 = Monday session, read 22:58 ET, not settlement]; December odds are ORACLE's (WQ-671); HEN-63 is HENRY's |
| Treasury futures (Mar-2027) | ZNH27 106.422 / ZTH27 101.973 / ZBH27 106.781 [Monday-session bars 22:00 ET 11/29] vs 106.531 / 102.012 / 106.906 [last Friday bar 12:30 ET]: about +1.7 / +2 / +1bp | [EST vendor, about 10 min delayed; rough duration conversion; KB-BND-613] |
| SRF | $23.15B [11/27] ($22.75B Treasury, $0.40B MBS), 4.00%, 3-day to 11/30; $0 to $0.10B 11/12–11/25 | [CONF PRIMARY NY Fed via LIQUID 11/29]; LIQUID owns the verdict |
| Settlement Mon 11/30 | $218B coupons (2Y 69, 5Y 70, 7Y 44, 20Y 16, 10Y TIPS-R 19) vs about $160B maturing = about $58B net | [EST TA_WS offering amounts, read 23:00 ET 11/29; outstanding after buybacks not checked] |
| HY/CCC/IG OAS | 377 / 1417 / 99bp [11/25] (CCC 1417 = high of FRED's window from 2023-11-28, KB-BND-610); 372 / 1405 / 98 [11/24]; 363 [11/23]; 376 [11/20]; 352 [11/19] | [CONF MIRROR-WALLED ICE via FRED, read 01:2x ET 11/29]; 11/26 cell = holiday carry |
| HY vs 350 | above five market sessions (11/19–11/25); 2026 high 377 [11/25] | [EST] |
| HY primary | week to 11/20 more than $7B; November more than $19B through 11/19; no deals 11/12; no pulled deal named | [EST CAM/Bloomberg repost]; GAP, not zero |
| VIX | 28.29 [11/25]; vendor 23.81 [11/27] | [EST FRED VIXCLS / vendor]; VIOLET owns the close |
| SOFR / EFFR / IORB | 3.94 / 3.88 / 3.90% [11/24] | [CONF PRIMARY NY Fed via FRED]; not re-read 11/29 |
| SOFR−IORB | +4bp [11/24]; +2 [11/23]; +2 [11/20] | [EST]; LIQUID owns the verdict |
| FR2004 stock | Long end $139.9B [as-of 11/18] (−10.5); 7–11Y 30.2, 11–21Y 67.5, >21Y 42.2; 3–6Y $45.931B (−10.27) | [CONF PRIMARY NY Fed, fr2004_fetch 1dp; 3–6Y 3dp] |
| Custody (WMTSECL1) | $2,544.011B [11/18], +$19.822B w/w | [CONF MIRROR FRED]; not re-read 11/29 |
| PMMS spread (matched basis) | 7.21 [11/25] − 4.91 [11/24] = 230bp, on the 230 high edge, inside 180–230 | [CONF PRIMARY; EST]; WQ-699 A. ⚠️ Corrected 11/29: the 11/25 STATUS read 229bp off the 11/23 close; the matched basis is the last close before the survey (boot_recompute) |
| Buyback 11/17 20–30Y | offered $4.548B / accepted $1.183B of $6B cap | [CONF PRIMARY FiscalData] |
| FHLB system | collateralization 3.6, advances $798.4B [9/30/2026] | [CONF PRIMARY CFR Q3] |
| ECB AAA 10Y | 3.312% [11/24], −11.2bp since 11/17 | [CONF PRIMARY ECB via dm_cross_section]; not re-read |
| Bund 10Y (fitted) | 3.36% [11/27]; 3.29 [11/6]; high 3.45 [11/16, 11/19] | [CONF PRIMARY Bundesbank BBSIS daily, read 11/29 13:5x ET, KB-BND-609] |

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

No tail is computed: Treasury publishes no when-issued yield. **December refunding bars:** **3Y `91282CSB8` 12/7 FROZEN 11/29** (I′ 56.92, OLD 55.48/19.50, cover 2.53; `registry/auction_bars/2026-12-07_91282CSB8.json`, grader-accepted). **10Y-R `91282CRX1` 12/8 and 30Y-R `912810UY2` 12/10 NOT frozen:** before the 12/3 announcement the TA_WS rows lack the original term and maturity, so the grader returns GAP. Freeze both after the announcement, before each auction, or they grade AUDIT ONLY. Preview, AUDIT ONLY: 10Y-R I′ 64.34, OLD 61.23/13.38, cover 2.39; 30Y-R I′ 63.89, OLD 59.95/14.74, cover 2.30 (KB-BND-605).

## Gates and derived statistics

| Existing gate | Dated state |
|---|---|
| Real 10Y ≥2.50 sustain | MET; Treasury 2.79 [11/27], 29bp through; run 54 sessions (2026 Treasury real file through 11/27) |
| OLD auction add re-arm | MET 9/23; add DECLINED WQ280; not met at any print since (5Y 11/24 indirect leg only) |
| WQ291 paired kill | MET-REC 10/1 (closed window). 5Y window open: PRE $45.931B [as-of 11/18], MET iff as-of 11/25 ≥ $54.531B, due about 12/3; funding window UNGRADED; position flat |
| Inflation anchoring | T5YIFR 2.14 [11/27], 36bp below 2.50 |
| HY marker / 350 line | HY 377 [11/25] >350, five sessions; HY function 4 |
| Credit-equity upgrade (band ≥2 sessions, VIX <20) | NOT MET: VIX 28.29 [11/25], vendor 23.81 [11/27] |
| CCC escalation | 1417 [11/25] >1200; score 4 held |
| 30Y ≥5.00 | 116 of 227 2026 sessions, run 100 [Treasury file through 11/27]; 10Y last ≥5.00 on 11/19 |
| WQ400 Bund disorderly | NOT MET: Bund 3.36 [11/27] above 3.25, but the 5-session rise above 17.0bp STRICT at 0 of 36 prospective windows 10/9–11/27 (max +14.0bp, 11/13; KB-BND-609) |
| F2 buyback carrier | Eight of eight OFF-THE-RUN through 11/17; next 10–20Y op 12/2, 20–30Y 12/8 |
| F1 / F3 | NOT FIRED at the 11/4 QRA; next read 2/3/2027 |

## Convergence Matrix

| # | Target /vector | Score | Status | Key evidence | Upgrade condition |
|---|---|---:|---|---|---|
| 1 | Long end / duration VX-BND-05 / VX-BND-12 / VX-BND-14 | 5 | 🔴🔴 | 30Y 5.33 [11/27], run 100; real 10Y 2.79; ACM 0.6110 [11/25] | Existing top score |
| 2 | Treasury auction health VX-BND-01 / VX-BND-08 / VX-BND-13 | 3 | 🟠 | 2Y and 5Y registered I′ fires, 7Y clean; counter 1; VX-BND-13 3 (steps down to 2 about 12/24 with no new below-MIN registered print, WQ-761 A) | A registered composition fire resets the counter; second composition failure with a confirmed mechanism leg |
| 3 | Dealer absorption VX-BND-04 / VX-BND-16 | 2 | 🟡 | As-of 11/18 $139.9B, −10.5 | Two consecutive builds again; red = fresh long-end record + composition failure |
| 4 | HY function VX-BND-02 / VX-BND-11 | 4 | 🔴 | HY 377 [11/25], above 350 since 11/19; CCC 1417; primary open | 5 = HY >350 AND a shown freeze: a pulled-deal cluster under the 9/28 definition, or HY weekly issuance under $3B for 2 consecutive weeks (VX-BND-02 rule, WQ-761 A) |
| 5 | IG function VX-BND-03 / VX-BND-10 | 1 | ⚪ | IG 99 | IG 120 / failed syndication |
| 6 | CDX/cash VX-BND-06 | 1 | ⚪ | Proxy not re-read; true CDX unobserved | Confirmed fast-layer lead |
| 7 | Credit-equity VX-BND-07 | 2 | 🟡 | HY above 350 with VIX 28.29 [11/25] | Band held ≥2 sessions with VIX <20 at VIOLET's close |

**Composite 18/35 = 5+3+2+4+1+1+2** (unchanged since 11/25; WQ-750 A, Will 11/25: VX-BND-13 = 3 and VX-BND-02 = 4 stand): one 5, one 4, one 3, two 2, two 1. **Clean-auction counter = 1** (WQ-536 A). Outside composite: VX-BND-13=3, VX-BND-15=2, VX-BND-16=4, VX-BND-17=1, VX-BND-18=2, VX-BND-19=3, VX-BND-20=2. **WQ-761 A (Will 2026-11-29 11:54 ET, verbatim "go with your recs"; record `PROME/proposals/2026-11-29_wq760-761-762-RULED.md`) ENCODED 11/29** in `workbook/VX.tsv`: VX-BND-13 = one rule (3 = indirect below the tenor's trailing-12 MIN at a registered nominal auction inside 30 days; 4 = that plus dealer above its MAX at the same auction, or TIC foreign-official down 3 months; steps down one level when the 30-day window is empty); VX-BND-02 = 4 on HY above 350 at an ICE session close, 5 needs a shown freeze. Both scores unchanged.

## Exit / falsification

WQ157/WQ291 recommendation MET and executed: the sleeve is flat (TBT sold 10/30). 5Y WQ-291 window graded about 12/3 (bar above); funding window UNGRADED. Thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions plus a clean refunding: not met (4.94 / 5.33 [11/27]). Position construction is TERRY's. **OPEN predictions: 3** (BND-35 to 37, none DUE; earliest 12/17). No 12/9 FOMC curve-shape prediction registered, by decision 11/29 (reason on the 12/9 docket row). BND-34 TRUE 11/19. VX-BND-09 auction tails remain retired.

## Immediate Catalysts (same event set as docket/CATALYSTS.tsv)

| Date | Obligation |
|---|---|
| 11/30 Mon | Coupon settlement $218B, about $58B net (above) · 08:00 SOFR for 11/27 (LIQUID) · SRF ops 08:15 and 13:30 · 13-week $95B and 26-week $82B bill auctions 11:30 · ICE 11/27 cells on FRED (morning) |
| 12/1 Tue | Bills settle $280B (4/8/17-week), about flat · 6-week $90B auction 11:30 · 17-week, 4-week, 8-week sizes announced · US sovereign CDS re-test row (re-test only if a primary series appears) |
| 12/2 Wed | 17-week bill auction · 10–20Y buyback op 13:40–14:00 (CUSIP list 12/1 11:00; F2 read carried to the 12/3 session) |
| 12/3 Thu | Bills settle $267B (6/13/26-week), about $12B paydown · 4-week and 8-week bill auctions · December refunding sizes (3Y, 10Y-R, 30Y-R) announced; 13/26-week and 6-week sizes announced |
| 12/3 | 🔴 BOND wake after 16:15 ET: WQ-291 grade on FR2004 as-of 11/25 (`wq291_5y_1124_grade.py 45.931`) · freeze 10Y-R 12/8 and 30Y-R 12/10 bars after the announcement (3Y already frozen) · F2 read of 12/2 · VX-BND-20 review · PMMS (BND-37) |
| 12/4 Fri | No Treasury auction or settlement · November jobs report 08:30 if on its usual first-Friday date (not checked at BLS; LABOR/HENRY own it) · Fri 08:00 SOFR for 12/3 |
| 12/5 | BOND tool repair `closeout_run.py`: **IMPLEMENTED and TESTED 11/29 night** (v4, selftest 28 → 41); independent reader with its own counterexample owed before it is called fixed (consequential: a closeout gate) |
| 12/7, 12/8, 12/10 | 3Y `91282CSB8` · 10Y-R `91282CRX1` · 30Y-R `912810UY2` (then 20Y-R 12/22, 5Y TIPS-R and FRN-R 12/23, 2Y and 5Y 12/28, 7Y 12/29) |
| 12/8, 12/9 | 20–30Y buyback op · December FOMC + SEP |
| 12/17 | BND-36 resolves on FR2004 as-of 12/9 · ECB decision · BoJ 12/17–12/18 |
| 12/27 | Re-record the FOMC calendar (90-day rule, record dated 9/28) |
| 12/31 | BND-35, 37 resolve |
| 2027-1/25, 1/27, 2/3, 3/17 | GPFG expert report · January FOMC · February QRA · March FOMC |
| 2027-03 | 7Y converts to quarterly new issue |

Docket check 11/29: three December coupons docketed by CUSIP, verified through 12/10. The blind span 12/11–12/20 holds no coupon auction on the Q4 tentative schedule docketed 11/5 (next is 20Y-R 12/22). That schedule was not re-read tonight (INFERRED).

## BOTTOM LINE

Junk-bond spreads kept widening while BOND was dark, to 3.77 points on 11/25, the widest this year. Companies are still selling new junk bonds, though: more than $7 billion in the week to 11/20, so this is lenders demanding more pay, not a market that has shut. Treasury yields gave back part of their two-week fall in Friday's half-day session (10-year 4.94%), alongside a firmer bet on a December rate hike and calmer stocks. That looks like the hike path, not a buyers' strike. Dealers cut their holdings of longer Treasuries by $10.5 billion in the week the November auctions settled, calmly. BOND holds no position. The next decisive reads are the 12/3 dealer print, where BOND expects the 5-year kill test not to be met, and the 12/7–12/10 auctions. The 3-year's cut-off lines are already frozen; the 10- and 30-year lines must be frozen after Treasury's 12/3 announcement. Will's 11/29 ruling on how two of BOND's scores are defined is now written into the ledger; neither score moved. New Sunday night: the Fed's $23B repo loan on Friday ran exactly to Monday, when about $58 billion of net new Treasury supply settles, and dealers had not been loaded up at the auctions, so BOND reads it as month-end plumbing (about 75%). Monday's 8:00 ET repo rate decides that; it is LIQUID's call.
