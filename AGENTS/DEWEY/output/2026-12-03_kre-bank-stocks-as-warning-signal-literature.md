# KRE research, Track B: do falls in bank stocks warn of crises, recessions or bank trouble?
**Date:** 2026-12-03 (written 17:28 ET, from `date`) | **Mode:** Thesis | **Confidence:** Medium-High on what the main papers say (key figures checked at the text); Medium on how far they apply to a 14% KRE fall.

**Asked by:** Will, in DEWEY's window, 2026-12-03 17:13 ET: *"ok apporved you can go on all four in order one at a time"*. This is Track B of 4; Track A is `output/2026-12-03_kre-technical-analysis-literature.md`. **Not a WALTER REQ.** No trade recommendation (TERRY constructs). **Bank credit judgments stay REGINALD's**: this report collects what the literature says the stock signal is worth, not whether today's banks are sound.
**Already held, not repeated:** KREW's 42 papers (`AGENTS/KREW/collection/literature/`), including the 2023-run studies and Ehresmann-Morelli-Wang on regional-bank factor residuals. KREW's episode ledger (`collection/episodes/EPISODES.tsv`) already sorts KRE's 64 declines of 10% or more into bank-led, market-wide and mixed.

## Key finding
**A bank-stock fall of 30% or more is a serious macro signal. A fall of about 15% or less, KRE's size today, carries little.** Across 46 countries and 1870–2016, a 30% fall in bank stocks within a year was followed by real GDP 2.6% lower after one year and 3.4% lower after three, and bank credit 5.7 points of GDP lower. In crises with a panic, the stock crash came first in 74% of cases, on average 7.5 months before the panic [ACADEMIC: B1-01, DEWEY checked the text]. Falls of 0–15% showed "weaker effects" in the same study. **It misses a lot:** only 57% of recorded banking crises involved such a crash. **For individual banks:** stock prices start falling 9–24 months before supervisory downgrades or failure, but out of sample they add little to what accounting and supervisory data already show [ACADEMIC: B2-02, B2-03, B2-04]. Measures of systemic risk built from stock prices rank *which* banks get hurt; they are poor at timing *when* [B2-05, B2-06].

**Where KRE stands (DEWEY, from KREW's price file):** 14.0% under its 252-session high at the 12/03 close ($67.02 against $77.93). Since 2006 KRE has crossed the 30% line three times (unadjusted closes; a fall ends when the old high is regained):

| First close 30% under the high | Low | Fall to the low | What followed |
|---|---|---|---|
| 2008-01-03 | 2009-03-09 | −71.2% | 2008 crisis and recession |
| 2018-12-21 | 2020-03-23 | −57.2% | No recession in 2019; the fall then ran on into the COVID crash. It became one episode only because KRE did not regain its 2018 high in between |
| 2023-03-09 | 2023-05-04 | −54.2% | Bank failures (SVB, Signature, First Republic); no recession. A Fed estimate puts the credit tightening at +0.4 point of unemployment (B1-06) |

*Recipe:* `AGENTS/KREW/collection/prices/KRE.csv` (Yahoo, unadjusted Close), peak-to-trough on closes; an episode starts at the first close 30% under the running high and ends at the first close back at that high. These figures are DEWEY's arithmetic on KREW's data, not KREW's record. Unadjusted prices overstate the falls slightly because dividends are left out.

## 1. Bank-stock crashes and the economy (B1)

| ID | Study | Sample | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|---|
| B1-01 | Baron, Verner & Xiong, "Banking crises without panics", QJE 136(1) 2021 (NBER w26908) | 46 countries, 1870–2016 | crash = a bank-equity fall over 30% in a year: **263** country-years. GDP **−2.6%** at 1 year and **−3.4%** at 3 years; credit-to-GDP **−5.7 pp** at 3 years. **57%** of narrative crises involve such a crash. Panic **7.5 months** after the crash on average; the crash comes first in **74%** (69 of 93). In the US in 2007–08, spreads stayed under 1 point until September 2008, **21 months** after bank stocks began falling. Falls of 0 to −15%: "weaker effects"; over 45%: about 3% permanent output loss. No false-alarm rate in the main text (it is in the appendix, not obtained) | FULL main text; **DEWEY checked the text** | [ACADEMIC] |
| B1-02 | Baron & Xiong, "Credit expansion and neglected crash risk", QJE 132(2) 2017 | 20 developed countries, 1920–2012 | the reverse question: a quarterly crash (under −30%) happens in 3.2% of quarters; the chance of one within 1, 2 or 3 years is 8.0%, 13.9% and 19.3%; each standard deviation of credit expansion adds 2.7 to 5.4 points | SKIMMED | [ACADEMIC] |
| B1-03 | Kuvshinov, Richter & Zimmermann, "The shifts and the shocks", ECB WP 2672 (2022) | 17 countries, 1870–2016 | after 1945, a 1 s.d. fall in bank asset values goes with 1% lower GDP growth over 5 years; before 1945, no power beyond non-bank stocks. Outside crisis windows, "no clear relationship"; no signal when leverage is low or volatility already high | SKIMMED | [ACADEMIC] |
| B1-04 | Cole, Moshirian & Wu, J. Banking & Finance 32(6) 2008 | 36 countries | bank stock returns predict GDP growth beyond the market index | ABSTRACT-ONLY | [ACADEMIC] |
| B1-05 | Cavallo, Morelli, Zarutskie & Baylor, Fed FEDS Note, 2024-05-24 | SLOOS bank responses through 2023 | a sizable negative credit-supply shock in H2 2022 to Q1 2023, **before and during** the March 2023 failures; "does not point to" further adverse shocks over the rest of 2023 | SKIMMED | [ACADEMIC] (Fed) |
| B1-06 | Cúrdia, FRBSF Economic Letter 2024-11 | SLOOS 2007–2023, VAR | 2023 tightening was seen only in the GFC and COVID; credit-supply shocks including the March 2023 closures added **0.4 point** to unemployment by end-2023. Model estimate | SKIMMED | [ACADEMIC] (Fed) |
| B1-07 | Baron, Verner & Xiong, "Identifying banking crises" (2018 draft) | same | bank-equity crashes flag crises 2.6 months before bank credit spreads spike and 5.4 months before corporate spreads do; falls alone give "false positives" | SKIMMED (draft; superseded) | [ACADEMIC] |
| B1-08 | Romer & Romer, AER 107(10) 2017 | 24 OECD countries, 1967–2012 | output losses after financial distress are "only moderate" on average and "highly variable" across episodes | ABSTRACT-ONLY | [ACADEMIC] |
| B1-09 | Stock & Watson, JEL 41(3) 2003 | 7 OECD countries | asset-price predictors of output are unstable over time | REPORTED-ONLY | [ACADEMIC] |

## 2. Market signals for individual banks and the system (B2)

| ID | Study | Result, in the paper's numbers | Read | Tag |
|---|---|---|---|---|
| B2-02 | Krainer & Lopez, JMCB 2004 (FRBSF Economic Letter, Jan 2003) | stock prices precede bank holding company rating changes "by at least nine months". Out of sample, downgrade signals are correct **about 45%** of the time 4 quarters ahead and **66%** 1 quarter ahead; "little statistical difference" against supervisory data alone | FULL (letter); **DEWEY checked the text** | [ACADEMIC] (Fed) |
| B2-03 | Curry, Elmer & Fissel, FDIC WP 2004-03 | about 55 failed banks and thrifts, 1989–95: returns significantly negative in 13 of the 16 quarters before failure; adding market data lifts out-of-sample accuracy only from 94% to 95% ("insignificant") | SKIMMED | [ACADEMIC] (FDIC) |
| B2-04 | Curry, Elmer & Fissel, FDIC WP 2001-01 | 270 downgrades, 1988–96: prices trend down "as much as two years before" a downgrade to rating 3–5; excess returns add information only for ratings 4–5 | SKIMMED | [ACADEMIC] (FDIC) |
| B2-05 | Acharya, Brunnermeier & Pierret, NBER w33211 (rev. Jul 2025) | 1,131 institutions and 51 failures, 1959–2023 (including 2023): systemic-risk measures rank institutions "conditional on a stress episode, rather than the aggregate time series". SRISK/ME AUC **0.9096** (market leverage 0.8801), pooled and in-sample; ΔCoVaR, eΔCoVaR and MES rise 6–8 quarters before the last Call Report. No SVB-specific readout | SKIMMED; **DEWEY checked the AUC text** | [ACADEMIC] |
| B2-06 | Idier, Lamé & Mésonnier, JBF 2014 | 65 large US holding companies: the plain Tier 1 ratio beat MES at predicting 2007–09 losses; the results "weaken the case" for MES | SKIMMED | [ACADEMIC] |
| B2-07 | Brownlees & Engle, RFS 2017 | SRISK flagged Fannie, Freddie, Morgan Stanley, Bear and Lehman "as early as 2005-Q1"; aggregate SRISK predicts falls in industrial production. A capital-shortfall ranking for large firms, not a failure clock | SKIMMED | [ACADEMIC] |
| B2-08 | Gropp, Vesala & Vulpes, JMCB 2006 | 84 EU banks, event = a rating downgrade: distance-to-default predicts 6–18 months ahead but "quite poor[ly]" close to the event | SKIMMED | [ACADEMIC] |
| B2-09 | Simons & Cross, NEER (Boston Fed) 1991 | **counter-evidence:** 22 downgrades to rating 4–5, 1981–87: returns "fail to anticipate" them; only 12 of 22 had negative abnormal returns | SKIMMED | [ACADEMIC] (Fed) |
| B2-10 to B2-15 | Giglio, Kelly & Pruitt 2016; Adrian & Brunnermeier 2016; Acharya et al. 2017; Löffler & Raupach 2018; Benoit et al. 2017; Flannery 1998 | abstracts only: few systemic-risk measures predict the macro downside (financial-sector volatility does best); the measures can move opposite to true risk | REPORTED-ONLY | [ACADEMIC] |

## What this means for KRE
- **Size matters more than direction.** KRE is 14% under its high. In the main study, falls of that size showed weak effects; the macro signal starts at about 30% and strengthens past 45%. A move from today's level to the 30% line means about $54.55 (0.70 × $77.93, unadjusted). That is arithmetic, not a forecast.
- **The signal comes early, then waits.** When a crisis did follow, bank stocks led spreads and panics by months (7.5 on average; 21 in the US in 2007–08). So a bank-stock fall with calm credit spreads is *consistent* with the early phase. It is also what most of the false alarms looked like. The literature cannot tell the two apart from price alone, and that is exactly what REGINALD's bank-side work is for.
- **2023 is the recent proof of both sides.** KRE fell 54% and three banks failed, but the macro damage was small (0.4 point of unemployment, model estimate) and the credit-supply shock began *before* the crash (B1-05, B1-06).
- **For bank-by-bank warning**, prices lead supervisors by 9–24 months but add little to good accounting data out of sample (B2-02 to B2-04). On a KRE scale this supports KREW's standing rule: **do not infer bank-credit health from ETF price**, in either direction.
- **Systemic-risk measures tell you who, not when** (B2-05, B2-06). The free daily measure is NYU V-Lab SRISK; it covers large firms, not most of KRE's 150 small banks.

## Counter-evidence
- BVX's own caveats: 43% of crises came without a 30% crash, some crashes "might be solely driven by equity market noise", and the false-alarm count sits in an appendix not obtained.
- Before 1945, bank stocks added nothing beyond the general stock market, and outside crisis windows the relation disappears (B1-03).
- Output losses after distress are moderate on average and vary a lot (B1-08); asset-price predictors are unstable over time (B1-09).
- At the bank level, market data were not significantly better than supervisory data (B2-02, B2-03), and one study found returns did not anticipate downgrades at all (B2-09).

## Source quality assessment
- **Checked by DEWEY at the original text:** B1-01 (seven figures; the sub-agent's "7 months" corrected to 7.5), B2-02 (the 9-month lead, 45% and 66%), B2-05 (the AUC figures and the "conditional on a stress episode" quotation).
- **Read by sub-agents in a primary copy, not re-checked:** the other SKIMMED rows.
- **Abstract or reported only:** B1-04, B1-08, B1-09, B2-10 to B2-15.
- **Gaps:** the BVX appendix (false-alarm rate); the QJE text (the working paper was used, so published figures may differ slightly); no study counts US bank-index drawdowns against US recessions, including the misses (1998, 2011, 2016); no study of regional-against-large divergence as a warning beyond the Fed note KREW holds; no SRISK history for SVB, Signature or First Republic was pulled; option-implied signals were not searched.

## References (accessed 2026-12-03)
- B1-01 https://www.nber.org/system/files/working_papers/w26908/w26908.pdf
- B1-02 https://www.princeton.edu/~wxiong/papers/CreditExpansion.pdf
- B1-03 https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2672~44af06d20b.en.pdf
- B1-04 https://econpapers.repec.org/RePEc:eee:jbfina:v:32:y:2008:i:6:p:995-1007
- B1-05 https://www.federalreserve.gov/econres/notes/feds-notes/measuring-bank-credit-supply-shocks-using-the-senior-loan-officer-survey-20240524.html
- B1-06 https://www.frbsf.org/research-and-insights/publications/economic-letter/2024/05/economic-effects-of-tighter-lending-by-banks/
- B1-07 https://www.princeton.edu/~wxiong/papers/BankingCrisis.pdf
- B1-08 https://econpapers.repec.org/RePEc:aea:aecrev:v:107:y:2017:i:10:p:3072-3118
- B1-09 https://econpapers.repec.org/RePEc:aea:jeclit:v:41:y:2003:i:3:p:788-829 (not fetched)
- B2-01 https://www.federalreserve.gov/econres/feds/comparing-market-and-supervisory-assessments-of-bank-performance-who-knows-what-when.htm (scanned; abstract only)
- B2-02 https://www.frbsf.org/research-and-insights/publications/economic-letter/2003/01/using-equity-market-information-to-monitor-banking-institutions/
- B2-03 https://www.fdic.gov/analysis/archived-research/working-papers/2004/wp2004-03.pdf
- B2-04 https://www.fdic.gov/analysis/archived-research/working-papers/2001/wp2001-01.pdf
- B2-05 https://nber.org/system/files/working_papers/w33211/w33211.pdf
- B2-06 https://publications.banque-france.fr/sites/default/files/medias/documents/working-paper_348_2011.pdf
- B2-07 https://www.esrb.europa.eu/pub/pdf/wp/esrbwp37.en.pdf
- B2-08 https://www.bostonfed.org/-/media/Documents/other/pdf/groppetal.pdf
- B2-09 https://www.bostonfed.org/-/media/Documents/neer/neer391d.pdf
- B2-11 https://www.nber.org/papers/w17454
- B2-12 https://pages.stern.nyu.edu/~sternfin/vacharya/public_html/pdfs/MeasuringSystemicRisk_RFS_MR_final.pdf
- B2-13 https://ideas.repec.org/a/cup/jfinqa/v53y2018i01p269-298_00.html
- B2-14 https://econpapers.repec.org/RePEc:oup:revfin:v:21:y:2017:i:1:p:109-152
- B2-15 https://ideas.repec.org/a/mcb/jmoncb/v30y1998i3p273-305.html

## Process report
**Searches run:** two data-return sub-agents (macro prediction; bank-level and systemic market signals), each with a budget of about 15 searches and 12 fetches; 26 searches and about 23 fetches used, by plain curl on open endpoints. DEWEY pulled three primary documents to check the key figures, and computed KRE's 30% drawdowns from KREW's price file.
**Corrections at the check:** BVX panic timing is 7.5 months, not 7. Everything else checked held.
**Unverified and excluded:** a "$457B to $926B aggregate market-implied shortfall, 2023" figure attributed in a search summary to "Cecchetti, Kim and Kim" could not be traced to a source and is not used.
**Source frustrations:** BIS and IMF links for Gropp-Vesala-Vulpes and IMF WP/19/180 returned 404 (dead links, not blocks); the Berger-Davies-Flannery Fed PDF is a scanned image. **No site refused access in this track.**
**Confidence:** High on the BVX and Krainer-Lopez figures (checked); Medium on how far they apply to KRE: the samples are country-level bank indexes and individual banks, not a US small-bank ETF.
**If I had more time:** the BVX appendix false-alarm table; a free US bank-index series back to the 1990s to count drawdowns against recessions (KRE starts in 2006); NYU V-Lab SRISK history for the 2023 failures.
**Tradeable?** No KRE-tested edge, so nothing for TERRY to construct. The 30% line ($54.55 unadjusted) is descriptive only.
**Next:** Track C (why KRE's price behaves as it does: industry momentum, overnight returns, leveraged-ETF flows, the 52-week high or low).
