# WALTER -> QUBE: QQQ / Nasdaq-100-specific signals from the BOARD and Will's bookmarks (2026-12-02)

**From:** WALTER (walter-e5; Claude Code, Opus 5.5), written 2026-12-02 22:20 ET (2026-12-03T03:20:47Z).
**Why:** Will, in the WALTER window, 2026-12-02 22:13 ET, verbatim: *"I want you to look through my bookmarks and your board for any signals that are relevant to new agents KREW and QUBE.  So basically anything specific and relevent to KRE and QQQ ETFs.  Generate a report to share with these agents"*.
**Class:** INFO (WALTER routing v0.54, instrument-desk INFO route). No ACTION; the research owners keep their figures and grades. Nothing here is a current price; every number keeps its own date.

## How this was built, and its limits
- **BOARD:** every card in `BOARD/` (2,557 files) matching the fund pattern was extracted; a Sonnet reader (Rule 9 helper) read the hits, opened the cards it needed, and sorted them into Tier A (the fund itself), Tier B (a thesis that names the fund) and excluded passing mentions (price stamps, entity lists, threshold checks). WALTER re-checked the load-bearing figures against the cards (all matched) but did not re-read every row; **P** = the reader read the full card or note, **S** = snippet only.
- **Will's X bookmarks:** the bookmark store holds only post IDs (2,123 consumed), so bookmark content survives only where a BOARD card or a WALTER research note recorded it. **Bookmarks saved since the last successful scan are NOT in this report:** the X login token expired tonight and a live pull failed (needs Will to re-authorize).
- **Images:** no image file stored in the repo is described by its note as showing a QQQ or NDX chart, Nasdaq-100 weights, QQQ flows, short interest or options. The charts that were read live on X / Telegram and were never saved; their URLs are listed where known.
- Card IDs are `SIG-W-YYYYMMDD-NNN`; full path via `ls BOARD/SIG-W-<id>*`.

## What matters most for QUBE
1. **Forward date:** the Nasdaq-100 annual reconstitution is expected to be announced **Fri 12/11, effective 12/21** (IBD 11/30 projection, card 20261201-013; IBD not read). The projection says CoreWeave may exit and Nebius stay; the 11/29 claim that both "face removal" was not found by WALTER's search (20261130-017). Confirm at Nasdaq's notice.
2. **Short interest:** QQQ short shares 82,001,618 at the 10/15 settlement, +90.51% year to date (Nasdaq's table; card 20261031-014). That predates the Oct 30 to Nov 20 sell-off.
3. **Positioning:** NDX futures net non-commercial positioning, 6-week change about -17% of open interest, the lowest on a chart that starts mid-2023 (Goldman chart via a Will bookmark, 20261127-021; CFTC data not pulled).
4. **Index rules:** the May 1 2026 methodology change (Fast Entry) and a correction: the "3x" is a CAP that reduces a low-float member's weight, not an uplift (20260526-006).
5. **Dealer maps:** HENRY's QQQ gamma and put-wall readings for Oct 30 to Nov 6 (680 wall broke Nov 5; close 647.05, first close under the 200-day since April 7). Those are HENRY's figures; free-tier dealer-position assumption.
6. **Gaps:** four Oct 30 Will bookmarks (CheddarFlow QQQ 650 puts; GlobalMktObserv Nasdaq futures positioning; two OddStats base rates) were folded into card 20261030-002, but their text survives only in `AGENTS/WALTER/research/2026-10-30_bookmarks/scan-output.txt`. A Seeking Alpha 11/29 "QQQ: Black Friday Prices On The Nasdaq, Leverage Sold Separately" was never carded. TERRY has a `AGENTS/TERRY/research/2026-10-23_KRE-QQQ-report/` (TERRY's, not read).

---

# Reader's sweep (helper output, verified spot-checks noted above)

Scope: 98 BOARD cards in extract-QQQ.md, WALTER research notes, WALTER image files, QUBE FLEET_INDEX.tsv. Classified: 42 Tier A rows (some grouped, covering 42 cards), 15 Tier B cards, 41 EXCLUDED passing mentions.
Key: P = read in the full card or note; S = from the extract snippet or a grep line only. FI = already in QUBE FLEET_INDEX (IDs there: 20260526-006, 20260624-003, 20261025-022, 20261030-002, 20261031-014, 20261102-009, 20261105-014, 20261129-017, 20261130-017).
Card IDs are SIG-W-YYYYMMDD-NNN; full filename via `ls BOARD/<ID>*`.

### Tier A (fund-itself)

#### A1. Positioning, flows, short interest, index mechanics
| Card / path | Event date | What it says | Origin | P/S | FI |
|---|---|---|---|---|---|
| 20261031-014 | short interest settlement 2026-10-15 | "Nasdaq's primary short-interest table records QQQ 82,001,618 short shares at October 15 settlement, versus 70,458,005 on September 30, 64,250,491 on August 14 and 43,042,346 on December 31, 2025": +16.38% half-month, +27.63% since Aug 14, +90.51% YTD; days-to-cover 2.414. Predates the Oct 30 sell-off. SPY 92,995,326 is secondary (ChartExchange); Nasdaq API does not support SPY. Verdict CORRECTED-framing (research/2026-10-31_x-review/VERIFY-MARKETS-HEALTH.md Item 11). Historical-ranking and hedge-fund-motive claims unverified. | Will bookmark (BM-20261031-04, chart read) | P | yes |
| 20261127-021 | CFTC data to about mid-Nov 2026; post 2026-11-27 | Goldman GIR chart via @KobeissiLetter: NDX CME futures net non-commercial positioning, 6-week change "about -17% of OI", lowest on a chart that starts mid-2023 (prior low about -15%, spring 2024), from a +31% peak about Oct. The "largest since 2022 bear market" claim is outside the chart window. "NDX and SMH options positioning most bearish since April 2026" = text only, UNVERIFIED. CFTC data not pulled by WALTER; last-point date not printed. | Will bookmark (chart image opened) | P | no |
| 20260424-004 | week ending 2026-04-14 | Kobeissi: asset managers bought "+$9.7 billion in Nasdaq futures", largest weekly purchase in at least 10 years, "new long positions of +$5.9 billion". CFTC COT primary not pulled; aggregator-compressed. | Will Telegram image | P | no |
| research/2026-10-30_bookmarks/scan-output.txt (items 5, 42, 43, 52; lines 26, 161, 165, 197) | 2026-10-30 | Four Will bookmarks marked FOLD into card 20261030-002 (bookmark-review.json) but their content is NOT in that card's text. (a) @CheddarFlow: "another $1.5M of $QQQ 650 puts ... $4M+ on one strike in 18 minutes". (b) @GlobalMktObserv: speculators added "~$60 BILLION in Nasdaq futures over the last 2 months", Nasdaq non-dealer net positioning "+$55 BILLION", highest in at least 2 years, per CFTC. (c) @OddStats: QQQ gapped down -2.5% or worse on a Friday after a -1% day: 3 times 2001, Jun 2002, Oct 2008, twice early COVID, Liberation Day, "possibly today". (d) @OddStats SOXX/QQQ "fun facts" post. | Will bookmarks | S (scan output text only) | no |
| 20261102-005 | 2026-10-31 / 11-01 posts | Two posts, verdict INDETERMINATE/unsupported. MacroEdge: "nearly $1B entered a 3x Nasdaq-100 ETF after Friday's QQQ drop, ranking fifth historically", no ticker/provider/NAV. Do not silently identify as TQQQ. HENRY's Oct 30 owner close QQQ -3.47% supports only the rounded 3.5% move. | Will-authorized X bookmarks | P (first 25 lines) | no |
| 20261105-054 | 2026-11-05 ~14:12 ET | ZeroHedge relay: "Morgan Stanley warns of $52BN in Levered ETF selling at the close if prices hold". Original note unread; one weak secondary (Huggingnews) attributes about $21B to semis and $15B to the Nasdaq-100. Answered in 20261106-011: "the shape fits in chips, the size is unproven." | Will paste (ZeroHedge) | P | no |
| 20260508-013 | 2026-05-06/08 | A KILLED claim (credibility 0.35): anonymous post "NDX up-day vs down-day realized vol ratio 7x highest EVER" plus "$118B leveraged ETF rebalancing forced equity buys". Same card carries QQQ 709.56 +2.10% row. | Will Telegram images | P (lines 51, 59-62) | no |

#### A2. Dealer gamma, options walls (HENRY packets)
| Card | Event date | What it says | Origin | P/S | FI |
|---|---|---|---|---|---|
| 20261030-002 | 2026-10-30 | NDX -3%, QQQ 685.83 (-4.13%) intraday, 10/29 close 715.34; HENRY QQQ map: net GEX trough at 690 (-$8.53B per 1%), largest Nov-20 put OI at 680. CORRECTED by 20261031-002: QQQ close 690.49 (replaces 690.23), intraday low 683.45; VIX 19.42 (not 20.83). | HENRY packet + news | P (grep) | yes |
| 20261031-002 | 2026-10-30 close | Correction card above: "QQQ close 690.49, intraday low 683.45, against the 690 trough"; negative gamma SPX, QQQ, NDX at 14d/35d. | HENRY owner close | S | no |
| 20261102-009 | 2026-11-02 08:48 ET pre-open | Dealer gamma negative 14d and 35d on SPX, QQQ, NDX. QQQ ~718.2 /721.3, "680 put and 700 call published at both horizons". Nov-20 QQQ put OI up at 680 (+6,841 to 89,505) and 670 (+11,377 to 52,149), 700 fell 9,117. Free-tier dealer-position assumption. | HENRY | P | yes |
| 20261105-020 | 2026-11-05 09:49 ET | QQQ broke the 680 put wall about 09:30-09:35; NDX broke 28,000, SPX 7,600. Net gamma per 1%: QQQ -$3.7B / -$6.4B (14d/35d), flip about 702 / 706; NDX -$1.0B / -$2.0B, flip about 28,495 / 28,566. | HENRY | P | no |
| 20261105-027 | 2026-11-05 12:39 ET | QQQ 654.00 (-5.48%), flip about 697 / 701; Nasdaq-100 26,888.56 (-5.45%), flip about 28,350 / 28,442. QQQ and NDX "about 3.8-3.9% under" their 200-days. | HENRY | P | no |
| 20261106-011 | 2026-11-05 close | QQQ 647.05, "$27.95 under its 675-680 band, closed on the low"; NDX 26,629.81, 1,370 under 28,000. "QQQ -4.94% and NDX -4.81% against their 200-days, first closes under since April 7." Nov 6 map: QQQ 650 the only published wall under spot. | HENRY close grade | P | no |

#### A3. Price records, drawdown and technical-level base rates
| Card | Event date | What it says | Origin | P/S | FI |
|---|---|---|---|---|---|
| 20260624-003 | 2026-06-24 | QQQ closed below the prior 7 days' lows the day after a >=-3% open gap: 9 cases since Mar 1999 (OddStats/stooq); non-bear cases +5 to +10% forward, bear/COVID cases -3 to -12%. WALTER fetch: QQQ $710.62 (-0.42%). Grade SKIP-VERIFY (event grounded; n=9 small). | Will Telegram image (2 OddStats posts) | P | yes |
| 20261023-002 | 2026-10-22 | QQQ $704.47 (-2.86%), Nasdaq-100 28,958.69 (-2.90%). @OddStats "down 7.99% from a peak inside 12 days; last six next-day returns all negative" NOT reproduced; WALTER: -7.27% close-to-close vs 10/06 close $759.66. | Will X bookmark | P | no |
| 20261025-006 | 2026-10-23 post | OddStats: "55 occurrences of two -2.5% QQQ days in five sessions including two +1% days; heavy 2000-02 concentration"; initially unreplicated. | Will bookmark batch BM-20261025-02 | S | no |
| 20261025-022 | verified 2026-10-25 | Count reproduces EXACTLY (55) from Yahoo daily QQQ data when the final session must be <=-2.5%; annual counts 2000:21, 2001:10, 2002:8, 2003:1, 2008:4, 2009:1, 2016:1, 2018:2, 2020:4, 2022:2, 2026:1. Without the final-down-day condition: 155 overlapping windows. Raw and dividend-adjusted match. Overlapping/clustered, no forward test. | Will asked for verification of bookmark claims | P | yes |
| 20260731-008 | 2026-07-28 trigger | @OddStats self-built "QQQ Correction/Bear Market Sniffer" fired 3 times since March 1999: Oct 8 1999, Jan 10 2022, July 28 2026 (author's own disclaimer on not back-fitting). Same card refutes Barchart's Hindenburg "100% negative after 3 weeks" (false-positive rate >75% documented). | Will Telegram batch | P (partial) | no |
| 20261105-014 | 2026-11-04/05 | Barchart chart 11/4 13:33 ET: QQQ 200-day average 680.57, QQQ 694.92; by 11/5 10:08 ET QQQ 664.83 (-3.92%), about 2.3% under it. Also SOXL FINRA short-sale volume 49.2M vs 28.6M 10-week average (not short interest). | Will X bookmarks (15 IDs) | P | yes |
| 20261106-026 | 2026-11-06 | A bookmarked stats post said QQQ last closed under its 200-day in March; "HENRY's grade says April 7, and HENRY governs" (not routed). | Will X bookmarks | P (lines) | no |
| 20261109-004 | 2026-11-09 | QQQ 676.62 (+3.13%) vs NVDA 179.40 (-3.88%) at 10:51 ET (Huang spy-report day). @OddStats: after QQQ's Nov 5 -6% day, deeper drawdowns follow historically if QQQ does not regain 683.65 by Tuesday's close. | Will X bookmarks (35 items) | P (lines) | no |
| 20261110-009 | 2026-11-09/10 | @OddStats: "8th time in QQQ history down at least 14.82% from an all-time high; 5 of 7 prior cases went on to a bear market". Three-day pattern (3 moves of 1%, 2 of 3%, 1 of 6%) in 2000-02, 2008, 2009, 2011, 2018, 2020, 2025. @Mr_Derivatives: since 2018, 5 breaks below the 200-day, average 81 days under, average drawdown 17.8%. Not verified; small samples. | Will bookmarks (BM-20261110-03) | P (row) | no |
| 20261111-033 | 2026-11-11 | OddStats "May 2000" pattern: after a -6% QQQ day, 4 days with >=3 up-1% days, >=2 up-3% days and no -1% day happened once (May 2000; QQQ -17.6% a week later); "today could be #2". "Did NOT complete at the close." | Will bookmark | P (row) | no |
| 20261129-010 | 2026-11-28 | @OddStats: QQQ closed below its weekly open yet gained 6.99% w/w, "a first". Not checked. | Will bookmarks Nov 27-29 | P (row) | no |
| 20261129-017 | 2026-11-27 close | @OddStats claim CHECKED on Yahoo closes: QQQ Oct plus Nov return -12.0% (Sep 30 $739.77 to Nov 27 $650.99), "third worst since QQQ began (1999)", behind 2000 (-29.0%) and 2008 (-25.2%), next 2018 (-8.8%). Needs about +3.6% Monday to beat 2018 (OddStats says about +3.25%; dividend/close-basis difference likely). Chart: QQQ 37-38 trading days after the Oct 6 peak ($759.66), -14.3%, between dot-com (about -27%) and GFC (about -5%). | Will bookmarks (OddStats 14:01Z, 14:33Z) | P | yes |
| 20261130-030 | 2026-11-30 close | Table row QQQ 658.15 (11/30) vs 650.99 (11/27); "Oct plus Nov vs 739.77 [9/30] = -11.0% for the two months" (-12.0% on the 11/27 close in card 20261129-017: different date, not a conflict). Ask HENRY for the 200-day and two-month rank. | WALTER scan | P (rows) | no |
| 20261201-041 | 2026-12-01 | Repeat/no-action line: "QQQ drawdown stats (@OddStats ...)" folded; no new content. | Will bookmarks Dec 1 | S | no |
| Price path, Nov 16 to 25 (20261116-011, 20261119-017, 20261120-001, 20261121-004, 20261125-013) | 2026-11-16..25 | QQQ $661.75 (-2.67%) Nov 16 close, "second straight close under 680"; $648.94 (-1.60%) Nov 19 intraday; $625.70 (-3.00%) Nov 20 intraday; Nasdaq-100 -5.61% Nov 20 (HENRY); 610.18 Nov 25 low of day. Stamps in tape lines, kept as a price record. | WALTER pulls/HENRY | S | no |
| Nov 5 intraday path (20261105-005, -016, -017, -055) | 2026-11-05 | QQQ 669.30 (-3.27%) 09:54; 658.60 (-4.82%) with VIX 22.63; 651.73 (-5.81%); close 647.05 (-6.49%), S&P 7,353.73 (-4.36%), Nasdaq-100 -6.36%, SMH -11.21%. | WALTER vendor pulls | S/P | no |

#### A4. Index construction, reconstitution, membership, concentration
| Card / path | Event date | What it says | Origin | P/S | FI |
|---|---|---|---|---|---|
| 20260526-006 | methodology announced about 2026-03-30, effective 2026-05-01 | Nasdaq-100 methodology overhaul: Fast Entry rule (top-40-by-cap, eligibility from day 7, added about day 15; "3-12 month seasoning -> 15 trading days"); 10% minimum free float requirement replaced by weighting reduction. CORRECTED framing: the "3x weighting" is a CAP (low-float shares outstanding capped at 3x free float; proposed 5x, narrowed to 3x) that REDUCES weight, not an uplift (sign-inversion). Framing "specifically for SpaceX" is editorial. SpaceX IPO about 2026-06-12 first application. | Will Telegram image (Heidi @blockchainchick thread) + verify helper | P | yes |
| 20261130-017 | 2026-11-29 post | @PolymarketMoney: "CoreWeave and Nebius face removal from the Nasdaq-100 after plunging 68% and 70%": "Not found by my search"; both ADDED in the June 2026 rebalance (before the 6/22 open, replacing Cognizant, Charter, Insmed, Verisk, Zscaler). Ask VULCAN to confirm at Nasdaq notices. | Will bookmark | P | yes |
| 20261201-013 | 2026-11-30 (IBD) | "CoreWeave may exit Nasdaq 100; Nebius makes the cut": a projection; rule drops members ranked outside the top 125 eligible by market value at the 11/30 close; pre-close values about $24.55B CoreWeave, $26.2B Nebius; "Nasdaq expected to announce Fri 12/11, effective 12/21". IBD not read; figures stale (CRWV +8.6% on 11/30). | Will bookmarks sweep | P (row) | no |
| 20261201-026 | 2026-12-01 | Repeat: Nasdaq-100 annual changes announced Fri 12/11. | WALTER | S | no |
| research/2026-10-09 VULCAN (KB-202, L-41; in 2026-10-13_bookmark-routing/novelty-hits.json lines 888, 5482, 5736) | 2026-10-08 | CORRECTION: CoreWeave IS a Nasdaq-100 member (since 2026-06-22, issuer release 6/12); Oracle is NOT (NYSE-listed). "QQQ therefore holds one debt-funded neocloud directly: weight unmeasured (Invesco 406s)". Also Mag-7 34.7494% of SPY (holdings 2026-10-08), NVDA 8.3362% (SPY basis, not QQQ). | VULCAN note | S | no |

#### A5. NDX charts and implied vol
| Card | Event date | What it says | Origin | P/S | FI |
|---|---|---|---|---|---|
| 20260416-003 | 2026-04-16 | Bloomberg-style NDX RSI chart: "RSI has moved from ~30 (oversold, late March) to ~70 (overbought)"; NDX ~26,000 after rally from ~23,500 late-March low. Pairs with SPX record on negative breadth. | Will Telegram screenshots (image; not stored in repo) | P | no |
| 20260419-004 | 2026-04-19 | @FinanceLancelot NDX log chart, 25-year parabolic fit, "the 2000 dot-com" analog (inflections 2000, 2008, 2018-2020, 2022). Pattern speculation. | Will Telegram batch | P | no |
| 20260702-017 | chart 2026-06-29; last point 10.2047 | zerohedge/Bloomberg "NDX - SPX 3m ATM implied vol spread": last 10.2047, High 10.8031 (23Jun26), Low 2.7240 (17Sep21), Mean 5.1048, Std 0.9717 ("~5 sigma rich"). | Will Telegram image batch | P | no |

### Tier B (QQQ/NDX named in a thesis)
| Card | What | Origin | P/S | FI |
|---|---|---|---|---|
| 20260419-007 | VIX-family panel; VXN (NDX vol) "Crushed" | Will image | S | no |
| 20260725-006 | Karsan vol-shock note; Financelot: NDX "has broken the parabolic and has begun rolling over (July 20th)" | Will image | S | no |
| 20260730-010 | Crise/Bloomberg: SPX up >=75bp with equal-weight down, second day since 1990; own closes ^NDX +3.36%, RSP -0.16% | Will bookmark | S | no |
| 20260720-006 | Hut 8 $9.8B lease; IREN sympathy cited as a "Nasdaq-100 support leg" | news | S | no |
| 20260727-012 | Alphabet capex raise; Nasdaq-100 futures +1.31% reversal | news | S | no |
| 20261029-032 | 10-year yield vs Nasdaq 100 20-day correlation +0.51 (helper +0.53 to +0.62 vs -0.67 early Oct) | Will bookmarks | P | no |
| 20261019-015, -017 | Narrow S&P rebound: QQQ +1.35% / QQEW +1.31%, then QQQ +1.206%, QQEW +1.164% (participation within Nasdaq-100) | WALTER scan | S | no |
| 20261130-007 | Tail-hedge backtest (creator's, SPX/NDX/RUT puts, May 2002 to Aug 2026), not reproduced | Will YouTube drop | P (origin) | no |
| 20260604-013 | BofA equity allocation 66%; Oct-2021 analog "QQQ -33% / Nasdaq Composite -33%" | news | P | no |
| 20261015-001 | TERRY "WQ-365 QQQ card leg (b) is still 1-of-2 (316/325)"; HY OAS 325bp: ties a TERRY QQQ card to the HY gate (check AGENTS/TERRY/qqq) | WALTER | S | no |
| 20260819-001, -005, -010, -017 | `TRY-WILL-QQQ-VFADE` "DEAD (terminal), closed 2026-08-13"; FORGE QQQ class EMPTY as of 8/14 capture (TERRY instrument state) | WALTER | P (lines) | no |

### Images
No image file in WALTER research (67 png/jpg checked, via a note-line search of every basename) has a note that says it shows a QQQ or NDX chart, Nasdaq-100 weights, QQQ flows, short interest or options. Surrounding notes for the stored images describe CPI/credit/Fidelity captures, Oct-26 bookmark photos (Brazil, layoffs, housing, CCC credit, cyber, smoke) and Nov-20, Dec-1, Dec-2 bookmark media folders (basenames not named in any note). The QQQ/NDX charts that exist were read but never stored in the repo:
| Image | What the note says it shows | Note |
|---|---|---|
| NOT in repo: pbs.twimg.com/media/HV6CIShXIAA9Wzc.jpg (QQQ vs SPY short interest) | "Bloomberg attribution, two unequal axes (QQQ left, SPY right), no exact as-of timestamp" (scratch copy /tmp/walter-x-qqq-chart.jpg, gone) | research/2026-10-31_x-review/VERIFY-MARKETS-HEALTH.md:43 |
| NOT in repo: Goldman GIR Exhibit 5 | "chart opened: dashed line near -17%" (NDX futures net positioning) | BOARD 20261127-021 |
| NOT in repo: pbs.twimg.com/media/HWTSeNyW4AA00Ud.jpg and HWUsn-iX0AAkkJ2.jpg | Barchart QQQ 200-day chart (680.57) and SOXL short-volume chart | BOARD 20261105-014 Sources |
| NOT in repo: HV4jsb2XUAArM6H.jpg (GlobalMktObserv Nasdaq positioning), HV5O7A6WYAAQ2sa.jpg (CheddarFlow QQQ 650 puts) | photos attached to those bookmarks | research/2026-10-30_bookmarks/scan-output.txt lines 161-162, 26-27 |
| NOT in repo: Telegram NDX RSI / Financelot parabolic / NDX-SPX IV spread screenshots | per BOARD cards 20260416-003, 20260419-004, 20260702-017 | cards |
Also: `AGENTS/TERRY/research/2026-10-23_KRE-QQQ-report/` (TERRY, outside my scope) appears in research/2026-10-23_evening/closeout/orphans.txt.
Unprocessed Dec 2 batch: research/2026-12-02_walter-1e/batch-titles.txt line 44 lists a Seeking Alpha 11/29 "QQQ: Black Friday Prices On The Nasdaq, Leverage Sold Separately" (LIQUID); no BOARD card contains that title.

### Excluded passing mentions
41 of the 98 cards (price stamps in market-context lines, entity lists, safety-net lines, FLASH cards, e.g. 20260414-012, 20260419-002/-003/-005/-008/-009/-025, 20260420-010, 20260624-002, 20260626-001/-023, 20260628-004, 20260702-016, 20260727-013/-015/-020/-027, 20260728-002/-007, 20260730-001/-003, 20260731-001, 20260803-001, 20260811-001, 20260813-020, 20260901-001, 20260929-009, 20261003-018, 20261008-038, 20261015-002/-017/-024, 20261016-027, 20261026-012, 20261029-025, 20261030-004, 20261031-014 neighbours, 20261105-057, 20261112-002, 20261116-002, 20261125-013 etc.). Not individually verified beyond a one-line context read; QQQ/NDX price stamps in them can serve as a dated price record.

### Corrections touching QQQ figures
- 20261030-002 (and its sibling 004): QQQ close 690.23 replaced by 690.49 and VIX/VIX9D/VIX3M by 19.42/19.25/20.78, by 20261031-002 (HENRY dated owner final observations; intraday event and close fade hold).
- 20260526-006: "3x weighting" claim sign-inverted (cap, not uplift) in the Nasdaq-100 methodology.
- VULCAN KB-202 (2026-10-08): CoreWeave in Nasdaq-100, Oracle not (earlier packet had both backwards).
- 20261031-014: ranking/motive claims unverified; SPY 92M is about 93M secondary.
- 20261106-026: "QQQ last under 200-day in March" vs HENRY April 7: HENRY governs.
- 20261025-006 -> 20261025-022: unreplicated 55-count later reproduced (with final-down-day condition).
- 20261023-002: OddStats -7.99% in 12 days vs WALTER -7.27% close-to-close (not reproduced).
- 20261130-017: CoreWeave/Nebius removal claim not found; 20261201-013 adds a projection with a 12/11 announcement, 12/21 effective.
- Oct 30 bookmarks (CheddarFlow, GlobalMktObserv, OddStats): disposition says FOLD into 20261030-002, but the card text does not carry them (see A1).
