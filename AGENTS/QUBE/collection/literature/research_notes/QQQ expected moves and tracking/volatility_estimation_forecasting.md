# Volatility estimation and forecasting for QQQ / Nasdaq-100 with free daily data, and what fat tails do to 1-sd and 2-sd band coverage

**Written 2026-12-07 13:25 EST** (repo HEAD 4dd4b3538b). Saving a paper's conclusion here is not accepting it.

**Labels.** EVIDENCE = tested on data, sample and period given where recovered. DERIVATION = a property proved under a model, not a market test. CONVENTION/OPINION = a practitioner default, recommendation or author's reading. **OLD** marks evidence whose sample ends before 2010.

**Two kinds of source.** (a) Published papers, read at the depth stated on each row (FULL TEXT, ABSTRACT, or SECONDARY when only a citing summary was seen). (b) **QUBE IN-SESSION** figures: computed 2026-12-07 13:0x ET by the three scripts in `volatility_scripts/` next to this file (`cov.py`, `rev.py`, `iv.py`), on files the desk already holds: QQQ Yahoo dividend-adjusted OHLC 1999-03-10 to 2026-12-02 (`collection/volatility/out/ohlc_adjusted.csv`, desk run 4F of 2026-12-03); ^NDX Yahoo OHLC 1985-10-01 onward (`collection/prices/NDX.csv`, cut at 2026-12-02); ^VXN close from FRED `VXNCLS` 2003-01-02 to 2026-12-03 (`collection/routine/2026-12-04/fred_VXNCLS.csv`). One vendor per series; two calculations on one vendor are not independent validation. Re-run before quoting. QQQ figures use 2004-01 onward; ^NDX figures exclude 1999-2003 (charter default) unless marked "all". Bands are tested out of sample in the sense that every forecast uses data through the prior close only; the parameters (lambda 0.94, window lengths) were not fitted on this sample.

---

## 1. Range-based estimators (Parkinson, Garman-Klass, Rogers-Satchell, Yang-Zhang): efficiency, biases, and fit for an ETF with overnight gaps

### Takeaway
Range estimators that ignore the close-to-open gap (Parkinson, Garman-Klass without the gap term, Rogers-Satchell) understate QQQ volatility badly, because about a third of QQQ's variance (half, lately) arrives overnight; Yang-Zhang is the one built for opening jumps and drift, and on QQQ 2004-2026 a 20-day Yang-Zhang forecast beat the 20-day close-to-close forecast on 21-day-ahead accuracy (QLIKE 0.345 vs 0.426) and produced better-shaped bands. ^NDX OHLC before 1999 is not usable for any range estimator.

### Cited Findings
- Yang & Zhang, "Drift-Independent Volatility Estimation Based on High, Low, Open, and Close Prices", *Journal of Business* 73(3):477-491 (2000): the estimator is unbiased in the continuous limit, independent of drift, and consistent in the presence of opening-price jumps. [DERIVATION; ABSTRACT] — [EconPapers record](https://econpapers.repec.org/RePEc:ucp:jnlbus:v:73:y:2000:i:3:p:477-91); [CityU record](https://scholars.cityu.edu.hk/en/publications/drift-independent-volatility-estimation-based-on-high-low-open-an/)
- Construction (as summarized by secondary sources): Yang-Zhang = overnight (close-to-open) variance + k x open-to-close variance + (1-k) x Rogers-Satchell, with k chosen to minimize estimator variance. Parkinson ignores opening jumps so it underestimates; Parkinson and Garman-Klass assume zero drift; Rogers-Satchell is drift-independent but does not handle opening jumps, so also underestimates. [DERIVATION; SECONDARY] — [arXiv 2205.01370 survey (2022)](https://arxiv.org/pdf/2205.01370); [MIT 18.642 lecture notes, Fall 2024](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/mit18_642_f24_lec17_2.pdf)
- Efficiency: one lecture note gives the Garman-Klass/Yang-Zhang extension an efficiency of about 8x the close-to-close estimator (single secondary claim, under continuous Brownian motion with no jumps). When drift is large relative to volatility the Garman-Klass-Yang-Zhang version overestimates; when opening jumps are large relative to overnight volatility the estimator converges toward close-to-close. [DERIVATION; SECONDARY] — [MIT 18.642 lecture notes, 2024](https://ocw.mit.edu/courses/18-642-topics-in-mathematics-with-applications-in-finance-fall-2024/mit18_642_f24_lec17_2.pdf); [arXiv 2205.01370 (2022)](https://arxiv.org/pdf/2205.01370)
- Shu & Zhang, "Testing range estimators of historical volatility", *Journal of Futures Markets* 26(3):297-313 (2006): in simulation all four range estimators perform very well under continuous geometric Brownian motion; significant differences among them appear when returns include an opening jump or a large drift; adding microstructure noise confirms Alizadeh, Brandt & Diebold (2002) that range estimators are fairly robust to microstructure effects; on S&P 500 index data, range-based variances are quite close to daily integrated variance, supporting their use on market data. [EVIDENCE: simulation + S&P 500; sample period not recovered; ABSTRACT; OLD] — [IDEAS/RePEc](https://ideas.repec.org/a/wly/jfutmk/v26y2006i3p297-313.html)
- QQQ overnight share of variance (sum of squared ln(open/prior close) over sum of squared overnight + session returns): 33.9% for 2004 onward; 51.3% for the 63 sessions to 2026-12-02; calendar 2026 48.7%, 2020 54.8%, 2024 40.9%, 2025 34.9%. [EVIDENCE: QQQ Yahoo adjusted OHLC 2004-2026] — desk run 4F, `collection/volatility/README.md` (run 2026-12-03 09:38 ET)
- QQQ 2004-01 to 2026-12-02, one-day bands from 20-day estimators (n = 5,766 days): Parkinson-20 (high-low only, no gap) held 61.8% of days inside 1 sd and 88.7% inside 2 sd, with 2.8% beyond 3 sd; Yang-Zhang-20 held 69.5% / 93.9% / 1.1%; close-to-close RV20 held 68.7% / 92.9% / 1.5%. 21-day-ahead variance forecast loss (QLIKE, lower is better): Yang-Zhang-20 0.345, close-to-close RV20 0.426, Parkinson-20 0.602. Excess kurtosis of returns divided by the forecast: Yang-Zhang-20 1.80, RV20 2.87. [EVIDENCE: QUBE IN-SESSION, QQQ Yahoo adjusted OHLC, one vendor] — `volatility_scripts/cov.py`
- ^NDX daily OHLC from Yahoo: the open equals the prior close on 87.7% of days 1986-1998, 13.9% of 1999-2003, 0.1% of 2004-2026; the vendor's early ^NDX open is a placeholder, so overnight gaps and Yang-Zhang cannot be computed for ^NDX before about 2004. [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/cov.py`
- Caveat recorded by the desk: from Mon 2026-12-07, NYSE Arca near-round-the-clock trading may change what the vendor's QQQ "open" means; every range or overnight reading after that date must say which open it uses. [CONVENTION/OPINION: desk rule] — `collection/volatility/README.md` (2026-12-03)

### Inferences
- For QQQ, any range estimator must carry the overnight leg; of the four, only Yang-Zhang is designed for it. Parkinson's 61.8% / 88.7% coverage is the size of the error from dropping the gap.
- Yang-Zhang's gain over close-to-close on QQQ is real but modest at 21 days (QLIKE 0.345 vs 0.426) and close to EWMA's (0.338, section 3): the theoretical "8x efficiency" is not what a band user sees, because overnight jumps (which carry no range information) are a large share of QQQ variance.
- If the vendor's open changes meaning after 2026-12-07, Yang-Zhang's overnight/session split changes with it while the total stays close-to-close; a desk using Yang-Zhang should keep close-to-close RV beside it as a control.

### Gaps
- The commonly quoted efficiency figures (Parkinson about 5.2x, Garman-Klass about 7.4x close-to-close) were not verified against the original papers (Parkinson 1980, Garman & Klass 1980, Rogers & Satchell 1991) in this session.
- Shu & Zhang's S&P 500 sample period and error statistics were not recovered (abstract only).
- No published head-to-head of range estimators on QQQ or ^NDX specifically was found.
- Discrete sampling bias (the observed high/low of a discretely traded price understates the true range, biasing range estimators down) is standard in the literature but no sourced magnitude for a liquid ETF was found.

---

## 2. Window length: 20-day versus other windows; bias-variance; which lookback forecasts next-day, next-week, next-month realized volatility

### Takeaway
Short windows react but are noisy; long windows are stable but stale. On QQQ 2004-2026 and ^NDX ex-bubble, the EWMA with lambda 0.94 (an effective memory of about 17 sessions with decaying weights) was the most accurate history-only forecast of the next 21 days' variance; 63-day beat 20-day slightly on QLIKE; 252-day was worst. The 252-day window gives bands that look better on average (73% inside 1 sd) because it is too wide in calm and too narrow in storms, which shows as standardized excess kurtosis of 4.5 vs 2.0 for EWMA.

### Cited Findings
- RiskMetrics Technical Document, 4th edition (J.P. Morgan/Reuters, December 1996): EWMA decay factors 0.94 for daily and 0.97 for one-month forecasts, chosen by minimizing average squared forecast errors across a large number of time series (section 5.3.2). [CONVENTION/OPINION, calibrated on 1990s data; SECONDARY for the selection criterion; OLD] — [RiskMetrics Technical Document PDF](https://hpirotte.ulb.be/library/PROVIDERS,%20REPORTS%20&%20TECHNIQUES/RiskMetrics/RiskMetrics%20before%202006/RiskMetrics_-_Technical_Document.PDF); [UNE working paper citing section 5.3.2](https://www.une.edu.au/__data/assets/pdf_file/0009/76464/unebsop14-1.pdf); [MSCI record](https://www.msci.com/research-and-insights/paper/1996-riskmetrics-technical-document)
- Poon & Granger survey (working-paper version dated 2002-09-18; published *Journal of Economic Literature* 41(2):478-539, 2003): among studies comparing simple historical models (random walk, historical averages, moving averages, EWMA, which the survey groups as "HISVOL") with GARCH, 22 found HISVOL better and 17 found GARCH better (56% / 44%); the authors read HISVOL and GARCH as "roughly equal, although possibly HISVOL does somewhat better". [EVIDENCE: meta-tally of 66 comparable studies to about 2002; FULL TEXT (working paper); OLD] — [PDF, revised edition, third-party host](https://c.mql5.com/forextsd/forum/215/Forecasting%20Volatility%20in%20Financial%20Markets%20-%20A%20Review%20(revised%20edition).pdf); [JEL record](https://ideas.repec.org/a/aea/jeclit/v41y2003i2p478-539.html)
- QQQ 2004-01 to 2026-12-02 (n = 5,746 forecast days), forecast of the mean squared daily return over the next 21 sessions: QLIKE EWMA-0.94 0.338, Yang-Zhang-20 0.345, RV63 0.411, RV20 0.426, RV252 0.449; RMSE of annualized volatility EWMA 8.6 pts, RV20 9.2, RV63 9.7, RV252 10.4. ^NDX 1986-2026 ex 1999-2003 (n = 9,033): QLIKE EWMA 0.339, RV63 0.403, RV20 0.415, RV252 0.444. [EVIDENCE: QUBE IN-SESSION, overlapping daily forecasts, one vendor] — `volatility_scripts/cov.py`
- Same samples, one-day bands at 1 and 2 forecast sd (QQQ): RV20 68.7% / 92.9%; RV63 70.5% / 93.5%; RV252 73.4% / 93.6%; EWMA 70.2% / 93.9%. Excess kurtosis of return divided by forecast: RV20 2.87, RV63 2.56, RV252 4.47, EWMA 1.97. ^NDX ex-bubble: RV20 68.8% / 92.9%, RV252 72.7% / 93.7%, EWMA 70.2% / 94.0%. [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/cov.py`
- Patton (2011, section 3) and Patton-Sheppard: QLIKE is one of the two standard loss functions that give rankings robust to a noisy volatility proxy, and QLIKE had the greatest power in their simulations; that is why QLIKE is the headline here. [EVIDENCE: theory + simulation + IBM 1993-2003] — [Patton 2011, J. Econometrics 160(1):246-256, EconPapers](https://econpapers.repec.org/RePEc:eee:econom:v:160:y:2011:i:1:p:246-256)
- Brownlees, Engle & Kelly, "A practical guide to volatility forecasting through calm and storm", *Journal of Risk* 14(2):3-22 (2011): comparing GARCH, TARCH, EGARCH, NGARCH, APARCH on domestic and international equity indices and exchange rates, model rankings are insensitive to the forecast horizon, and volatility in the 2008 crisis was well approximated by one-day-ahead predictions. [EVIDENCE: sample to about 2010; ABSTRACT] — [Risk.net abstract](https://www.risk.net/journal-risk/2161026/practical-guide-volatility-forecasting-through-calm-and-storm); [online appendix](https://ctbrownlees.github.io/docs/volfor-appendix.pdf)

### Inferences
- The 20-day close-to-close window, one of the desk's four band sources, is the noisiest of the reasonable choices: an EWMA with lambda 0.94 or a Yang-Zhang-20 uses the same recent information with less noise and scored better at 21 days on both instruments.
- The 252-day window is not a forecast of next week's volatility in a clustered series; its 73% one-sd coverage is an average of too-wide calm-period bands and too-narrow stress bands (standardized kurtosis 4.5). It is better read as a long-run anchor (the level volatility reverts toward, section 4) than as a band source on its own.
- Lambda 0.94 has an average weight age of about 1/(1-0.94) = 16.7 sessions (DERIVATION); RiskMetrics' 0.97 for monthly horizons (about 33 sessions) matches the finding that longer horizons want longer memory because volatility mean-reverts.

### Gaps
- No published horizon-by-horizon test of 10/20/63/252-day windows on ^NDX or QQQ was found; the in-session table is the only Nasdaq-100 evidence here, one vendor, and was not split by era.
- The in-session tests used next-21-session variance as the target; next-day and next-5-day accuracy were checked only through band coverage, not by a loss function.
- RiskMetrics 0.94 selection details (number of series, the RMSE values) were not read directly.

---

## 3. Forecasting models with free daily data (EWMA, GARCH(1,1), GJR/EGARCH, HAR) and their accuracy, including horse races against implied volatility

### Takeaway
The literature and the desk's own QQQ test agree: index implied volatility is the best single forecast of index realized volatility, and history adds little once it is included. On QQQ 2004-2026 (monthly, non-overlapping, n = 274), ^VXN explained 51% of next-21-session realized volatility vs 42% for EWMA and 41% for RV20; adding EWMA to VXN raised that to 51% only (+0.3 pts); VXN's QLIKE was 22% below EWMA's and 39% below RV20's. But VXN sits above subsequent realized volatility about 80% of the time (mean 22.2 vs 19.0 vol points), so bands set directly at VXN are too wide on average (97.4% of days inside 2 sd). Among history-only models, asymmetric GARCH (GJR/EGARCH) generally beats plain GARCH for equity indices, and simple EWMA/moving averages roughly tie GARCH.

### Cited Findings
- Poon & Granger (2002 working paper; JEL 2003): of 93 papers, 66 allowed comparisons; implied (ISD) beat historical (HISVOL) in 26 studies vs 8 (76% / 24%); implied beat GARCH in 17 vs 1 (94% / 6%); "the overall ranking suggests that ISD provides the best forecasting with HISVOL and GARCH roughly equal"; asymmetric models (EGARCH, GJR-GARCH) "in general" beat GARCH; 22 studies used index-option implied volatility and all but one (Canina & Figlewski 1993) found it contains useful information. The authors warn of selection (studies written to support a viewpoint) and that significance of differences is rarely tested. [EVIDENCE: meta-tally to about 2002; FULL TEXT (working paper); OLD] — [PDF, third-party host](https://c.mql5.com/forextsd/forum/215/Forecasting%20Volatility%20in%20Financial%20Markets%20-%20A%20Review%20(revised%20edition).pdf); [JEL record](https://ideas.repec.org/a/aea/jeclit/v41y2003i2p478-539.html)
- Poon & Granger, "Practical Issues in Forecasting Volatility", *Financial Analysts Journal* 61(1):45-56 (2005): option-implied volatility provides more accurate forecasts than time-series models. [CONVENTION/OPINION summarizing the 2003 survey; SECONDARY] — [IDEAS](https://ideas.repec.org/a/taf/ufajxx/v61y2005i1p45-56.html)
- Christensen & Prabhala, "The Relation between Implied and Realized Volatility", *Journal of Financial Economics* 50(2):125-150 (1998): with longer series and non-overlapping data, S&P 100 (OEX) implied volatility outperforms past volatility in forecasting future volatility, against earlier findings of bias and inefficiency; a regime shift around the October 1987 crash explains why implied looked more biased in earlier work. [EVIDENCE: S&P 100 options, sample period not recovered; ABSTRACT; OLD] — [SUFE abstract](https://academicnewsletter.sufe.edu.cn/info/358008)
- Blair, Poon & Taylor, "Forecasting S&P 100 volatility: the incremental information content of implied volatilities and high-frequency index returns", *Journal of Econometrics* 105(1):5-26 (2001): horizons 1 to 20 days; in sample the VIX (then the S&P 100 index) supplies almost all relevant information and intraday returns add insignificant information; out of sample the VIX gives the most accurate forecasts at every horizon and measure tested. [EVIDENCE: S&P 100, sample period not recovered; ABSTRACT; OLD] — [EconPapers](https://econpapers.repec.org/RePEc:eee:econom:v:105:y:2001:i:1:p:5-26); [Lancaster record](https://eprints.lancs.ac.uk/id/eprint/43424/)
- Corrado & Miller, "The Forecast Quality of CBOE Implied Volatility Indexes", *Journal of Futures Markets* 25(4):339-373 (2005): VXN, Jan 1995-Dec 2003 (108 monthly observations): average VXN 40.78% vs realized 40.39%, difference not significant (t = -0.55); VXO and VIX upward-biased (VIX 22.30% vs realized 20.32%, 1995-2003, t = -4.02); regression of monthly Nasdaq-100 realized volatility on prior VXN: slope 0.985 (se 0.082), log form 1.032 (se 0.068), against slopes of 0.678 / 0.744 on lagged realized volatility; "VXN volatility is nearly unbiased and provides significantly more efficient forecasts than realized volatility"; adding historical volatility "yields only trivial differences in regression R-squared". [EVIDENCE: Nasdaq-100 1995-2003, bubble era; FULL TEXT; OLD] — [PDF (Wiley, university mirror)](https://download.clib.psu.ac.th/datawebclib/e_resource/trial_database/WileyInterScienceCD/pdf/FUT/FUT_4.pdf)
- Busch, Christensen & Nielsen, *Journal of Econometrics* 160(1):48-57 (2011): splitting realized volatility into continuous and jump parts inside a HAR model, implied volatility adds information beyond both components in FX, stock and bond markets; it is an unbiased forecast in FX and stocks; out-of-sample tests confirm; the jump component is partly predictable and options appear to price future jumps. [EVIDENCE: intraday realized measures, sample not recovered; ABSTRACT] — [EconPapers](https://econpapers.repec.org/RePEc:eee:econom:v:160:y:2011:i:1:p:48-57); [CREATES working paper](https://repec.econ.au.dk/repec/creates/rp/07/rp07_09.pdf)
- Corsi, "A Simple Approximate Long-Memory Model of Realized Volatility", *Journal of Financial Econometrics* 7(2):174-196 (2009): HAR-RV regresses realized volatility on its daily, weekly (5-day) and monthly (22-day) averages; despite no true long memory it reproduces long memory, fat tails and self-similarity in simulation, with "remarkably good" forecasting performance. Built on intraday realized volatility. [EVIDENCE: sample not recovered; ABSTRACT; OLD] — [EconPapers](https://econpapers.repec.org/RePEc:oup:jfinec:v:7:y:2009:i:2:p:174-196); [PDF mirror](https://statmath.wu.ac.at/~hauser/LVs/FinEtricsQF/References/Corsi2009JFinEtrics_LMmodelRealizedVola.pdf)
- Hansen & Lunde, "A forecast comparison of volatility models: does anything beat a GARCH(1,1)?", *Journal of Applied Econometrics* 20(7):873-889 (2005): 330 ARCH-type models; for DM/$ exchange rates no evidence that anything beats GARCH(1,1); for IBM stock returns GARCH(1,1) is clearly inferior to models with a leverage effect; tested with the SPA test and reality check for data snooping. [EVIDENCE: one FX rate, one stock; ABSTRACT; OLD] — [EconPapers](https://econpapers.repec.org/RePEc:jae:japmet:v:20:y:2005:i:7:p:873-889); [PDF](https://www.bauer.uh.edu/rsusmel/phd/HansenLunde_Garch.pdf)
- Patton (2011): with a noisy proxy (daily squared return, intraday range, or realized variance), only losses in a family nesting MSE and QLIKE rank forecasts correctly; other losses (for example MSE on volatility rather than variance, or absolute error) can prefer a worse forecast. [EVIDENCE + DERIVATION: IBM 1993-2003 illustration; ABSTRACT] — [EconPapers](https://econpapers.repec.org/RePEc:eee:econom:v:160:y:2011:i:1:p:246-256)
- QQQ 2004-01 to 2026-11 (^VXN from FRED, close on day t; target = annualized root mean squared QQQ log return over sessions t+1..t+21; monthly non-overlapping, n = 274): regression slope on VXN 0.889, R-squared 0.505; on EWMA-0.94 0.705, R-squared 0.421; on RV20 0.645, R-squared 0.409; on RV252 0.487, R-squared 0.114; VXN + EWMA R-squared 0.508 (VXN slope 0.768, EWMA 0.120); VXN + RV20 R-squared 0.513. QLIKE: VXN 0.253, EWMA 0.323, RV20 0.414, RV252 0.435; RMSE (vol points): VXN 8.0, EWMA 8.2, RV20 8.6, RV252 10.3. [EVIDENCE: QUBE IN-SESSION; one vendor per series] — `volatility_scripts/iv.py`
- Same data, daily: VXN exceeded the subsequent 21-session realized volatility on 79.8% of days 2004-2026 (mean 22.2 vs 19.0); 2004-2012 23.6 vs 19.7 (83.5%); 2013-2019 17.4 vs 14.8 (77.4%); 2020-2026 25.2 vs 22.4 (77.4%). [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/iv.py`

### Inferences
- "Does implied beat history, and by how much?" For the Nasdaq-100 on 2004-2026 daily data: yes, by about 9 points of R-squared over the best history-only forecast (0.505 vs 0.421) and about 22% lower QLIKE than EWMA; history adds almost nothing once VXN is in (R-squared +0.3 to +0.8 pts). This matches the published record (Poon-Granger tally, Blair-Poon-Taylor, Corrado-Miller, Busch-Christensen-Nielsen).
- Implied is the best predictor of the *ranking and timing* of volatility but not of its *level*: the 2004-2026 gap of about 3 vol points (VXN 22.2 vs realized 19.0) is the volatility risk premium. Corrado-Miller's finding that VXN was unbiased (1995-2003) does not carry into 2004-2026 on this test; their sample was dominated by the bubble and bust.
- A practical blend for a band: implied for the shape through time, scaled down by a long-run implied/realized ratio (about 0.86 on these means), or a regression-fitted combination. Either is a fitted parameter and should be fixed before grading (charter rule: definition before outcome).
- With free daily data, HAR can be run on daily squared returns or on a daily range estimator (Yang-Zhang per day) in place of intraday RV; that is an adaptation, not Corsi's tested model, and its accuracy on QQQ is untested here.
- GJR/EGARCH: the survey and Hansen-Lunde (for a stock) favour a leverage term for equity data; this matters most after down moves, when an EWMA reacts symmetrically.

### Gaps
- Sample periods for Christensen-Prabhala, Blair-Poon-Taylor and Busch-Christensen-Nielsen were not recovered (abstracts only); from memory they are mid-1980s to late 1990s or early 2000s, all OLD, all S&P 100/500, none Nasdaq-100 except Corrado-Miller.
- No in-session GARCH, GJR or HAR fit was run; their QQQ accuracy relative to EWMA and VXN is unmeasured here.
- Brownlees-Engle-Kelly's per-model rankings (whether TARCH/GJR won on equity indices) were not read; only the abstract.
- FRED VXNCLS history before 2009 is a Cboe back-calculation under the newer methodology (not verified in this session); if not, early VXN readings are not comparable.
- The ATM QQQ straddle (the desk's other implied source) was not tested here; it should behave like VXN but for a specific expiry and strike.

---

## 4. Volatility clustering and mean reversion: after a spike, how fast volatility reverts, and recent window vs long window

### Takeaway
Volatility clusters strongly and reverts slowly: after the 21-day realized volatility first entered its top 2% (QQQ above 48%), the median episode was still as high or higher 21 sessions later, about 60% of the spike level after 42 sessions, about half after 63, and still above the long-run median a year later. Only 5 (QQQ) or 6 (^NDX) episodes exist, one of them the current one (2026-11-27), so these are illustrations, not base rates.

### Cited Findings
- Cont, "Empirical properties of asset returns: stylized facts and statistical issues", *Quantitative Finance* 1(2):223-236 (2001): heavy tails, volatility clustering, and slowly decaying autocorrelation of absolute or squared returns (minutes to weeks) while raw returns are nearly uncorrelated, shared across many markets and instruments. [EVIDENCE: multi-market survey; ABSTRACT/SECONDARY; OLD] — [EconPapers](https://econpapers.repec.org/RePEc:taf:quantf:v:1:y:2001:i:2:p:223-236); [summary in arXiv cond-mat/0407626](https://arxiv.org/pdf/cond-mat/0407626)
- Ratliff-Crain et al., "Revisiting Cont's Stylized Facts for Modern Stock Markets" (arXiv 2023; *Quantitative Finance* 25(9), 2025): on intraday Dow 30 returns, 8 of Cont's 11 facts supported, 3 not. [EVIDENCE: Dow 30 intraday, recent; SECONDARY] — [arXiv 2311.07738](https://arxiv.org/abs/2311.07738v2); [EconPapers](https://econpapers.repec.org/RePEc:taf:quantf:v:25:y:2025:i:9:p:1343-1373)
- QQQ 2004-2026: autocorrelation of absolute daily returns 0.244 at lag 1, 0.148 at lag 21, 0.083 at lag 63; ^NDX ex-bubble 0.244 / 0.135 / 0.079. [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/rev.py`
- QQQ 2004-2026, RV21 (annualized close-to-close) median 16.4%, 98th percentile 48.0%. First entries into the top 2% (no top-2% day in the prior 21 sessions): 2008-10-02 (48.6%), 2011-08-29 (49.2%), 2020-03-10 (49.7%), 2025-04-09 (54.5%), 2026-11-27 (48.0%, no outcome yet). Median ratio of RV21 to the entry level after 21 / 42 / 63 / 126 / 252 sessions: 1.09 / 0.61 / 0.46 / 0.42 / 0.39; median level 54.4% / 30.1% / 22.6% / 20.6% / 20.1%. 2008 and 2020 rose further in the first 21 sessions (80.3%, 87.4%); 2011 and 2025 halved within 21 sessions. ^NDX ex-bubble (98th pct 48.7%; adds 1987-10-19 and 1998-09-01): ratios 1.07 / 0.62 / 0.54 / 0.49 / 0.36. [EVIDENCE: QUBE IN-SESSION; n = 4 and 6 completed episodes] — `volatility_scripts/rev.py`
- AR(1) of log RV21 on non-overlapping 21-session steps: QQQ coefficient 0.60 (implied half-life about 28 sessions); ^NDX ex-bubble 0.545 (about 24 sessions). [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/rev.py`
- Desk run 4F: across 34 completed troughs in the episode ledger, median RV21 27.8% in the 21 sessions before a low and 24.8% in the 21 after; it fell in 26 of 34 but stayed well above the all-window median (16.4%). [EVIDENCE: QQQ/^NDX 1985-2026] — `collection/volatility/README.md` (2026-12-03)
- Brownlees-Engle-Kelly (2011): 2008-crisis volatility was well approximated by one-day-ahead predictions, i.e. short-memory models tracked the storm day by day. [EVIDENCE; ABSTRACT] — [Risk.net](https://www.risk.net/journal-risk/2161026/practical-guide-volatility-forecasting-through-calm-and-storm)

### Inferences
- The half-life figure (24-28 sessions) is a lower bound on persistence: noise in a 21-day estimate biases the AR coefficient down, and volatility has long memory (lag-63 autocorrelation of absolute returns still 0.08), so a single exponential half-life understates how long elevated volatility lingers. The spike table says the same: still about twice the long-run median after 3 to 6 months.
- For bands right after a spike: a 20-day window (or EWMA) is right for the next day or week; for a 1-month horizon the best forecast lies between the spike and the long-run level, closer to the spike for the first month. A 252-day window is far too low at the start of a spike and too high a year later.
- The current episode (QQQ RV21 into the top 2% on 2026-11-27) has no outcome; the four completed QQQ cases split two ways in the first month (higher in 2008 and 2020, halved in 2011 and 2025).

### Gaps
- No published Nasdaq-100-specific estimate of volatility half-life was found in this session (Engle & Patton 2001, "What good is a volatility model?", reports half-lives for a US index but was not read).
- A GARCH-implied term structure (the formal mean-reversion forecast) was not fitted.

---

## 5. Fat tails and band coverage at 1 and 2 sd; Student-t and empirical quantiles; standardizing by forecast volatility

### Takeaway
On QQQ and ^NDX, a normal band set at the full-sample sd holds MORE than 68% inside 1 sd (77%) and about 95% inside 2 sd, while moves beyond 3 sd are five to six times the normal rate (1.3-1.5% vs 0.27%): the fat tails sit beyond about 2.5 sd, not at 2 sd. Once bands use a time-varying forecast, the 1-sd band holds about 69-70% and the 2-sd band fails 6-7% (holds 93-94%), and standardized returns are much closer to normal (excess kurtosis 2 vs 7-9) but still fat-tailed. Bands set directly at ^VXN are too wide on average (78% inside 1 sd, 97% inside 2 sd), the risk premium of section 3.

### Cited Findings
- Cont (2001): the unconditional return distribution is heavy-tailed with positive excess kurtosis; volatility clustering. [EVIDENCE: multi-market; ABSTRACT/SECONDARY; OLD] — [EconPapers](https://econpapers.repec.org/RePEc:taf:quantf:v:1:y:2001:i:2:p:223-236)
- Coverage table, share of observations inside the band (normal reference: 68.3% at 1 sd, 95.4% at 2 sd, 0.27% beyond 3 sd). [EVIDENCE: QUBE IN-SESSION, one vendor; forecasts use data through the prior close] — `volatility_scripts/cov.py`, `volatility_scripts/iv.py`

| Series, horizon | sd used | n | inside 1 sd | inside 2 sd | beyond 3 sd | excess kurtosis of r / sd |
|---|---|---|---|---|---|---|
| QQQ 2004-2026, 1 day | full-sample (in sample) | 5,766 | 77.3% | 94.9% | 1.49% | 7.35 |
| QQQ, 1 day | RV20 | 5,766 | 68.7% | 92.9% | 1.47% | 2.87 |
| QQQ, 1 day | RV252 | 5,766 | 73.4% | 93.6% | 1.56% | 4.47 |
| QQQ, 1 day | EWMA 0.94 | 5,766 | 70.2% | 93.9% | 1.13% | 1.97 |
| QQQ, 1 day | Yang-Zhang 20 | 5,766 | 69.5% | 93.9% | 1.14% | 1.80 |
| QQQ, 1 day | VXN / sqrt(252) | 5,766 | 77.6% | 97.4% | 0.31% | n/c |
| QQQ, 5 days (non-overlapping) | full-sample (in sample) | 1,153 | 73.5% | 94.2% | 0.95% | 2.93 |
| QQQ, 5 days | RV20 x sqrt(5) | 1,153 | 67.7% | 93.8% | 0.87% | 1.43 |
| QQQ, 5 days | RV252 x sqrt(5) | 1,153 | 73.6% | 95.0% | 0.95% | 1.94 |
| QQQ, 5 days | EWMA x sqrt(5) | 1,153 | 69.9% | 95.0% | 0.78% | 1.54 |
| QQQ, 5 days | VXN x sqrt(5/252) | 1,153 | 78.1% | 98.0% | 0.52% | n/c |
| ^NDX ex 1999-2003, 1 day | full-sample (in sample) | 9,053 | 76.9% | 95.2% | 1.33% | 8.98 |
| ^NDX ex-bubble, 1 day | RV20 | 9,053 | 68.8% | 92.9% | 1.54% | 3.31 |
| ^NDX ex-bubble, 1 day | EWMA 0.94 | 9,053 | 70.2% | 94.0% | 1.09% | 2.61 |
| ^NDX ex-bubble, 5 days | EWMA x sqrt(5) | 1,811 | 69.4% | 94.8% | 0.77% | 3.29 |
| ^NDX 1986-2026 all, 1 day | full-sample (in sample) | 10,309 | 78.4% | 94.7% | 1.56% | 7.66 |

(n/c = not computed.)

- Corsi (2009): the HAR-RV model reproduces fat tails through volatility dynamics alone, i.e. much of the unconditional kurtosis is volatility changing over time. [EVIDENCE: simulation; ABSTRACT] — [EconPapers](https://econpapers.repec.org/RePEc:oup:jfinec:v:7:y:2009:i:2:p:174-196)

### Inferences
- Why 1 sd over-covers and the far tail under-covers (unconditional): a distribution with high kurtosis and the same variance puts more mass near the centre and in the far tails and less in the shoulders (about 1-2.5 sd); this is what a mixture of calm and stormy days produces (DERIVATION; consistent with the table).
- The user's premise ("2-sd bands fail MORE than 5%") holds for **conditional** bands (RV20, EWMA, Yang-Zhang: 6.1-7.1% outside 2 sd on QQQ 1-day) but not for the unconditional full-sample sd (5.1% outside). The large normal-model miss in every version is beyond 3 sd: 1.1-1.6% vs 0.27%.
- Standardizing by forecast volatility before reading coverage is worth doing: it removes most of the kurtosis (7.35 to 1.80-1.97 on QQQ with Yang-Zhang or EWMA), so what is left is the residual shape a Student-t or an empirical quantile has to carry. Coverage read on raw returns against a single sd mixes the volatility forecast's error with the shape.
- Practical options, in rising order of fuss: (a) keep normal bands from a good conditional forecast and report coverage against 68/95 knowing the 2-sd band misses about 6-7% on QQQ; (b) widen by the empirical quantiles of standardized returns (filtered historical simulation: the 2.5%/97.5% quantile of r / forecast-sd over the history in place of +/-1.96); (c) a Student-t with degrees of freedom fitted to standardized returns. (b) uses the desk's own data and no distributional assumption. These are CONVENTION/OPINION (mine), not tested here.
- VXN-based bands answer a different question: they are the market's price of the move, inflated by the risk premium; their 97-98% 2-sd coverage is the premium, not a fat-tail correction.

### Gaps
- No published coverage figures at 1 and 2 sd for the S&P 500 or Nasdaq-100 were found in this session; the table is QUBE's own, one vendor.
- Coverage was not split by era or by volatility regime; it is expected to be worse right after spikes (sections 4, 6).
- Student-t degrees of freedom and empirical quantiles of standardized QQQ returns were not computed.
- Barone-Adesi et al. (filtered historical simulation) and Christoffersen's textbook treatment were not read in this session.

---

## 6. Scaling: is sqrt(time) valid from 1 to 21 days?

### Takeaway
Square-root-of-time scaling assumes independent returns with constant volatility; neither holds. Published work shows it misstates long-horizon volatility when volatility is time-varying, and on QQQ 2004-2026 the 21-day return variance was only 72% of 21 x the daily variance (^NDX ex-bubble 83%), because of small negative day-to-day return autocorrelation concentrated in crises. For 1 to 5 days the error is small (variance ratio 0.89-0.91) and 5-day sqrt-scaled bands covered no worse than 1-day bands.

### Cited Findings
- Diebold, Hickman, Inoue & Schuermann, "Converting 1-Day Volatility to h-Day Volatility: Scaling by sqrt(h) is Worse than You Think" (Wharton/Penn working paper 97-34, 1997): sqrt(h) scaling is valid only under iid assumptions; under GARCH(1,1) the correct conversion uses the Drost-Nijman temporal-aggregation formula; sqrt(h) scaling produces overestimates of the variability of long-horizon volatility. [DERIVATION + worked GARCH example; ABSTRACT; OLD] — [IDEAS/RePEc](https://ideas.repec.org/p/wop/pennin/97-34.html); [Penn Economics](https://economics.sas.upenn.edu/node/10078)
- Christoffersen, Diebold & Schuermann, "Horizon Problems and Extreme Events in Financial Risk Management", FRBNY *Economic Policy Review* 4(3) (October 1998): repeats that sqrt(h) scaling is inappropriate and misleading for converting short-horizon to long-horizon volatility. [CONVENTION/OPINION + derivation; SECONDARY; OLD] — [FRBNY PDF](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810chri.pdf)
- QQQ 2004-2026: lag-1 autocorrelation of daily log returns -0.081; variance ratio (non-overlapping h-day return variance / h x daily variance) VR(5) = 0.886 (n = 1,154), VR(21) = 0.723 (n = 275). ^NDX ex-bubble: lag-1 -0.034; VR(5) = 0.905 (n = 1,811), VR(21) = 0.829 (n = 432). [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/rev.py`
- 5-day bands scaled by sqrt(5) from daily forecasts: 2-sd coverage 93.8-95.0% vs 92.9-93.9% for 1-day bands from the same forecasts (QQQ); see the table in section 5. [EVIDENCE: QUBE IN-SESSION] — `volatility_scripts/cov.py`

### Inferences
- Two separate failures of sqrt(t): (1) return autocorrelation (here slightly negative, so sqrt(21) overstates the 21-day sd by about 1 - sqrt(0.723) = 15% on QQQ, 9% on ^NDX); (2) volatility mean reversion (section 4), so scaling today's daily volatility by sqrt(21) overstates the month after a spike and understates it after a calm stretch. The second is the larger error right after a spike.
- The VR(21) of 0.72 has a wide sampling error with 275 observations and is driven by reversals in 2008 and 2020; it should not be used as a fixed haircut without an era split. For daily and weekly bands, sqrt(t) is adequate; for monthly bands, a mean-reverting term structure (GARCH-style, or the spike table) matters more than the autocorrelation correction.
- Implied volatility for a given expiry already carries the market's own term structure, which avoids failure (2) for the straddle and VXN sources (VXN is a 30-day measure; scaling it to 1 day by sqrt(1/252) reintroduces the assumption).

### Gaps
- Standard errors for the in-session variance ratios were not computed (Lo-MacKinlay test not run).
- No published Nasdaq-100 test of sqrt(t) scaling at 1-21 days was found.
- The Drost-Nijman aggregation formula and Diebold et al.'s worked numbers were garbled in the extracted text and are not reproduced here.
