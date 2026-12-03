# KRE literature review
**Written:** Wed Dec  2 22:59:58 EST 2026 by a KREW research agent (SET 2 part 2A).

**Scope.** Will's word, 2026-12-02 22:37 ET: "look for relevant research and academic studies regarding their ETFs". 42 sources in [`SOURCES.tsv`](SOURCES.tsv): 7 read FULL, 23 SKIMMED (abstract, introduction and result passages), 12 ABSTRACT-ONLY. Every figure below is **reported-only**: KREW has reproduced none of it. Saving a paper's claim is not accepting it; contested points are marked. "Pre-2015" means the sample ends before 2015, before much of today's ETF market structure.

**What KRE is, for every "so what" line below.** A modified equal-weight fund of about 140-170 small and mid-size US banks, rebalanced quarterly on the third Friday of the quarter-end month (next: 2026-12-18), the same day as quarterly options expiry. Most of the literature studies cap-weighted funds, large stocks or the cross-section of all ETFs; each section says how far that carries to KRE.

## Bottom line

| # | Plain-words takeaway | Sources | Confidence |
|---|---|---|---|
| 1 | Short interest above 100% of an ETF's shares is normal plumbing (lending chains, market makers selling before they create shares). For industry ETFs, a RISE in short interest has, on average, predicted slightly HIGHER returns in calm periods (hedgers, not bears); in 2007-08 it was bearish. | LIT-009, LIT-010, LIT-002, LIT-014; against: LIT-011 | Medium: two working-paper/conference sources plus one RFS paper read in draft |
| 2 | Creations and redemptions are expected to predict a REVERSAL (redemptions followed by better returns), but the evidence is cross-sectional, monthly and risk-adjusted. KREW's single-fund null (P-01) does not test that claim; one source finds market-maker shorting predicts the ETF price, not the NAV. | LIT-015, LIT-001, LIT-035, LIT-009 | Medium, contested at single-fund level |
| 3 | Bank stocks fall when rates surprise upward, but before 2008 they were no more rate-sensitive than the market. 2022-23 changed the regime: losses on long assets plus uninsured deposits made smaller and mid-size banks rate-fragile, and the 10-year LEVEL became a solvency variable for some banks. | LIT-017, LIT-020, LIT-018, LIT-019, LIT-033, LIT-021 | High on direction; regime-dependent on size |
| 4 | When regional banks move apart from large banks, that split itself is the signature of a regional-specific shock (NYCB 2024: up to half of the regional index's fall unexplained by market factors). Re-coupling (P-02) is the absence of that signature. | LIT-028, LIT-023 | Medium: one Fed note, one paper |
| 5 | Put-heavy open interest is weak evidence of direction. Only signed, opening, non-public option flow predicted single stocks; in index puts, the quantity reflects dealer constraints. | LIT-041, LIT-042 | Medium; no ETF-option-specific study found |

## Q1. ETF ownership and the volatility and co-movement of the holdings

| Claim | Source | Sample | Read |
|---|---|---|---|
| 1 s.d. more ETF ownership goes with 16% higher daily stock volatility; ETF flows cause daily price reversals; effects "less economically significant for smaller stocks" | LIT-001 | 2000-2012 (pre-2015) | SKIMMED, 2014 draft |
| 1 s.d. more ETF turnover goes with about 1% higher average correlation among the fund's stocks; stronger in small and illiquid stocks; partly reverses | LIT-003 | Jul 2006-Dec 2013 (pre-2015) | SKIMMED |
| ETF ownership raises commonality in liquidity; it falls when ETF trading halts | LIT-005 | not seen | ABSTRACT-ONLY |
| More ETF ownership: higher trading costs, more synchronicity, fewer analysts, less informative prices | LIT-006 | likely pre-2015 | ABSTRACT-ONLY |
| Opposite: ETF trading makes small and thinly covered stocks MORE efficient, via faster pricing of systematic news | LIT-004 | 2004-2013 (pre-2015) | ABSTRACT-ONLY |
| Passive trading can raise correlation; ETF flows are volatile but their link to prices is "less straightforward" | LIT-007 | 2013-2016 episodes | SKIMMED |
| Institutional ownership of banks goes with higher future systemic risk, through active and transient holders | LIT-008 | 2001-2013 (pre-2015) | ABSTRACT-ONLY |

**Contested.** LIT-006 and LIT-004 disagree on sign for small stocks. LIT-001's own survey (LIT-002) warns that studies without a clean identification can mistake selection for effect. No study of ETF ownership and co-movement among US regional banks was found.

**For an equal-weighted fund of ~150 small banks.** Equal weighting gives the smallest banks the same weight as the largest, so KRE is often a large owner of its smallest holdings. The co-movement and liquidity-commonality results (LIT-003, LIT-005) are strongest exactly there: part of how KRE's small banks move together, and how their liquidity dries up together, can be KRE's own trading rather than shared bank fundamentals. The volatility result (LIT-001) is weakest for small stocks. So: a strong or weak KRE day is partly a fund-flow event in thin stocks, which is one more reason the collection rule "do not infer bank-credit health from ETF strength" stands.

## Q2. Short interest above 100%, operational shorting, fails-to-deliver

| Claim | Source | Sample | Read |
|---|---|---|---|
| ETFs held about 20% of aggregate US short interest at end 2016 | LIT-002 | to 2016 | SKIMMED |
| Market makers sell ETF shares before creating them ("operational shorting"), the strongest driver of ETF short interest and fails; mean fails 0.42%, mean operational shorting 1.01% of shares; it predicts an ETF return reversal and nothing about the holdings' returns; ETF fails were 78% of all fails (2016) | LIT-009 | Mar 2004-Dec 2016 | SKIMMED (slides only) |
| Industry ETFs: mean short interest ratio about 12% (95th percentile 60%) vs 4% for other ETFs; mostly hedging outside crises, speculative in 2007-08; a RISE in short interest predicts the industry ETF's return positively (long-short alpha about 23 bp/month); for member stocks negatively (-50 bp) | LIT-010 | 1999-2017 | SKIMMED, 2018 draft |
| Passive holders lend: Russell 2000 entry raises passive ownership 1.2-1.5 pp, lendable supply one-for-one, and short interest | LIT-012 | 2006-2018 | SKIMMED |
| 2008 short-sale ban on financials: short sales of SPY rose; liquidity damage about 30% smaller for SPY's stocks | LIT-013 | 2008 (pre-2015) | ABSTRACT-ONLY |
| No link between a bank's short interest and its deposit outflows; mean bank short interest 1.87% of shares | LIT-014 | 2021Q1-2023Q3 | FULL |
| Against: ETF shorting can be a way to short hard-to-borrow stocks; stocks heavily shorted through ETFs underperform by 94 bp/month | LIT-011 | uncertain | ABSTRACT-ONLY |

**For KRE.** KREW's reading of OBS-KRW-008 (112.7% of shares on 2026-11-13, 159.1% on 10-15) is supported: an industry ETF is the standard hedge for a long position in its member stocks, and market-maker selling ahead of creation inflates both short interest and fails. Two cautions. (1) The informative variable in LIT-010 is the CHANGE in short interest, and its sign flips in a crisis; KREW has tested neither. (2) LIT-011 shows ETF shorting can also be a back door to short thin, hard-to-borrow names, and KRE's small banks are exactly that kind of stock. "Not by itself a squeeze signal" holds; "carries no information" is not established.

## Q3. Creations and redemptions as information

| Claim | Source | Sample | Read |
|---|---|---|---|
| Monthly creations predict lower and redemptions higher subsequent returns: stock-level long-short alpha 7%/year; ETF-level 11-26%/year; the ~1% gap reverses within 1-3 months | LIT-015 | Jan 2007-Dec 2016 | SKIMMED, 2017 draft |
| ETF flows coincide with price moves that partly revert within a few days | LIT-001 | 2000-2012 | SKIMMED |
| 1 s.d. more ETF trading: +0.44% same-month, -0.27% next-month stock return | LIT-035 | 2005-2020 | SKIMMED |
| Operational shorting predicts ETF price reversal, not underlying returns | LIT-009 | 2004-2016 | SKIMMED |

Staer (2014-2017, ETF flows and underlying returns) is cited in LIT-002 as finding partial reversal within days; no free copy was found and it is not in the table.

**For KRE.** P-01 (46 five-session share-count drops past 15%; next 21 sessions NAV median +0.6%, up 51%, vs +0.9% / 55% for all windows) looks like a contradiction of LIT-015, but the tests differ: LIT-015 ranks thousands of ETFs against each other, monthly, after risk adjustment; P-01 is one fund, absolute NAV, 21 overlapping sessions, n=46. Equal weighting matters here: a KRE redemption forces sales in every small bank in proportion, so the price-pressure channel should be stronger for KRE than for a cap-weighted fund, if it exists. LIT-009 adds a subtler reading consistent with P-01: market-maker activity predicts the ETF's PRICE reversal (premium/discount), not the NAV that P-01 measured. Verdict: P-01 stands as a single-fund null; it does not refute the literature.

## Q4. Bank stocks, interest rates, deposit betas and the 2023 run

**Rates and bank equity, before 2022.**

| Claim | Source | Sample | Read |
|---|---|---|---|
| 25 bp surprise parallel rise: average bank stock -2.0% to -2.5%; 25 bp steepening: a bit over -1.0%; core-deposit-funded banks fall more; larger banks react more to level | LIT-020 | 84 FOMC days 1997-2007 (pre-2015) | SKIMMED |
| 100 bp rise in the 1-year rate on FOMC days: bank stocks -4.2% vs market -3.7%; NIM 2.2-3.8% since 1955; expense beta 0.354, income beta 0.371 | LIT-017 | 1994-2008 FOMC; 1984-2017 Call Reports (pre-2015 for the stock test) | SKIMMED |
| Rising Fed funds widen deposit spreads and push deposits out | LIT-016 | 1994-2013 | ABSTRACT-ONLY |
| 5 bp tightening surprise: top size decile banks lose ~0.6 pp more than bottom decile; top leverage ~0.5 pp more; wholesale funding ~0.5 pp more | LIT-029 | 1990-2023 | FULL |
| KBW Regional index loadings: market 1.01, value 1.04, size 1.05, term -0.23 (not significant), default -0.51; R2 0.84 | LIT-028 | monthly 2012-2024 | FULL |

**2022-2023 regime.**

| Claim | Source | Sample | Read |
|---|---|---|---|
| Mark-to-market asset loss about 10% (~$2 trillion); 186 banks (~$300B assets) would impair insured deposits if half of uninsured left | LIT-019 | Q1 2022-Q1 2023 | SKIMMED |
| Deposit franchise is runnable and worth more when rates are high; bank stocks -20% after SVB and stayed down; deposit betas historically ~0.4 | LIT-018 | 2021-2023 | SKIMMED |
| Rate and credit exposures lost together in 2022-23, hurting less-regulated small banks most; stock-return regressions mismeasure exposure (franchise value 27% of small banks' market value, end 2021) | LIT-021 | ~30 years to 2023 | ABSTRACT-ONLY |
| 10-year level at which securities losses exceed equity: 2 banks already past, 4 at 4-5%, 7 at 5-6%, 8 at 6-7%, 11 at 7-8%, 109 above 8% (141 banks over $10B, Q2 2023) | LIT-033 | Q4 2020-Q2 2023 | FULL |
| Deposit beta ~0.4 within one year (vs three years last cycle); fed funds 3.7% vs 1.4% on interest-bearing deposits (2022Q4) | LIT-030 | 1995-2022Q4 | FULL |
| Super-regionals ($50-250B) had higher deposit betas than smaller banks throughout; no acceleration after March 2023 | LIT-031 | to 2023Q4 | FULL |
| Whether rising rates raise or cut a bank's going-concern value depends on its deposit beta (25% vs 75%) and on whether depositors stay | LIT-032 | illustration | FULL |
| More uninsured deposits: larger equity declines after rates rose from early 2022 | LIT-027 | 2022-2023 | ABSTRACT-ONLY |

**What moved bank equities in 2023, and how fast.**

| Claim | Source | Read |
|---|---|---|
| Top-tercile pre-run Twitter exposure: 6 pp larger loss Mar 1-14; high run-exposure banks lost an extra 4.12 bp per hour from 9 March | LIT-022 | SKIMMED |
| Uninsured deposits, HTM losses, size, cash explained post-SVB declines; liquid securities did not help; $50-250B banks hit first; over-$1T banks outperformed; the worst post-SVB banks had already lagged in the prior year | LIT-023 | SKIMMED |
| Balance-sheet risk betas ~0 in Jan-Feb 2023, significant Mar 1-May 5; news raised them up to 20% per 1 s.d.; BTFP switched off the loss sensitivity | LIT-024 | SKIMMED |
| Pre-SVB, uninsured deposits and leverage priced separately but not together; post-SVB, banks unable to meet outflows lagged | LIT-025 | SKIMMED |
| Contested: business model (venture capital, crypto) explains which banks ran better than balance-sheet ratios; regional banks in general only "slightly punished" | LIT-026 | SKIMMED |

**For KRE.** OBS-KRW-013 (63-session beta -0.046% per basis point of the 10-year, i.e. -4.6% per 100 bp, 12th percentile since 2012) is the right direction and a similar size to LIT-017's -4.2% per 100 bp, but the two are not like-for-like (1-year vs 10-year; FOMC days 1994-2008 vs all days 2012-2026). OBS-KRW-004 (KRE lags SPY on yield-up days) is NOT what pre-2008 averages show (LIT-017: banks about equal to the market) and runs against the size gradient in LIT-029 (large banks more policy-sensitive). It fits the 2022-23 regime literature (LIT-018, LIT-019, LIT-021, LIT-033), where the 10-year LEVEL matters through securities and loan losses. For an equal-weighted fund the small banks dominate: their deposit betas were lower this cycle (LIT-031), which helps funding cost, while their losses sat in loans more than securities (LIT-019), which public securities metrics (LIT-033, banks over $10B only) do not see. The run literature says bank equity reprices in hours and that the market can ignore a known risk until news coordinates attention (LIT-022, LIT-024, LIT-025). Constituent balance-sheet facts are REGINALD's domain, not KREW's.

## Q5. Index rebalancing and predictable flows

| Claim | Source | Sample | Read |
|---|---|---|---|
| S&P 500 addition effect: 3.4% (1980s), 7.6% (1990s), 5.2% (2000s), 0.8% (2010-2020, not significant); deletions -0.6% in 2010-2020 | LIT-034 | 1980s-2020 | SKIMMED |
| Rebalancing-induced ETF trades, including equal-weight weight changes, predict lower next-month returns; hedge funds trade ahead; stronger in small stocks | LIT-035 | 2005-2020 | SKIMMED |
| 56% of ETFs track pre-announced indices and trade all at the close on rebalance day, paying 67 bp (about 3x similar institutional trades) | LIT-036 | 2012-2020 | ABSTRACT-ONLY |
| Many funds' threshold rules net to unpredictable noise | LIT-037 | not seen | ABSTRACT-ONLY |
| Balanced-fund rebalancing: -17 bp equity return next day when stocks are overweight | LIT-038 | 1997-2023 | SKIMMED |
| Witching-day return anomaly in US indices (single working paper, weak) | LIT-039 | 2000-2021 | ABSTRACT-ONLY |

No study of S&P Select Industry indices or of KRE's rebalance was found; the S&P methodology page was blocked.

**For KRE.** A modified equal-weight index has to sell its winners and buy its losers every quarter, so its rebalance trades are larger relative to each small bank's float than a cap-weighted fund's, and they are scheduled and public. LIT-035 and LIT-036 say exactly this kind of trade is front-run and costly, most in small stocks; LIT-034 says the headline index effect has shrunk toward zero in liquid large caps. Expect the effect, if any, in KRE's smallest holdings around the close of the rebalance day, confounded with quarterly options expiry (LIT-039). Nothing here is tested for KRE.

## Q6. Put-heavy open interest in a hedging vehicle

| Claim | Source | Sample | Read |
|---|---|---|---|
| Low open-buy put-call volume ratios beat high ones by >40 bp next day, >1% next week; the predictive part is non-public; publicly observable signals do not predict | LIT-041 | 1990-2001 (pre-2015) | SKIMMED |
| Public net buying of deep out-of-the-money index puts tracks dealer constraints: 1 s.d. LOWER public buying predicts +3.4% market excess return over 3 months; robust to open interest | LIT-042 | 1991-2012 (pre-2015) | SKIMMED |
| ETF shorts substitute for single-stock shorts when financials cannot be shorted | LIT-013 | 2008 | ABSTRACT-ONLY |

No peer-reviewed study of sector-ETF put-call open interest was found (a 2025 thesis on Sector SPDR implied volatility appeared in search only, not read).

**For KRE.** OBS-KRW-009 (3.64 puts per call in open interest) is a public, unsigned level, the kind of signal LIT-041 finds carries no forecast. It fits KREW's reading of KRE as a hedging vehicle (LIT-010, LIT-013). LIT-042 warns the other way: put QUANTITIES can predict when they reflect dealers' capacity to carry crash risk. Dealer-positioning claims for KRE are HENRY's; implied-volatility reads are VIOLET's.

## Q7 (added). Does a KRE split from large banks mark regional-specific stress?

| Claim | Source | Read |
|---|---|---|
| NYCB, from 2024-01-31: up to 50% of the KBW Regional fall unexplained by five market factors while the large-bank KBW index was explained; SVB 2023 was mostly systematic | LIT-028 | FULL |
| After SVB, $50-250B banks fell first, then losses spread; over-$1T banks outperformed | LIT-023 | SKIMMED |

**For KRE.** P-02 (21-session correlation with KBWB back to 0.906 after a summer 2026 decoupling) is, on this evidence, the absence of a regional-specific shock signature, not evidence of bank health. The collection README notes a later report attributing KRE's modest cumulative gap to KBWB largely to capital-markets holdings inside KBWB; LIT-028's method (net out market factors first, then read the residual) is the matching discipline.

## What the literature says we should measure that we do not yet measure

| # | Measure | Why (source) | Data KREW has or needs | Owner |
|---|---|---|---|---|
| 1 | CHANGE in KRE short interest vs next 21-session return, split calm vs stress | Sign flips by regime (LIT-010) | FINRA short interest folder: have | KREW |
| 2 | Redemption test redone: relative to an equal-weight bank benchmark or KBWB, at 1-5 sessions and 1-3 months, and on PRICE and premium/discount as well as NAV | LIT-015 is relative and monthly; LIT-009 says price, not NAV | price, NAV, shares: have; benchmark: build | KREW |
| 3 | Operational-shorting proxy: buy-sell imbalance minus share-count change; SEC fails-to-deliver for KRE | LIT-009 | Reg SHO daily folder: have; SEC fails file and signed volume: need | KREW |
| 4 | Rebalance window: KRE price vs NAV and its smallest holdings, T-5 to T+20 around each rebalance, against plain drift, separating quarterly expiry | LIT-035, LIT-036, LIT-034, LIT-039 | holdings: have; constituent prices: have (`relationships/2026-12-02/constituents/`, since 2016; KREW correction 2026-12-02) | KREW |
| 5 | Five-factor residual of KRE (market, size, value, term, default) and its share of KRE's move, as a regional-shock gauge beside P-02 | LIT-028 | Fama-French and bond factors: need | KREW |
| 6 | Rate sensitivity split by level vs slope (2-year vs 10-year), FOMC days vs all days, and vs KBWB, not only SPY | LIT-020, LIT-017, LIT-029 | yields: have (FRED DGS2, DGS10 in `studies/2026-12-02_SET2C/source/`; the 2-year by year is Q6; KREW correction) | KREW |
| 7 | Average pairwise correlation of KRE's holdings vs KRE turnover | LIT-003, LIT-005 | constituent prices: have (KREW correction) | KREW |
| 8 | Holdings-weighted uninsured deposits, securities and loan losses, critical 10-year rate | LIT-019, LIT-023, LIT-033 | bank fundamentals | ASK to REGINALD, never computed by KREW |
| 9 | Signed opening put volume or put-call flow for KRE, not open-interest level | LIT-041, LIT-042 | CBOE open-close data: paid, not available | note only; HENRY/VIOLET |

## Which of our own findings it contradicts (and which it supports)

| KREW finding | Supported by | Contradicted by | Net reading |
|---|---|---|---|
| P-01: share-count swings carried no direction | LIT-009 (no power for underlying returns) | LIT-015, LIT-001, LIT-035 (flows predict reversal) | Single-fund null stands; literature effect is cross-sectional and relative; test #2 above decides |
| OBS-KRW-008: short interest >100% is plumbing, not a squeeze signal | LIT-009, LIT-010, LIT-002, LIT-012, LIT-014 | LIT-011 (partly) | Supported; but the CHANGE in short interest may carry a forecast, regime-dependent |
| OBS-KRW-009: KRE as a hedging vehicle | LIT-013, LIT-010, LIT-041, LIT-042 | none | Supported; open-interest level carries little forecast |
| OBS-KRW-013: KRE falls when the 10-year rises | LIT-020, LIT-018, LIT-019, LIT-021, LIT-029, LIT-030, LIT-032, LIT-033, LIT-027 | none on direction | Supported; LIT-021 warns a return beta is a co-movement, not an exposure |
| OBS-KRW-004: KRE lags SPY on yield-up days | 2022-23 regime papers (LIT-018, LIT-019, LIT-033) | LIT-017 (pre-2008: banks = market); LIT-029 (large banks more sensitive) | Regime-dependent; not a stable property |
| P-02: re-coupling with KBWB | LIT-028, LIT-023 | none | Supported as "no regional-specific shock", not as bank health |
| Rebalance (12/18, same day as expiry) | LIT-035, LIT-036 | LIT-034 (effect shrank) | Worth measuring; untested |
| Q1: after a 12% fall pressing the 20-session low, 63-session median +4.26% vs +2.33% | LIT-040 (index reversal, days) | LIT-023 (in stress, prior losers kept losing) | Weak support at a much shorter horizon; Q1 stays SEEN |

## Gaps, cautions, not read

- No study of KRE itself, of S&P Select Industry index rebalances, or of sector-ETF options was found.
- No free copy of a direct critique or replication of LIT-001 was found; Staer's ETF-flow paper and critiques of the Russell 1000/2000 cutoff design (a Wei and Young re-examination is recalled from memory, not verified) were not read.
- Venues marked "from memory" or "uncertain" in `SOURCES.tsv` were not verified. Several papers were read in earlier drafts; journal versions may differ.
- Pre-2015 samples (LIT-001, LIT-003, LIT-020, LIT-041, LIT-042 and others) predate today's ETF size and market structure.

**Blocked:** papers.ssrn.com (403), core.ac.uk (403), hub.hku.hk (403), repec.cepr.org (403), cepr.org VoxEU (403), spglobal.com S&P methodology PDF (403), aaii.com (403), dspace.mit.edu (429). Not bypassed; other copies used where they existed.


**KREW check before commit (2026-12-02 23:00 ET):** LIT-028's KBW Regional loadings (market 1.01, value 1.04, size 1.05, term −0.23, default −0.51), adjusted R² 0.84, authors and date verified verbatim at the Fed page; its "as much as 50%" NYCB sentence seen only in a summarised tail of the page (partly verified). Three "need" cells in the measures table corrected to "have" (data held). Nothing else changed.
