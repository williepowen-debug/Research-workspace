# QQQ literature review: six questions tested against QUBE's findings

**Built:** 2026-12-02 22:55:48 EST (-0500) by a QUBE-spawned literature agent, Claude Code. Not committed by the agent (QUBE commits).
**Companion file:** `SOURCES.tsv` (32 rows, LIT-01 to LIT-32). Every claim below carries its LIT ID.
**Read levels:** FULL = the full text was obtained and its abstract, introduction and the result sections cited here were read in the raw extracted text (not every table); ABSTRACT-ONLY = only the abstract; SECONDARY = only a summary or a citation elsewhere. 22 FULL, 1 ABSTRACT-ONLY, 9 SECONDARY.
**Status of this file:** saving a paper's conclusion here is not accepting it. Each row names sample, method and known critics. Nothing here is a gate, trigger or trade rule; construction stays with TERRY, gamma and walls with HENRY, implied volatility with VIOLET.
**Bears_On codes in SOURCES.tsv:** VIEW, BASE, P1, P2, P3, REL, POS, ERA = the findings in the last section. For POS, SUPPORTS or CONTRADICTS means whether dealer gamma positioning moves the underlying at all, not whether the 662-665 level is right.
**Pre-2015 flag:** each table has a Pre-2015 column (yes = the sample ends before 2015; SOURCES.tsv Pre_2015 the same). Since then: same-day (0DTE) index options went from about 5% of S&P 500 option volume in 2016 to about half (LIT-22, SECONDARY); leveraged-ETF assets rose from about $40bn (2012) to $130bn (2020) leverage-adjusted (LIT-15); index providers began capping growth indexes (2024, 2025; LIT-09). Pre-2015 results describe a different market structure.

## Summary table

| # | Question | What the evidence says, in one line | Strongest source | Post-2015 evidence? |
|---|---|---|---|---|
| 1 | ETF ownership and volatility/co-movement | More ETF ownership and turnover go with more volatility and more co-movement in held stocks, partly reversing | LIT-01, LIT-02 | No: both samples end 2012-2013 |
| 2 | Nasdaq-100 December reconstitution | First-time additions gained 16.24% abnormal from 30 days before the November reference to 60 days after the effective date, without reversal (1997-2015); the S&P 500 analogue has shrunk to about zero since 2010 | LIT-05, LIT-06 | Indirect only (S&P 500) |
| 3 | Concentration and special rebalances | Capping the Nasdaq-100 cost about 1.5%/yr vs an uncapped version 2019-2024; no academic study of the 2011 or 2023 special rebalance found | LIT-09 | Yes |
| 4 | Leveraged ETFs (TQQQ/SQQQ class) | Their rebalancing moves the last hour and the close, then reverts next morning; flows offset much of it | LIT-12, LIT-13, LIT-15, LIT-16 | Partly (to 2020) |
| 5 | 0DTE and dealer gamma | Gamma sign conditions last-30-minute momentum vs reversal (pre-2020, SPX); 0DTE-era evidence is split and mostly unread (SSRN blocked) | LIT-16; LIT-19 to LIT-22 | Yes, but SECONDARY |
| 6 | Momentum, drawdown, recovery | Trend persists 1-12 months; turning points became more frequent after 2009; a price-shape signal predicts crash probability, not the mean | LIT-23, LIT-26, LIT-27, LIT-29 | Partly |

## 1. ETF ownership, volatility and co-movement

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| A 1 SD increase in ETF ownership goes with +16% daily stock volatility; for S&P 500 stocks +19% of a SD in intraday volatility; the channel is ETF-stock arbitrage; daily ETF flows are followed by price reversals | LIT-01 Ben-David, Franzoni, Moussawi 2014 (NBER WP; JF 2018) | 2000-2012; ETF ownership of S&P 500 stocks rose from 0.27% (2000) to 3.78% (2012) | yes |
| A 1 SD rise in an ETF's turnover goes with a 1% rise in average pairwise correlation among its holdings; creation/redemption activity matters less than turnover; partial reversal suggests some co-movement is excess | LIT-02 Da, Shive 2018 | Jul 2006-Dec 2013, 549 ETFs, 4,887 stocks | yes |
| Critic of method: the Russell 1000/2000 "index switcher" design (LIT-01's second identification) can be biased; LIT-03 notes LIT-01's authors showed robustness to a properly estimated fuzzy RD in an unpublished note | LIT-03 Appel, Gormley, Keim 2020 (CFR 2024) | simulation | no |
| Counter-view: ETF activity improves short-run informational efficiency of weak-information stocks | LIT-04 Glosten, Nallareddy, Zou 2021 | not seen | SECONDARY only |

**For QQQ.** QQQ is the vehicle these papers describe, not a passive bystander: part of the co-movement among Nasdaq-100 names is the fund itself. Neither paper tests the Nasdaq-100 separately, both end by 2013, and LIT-01's main magnitudes come from S&P 500 stocks. Nothing here bears on QUBE's direction or base rate.

## 2. Nasdaq-100 additions and deletions; the 2026 reconstitution

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| New annual additions: +9.38% CAR in the 30 days before AD1 (first trading day of November, when the October-end close sets ranks); significant gains on ED-1 and ED; +16.24% from AD1-30 to ED+60, no reversal | LIT-05 Biktimirov, Xu 2018 | 1997-2015; 128 new adds | yes |
| Repeat additions: no significant run-up; gains only on AD1-1 (+1.34%) and AD3-1 (+0.90%) | LIT-05 | 37 repeat adds | yes |
| New deletions: -4.94% before AD1, -1.16% (AD3-1) and -1.24% (AD3), then +8.08% from ED+1 to ED+60; net not significant | LIT-05 | 141 new deletes | yes |
| Irregular (off-cycle) first-time adds: +9.83% run-up, +2.55% on announcement, +8.91% AD-30 to ED+60 | LIT-05 | 62 adds | yes |
| Largest abnormal volume falls on the effective day for adds and deletes | LIT-05 | | yes |
| S&P 500 index effect has shrunk: adds 3.4% (1980s), 7.6% (1990s), 5.2% (2000s), 0.8% (2010-2020, not different from zero); deletes -0.6% (2010-2020). Causes weighed: more migrations from the MidCap index, more front-running before announcement, deeper liquidity provision; effective-date share of the +/-1-month volume rose from 15% (1990s) to almost 30% (2010s) | LIT-06 Greenwood, Sammon 2022 (JF 2025) | S&P 500, 1980s-2020 | no |
| Passive ownership can be inferred from closing-auction volume on reconstitution days (about 37.8% of US equity, a lower bound) | LIT-07 Chinco, Sammon 2024 | not seen | SECONDARY |

**Has it shrunk for the Nasdaq-100?** No Nasdaq-100 study after 2015 was found. LIT-05 reports no time trend. The S&P 500 evidence (LIT-06) says the effect has largely gone, but its main causes (MidCap migration) are specific to S&P's index family. Treat a Nasdaq-100 effect as unmeasured since 2015.

**What to measure around the 2026 dates (LIT-05's windows mapped onto the calendar; the 1997-2015 ranking rules LIT-05 describes differ from today's, see `../2026-12-02_A3_index-mechanics/README.md`):**

| Window | Date | Measure |
|---|---|---|
| AD1 under the old rule | Mon 2026-11-02 | start of pre-announcement drift for likely adds/deletes (already past) |
| AD2 under the old rule | Mon 2026-11-30 | shares-outstanding date (already past) |
| Announcement | Fri 2026-12-11 after the close | list of adds and deletes; first-time vs repeat |
| AD3 | Mon 2026-12-14 | first-day abnormal return of adds and deletes |
| ED (last trading day before effective) | Fri 2026-12-18 | closing-auction volume of adds/deletes as a multiple of normal; QQQ creations/redemptions |
| Effective | Mon 2026-12-21 | |
| ED+1 to ED+60 | about mid-March 2027 | does the deletes' drop reverse (+8.08% in 1997-2015)? do first-time adds hold? |

Benchmark each against the Nasdaq Composite or a factor model, as LIT-05 did, and set the index-level change against plain drift. The literature is about the added and deleted stocks, not QQQ's own price: the 100 members' weights shift, and no paper read predicts a QQQ-level move from the reconstitution.

## 3. Index concentration and the Nasdaq-100 special rebalances

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| Uncapped (cap-weighted) Nasdaq-100 counterfactual returned 24.8%/yr vs 23.3% for the capped index, 2019-2024 (a statistically significant 1.5%/yr); 3.4%/yr gap in 2023-2024; QQQ returned 23.1%/yr net, 1.7% below the counterfactual (3.6% in 2023-2024) | LIT-09 Pastor, Sikorskaya, Wang 2026, Table 2 | 2019-2024 | no |
| The Nasdaq-100 has capped weights since 1998-12-21; its special-rebalance trigger (over-4.5% names summing above 48%) sits just under the tax-code 5%/50% fund limit; S&P 500 Growth adopted a 4.8%/50% cap on 2024-06-21 and Russell a 4.5%/45% cap on 2025-03-24 | LIT-09 | | no |
| Funds near the diversification limit trim their largest holdings and perform worse; a constraint-based ownership measure predicts returns, mainly among the largest firms (mechanism: caps suppress optimists, so largest names can be underpriced) | LIT-09 | fund holdings Sep 2019-2024 | no |
| 2023 special rebalance: reference 2023-07-03, announced 2023-07-14, effective before the open 2023-07-24; no adds or deletes; largest weights cut | LIT-08 Nasdaq notice | | no |
| Highest-concentration third of 1964-2024: equal-weight bottom 490 of the S&P 500 beat equal-weight top 10 in 88% of rolling 5-year windows (69% overall) | LIT-10 (CFA Institute blog, Hartford data) | 1964-2024 | SECONDARY, practitioner |

**No academic study of the 2011 or 2023 Nasdaq-100 special rebalances was found.** Only news and practitioner notes describe them (not read; not in SOURCES). **No peer-reviewed study read tests aggregate returns after top-heavy weights;** LIT-10 is a practitioner blog on S&P 500 constituents, read through a summarizing fetch tool. QUBE's own A3 file puts the over-4.5% group at 31.61%, 16.39 points under 48%, so no special rebalance is close; LIT-09's point is that the cap itself is a standing drag when concentration rises, a slow effect, not a dated event.

## 4. Leveraged and inverse ETFs on the same index (TQQQ, SQQQ class)

Mechanics (LIT-12, LIT-16): a fund with leverage L must trade about A x (L^2 - L) x r at the close after index return r on assets A. For +3x that is 6 x A x r; for -3x, 12 x A x r: both buy after up days and sell after down days.

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| LETF rebalancing estimated at 16.8% (50.2%) of market-on-close volume on a 1% (5%) market day, Feb 2009 | LIT-11 Cheng, Madhavan 2009, as cited in LIT-16 | Feb 2009 | yes; SECONDARY |
| A 1% broad-market move triggers about $1.04bn of LETF rebalancing (about 0.84% of daily stock volume, NAV $20.14bn at 2011-12-15); last-hour trading causes price reaction and extra volatility in every category; about 30.7 bp extra end-of-day return volatility for an average technology (Nasdaq-100) stock per 1% move; smaller in 2010-2011 than 2006-2009 | LIT-12 Tuzun 2013 (Fed FEDS) | Jun 2006-Dec 2011 | yes |
| Critic: flows into and out of LETFs offset rebalancing; rebalancing demand falls by up to 74% (+3x) and 63% (+2x) once flows are counted; flows occur on about 75% of +/-3x ETF-days | LIT-13 Ivanov, Lenkey 2014 (JFM 2018) | Jun 2006-May 2014; 31 funds | yes |
| End-of-day LETF rebalancing effect is about 4 times the option-dealer effect at the close; both revert at the next day's open | LIT-15 Barbon, Beckmeyer, Buraschi, Moerke 2021 | stocks 2005-2020; joint 2012-2019 | no |
| Markets with a larger LETF share show stronger last-30-minute momentum; LETF hedging demand predicts the last half hour in equity-index and bond futures | LIT-16 Baltussen, Da, Lammers, Martens 2021 | 2006-2020 subsample for LETFs | no |
| Market-on-close fill risk means LETF hedging can start about 30 minutes before the close | LIT-14 Shum et al. 2016, as cited in LIT-16 | not seen | SECONDARY |

**For QQQ.** The effect is intraday and on the close, and the papers find it reverts the next morning (LIT-15, LIT-16). No paper read studies TQQQ/SQQQ separately or any period after mid-2020. The papers bear on how QQQ closes on big days, not on QUBE's 6-week view.

## 5. Same-day (0DTE) options and dealer gamma

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| S&P 500: the rest-of-day return predicts the last-30-minute return with slope 6.63 (t 4.78) on days the dealer-gamma proxy is negative, and 0.82 (t 1.03, not significant) when positive; 2,930 negative vs 3,158 positive days; the move reverts over following days. The proxy assumes dealers are long all calls and short all puts (assumption iii) | LIT-16 Baltussen et al. 2021, Table 7 | Jan 1996-May 2020 (gamma from OptionMetrics, then SqueezeMetrics) | no, but pre-0DTE-boom |
| Single stocks: hedgers' net purchased option positions lower volatility; net written positions raise it | LIT-18 Pearson, Poteshman, White 2006 (published as Ni et al., RFS 2021) | 1990-2001 | yes |
| Large negative gamma imbalance gives end-of-day momentum, positive gives reversal (stocks) | LIT-15 | 2005-2020 | no |
| Cross-section: intraday losers rebound in the last 30 minutes; not explained by gamma hedging | LIT-17 Baltussen, Da, Soebhag 2026 | 1993-2024 | no |
| 0DTE: high open-interest gamma does not propagate volatility; intraday 0DTE volume shocks do not amplify recent index returns | LIT-19 Dim, Eraker, Vilkov 2024 | SPX | ABSTRACT-ONLY |
| 0DTE: 1 SD more 0DTE volume goes with almost 14% higher S&P 500 daily volatility | LIT-20 Brogaard, Han, Won 2023 (via Bloomberg 2023-05-18) | SPX | SECONDARY |
| 0DTE: S&P 500 volatility 60 bp (annualized) lower on 0DTE days; higher dealer net gamma predicts lower volatility over the next 10 minutes, fading within about an hour | LIT-21 Adams et al. (via Quantpedia) | SPX | SECONDARY |
| Review: dealer 0DTE net gamma estimated by CBOE at 0.04%-0.17% of daily S&P futures liquidity; evidence mixed; too little history | LIT-22 Xiao 2024 (Bank of England blog) | review | SECONDARY |

**Gamma-flip estimates.** No academic paper read tests a "zero-gamma flip" price level as a predictor of direction over days or weeks. The closest test is LIT-16: the sign of a dealer-gamma proxy conditions last-30-minute continuation versus none, on the S&P 500, before 2020, and the effect reverses within days. The 0DTE-era papers disagree (LIT-19, LIT-21 say dealer gamma damps or does not spread volatility; LIT-20 says more 0DTE volume, more volatility), and none was read in full because SSRN blocks automated access. All study SPX, not QQQ options.

## 6. Momentum, drawdown and recovery

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| Past 12-month excess return predicts the next 1-12 months positively for all 58 futures, then partially reverses; strongest in extreme markets | LIT-23 Moskowitz, Ooi, Pedersen 2012 | 1985-2009 | yes |
| Trend following was positive in 8 of the 10 largest 60/40 drawdowns since 1880; those drawdowns averaged about 15 months; trend can fail in fast crashes (1987) | LIT-24 Hurst, Ooi, Pedersen 2017 (AQR authors) | 1880-2016 | no |
| Turning points (12-month and 2-month trend signals disagree: "correction" or "rebound") became more frequent in 2009-2019; static 12-month trend earned about 6.4%/yr 1990-2022 but 0.3%/yr 2009-2019 (10% vol); for equities the 1-month vs 12-month disagreement may be the more informative pair | LIT-27 Goulding, Harvey, Mazzoleni 2023 (FAJ) | 1990-2022 | no |
| The same four-state scheme applied to equity indices | LIT-28 GHM 2023 (JFE) | not seen | SECONDARY |
| Momentum crashes happen in "panic" states (after market falls, high volatility) and coincide with rebounds; past losers beat past winners (loser decile +163% Mar-May 2009) | LIT-25 Daniel, Moskowitz 2014 | US 1927-2013 | yes |
| A 100% two-year run-up does not predict low mean returns, but crash probability (40% drawdown) rises from 20% (+50% net of market) to 53% (+100%) and 80% (+150%); volatility, turnover, issuance and an accelerating price path forecast crashes | LIT-26 Greenwood, Shleifer, You 2017 (JFE 2019) | US industries 1926-2014 | no (to 2014) |
| After a 12-month fall of 50% or more, about 60% chance of a positive next year, returns 14.0-18.4% higher; a 0 to -10% prior year goes with 5.6-6.2% lower next-year return; falls up to -40% are more often followed by another fall. **The modest-decline result is not present in the 41-major-market subsample** | LIT-29 Goetzmann, Kim 2017 | 101 markets 1692-2015 | no (to 2015) |
| Drawdown/drawup triggers on 10 indexes incl. the Nasdaq Composite: no conclusive short-term predictability; continuations more common than reversals | LIT-30 Brandi 2020 (Banco Central do Brasil) | series end 2015-12-31 | no (to 2015) |
| Dot-com: Internet stocks +1,000% early 1998 to Feb 2000; short-sale limits let optimists set prices; post-lockup excess returns as low as -33%; the burst lines up with lockup expirations and insider selling | LIT-31 Ofek, Richardson 2003 | 1998-2000 | yes |

## Added question 7: QQQ and the 10-year yield (bears on REL)

| Claim | Source | Sample | Pre-2015 |
|---|---|---|---|
| The bond-stock beta (daily bond return on stock return) was positive in the late 20th century, negative 2000-2020, and turned positive again in 2023-2025 (too early to call a lasting return); recent shifts were short-lived; comovement is largest in high-risk-premium periods | LIT-32 Campbell, Pflueger, Viceira 2025 | 1970-2025Q2 | no |

Stocks rising with the 10-year yield (QUBE's REL, beta +0.10%/bp, corr +0.30 over 63 sessions) is the same thing as a negative bond-stock beta: the 2000-2020 sign, the opposite of LIT-32's 2023-2025 reading. The literature treats the sign as a regime that flips with whether inflation or growth news dominates, so a 63-session reading is a state, not a law.

## What the literature says we should measure that we do not yet measure

1. **Tail, not only the share up.** For P3 and the base rate, add the probability of a further drawdown of a set size within the horizon, and the run-up features of LIT-26 (volatility, turnover, issuance, price-path acceleration). LIT-26 found the mean says nothing while the crash odds carry the information; "83% up" cannot see that.
2. **A defined failure for P1.** "Failure" as a close below the V's low within N sessions, counted per episode, against all episodes ex-1999-2003, before any label moves from SEEN.
3. **Trend state.** Classify QQQ each session as bull / correction / bear / rebound from its 12-month and 1- or 2-month returns (LIT-27, LIT-28), and tabulate ^NDX returns after each state ex-1999-2003, against drift.
4. **Trailing 12-month return bins** (LIT-29) beside distance-from-high, to see whether the 83%-up base rate survives a different conditioning.
5. **Leveraged-ETF rebalancing estimate.** Daily: sum over Nasdaq-100 leveraged funds of assets x (L^2 - L) x index return, net of that day's share-count change (LIT-13), as a share of Nasdaq-100 closing volume. Then QUBE's own test of LIT-16 on QQQ: does the rest-of-day return predict the last 30 minutes in 2024-2026, and does it reverse next day?
6. **The gamma test the literature supports, instead of a level.** Condition the last-30-minute regression on the sign of the dealer-gamma proxy (LIT-16) and record the next-day reversal. A free-tier proxy that assumes dealers are long calls and short puts carries LIT-16's assumption (iii); the 0DTE-era papers that use actual dealer positions (LIT-21) find the opposite sign on volatility. NDX and SPX option gamma are HENRY's to read: ask by packet.
7. **Reconstitution event box** for 12/11-12/18 and ED+60 (table in section 2), including closing-auction volume as a multiple of normal (LIT-06, LIT-07) and first-time vs repeat additions (LIT-05).
8. **Cap drag as a tracked relationship.** Capped Nasdaq-100 vs a cap-weighted counterfactual return gap, and the 50%-minus-weights-over-5% buffer (LIT-09), beside the 4.5%/48% distance QUBE already holds.
9. **Vehicle-driven co-movement.** Average pairwise correlation of Nasdaq-100 members against QQQ turnover and creation/redemption activity (LIT-02, LIT-01).
10. **Supply events in top holdings.** Lockup expirations, insider selling and issuance in the largest names (LIT-31, LIT-26).
11. **Bond-stock regime split.** Report the yield beta with LIT-32's convention and, where data allow, split the 10-year move into real yield and breakeven: the two components have behaved differently (LIT-32).

## Which of our own findings it contradicts

| Our finding | Verdict | Papers | Plain words |
|---|---|---|---|
| BASE: from 10-15% under a high, 3-month median +8.4%, 83% up (^NDX ex-1999-2003, n=722 overlapping days) | **Weakly contradicted** | LIT-29 | Across 101 markets, a modest 12-month decline (0 to -10%) was followed by 5.6-6.2% lower next-year returns, and falls up to -40% more often by another fall. Different conditioning (12-month return, not distance from the high), annual horizon, country panel, and the result is absent in the 41 major markets. Not enough to drop the base rate; enough to test it under item 4 above. |
| VIEW: 65% for a 2027-01-15 close at or above 650; range 640-700 | **No paper contradicts it** | LIT-05, LIT-15, LIT-16 | Reconstitution, leveraged-ETF and gamma effects in the literature are intraday or stock-level and revert within days; none predicts a QQQ-level move over six weeks. |
| P1 (SEEN): recent V-rebounds fail more often than the long run | **Consistent, untested** | LIT-27 | Turning points became more frequent after 2009, which fits a recent rise in failed rebounds; it does not test QQQ's V shape. |
| P2 (NO EDGE): chips lagging in a rebound under the 200-day does not predict another leg down | **Consistent** | LIT-25 | In rebounds after falls, former leaders usually lag former losers; lagging leaders are the normal pattern, so no signal is the expected result (interpretive: chips as former leaders). |
| P3 (NO EDGE): a sharp V near the highs does not beat ordinary drift (83% vs 83%) | **Consistent on the mean; the test is blind to the tail** | LIT-26, LIT-30 | LIT-26 also finds no mean effect from a price pattern, but finds the crash probability does move; a share-up test cannot see that. The finding stands; extend the test (item 1). |
| REL: QQQ moves with the 10-year yield | **Consistent with the 2000-2020 regime; opposite to LIT-32's 2023-2025 reading** | LIT-32 | Worth logging as a regime change since mid-2025, not as a contradiction. |
| POS: QQQ just above its zero-gamma flip (662-665) on a free-tier proxy | **The level is not contradicted; using it beyond the same day is** | LIT-16, LIT-19, LIT-21 | The evidence ties gamma sign to the last 30 minutes, reversing within days, on SPX before 2020; 0DTE-era work says dealer gamma damps or does not spread volatility. No paper supports the flip as a multi-day direction signal. |
| ERA: QQQ and ^NDX disagree in 1999-2003, so that era is excluded | **No bearing** | none | No paper on early-QQQ tracking was found. Excluding the dot-com era also drops the episode that LIT-26 and LIT-31 study; P1 and P3 counts should say so. |

## Blocked sources

| Site | What happened | Effect |
|---|---|---|
| SSRN (papers.ssrn.com) | HTTP 403 with a "Just a moment..." bot challenge on the PDF delivery URL (curl) and on the abstract page (WebFetch). Skipped, no workaround. | LIT-04, LIT-07, LIT-19, LIT-20, LIT-21 not read in full |
| Journal of Investment Management (joim.com) | Full text needs a login or guest account; not attempted (log in to nothing) | LIT-11 SECONDARY |
| Subscription journals (ScienceDirect, OUP, Wiley published versions) | Not attempted; free working-paper or author copies used instead | Published versions of LIT-01, LIT-06, LIT-18 not read; numbers come from the working papers |
| nasdaq.com 2021 research note on additions (`nasdaq.com/docs/2021/04/22/EN.pdf`) | No HTTP response (curl code 000) on the one attempt; not a confirmed block | Not in SOURCES |

## Method and limits

- 29 papers, one index notice (LIT-08) and two blog posts (LIT-10 practitioner, LIT-22 Bank of England staff). PDFs were downloaded with a plain client and text-extracted; figures were copied from that text with table or section named where possible. Pages read through the WebFetch tool (LIT-10, LIT-19, LIT-21, LIT-22) passed through a summarizing model and are marked SECONDARY or ABSTRACT-ONLY.
- Working-paper versions were read for LIT-01, LIT-06, LIT-13, LIT-18, LIT-25, LIT-26, LIT-29; published numbers may differ.
- Of the 32 rows, 10 have samples ending before 2015. The post-2020 evidence on 0DTE, the market most changed since these studies, is the thinnest and least read.
