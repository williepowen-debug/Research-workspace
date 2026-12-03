# KRE research, Track C: why KRE's price behaves as it does: overnight returns, the close, leveraged funds, momentum, volatility
**Date:** 2026-12-03 (written 17:38 ET, from `date`) | **Mode:** Thesis | **Confidence:** Medium. The main papers are checked at the text; none studies KRE or bank ETFs directly.

**Asked by:** Will, in DEWEY's window, 2026-12-03 17:13 ET: *"ok apporved you can go on all four in order one at a time"*. This is Track C of 4 (A: `output/2026-12-03_kre-technical-analysis-literature.md`; B: `output/2026-12-03_kre-bank-stocks-as-warning-signal-literature.md`). **Not a WALTER REQ.** No trade recommendation (TERRY constructs). Implied volatility is VIOLET's and dealer positioning HENRY's; this report covers realized volatility and flows only.
**KREW's facts this report sets against the literature** (from `AGENTS/KREW/FACT_SHEET.md`, as of 12/02–12/03):
- Since 2006 all of KRE's gain came overnight: close-to-open +933% against open-to-close −77%. SPY: +382% and +78%.
- The first half hour holds 62% of KRE's daily range, against 42% for SPY (58 sessions of 5-minute bars).
- KRE's 21-session realized volatility against SPY's is 0.59, the lowest since 2006 (12/02).
- Q5: big banks one day ahead, NO EDGE. Q11: realized volatility after a down day in a calm regime, NO EDGE.

## Key finding
- **KRE's "all gains overnight" pattern is NOT what the literature leads one to expect for small stocks.** The best-known study finds that the largest stocks earn "essentially all" their premium overnight, while "the well-known small-stock effect is entirely an intraday phenomenon" [ACADEMIC: C1-01, DEWEY checked the text]. Two other things apply. The overnight drift in index futures has "averaged close to zero since 2021" [C1-08, checked]. And some of the overnight effect elsewhere comes from how the opening price is measured [C1-16, reported only]. So KRE's split is either a feature of the ETF wrapper and its hedging flows, or partly a measurement effect of Yahoo's opening prices. The literature cannot say which.
- **The close is where flows bite.** 3x leveraged funds' daily rebalancing hits **financial and small stocks hardest**: about 6% of last-hour volume in the average financial stock in late 2011, up to 18% in small stocks. Each 1% index move pushes the close by about 13 bp [ACADEMIC: C2-02, checked]. The effect partly reverses next day, and a 2024 survey calls it "economically insignificant" [C2-06].
- **Realized volatility forecasts volatility, not direction** [C3-01, checked; C3-02, checked]. That matches KREW's Q11. No study tests a sector-to-market volatility ratio such as KRE's 0.59.

## 1. Overnight, intraday and the close (C1)

| ID | Study | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|
| C1-01 | Lou, Polk & Skouras, "A tug of war", JFE 134 (2019) | US market 1993–2013: intraday 0.38%/month against overnight 0.55%. "For the largest stocks, essentially all of their risk premium is earned overnight"; "the well-known small-stock effect is entirely an intraday phenomenon". Survives midquote opening prices: "bid-ask bounce is not responsible" | FULL; **DEWEY checked the text** | [ACADEMIC] |
| C1-02 | Lou, Polk & Skouras, "The day destroys the night" (WP 2024) | smoothed past overnight market returns forecast the next quarter negatively (R² 16%); individual investors drive overnight returns, intermediaries intraday | SKIMMED | [ACADEMIC] (WP) |
| C1-03 | Baltussen, Da, Lammers & Martens, JFE 142 (2021) | 60+ futures, 1974–2020: the rest-of-day return predicts the last 30 minutes (t 7.29, out-of-sample R² 2.88%), stable across both halves of the sample; attributed to option market makers and **leveraged ETFs hedging in the direction of the move** | SKIMMED | [ACADEMIC] |
| C1-04 | Baltussen, Da & Soebhag, "End-of-day reversal" (WP Sept 2026) | individual stocks down on the day rebound in the last 30 minutes: 3.55 bp/day value-weighted (t 11.05) and 5.81 bp equal-weighted (t 17.75), stronger in smaller stocks | SKIMMED | [ACADEMIC] (WP) |
| C1-05 | Bogousslavsky, JFE 141 (2021) (WP read) | 1985–2015: "Size and illiquidity premia are realized in the last thirty minutes of trading"; overnight returns show "no marked relation to firm size" | SKIMMED | [ACADEMIC] |
| C1-06 | Heston, Korajczyk & Sadka, J. Finance 65(4) (2010) | a stock's return in a given half hour repeats at the same half hour on later days for at least 40 days; strongest at the open | SKIMMED | [ACADEMIC] |
| C1-07 / C1-08 | Boyarchenko, Larsen & Whelan, RFS 36(9) 2023; NY Fed Liberty Street, July 2026 | E-mini 2–3 a.m. ET window: about 3.7%/yr in 1998–2020, "more than 60 percent" of the 5.9% close-to-close return; "averaged close to zero since 2021"; the NightShares overnight ETFs closed after 14 months | ABSTRACT / FULL; **DEWEY checked the NY Fed text** | [ACADEMIC] |
| C1-09 | Dyhrberg, Félez-Viñas, Foley & Putniņš (WP 2022) | closing-auction design across 45 markets | SKIMMED | [ACADEMIC] (WP) |
| C1-10 / C1-11 | Glasserman et al. (arXiv 2025); Wang et al. (arXiv 2009) | news timing and overnight returns; the daytime leg contributes more to return *variance*, and the two legs are anti-correlated | ABSTRACT | [ACADEMIC] (preprint) |
| C1-12 | Gao, Han, Li & Zhou, JFE 129 (2018) | the first half hour (with overnight) predicts the last half hour in SPY and ten ETFs | REPORTED-ONLY | [ACADEMIC] |
| C1-16 | Berkman, Koch, Tuttle & Zhang, JFQA 47(4) (2012) | positive overnight returns reverse intraday, driven by an opening price high against intraday midquotes in high-attention stocks | REPORTED-ONLY | [ACADEMIC] |
| C1-18 | Salotra et al., *Risks* (MDPI) 14(4) art. 84 (2026) | ten sector ETFs, 1999–2025: overnight-only "consistently outperformed across all ten"; daytime lost money in 8 of 10. Whether a financial ETF is in the set is UNKNOWN | REPORTED-ONLY (mdpi.com 403) | [UNVERIFIED] |

**What this means for KRE.**
- **The overnight split cuts against the small-stock pattern.** The one study of sector ETFs (C1-18, unread) points KRE's way, so this may be an ETF-wrapper effect: the fund is priced at the open from its holdings' opening prints, and hedgers trade it during the day. That is a hypothesis, not a finding.
- **Opening prices.** KREW's split uses Yahoo opening prices; C1-16 and C1-01 show the opening-price definition can matter. A midquote open is not available free.
- **The first half hour.** KREW's 62% range share fits the open-concentrated periodicity in C1-06. The firmer finding is end-of-day: the rest of the day predicts the last 30 minutes (C1-03), partly through leveraged-ETF hedging, and down stocks rebound late (C1-04). KREW holds only about 60 days of free 5-minute bars, too few to test either.

## 2. Leveraged funds, momentum, big-to-small lead-lag, 52-week anchors (C2)

| ID | Study | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|
| C2-02 | Tuzun, Fed FEDS 2013-48 | for a 1% move in financial indexes, leveraged-ETF rebalancing equals **2.1% of daily volume** in an average financial stock. Last hour: 4–8% after 2008, about 6% in December 2011; small stocks up to 18% of closing-hour volume. End-of-day price push **13 bp** (financials) and 12.7 bp (small stocks). Hypothetical flows, December 2011 volatility | FULL; **DEWEY checked the text** | [ACADEMIC] (Fed) |
| C2-01 | Ivanov & Lenkey, Fed FEDS 2014-106; J. Fin. Markets 41 (2018) | net of share creations and redemptions, rebalancing explains 0.5–1.8% of late-day returns (about 0.9 bp); flows cut rebalancing needs by up to 74% | SKIMMED (WP) | [ACADEMIC] |
| C2-06 | Lenkey, *Quantitative Finance and Economics* (2024 survey) | effects "statistically significant but economically insignificant"; no front-running strategy profitable after costs; closing-auction volume rose from 3.1% to 7.5% of daily volume (2010–18). The author co-wrote C2-01 | FULL | [ACADEMIC] |
| C2-04 / C2-05 / C2-03 | Bai, Bond & Hatch 2015; Shum et al. 2016; Cheng & Madhavan 2009 | 63 financial and real-estate stocks, 2008–10: $1M of demand moves the last hour 12.9 bp (via the survey) | REPORTED-ONLY | [ACADEMIC] |
| C2-12 | George & Hwang, J. Finance (2004) | industry momentum 0.45%/month (t 3.43), about zero in January; nearness to the 52-week high absorbs most of it; stocks near 52-week lows show a January rebound (tax-loss) | FULL (author copy) | [ACADEMIC] |
| C2-09 / C2-10 / C2-11 | Moskowitz & Grinblatt 1999; Asness, Porter & Stevens; Grundy & Martin 2001 | industry momentum strongest at one month (abstract); over one month industries continue while stocks within them reverse; one-month industry momentum does not survive bid-ask bounce or skipping a month | REPORTED-ONLY | [ACADEMIC] |
| C2-13 | Lo & MacKinlay, NBER w2977 (1990) | weekly, 1962–87: last week's large-stock return correlates **27.6%** with this week's small-stock return; reverse direction **2.0%** | SKIMMED | [ACADEMIC] |
| C2-14 | Hou, RFS 20(4) (2007) | lead-lag is mainly within industries, driven by slow reaction to bad news, strongest in small, neglected industries | ABSTRACT-ONLY | [ACADEMIC] |
| C2-15 / C2-17 | Li & Yu, JFE 2012; Hong, Jordan & Liu 2015 | Dow near its 52-week high predicts higher returns, near its all-time high lower; the 52-week-high effect is mainly under-reaction to industry news | ABSTRACT / REPORTED | [ACADEMIC] |

**What this means for KRE.**
- **Leveraged funds.** DPST, the 3x regional-bank fund, trades the same small banks near the close. The literature puts the push at about 13 bp per 1% index move, partly reversed the next day, and small after netting flows. Every stock sample ends in 2014, and no paper studies regional banks or DPST. Whether DPST's flows matter for KRE today is UNKNOWN.
- **Lead-lag.** KREW's Q5 tested *daily* lead-lag and found no edge. The classic evidence is *weekly* (27.6% against 2.0%), and Hou says the effect is strongest in exactly KRE's kind of industry. A weekly test has not been run.
- **52-week lows.** Nothing studies industry or ETF behaviour near lows. The only finding at stock level is a January rebound, the tax-loss pattern KREW's calendar tests did not find in December (0 of 36).

## 3. Realized volatility (C3)

| ID | Study | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|
| C3-01 | Moreira & Muir, J. Finance (2017) | market: alpha 4.9%, appraisal ratio 0.33, **25%** higher Sharpe. Variance is "highly forecastable at short horizons" and forecasts are "only weakly related to future returns" | FULL; **DEWEY checked the text** | [ACADEMIC] |
| C3-02 | Cederburg, O'Doherty, Wang & Yan, JFE (2020) | across 103 strategies the managed version wins **53**, loses **50**; in real time the combined strategy has a lower certainty-equivalent return than the original in **72 of 103** | SKIMMED; **DEWEY checked the text** | [ACADEMIC] |
| C3-03 / C3-05 | Bekaert & Wu, RFS (2000); Figlewski & Wang (NYU WP 2000) | volatility rises after falls, but not through leverage: a "down market effect", "much weaker or nonexistent" on up-moves, dying out "over a few months"; elasticity "less than half" of 1.0. Samples exclude banks | SKIMMED | [ACADEMIC] |
| C3-04 | Danielsson, Valenzuela & Zer, RFS (2018) | 60 countries, up to 211 years: **long stretches of low volatility** predict banking crises (a 1% fall below trend raises crisis probability by 1.01% over five years); the level alone does not | SKIMMED | [ACADEMIC] |
| C3-06 / C3-07 | Corsi (2009) HAR; Andersen, Bollerslev, Diebold & Labys (1999) | S&P futures 1990–2007: next-day volatility loads 0.372 on the last day, 0.343 on the last week and 0.224 on the last month; long memory (d about 0.4, FX), so there is no single half-life | SKIMMED | [ACADEMIC] |
| C3-08 | Giglio, Kelly & Pruitt, JFE (2016) | US 1946–2011: high **financial-sector** volatility predicts the bad tail of industrial production (out-of-sample quantile R² 5.21% against −0.72% for non-financial; read from an extracted table) | SKIMMED | [ACADEMIC] |
| C3-10 | Curry, Elmer & Fissel, FDIC WP 2004-03 | return volatility rises steadily over the 16 quarters before a bank fails ("2.47 … to 13.87 percent"; units unclear) | SKIMMED | [ACADEMIC] (FDIC) |

**What this means for KRE.**
- **Volatility predicts volatility, not direction.** That matches Q11. 12/03's fall on record volume should, by C3-05, lift KRE's realized volatility for weeks to months, more after falls than after rises. That is a statement about volatility, not price.
- **KRE's calm against SPY (0.59) has no tested meaning.** In this literature it is *high* financial-sector or bank volatility that precedes distress (C3-08, C3-10). The low-volatility-before-crisis result (C3-04) is multi-year, market-wide and country-level, so it does not carry to a 21-session ratio.

## Tests the literature suggests KREW could run (KREW decides; each must be defined before its data is read; Track A's family warning applies)
| # | Candidate | From | Feasible with held data? |
|---|---|---|---|
| C-T1 | Weekly lead-lag: does KBWB's (or big banks') return in week *t* predict KRE's in week *t*+1? Q5 tested only daily | C2-13, C2-14 | yes (KRE, KBWB daily since 2011) |
| C-T2 | After big KRE days (|move| ≥ 2%), the next close-to-open return: a daily proxy for leveraged-fund close push and next-day reversal | C2-02, C2-01 | yes, descriptive; cannot separate DPST from other flows |
| C-T3 | Rest-of-day return predicting the last 30 minutes, for KRE against SPY | C1-03, C1-04 | **no**: free 5-minute bars reach only about 60 days |

Not suggested: further overnight-split tests (the open-price question needs midquotes, which are not free); a volatility-ratio signal (no literature basis, and Q11 already found nothing).

## Counter-evidence
- Overnight: the sector-ETF study (C1-18, unread) says overnight-only beat buy-and-hold in all ten sector ETFs, which supports KRE's pattern as normal *for ETFs*. C1-11 notes the daytime leg drives more of the variance.
- Leveraged ETFs: the strongest numbers (Tuzun) are hypothetical flows at 2011 volatility; net of flows the effect is about 0.9 bp (C2-01), and the survey author co-wrote that paper.
- Volatility management: works for the market in-sample (C3-01) but not reliably in real time (C3-02); momentum is the one consistent exception.

## Source quality assessment
- **Checked by DEWEY at the text:** C1-01 (three quotations), C1-08 (the "close to zero since 2021" and "more than 60 percent" quotations), C2-02 (2.1%, 18%, 13 bp, 12.7 bp, 4–8%, 6%), C3-01 (4.9%, 0.33, 25%, "only weakly related"), C3-02 (53, 50, 72 of 103; the 72 is a certainty-equivalent comparison, which the sub-agent described loosely as "earned less").
- **Read by sub-agents, not re-checked:** the other SKIMMED rows.
- **Reported only:** C1-12, C1-16, C1-18, C2-03 to C2-05, C2-09 to C2-11, C2-15, C2-17, Christie (1982), Liu-Tang-Zhou (2019).
- **Coverage:** no study of KRE, of bank ETFs or of DPST; the leveraged-ETF stock data end in 2014; the leverage-effect samples exclude banks.

## References (accessed 2026-12-03)
- C1-01 https://personal.lse.ac.uk/polk/research/TugOfWar.pdf
- C1-02 https://personal.lse.ac.uk/loud/LouPolkSkouras.pdf
- C1-03 https://www3.nd.edu/~zda/intramom.pdf
- C1-04 https://www3.nd.edu/~zda/EOD.pdf
- C1-05 https://finance.unibocconi.eu/sites/default/files/files/media/attachments/The%2520Cross-Section%2520of%2520Intraday%2520and%2520Overnight%2520Returns_21Dec1620170112151545.pdf
- C1-06 https://arxiv.org/pdf/1005.3535.pdf
- C1-07 https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf
- C1-08 https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/
- C1-09 https://opus.lib.uts.edu.au/bitstream/10453/155907/2/SSRN_ClosingPrice.pdf
- C1-10 https://arxiv.org/abs/2507.04481
- C1-11 https://arxiv.org/abs/0903.0993
- C1-16 https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/paying-attention-overnight-returns-and-the-hidden-cost-of-buying-at-the-open/F9AAD159B512C651F09D5D52011D88E0
- C1-18 https://www.mdpi.com/2227-9091/14/4/84/htm (refused, 403; not read)
- C2-01 https://www.federalreserve.gov/econresdata/feds/2014/files/2014106pap.pdf
- C2-02 https://www.federalreserve.gov/pubs/feds/2013/201348/201348pap.pdf
- C2-06 https://www.aimspress.com/aimspress-data/qfe/2024/4/PDF/QFE-08-04-031.pdf
- C2-09 https://www.aqr.com/insights/research/journal-article/do-industries-explain-momentum
- C2-12 https://www.bauer.uh.edu/tgeorge/papers/gh4-paper.pdf
- C2-13 https://www.nber.org/system/files/working_papers/w2977/w2977.pdf
- C2-14 https://ideas.repec.org/a/oup/rfinst/v20y2007i4p1113-1138.html
- C2-15 https://ideas.repec.org/a/eee/jfinec/v104y2012i2p401-419.html
- C3-01 https://amoreira2.github.io/alan-moreira.github.io/VolPortfolios_published.pdf
- C3-02 https://www.lehigh.edu/~xuy219/research/COWY.pdf
- C3-03 https://www.bauer.uh.edu/wu/Papers/RFS2000_AsyVol.pdf
- C3-04 https://www.fmg.ac.uk/sites/default/files/publications/dp-57.pdf
- C3-05 https://archive.nyu.edu/jspui/bitstream/2451/26702/2/FIN-00-037.pdf
- C3-06 https://statmath.wu.ac.at/~hauser/LVs/FinEtricsQF/References/Corsi2009JFinEtrics_LMmodelRealizedVola.pdf
- C3-07 https://archive.nyu.edu/bitstream/2451/27128/2/wpa99061.pdf
- C3-08 https://www.nber.org/papers/w20963.pdf
- C3-10 https://www.fdic.gov/analysis/archived-research/working-papers/2004/wp2004-03.pdf

## Process report
**Searches run:** three data-return sub-agents (overnight and intraday; flows, momentum and lead-lag; realized volatility), each with a budget of about 15 searches and 12 fetches; about 39 searches and about 41 fetches used (slightly over on fetches), by plain curl on open endpoints. DEWEY pulled five primary documents to check the key figures.
**Corrections at the check:** C3-02's 72 of 103 is a certainty-equivalent comparison, now worded that way. Nothing else changed.
**Blocked sites (stopped, never worked around):** mdpi.com (403; the sector-ETF overnight study C1-18 stays unread), typeset.io (403), markus.scholar.princeton.edu (403). Known refusers not attempted: SSRN, core.ac.uk (the only free copy of Liu-Tang-Zhou 2019). Dead links (404, not blocks): joim.com, sjpyun.github.io.
**Data gaps:** no study of KRE, of bank ETFs or of DPST; no study of a sector-to-market volatility ratio; no study of industry or ETF behaviour near 52-week lows; no free intraday history long enough to test the end-of-day findings.
**Confidence:** High on what the checked papers say; Medium-Low on how far they carry to KRE.
**If I had more time:** the MDPI sector-ETF overnight paper by another route (if a non-refusing copy exists); DPST's daily assets to size its rebalancing against KRE holdings' closing volume.
**Tradeable?** No KRE-tested edge, so nothing for TERRY to construct.
**Next:** Track D (published analysts' technical views on KRE), last of the four.
