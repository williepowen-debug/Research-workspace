# KRE research, Track A: what the academic literature says about technical analysis
**Date:** 2026-12-03 (written 17:21 ET, from `date`) | **Mode:** Thesis | **Confidence:** Medium. Classic results are confirmed in their text; no study covers KRE, sector ETFs or bank indexes.

**Asked by:** Will, in DEWEY's window, 2026-12-03 17:13 ET: *"ok apporved you can go on all four in order one at a time"*. This answers the plan DEWEY offered at 17:11 ET (Tracks A to D, run in that order). This is Track A. **Not a WALTER REQ.** No trade recommendation; trades are TERRY's.
**Already held, not repeated:** KREW's 42-paper review `AGENTS/KREW/collection/literature/LITERATURE.md` (ETF plumbing, short interest, flows, banks and rates, the 2023 runs, rebalancing, put open interest). None of its 42 papers is in this report. KREW's own tests are referenced by their Q numbers in `AGENTS/KREW/collection/QUESTIONS.md`.

## Key finding
Simple chart rules (moving averages, breakouts, trend-following) made money on US stock indexes until about the late 1980s. Since then the edge has been close to nil after trading costs, once you allow for the number of rules tried [ACADEMIC: A1-02, A1-03, A3-02]. **No academic study of these rules on KRE, on sector ETFs or on a bank index was found.** Support and resistance levels work only slightly better than arbitrary levels, and only because orders already sit there [ACADEMIC: A2-03, A2-05]. That matches KREW's Q15 result on the broken $68.32 line. KREW's run of about 2 passes in roughly 45+ tests is what pure chance would produce. The literature gives a concrete bar for future tests: a t-statistic of about 3, a fixed holdout period and trading costs included [ACADEMIC: A3-01, A3-03].

## 1. Do trading rules work on stock indexes? (A1)

| ID | Study | Sample | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|---|
| A1-01 | Brock, Lakonishok & LeBaron 1992, J. Finance 47(5) | Dow 1897–1986 | "strong support for the technical strategies"; returns after sell signals were negative; no trading costs | ABSTRACT-ONLY | [ACADEMIC] |
| A1-02 | Sullivan, Timmermann & White 1999, J. Finance 54(5) | Dow 1897–1996; S&P futures 1984–96 | Survives in 1897–1986. **1987–96 out of sample:** BLL's best rule about 8.5%/yr, p-value **0.15 adjusted for the rules tried** (0.05 alone); on Sharpe ratio, 0.72 adjusted (0.12 alone). The best rule as of end-1986 (a 5-day average) earned 2.8%/yr, p 0.322. **S&P futures, 7,846 rules:** adjusted p about 0.90 (0.99 on Sharpe). The best 100-year rule breaks even at a 0.27% cost per trade | FULL; **DEWEY checked the text** | [ACADEMIC] |
| A1-03 | Park & Irwin 2007, J. Econ. Surveys 21(4) | 95 modern studies | 56 positive, 20 negative, 19 mixed; profitable in US stocks "until the late 1980s, but not thereafter" (2004 working paper) | SKIMMED | [ACADEMIC] |
| A1-04 | Han, Yang & Zhou 2013, JFQA 48(5) | US portfolios sorted by volatility | moving-average timing works best in **high-volatility** portfolios, with alphas larger than momentum | ABSTRACT-ONLY (no figures) | [ACADEMIC] |
| A1-05 | Neely, Rapach, Tu & Zhou 2014, Mgmt Sci 60(7) | S&P 500, monthly | buy signals: premium 48–94 bp/month higher than sell signals; technical-indicator out-of-sample R² **0.65%**; investor gain up to 317 bp/yr. The 11.24% recession / −2.80% expansion R² is **technical and economic indicators together** | FULL (WP); **DEWEY checked the text** | [ACADEMIC] |
| A1-06 | Moskowitz, Ooi & Pedersen 2012, JFE 104 | 58 futures (9 equity indexes), 1985–2009 | 12-month trend positive in all 58, significant in 52; **before costs** | SKIMMED | [ACADEMIC] |
| A1-07 | Hurst, Ooi & Pedersen 2017, JPM 44(1) | 67 markets, 1880–2016 | average Sharpe about 0.4 per market before costs | SKIMMED | [INSTITUTIONAL] (AQR) |
| A1-08 | Glabadanidis 2015, Rev. Fin. 15(3) | US decile portfolios | moving-average timing earns "3–7% per year after transaction costs"; pays off like a protective put | ABSTRACT-ONLY | [ACADEMIC] |
| A1-09 / A1-10 | Zarattini & Antonacci 2024 (SSRN, not fetched); Massaad et al. 2024 (arXiv 2412.14361) | 48 US industries | 18.2%/yr with a Sharpe of 1.39 (reported only); a walk-forward retest for 2000–2024 "fell short of market benchmarks" | REPORTED-ONLY / preprint | [UNVERIFIED] |
| A1-11 | McLean & Pontiff 2016, J. Finance 71(1) | 82 cross-sectional predictors (2013 WP) | about 35% decay after publication (WP); 26% / 58% in the journal version (reported only); analogy only, not index trend rules | SKIMMED | [ACADEMIC] |

**What this means for KRE.** The evidence is strongest exactly where KRE is not: long histories, broad markets, futures, and before trading costs. Two results point toward KRE, and both are thin. Han-Yang-Zhou find the rules work best in high-volatility, small-stock portfolios, which describes an equal-weight fund of small banks. Neely et al. find technical signals carry information mainly near recessions. Neither paper has been read past its abstract or applied to a bank index. **A search for studies on sector ETFs and bank indexes found blogs and one GitHub backtest, and nothing peer-reviewed.** A Swiss "bank index" study the search engine surfaced is a broad market index compiled by a bank, and it is dropped (A1-12).

## 2. Patterns, levels, round numbers and volume (A2)

| ID | Study | Result | Read | Tag |
|---|---|---|---|---|
| A2-01 | Lo, Mamaysky & Wang 2000, J. Finance (NBER w7613) | **Defines chart patterns by formula, without hindsight**: a smoothed price, a 38-day rolling window, and detection 3 days after the pattern completes. 5 of 10 patterns change the next-day return distribution on NYSE/AMEX stocks, and 10 of 10 on Nasdaq. The authors: this "does not guarantee a profitable trading strategy" | SKIMMED | [ACADEMIC] |
| A2-02 | Savin, Weller & Zvingelis 2007, J. Fin. Econometrics | Head-and-shoulders: 5–7%/yr only after risk adjustment, combined with the market. **As a stand-alone short it lost money in the S&P 500 in 1990–99**; Russell 2000 break-even cost 6–39.5 bp one way | SKIMMED | [ACADEMIC] |
| A2-03 | Osler 2000, FRBNY Economic Policy Review | Currencies, intraday: rates bounced off **arbitrary** levels **56.2%** of the time and off firms' **published** levels **60.8%**. The firms' own rankings of level strength carried no information | SKIMMED; **DEWEY checked the text** | [ACADEMIC] |
| A2-04 | Osler 2003, J. Finance (FRBNY SR125) | Stop and take-profit orders cluster at round numbers; stop-loss buys cluster just above round numbers (14.4% at endings 01–10 against 7.4% at 90–99) | SKIMMED | [ACADEMIC] |
| A2-05 | Kavajecz & Odders-White 2004, RFS 17(4) | Support and resistance levels coincide with peaks of resting limit-order depth: the rules locate orders that are already there | ABSTRACT-ONLY | [ACADEMIC] |
| A2-06 | Bhattacharya, Holden & Jacobsen 2012, Mgmt Sci | Round numbers in US stocks: returns of −7 to −13 bp over 24 hours after a price crosses a whole dollar; the authors say this is not exploitable after costs | SKIMMED | [ACADEMIC] |
| A2-07 / A2-08 | Donaldson & Kim 1993; De Ceuster et al. 1998 | Dow 100-point barriers; the critique calls them a method artefact | ABSTRACT / REPORTED-ONLY | [ACADEMIC] |
| A2-09 / A2-10 | George & Hwang 2004; Li & Yu 2012 | Nearness to the 52-week high predicts returns (stocks; the Dow at index level) | REPORTED / ABSTRACT-ONLY | [ACADEMIC] |
| A2-12 | Gervais, Kaniel & Mingelgrin 2001, J. Finance | A high-volume day (top 10% of the past 50 days) predicts +0.50–0.94% over 20 days in single stocks, **strongest when that day's own return was ordinary** | SKIMMED | [ACADEMIC] |
| A2-13 | Campbell, Grossman & Wang 1993, QJE (NBER w4193) | Value-weighted index, 1962–87: price moves on high-volume days tend to reverse. Volume × return coefficient −0.33 (s.e. 0.06). Small (R² +0.8 points) and weaker once 1987 is included | SKIMMED (scanned) | [ACADEMIC] |
| A2-14 | Llorente, Michaely, Saar & Wang 2002, RFS | When volume comes from informed trading, it predicts **continuation**, not reversal | REPORTED-ONLY | [ACADEMIC] |
| A2-16 | "Capitulation" (record-volume down days in indexes or ETFs) | **No peer-reviewed study found** within budget | n/a | gap |

**What this means for KRE.**
- **KREW's Q15 already ran Osler's control.** Q15 found that the broken $68.32 line behaved like any level the same distance away. Osler's comparison of published against arbitrary levels is the same design, and in currencies it found an edge of only 4.6 points. Kavajecz-Odders-White explain why: a level holds when orders rest there. KREW has no order-book data, so whether orders rest at $68.32 is UNKNOWN.
- **KREW's objection to chart patterns has an answer.** In its 12/03 plan KREW dropped chart patterns because it had "no definition that avoids hindsight". Lo-Mamaysky-Wang supply one. The prior is weak, though: the patterns change the shape of returns, not their profit, and head-and-shoulders lost money on its own in 1990–99.
- **Round numbers.** HENRY's $65 and $60 bands, and $70, are round numbers. The literature says stop orders cluster just beyond such numbers (currencies, A2-04), and in US stocks the price effect is penny-sized and not tradeable (A2-06). That is a description of where orders may sit, not a forecast.
- **12/03 record volume (47.4M shares, KREW).** The literature points both ways: high-volume moves in an index partly reverse (A2-13, 1962–87, small), while informed volume continues (A2-14). No study of index or ETF capitulation was found. **No sign can be drawn from the literature.**

## 3. How to judge many tests honestly (A3)

| ID | Study | Practical rule, in the paper's numbers | Read | Tag |
|---|---|---|---|---|
| A3-01 | White 2000, Econometrica 68(5) | Judge the best rule against all the rules tried: in its example, the best of 3,654 models has p **0.0036 alone and 0.204 adjusted** | SKIMMED | [ACADEMIC] |
| A3-02 | Bajgrowicz & Scaillet 2012, JFE | Dow 1897–2011, false-discovery control at 10%: **one-way costs of 5–35 bp erase all out-of-sample edge**, and the best rules could not be picked in advance | SKIMMED | [ACADEMIC] |
| A3-03 | Harvey, Liu & Zhu 2016, RFS 29(1) | A new finding should clear **t > 3.0** (Bonferroni 3.78; BHY at 1% 3.39; about 2.8 at a 5% false-discovery rate) | SKIMMED (2014 WP) | [ACADEMIC] |
| A3-05 | Hansen 2005, JBES 23(4) | Adding 3,304 poor models moved White's p from 10.6% to 96.3%, and Hansen's test only from 4.8% to 10%: **do not pad a family of tests with junk** | SKIMMED | [ACADEMIC] |
| A3-07 | Romano & Wolf 2005, Econometrica 73(4) | A stepwise test finds every surviving rule while controlling family error | SKIMMED | [ACADEMIC] |
| A3-08 | Harvey & Liu 2015, JPM "Backtesting" | A Sharpe of 0.75 over 240 months after 200 tests becomes 0.32; Sharpes under 0.4 lose more than half | SKIMMED | [ACADEMIC] |
| A3-10 | Chordia, Goyal & Saretto 2020, RFS | Hurdle about 3.8 (time series) and 3.4 (cross section); 45.3% of rejections are false if multiple testing is ignored | ABSTRACT-ONLY | [ACADEMIC] |
| A3-15 | Boudoukh, Richardson & Whitelaw 2008, RFS | Overlapping windows give near-duplicate estimates, so "confirmed at several horizons" is largely one observation | ABSTRACT-ONLY | [ACADEMIC] |

**Arithmetic for about 45 tests, as an illustration** (DEWEY recomputed it; this is not a re-grade of KREW's work). If 45 independent tests have no real effect, each at a 5% bar, about 2.25 pass by chance, and the chance of 2 or more passing is **0.665** (0.948 at a 10% bar). Bonferroni at 5% over 45 tests needs p ≤ 0.0011 per test, which is a t of about 3.26. Caveats: KREW's tests are correlated (36 of them are calendar cuts), which lowers the penalty (White p.1115; HLZ §4.7). KREW grades by its own pre-set bars, not 5% p-values. KREW's own count is "about 10 readings plus 36 calendar cuts" before 12/03, then Q9–Q20 on 12/03 (`RESEARCH_PLAN_2026-12-03.md`, `QUESTIONS.md`). Even so, the reading holds: **2 fragile passes in this many tests is what noise produces.** KREW already labels both passes fragile.

## Tests the literature suggests KREW could run (KREW decides; each must be defined before its data is read)
Hansen (A3-05) warns against padding the family, so this list is short. Every test added counts toward the total.

| # | Candidate | Definition from | Prior from the literature |
|---|---|---|---|
| T1 | **Adopt the family rule:** keep one register of every KRE test ever run, and require a t of about 3 or more, a holdout period set in advance and one-way costs (5–35 bp) before calling anything an edge | A3-01, A3-03, A3-02 | a method, not a test; costs nothing |
| T2 | One family of trend rules on KRE, 2006–2026: the 200-day average, and 12-month trend, against buy-and-hold, net of costs, with 2020 onward held out | A1-02, A1-06 | low on broad indexes; Han-Yang-Zhou is the reason to try it on a high-volatility fund |
| T3 | High-volume days (top 10% of the past 50) on KRE, split by that day's return; next 20 sessions | A2-12 | mixed (A2-13 against A2-14); answers the 12/03 question descriptively |
| T4 | Head-and-shoulders and its relatives, by the Lo-Mamaysky-Wang formula | A2-01, A2-02 | weak, and costly to build; only if Will wants chart patterns tested |

Not suggested: more support-level tests (Q15 already ran the control); round-number tests (the US-stock effect is penny-sized); 52-week anchors (single-stock momentum evidence, reported only).

## Counter-evidence
- **Technical signals do carry information on the aggregate market** (A1-05), concentrated near recessions, which is exactly when a bank fund matters most. That cuts against "it is all noise".
- **Trend-following works across 58–67 markets over a century** (A1-06, A1-07), before costs, on futures. A daily-traded ETF with a 0.01% spread (KREW, `collection/liquidity/`) has low costs, which weakens the cost objection for slow rules.
- **The counter-view to a replication crisis:** 82.4% of US cross-sectional factors replicate, and the posterior false-discovery rate is 0.1% (Jensen, Kelly & Pedersen 2023, A3-09). That covers cross-sectional factors, not price rules on one instrument.
- **Moving-average timing after costs:** 3–7%/yr on US portfolios (A1-08, abstract only).

## Source quality assessment
- **Checked by DEWEY at the original text:** A1-02 (two figures corrected from the sub-agent's summary), A1-05 (one label corrected: the recession R² is macro and technical together), A2-03, and the 45-test arithmetic.
- **Read by sub-agents in a primary copy, summarized and not re-checked by DEWEY:** most rows marked SKIMMED or FULL.
- **Abstract only or reported only:** A1-01, A1-04, A1-08, A2-05, A2-07 to A2-10, A2-14, A3-10, A3-15, and the deflated-Sharpe and backtest-overfitting papers (not tabled). Use those as pointers, not figures.
- **How far it applies to KRE:** almost every sample is a broad index, single stocks, currencies or futures, and many end before 2000. **Nothing here studies KRE, a sector ETF or a bank index.**

## References (accessed 2026-12-03)
- A1-01 https://ideas.repec.org/a/bla/jfinan/v47y1992i5p1731-64.html
- A1-02, A3-04 https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Sullivan_Timmermann_White.pdf
- A1-03 https://ideas.repec.org/a/bla/jecsur/v21y2007i4p786-826.html
- A1-04 https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/new-anomaly-the-crosssectional-profitability-of-technical-analysis/B9E41049F2E55B4F274D46E72ECA8E29
- A1-05 https://fraser.stlouisfed.org/docs/publications/frbsl_wp/2010-008.pdf
- A1-06 https://fairmodel.econ.yale.edu/ec439/jpde.pdf
- A1-07 https://fairmodel.econ.yale.edu/ec439/hurst.pdf
- A1-08 https://ideas.repec.org/a/bla/irvfin/v15y2015i3p387-425.html
- A1-09 https://ssrn.com/abstract=4857230 (not fetched; SSRN refuses automated access)
- A1-10 https://arxiv.org/abs/2412.14361
- A1-11 https://ivey.uwo.ca/media/3775549/pontiff.pdf
- A2-01 https://www.nber.org/system/files/working_papers/w7613/w7613.pdf
- A2-02 https://ideas.repec.org/a/oup/jfinec/v5yi2p243-265.html
- A2-03 https://resources.newyorkfed.org/medialibrary/media/research/epr/00v06n2/0007osle.pdf
- A2-04 https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr125.pdf
- A2-05 https://ideas.repec.org/a/oup/rfinst/v17y2004i4p1043-1071.html
- A2-06 https://host.kelley.iu.edu/cholden/Bhattacharya%20Holden%20and%20Jacobsen%20(2012).pdf
- A2-07 https://ideas.repec.org/a/cup/jfinqa/v28y1993i03p313-330_00.html
- A2-08 https://ideas.repec.org/a/eee/empfin/v5y1998i3p263-279.html
- A2-10 https://econpapers.repec.org/RePEc:eee:jfinec:v:104:y:2012:i:2:p:401-419
- A2-12 https://rodneywhitecenter.wharton.upenn.edu/wp-content/uploads/2014/04/9901.pdf
- A2-13 https://www.nber.org/system/files/working_papers/w4193/w4193.pdf
- A2-14 https://www.nber.org/papers/w8312
- A3-01 https://users.ssc.wisc.edu/~bhansen/718/White2000.pdf
- A3-02 https://bashtage.github.io/kevinsheppard.com/files/teaching/mfe/advanced-econometrics/Bajgrowicz_Scaillet.pdf
- A3-03 https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html
- A3-05 https://cdr.lib.unc.edu/downloads/zp38wf793?locale=en
- A3-07 https://econpapers.repec.org/RePEc:ecm:emetrp:v:73:y:2005:i:4:p:1237-1282
- A3-08 https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF
- A3-09 https://research-api.cbs.dk/ws/portalfiles/portal/95651880/theis_ingerslev_jensen_et_al_is_there_a_replication_crisis_in_finance_publishersversion.pdf
- A3-10 https://ideas.repec.org/a/oup/rfinst/v33y2020i5p2134-2179..html
- A3-15 https://archive.nyu.edu/handle/2451/26623

## Process report
**Searches run:** three data-return sub-agents (trading rules; patterns, levels and volume; multiple testing), each with a budget of about 15 searches and 12 fetches. They used 41 searches and about 39 fetches, running slightly over on fetches. WebFetch was not available to the sub-agents, so they fetched with plain curl and its default client string, on open endpoints only. DEWEY pulled three PDFs itself to check the key figures.
**Corrections at the check:** the STW 1987–96 figures (the sub-agent's "best rule p about 0.12" is the Sharpe figure judged alone; the adjusted figures are 0.15 for mean return and 0.72 for Sharpe) and the Neely recession R² (the combined model, not technical indicators alone). A1-09 and A1-10 had their URLs swapped in the scratch file; fixed here.
**Data gaps:** no study of KRE, of sector ETFs or of bank indexes; no capitulation study; no small-sample rule for about 8 clustered episodes (the effective-sample rule in A3's notes is partly from memory and is not used here); the Han-Yang-Zhou and Brock et al. figures were not reached.
**Blocked sites (stopped, never worked around):** acfr.aut.ac.nz (403), dash.harvard.edu (429; the NBER copy was used instead), escholarship.org (an empty 202 reply that looks like a bot challenge). Not attempted, already known to refuse: SSRN, core.ac.uk, hub.hku.hk (the only open copy of Hsu, Hsu & Kuan 2010).
**Confidence:** High on what the classic papers say (checked at the text); Medium on how far it carries to KRE; Low on anything read at abstract level.
**If I had more time:** the full Han-Yang-Zhou paper (the most KRE-relevant result); Zakamulin's moving-average timing papers; one more pass for industry-index trend studies.
**Tradeable?** No. This is a literature review with no KRE-tested edge, so there is nothing for TERRY to construct.
**Next:** Track B (bank stocks as a warning signal), then C, then D, one at a time, as Will ordered at 17:13 ET.
