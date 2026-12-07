# Grading interval and probability forecasts, and computing touch (barrier) probabilities, for a small QQQ desk

Research notes, 2026-12-07. Labels: **EVIDENCE** = a tested result or a mathematical result; **CONVENTION/OPINION** = a regulatory convention, practitioner rule of thumb or author judgment. "Own computation" = computed in this session (Python 3, scipy 1.18.1 / numpy 2.4.4, exact binomial or Monte Carlo as stated); the scripts were run from the session scratchpad (`calib.py`, `touch.py`, `extra.py`) and their method is described beside each figure so it can be re-run. Search-engine summaries that I could not check against the primary text are marked "(secondary, not verified at primary)".

Notation: p0 = 0.6827 = the target INSIDE rate of a 1-sd band; an OUTSIDE grade is an "exception" with rate q0 = 0.3173.

## 1. Interval-forecast coverage tests (Kupiec, Christoffersen), small-sample power, and the 20-daily / 12-weekly minimum

### Takeaway
At n = 20 daily grades, anything from 9 to 17 INSIDE (45% to 85%) is consistent with a true 68.3% band at the 5% level; at n = 60 the range is still 34 to 48 (57% to 80%). The 20 / 12 floor is a sensible "do not even look before" rule, but it can only catch gross failures: telling 68% from 80% with 80% power needs about 125 grades, and from 55% about 114 (own computation). At 12 weekly grades the exact test has 7% power against a true 80% band.

### Cited Findings

**The tests themselves**
- Kupiec's unconditional-coverage ("proportion of failures") test treats exceptions of an accurate model as independent Bernoulli draws with the nominal rate, so the exception count is binomial; it is a likelihood-ratio test of the observed exception rate against the nominal rate. — [Lopez, "Methods for Evaluating Value-at-Risk Estimates", FRBNY Economic Policy Review, Oct 1998](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810lope.pdf) (describing Kupiec 1995, J. of Derivatives) — EVIDENCE (mathematical setup).
- Christoffersen (1998) "Evaluating Interval Forecasts", International Economic Review 39(4):841-862, adds a test of independence of the hit sequence and a joint conditional-coverage test (correct coverage AND serial independence); it was motivated by the literature testing only unconditional coverage while ignoring heteroskedasticity. — [RePEc/IDEAS record](https://ideas.repec.org/a/ier/iecrev/v39y1998i4p841-62.html) (1998); [Lopez 1998](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810lope.pdf) — EVIDENCE (method). Note: full text of Christoffersen 1998 is not freely downloadable (JSTOR); description is from citing sources.
- The independence test is a first-order Markov test: it compares P(OUTSIDE today | OUTSIDE yesterday) with P(OUTSIDE today | INSIDE yesterday) by likelihood ratio, chi-square(1); LR_cc = LR_uc + LR_ind, chi-square(2). — [Lopez 1998](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810lope.pdf) — EVIDENCE (mathematical).
- A 2025 paper proposes assessing *conditional* calibration of interval forecasts by decomposing the interval score (a proper score for intervals). — [arXiv 2508.18034 (2025)](https://arxiv.org/pdf/2508.18034) — existence of the paper only; content not read.

**Power is low even at 250 observations (VaR literature)**
- Lopez's simulation (1,000 reps, 250 observations, 99% VaR, GARCH(1,1)-normal truth, finite-sample critical values, size 5%): power of LR_uc / LR_cc against alternative models ranged from 5.1% / 6.7% (historical simulation, 500-obs window) and 10.3% / 11.9% (a homoskedastic model) up to 81.7% / 91.6% (best case); his conclusion: "the power of these tests can be low against reasonable alternative VaR models." — [Lopez, FRBNY EPR, Oct 1998](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810lope.pdf), Table panel A — EVIDENCE.
- Basel backtesting guidance: with 250 observations and a 99% model, a rejection threshold of one exception rejects an accurate model 91.9% of the time; a 97%-coverage (inaccurate) model is erroneously accepted 37.5% of the time if the rejection threshold is 7 or more exceptions; "there is no threshold number of exceptions that yields both a low probability of erroneously rejecting an accurate model and a low probability of erroneously accepting all of the relevant inaccurate models", which is why the Committee rejected a single threshold. — [BCBS Basel Framework MAR99.13-99.15, version effective 1 Jan 2023](https://www.bis.org/committees/bcbs/basel-framework/81331/chapter.pdf) (originally BCBS 22, [Jan 1996](https://www.bis.org/publ/bcbs22.htm)) — EVIDENCE (binomial tables) + CONVENTION (the choice of zones).
- Traffic-light zones: green 0-4 exceptions, amber (yellow) 5-9, red 10+ out of 250 at 99%; amber begins where the cumulative binomial probability first reaches 95% (5 or fewer exceptions: 95.88%), red where it reaches 99.99%; "for other sample sizes, the boundaries should be deduced by calculating the binomial probabilities." — [MAR99.16-99.17 and Table 2 notes](https://www.bis.org/committees/bcbs/basel-framework/81331/chapter.pdf) (eff. 2023-01-01); zone counts also in [Lopez 1998](https://www.newyorkfed.org/medialibrary/media/research/epr/98v04n3/9810lope.pdf) — CONVENTION. Own check: exact P(X<=4)=0.8922, P(X<=5)=0.9588, P(X<=9)=0.99975, P(X<=10)=0.99995 (Basel's table prints 99.97% and 99.99%, i.e. its red-zone boundary relies on the printed, truncated figures; strictly 9 already exceeds 99.99%) — EVIDENCE (own computation).
- Kupiec's chi-square approximation can be inaccurate at small coverage probabilities and moderate samples, so actual size can exceed nominal 5%; some practitioners skip the test below 250 observations. — [USPTO patent text, "Systems and methods for determining an initial margin"](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10922755) (date not checked; secondary) — CONVENTION/OPINION.

**Concrete numbers for a 68.27% band (own computation, exact binomial, 2026-12-07)**
- Range of INSIDE counts consistent with true p0 = 0.6827 (equal-tailed exact acceptance region; "actual" = true probability of landing inside it):

| n | expected INSIDE | 95% region (INSIDE count / share) | actual | 90% region |
|---|---|---|---|---|
| 12 | 8.2 | 5-11 (41.7%-91.7%) | 0.976 | 5-11 |
| 20 | 13.7 | 9-17 (45%-85%) | 0.967 | 10-17 (50%-85%) |
| 26 | 17.7 | 13-22 (50%-84.6%) | 0.967 | 14-22 |
| 52 | 35.5 | 29-42 (55.8%-80.8%) | 0.964 | 30-41 |
| 60 | 41.0 | 34-48 (56.7%-80%) | 0.964 | 35-47 (58.3%-78.3%) |
| 100 | 68.3 | 59-77 (59%-77%) | 0.959 | 61-76 |
| 250 | 170.7 | 156-185 (62.4%-74%) | 0.959 | 158-183 |

  — EVIDENCE (own computation). Discreteness makes the test conservative (actual size 2.4%-4.1%).
- 95% confidence intervals for an *observed* share (Clopper-Pearson exact / Wilson): 14/20 (70%) → [45.7%, 88.1%] / [48.1%, 85.5%]; 8/12 → [34.9%, 90.1%] / [39.1%, 86.2%]; 41/60 → [55.0%, 79.7%] / [55.8%, 78.7%]; 50/60 (83%) → [71.5%, 91.7%]; 33/60 (55%) → [41.6%, 67.9%]; 171/250 → [62.2%, 74.1%]. — EVIDENCE (own computation).
- Power of the exact two-sided 5% test (probability of rejecting 68.27% when the band's true INSIDE rate is p1):

| n | p1=0.50 | 0.55 | 0.60 | 0.75 | 0.80 | 0.85 | 0.90 |
|---|---|---|---|---|---|---|---|
| 12 | 0.19 | 0.11 | 0.06 | 0.03 | 0.07 | 0.14 | 0.28 |
| 20 | 0.25 | 0.13 | 0.06 | 0.09 | 0.21 | 0.40 | 0.68 |
| 26 | 0.42 | 0.24 | 0.11 | 0.08 | 0.21 | 0.44 | 0.74 |
| 52 | 0.76 | 0.49 | 0.22 | 0.13 | 0.39 | 0.75 | 0.97 |
| 60 | 0.82 | 0.55 | 0.25 | 0.15 | 0.45 | 0.82 | 0.99 |
| 100 | 0.96 | 0.76 | 0.38 | 0.29 | 0.74 | 0.98 | 1.00 |
| 250 | 1.00 | 0.99 | 0.76 | 0.62 | 0.99 | 1.00 | 1.00 |

  — EVIDENCE (own computation).
- n needed for at least 80% power (exact test, alpha 0.05 two-sided, stable over the next 10 n): true 0.50 → 62; 0.55 → 114; 0.60 → 282; 0.75 → 379; 0.80 → 125; 0.85 → 58. Normal-approximation formula gives 53 / 101 / 257 / 360 / 113 / 53. — EVIDENCE (own computation).
- Kupiec LR_uc with chi-square(1) critical value: n = 12 accepts 5-11 INSIDE (exact size 0.024); n = 20 accepts 10-17 (size 0.051, power vs 0.80: 0.21, vs 0.55: 0.25); n = 60 accepts 34-47 (size 0.053; power vs 0.80: 0.58, vs 0.55: 0.55); n = 250 size 0.057. At these sample sizes the exact binomial test is the cleaner choice; Kupiec's asymptotic version can run slightly over nominal size. — EVIDENCE (own computation).
- Christoffersen independence test power (Monte Carlo, 5,000 reps, OUTSIDE rate held at 31.7%, Markov persistence P(OUT|OUT) varied): size 0.05 throughout; P(OUT|OUT)=0.45 → power 0.09 at n=20, 0.26 at n=60, 0.83 at n=250; P(OUT|OUT)=0.60 → 0.28 / 0.80 / 1.00. — EVIDENCE (own computation). Clustering of misses (vol regime shifts) is close to undetectable at n = 20.
- Basel-style traffic light transposed to a 68.27% band (OUTSIDE count, cumulative-binomial 95% / 99.99% boundaries, own computation): n=20 green 0-9 OUTSIDE, amber 10-13, red 14+ (expected 6.3); n=60 green 0-24, amber 25-32, red 33+ (expected 19.0); n=250 green 0-91, amber 92-106, red 107+ (expected 79.3). — EVIDENCE (computation) applied to a CONVENTION (Basel's one-sided zones).

### Inferences
- Basel's traffic light is one-sided (it only punishes too many exceptions, because VaR's regulatory concern is under-coverage). A 1-sd expected-move band can fail in *both* directions: too many OUTSIDE (band too narrow, e.g. implied vol under-priced realized), or too few (band too wide, e.g. the variance risk premium makes straddle-implied bands systematically wide). The two-sided exact binomial table above is the right analog, not the one-sided Basel zones.
- 20 daily / 12 weekly as a "no reading before" floor is defensible as a convention (it prevents reading noise), but at that n the test can only flag bands whose true coverage is below about 45-50% or above about 85-90%. A meaningful statement like "the straddle band is too wide (true ~80%)" needs ~125 grades: ~6 months of daily grades, ~2.4 years of weekly grades. Weekly grades alone will not settle calibration within any reasonable horizon; daily grades are where evidence accumulates.
- A practical reporting rule consistent with the literature: at each reading, print the INSIDE count, the exact two-sided p-value against 0.6827, and the Clopper-Pearson 95% CI, and state the power against 0.55 and 0.80 at the current n (from the table above), so a "not rejected" is never read as "calibrated".
- Coverage tests ignore sharpness. A band that is always wide on calm days and narrow on volatile days can show 68% coverage overall. The interval (Winkler) score from Gneiting & Raftery 2007 (see section 3) rewards both coverage and narrowness and is a natural second metric; a per-regime split (e.g. by VXN tercile) is the cheap check of conditional coverage, but each split cuts n.
- Daily bands set from each day's close do not overlap, so the binomial independence assumption is about hit clustering, not window overlap; Christoffersen's test is the relevant check, with very low power at n < 60.

### Gaps
- Kupiec (1995) and Christoffersen (1998) full texts not retrieved (paywalled); their own small-sample power tables are not quoted here. Lopez 1998 and Basel MAR99 stand in.
- No source found that discusses backtesting a central (68%) interval rather than a 95-99% tail VaR; the numbers above for 68.27% are my computation only.

## 2. Overlapping windows in historical base rates (17- to 28-session touch windows, daily-overlapping, since 2004)

### Takeaway
A touch rate computed on daily-overlapping h-session windows has roughly h-fold serially dependent observations; the naive binomial standard error is too small by a factor of about 3.5x (h = 17) to 4x (h = 28), and the effective sample size of ~5,540 overlapping windows is only about 320-440 even with i.i.d. returns (own Monte Carlo), and smaller with real volatility clustering. Newey-West / Hansen-Hodrick corrections are known to be biased downward in small samples; a block bootstrap with block length at least h, or non-overlapping subsamples, are the usual alternatives.

### Cited Findings
- Overlapping observations induce a moving-average error structure (e.g. annual observations of ten-year returns are MA(9)); OLS point estimates remain usable but standard errors must be corrected; Hansen & Hodrick (1980) proposed a consistent covariance estimator using the serial covariances up to the overlap, which is the basis of the later Newey-West (1987) estimator. — [Nelson & Kim, NBER w3297 (1990)](https://www.nber.org/system/files/working_papers/w3297/w3297.pdf); [RBA RDP 8603 (1986)](https://www.rba.gov.au/publications/rdp/1986/8603/econometric-methodology.html) (secondary, not verified at primary) — EVIDENCE.
- Hansen-Hodrick and Newey-West standard errors "tend to be severely biased down" with overlapping data, and Hansen-Hodrick is criticized for poor small-sample performance with severe size distortions for long-horizon returns. — [Britten-Jones, Neuberger & Nolte, "Improved inference in regression with overlapping observations", J. Business Finance & Accounting (2011)](https://openaccess.city.ac.uk/id/eprint/15212/1/JBFA%20Overlapping%20observations%20with%20BrittenJones.pdf) (secondary, not verified at primary) — EVIDENCE.
- Harri & Brorsen, "The Overlapping Data Problem": Monte Carlo comparison finds Newey-West and non-overlapping OLS can be "grossly inefficient"; Newey-West has large small-sample bias unless combined with a bootstrap; discarding overlapping data is inefficient. — [academia.edu copy (publication date not verified)](https://www.academia.edu/15822903/The_overlapping_data_problem) (secondary, not verified at primary) — EVIDENCE.
- Own Monte Carlo (400 reps; i.i.d. normal daily returns, 20% annual vol, 5,540 sessions ≈ 2004-2026; event = a close at or below -5% within the next h closes):

| h | touch rate | naive iid SE | true SE | inflation | effective n | T/h | non-overlap-only SE |
|---|---|---|---|---|---|---|---|
| 17 | 0.264 | 0.0059 | 0.0209 | 3.5x | ~444 | 326 | 0.0254 |
| 28 | 0.383 | 0.0065 | 0.0271 | 4.2x | ~321 | 198 | 0.0330 |

  — EVIDENCE (own computation). Using all overlapping windows is more precise than keeping only every h-th window (SE 0.021 vs 0.025), consistent with Harri & Brorsen's inefficiency point; but the precision is about that of ~T/h·1.3 independent windows, not T.

### Inferences
- For QUBE's unconditional touch rate since 2004: quote the rate with an effective-n note, e.g. "~5,500 overlapping windows ≈ 300-450 independent windows", and a 95% interval of roughly ±4-5 percentage points around a 25-40% rate (±1.96 × 0.021-0.027 under i.i.d. returns). Real QQQ returns cluster in volatility (2008, 2020, 2022), so whole crisis episodes contribute many correlated windows; true uncertainty is wider than the i.i.d. simulation shows.
- Practical estimators, in increasing robustness: (a) Newey-West/Hansen-Hodrick on the 0/1 indicator with at least h-1 lags (known to understate SE in small samples); (b) moving- or stationary-block bootstrap of the indicator series with block length ≥ h (and preferably several × h to capture vol regimes); (c) report the spread of the rate across the h possible non-overlapping offsets, or by calendar year, which makes the regime dependence visible.
- The overlap issue applies to the historical *anchor*; it does not apply to grading the desk's own calls if those calls' windows do not overlap. Calls registered days apart with overlapping resolution windows (e.g. two "touch $X by 12/31" calls) are dependent outcomes and should not be counted as independent Brier observations.

### Gaps
- I did not retrieve a primary source specific to block-bootstrap block-length choice (Künsch 1989; Politis & Romano 1994) in this session; recommendation (b) is standard practice but unsourced here.
- No source found that studies overlapping *binary* (hit/no-hit) base rates for equity barrier events specifically.

## 3. Probability-forecast scoring: Brier, Murphy decomposition, log score, skill scores, sample sizes, Good Judgment practice

### Takeaway
The Brier score is a strictly proper score (an honest forecaster minimizes it in expectation), decomposes into reliability (miscalibration), resolution and uncertainty, and has an exact sampling variance. But with a handful of calls a month it cannot distinguish forecasters: in my simulation, a forecaster whose probabilities are 10 points too high still has a *lower* Brier score than a perfectly calibrated one about a third of the time at n = 12, and a paired test detects a 20-point bias only 16% of the time at n = 12 and 60% at n = 100.

### Cited Findings
- Brier score = mean squared difference between forecast probability and the 0/1 outcome; lower is better, 0 is perfect (Brier 1950). — [Mellers et al., "Psychological Strategies for Winning a Geopolitical Forecasting Tournament", Psychological Science (2014)](https://www.psychologicalscience.org/journals/psychological-science/0956797614524255/); [Tetlock et al. 2014 "Forecasting tournaments"](https://faculty.wharton.upenn.edu/wp-content/uploads/2015/07/2014---forecasting-tournaments-tools-for-increasing-transparency-and-improving-debate.pdf) — EVIDENCE (definition).
- Murphy (1973), "A New Vector Partition of the Probability Score", J. Applied Meteorology 12:595-600: Brier = reliability − resolution + uncertainty. Uncertainty depends only on the base rate (the score of a forecaster who always issues the sample frequency); reliability measures miscalibration (lower is better); resolution rewards forecasts that vary with outcomes; a forecaster who always issues the same probability has zero resolution. A useful forecast has Brier below the uncertainty term. — [Murphy 1973 via Scilit record](https://scilit.com/publications/33f100f3485bed290b76f75810285843); [Siegert, "Variance estimation for Brier Score decomposition", arXiv 1303.6182 (2013)](https://arxiv.org/pdf/1303.6182) (secondary, not verified at primary) — EVIDENCE (mathematical identity).
- The reliability/resolution terms are estimated by binning forecasts; with few forecasts per bin, the decomposition terms are biased and noisy, which motivated variance estimators for the decomposition. — [Siegert arXiv 1303.6182 (2013)](https://arxiv.org/pdf/1303.6182) (abstract-level, secondary) — EVIDENCE.
- Bradley, Schwartz & Hashino (2008), Weather and Forecasting 23(5):992-1006: the Brier score is an unbiased estimator with an exact sampling variance; the Brier *skill* score (vs climatology) is biased and needs approximations; estimates depend on sample size and event frequency; for rare events "a few hundred" forecast-observation pairs may be needed to show a forecast is skillful. — [Univ. of Iowa repository abstract](https://iro.uiowa.edu/esploro/outputs/journalArticle/Sampling-Uncertainty-and-Confidence-Intervals-for/9983991990102771) (2008; secondary summary of abstract) — EVIDENCE.
- Gneiting & Raftery (2007), "Strictly Proper Scoring Rules, Prediction, and Estimation", JASA 102(477):359-378: characterizes proper scoring rules on general spaces; covers interval and quantile forecasts (the interval score); links to likelihood/cross-validation (the log score is the proper rule behind maximum likelihood). Their sign convention is higher = better, the opposite of Brier usage. — [DTIC tech-report version (2005/2007)](https://apps.dtic.mil/sti/pdfs/ADA459827.pdf); [arXiv 2504.01781 review (2025)](https://arxiv.org/pdf/2504.01781) — EVIDENCE.
- Why propriety matters: under a strictly proper rule the forecaster's expected score is optimized only by reporting the true belief, so the score cannot be gamed by shading probabilities. — [Gneiting & Raftery 2007 (DTIC)](https://apps.dtic.mil/sti/pdfs/ADA459827.pdf) — EVIDENCE (mathematical).
- Diebold-Mariano (1995) tests equal accuracy of two forecasters via the mean loss differential; it can have large size distortions in small samples, spuriously suggesting superiority; Harvey, Leybourne & Newbold (1997) rescale the statistic and use t(T−1) critical values, justified when the loss differential is independent; later work finds DM/HLN can produce negative long-run variance estimates at multi-step horizons. — [Harvey, Leybourne & Whitehouse, IJF 33(4) 2017 (Nottingham repository)](https://eprints.nottingham.ac.uk/43017); [Bank of Canada WP 04-2](https://oar-rao.bank-banque-canada.ca/record/936/files/wp04-2.pdf) (secondary, not verified at primary) — EVIDENCE.
- Good Judgment Project: forecasts on 199 geopolitical questions over two years; training, teaming and tracking improved accuracy; statistical aggregation improved it further. — [Mellers et al. 2014, Psychological Science](https://www.psychologicalscience.org/journals/psychological-science/0956797614524255/) — EVIDENCE.
- GJP selected the top 2% each year as "superforecasters"; about 70% kept that status year to year; superforecasters scored 30-40% better than the average forecaster; official forecasts were aggregated with performance weighting then "extremized" toward 0/1, a step whose merit "is still controversial"; on GJP's question set, even odds on all options scored ~0.53. — [AI Impacts, "Evidence on good forecasting practices from the Good Judgment Project" (2019)](https://aiimpacts.org/evidence-on-good-forecasting-practices-from-the-good-judgment-project/) (secondary blog summary) — EVIDENCE (the persistence figure) / OPINION (on extremizing).
- Own Monte Carlo (20,000 reps; true event probabilities uniform 0.10-0.60; forecaster A reports the truth, forecaster B reports truth + bias; same outcomes for both, i.e. a paired comparison):

| bias of B | n | P(A's Brier < B's) | P(paired t > 1.96) | expected Brier gap |
|---|---|---|---|---|
| +0.05 | 12 | 0.59 | 0.07 | 0.0025 |
| +0.05 | 100 | 0.71 | 0.09 | 0.0025 |
| +0.05 | 250 | 0.81 | 0.15 | 0.0025 |
| +0.10 | 12 | 0.66 | 0.10 | 0.0100 |
| +0.10 | 50 | 0.78 | 0.14 | 0.0100 |
| +0.10 | 250 | 0.96 | 0.42 | 0.0100 |
| +0.20 | 6 | 0.71 | 0.15 | 0.041 |
| +0.20 | 12 | 0.77 | 0.16 | 0.039 |
| +0.20 | 100 | 0.98 | 0.60 | 0.040 |
| +0.20 | 250 | 1.00 | 0.93 | 0.040 |

  — EVIDENCE (own computation). The expected Brier gap equals the squared bias (0.05² = 0.0025, 0.10² = 0.01), which is small against per-forecast Brier noise (SD of a single Brier term on a 30% event ≈ 0.18; SE of a mean Brier over 12 such forecasts ≈ 0.053, own computation).

### Inferences
- For QUBE's ledger (desk probability vs the historical-touch anchor, a handful of calls per month): the right comparison is *paired* (same outcomes), reported as the mean Brier difference with its SE, plus the count of calls where the desk moved off the anchor and which way it went. At ~50 calls a year, a desk that is 10 points better-calibrated than the anchor will not be statistically distinguishable for years; the honest reading in year one is descriptive (running Brier, running difference, sign test on "moved toward the outcome") with the power caveat printed beside it.
- Because the desk scores *against an anchor*, the Brier skill score BSS = 1 − Brier_desk / Brier_anchor is the natural headline, but per Bradley et al. 2008 it is biased at small n; report the raw paired difference as primary.
- Reliability diagrams need roughly 10+ forecasts per bin to be readable; with a few calls a month, bin coarsely (e.g. <20%, 20-40%, 40-60%, >60%) and pool across all binary call types, or use a single calibration-in-the-large check (mean forecast vs observed frequency).
- Log score punishes confident misses much harder than Brier (a 2% forecast on an event that happens costs −ln 0.02 ≈ 3.9 vs Brier 0.96); for touch calls with probabilities in the 10-60% range the two rank similarly, and Brier is the common convention (GJP used it). Keeping both is cheap.
- Overlapping or near-duplicate calls (same barrier, same window, registered on different days) inflate apparent n; count them as one cluster when testing.

### Gaps
- I did not find a GJP document stating a minimum number of resolved questions before a forecaster was ranked; Tetlock & Gardner's *Superforecasting* (2015) was not retrieved (not free).
- Murphy 1973 and Brier 1950 full texts were not retrieved; descriptions are from citing sources.

## 4. Touch (barrier) probability: reflection principle, discrete daily-close monitoring (Broadie-Glasserman-Kou), option-implied odds, and empirical versus model rates

### Takeaway
For a driftless Brownian motion, P(touch a level before T) = 2 × P(finish beyond it); with a lognormal drift the factor is slightly under 2. But a call graded on *daily closes* is a discretely monitored barrier, and the continuous formula overstates it materially: for a barrier 5% below spot, 20% vol, 17 sessions, continuous touch = 33.2%, daily-close touch = 27.1% (Monte Carlo), and the Broadie-Glasserman-Kou shift reproduces it (26.7%). Option-implied touch odds are risk-neutral and embed the volatility risk premium; the empirical literature says Brownian models *under*-estimate barrier-hit frequencies because of fat tails and volatility clustering.

### Cited Findings
- Reflection principle: for standard Brownian motion, P(max_{s≤t} B_s ≥ x) = 2 P(B_t ≥ x) for x > 0. — [Pitman, UC Berkeley Stat 205 lecture 17 (2003)](https://www.stat.berkeley.edu/~pitman/s205s03/lecture17.pdf); [Wikipedia, "Reflection principle (Wiener process)"](https://en.wikipedia.org/wiki/Reflection_principle_(Wiener_process)) (accessed 2026-12-07); classical treatment Feller (1957) ch. III per [Siegmund, NUS Math Medley](https://sms.math.nus.edu.sg/html/smsmedley/Vol-15-2/The%20reflection%20principle%20and%20hearing%20the%20shape%20of%20a%20drum(David%20Siegmund).pdf) — EVIDENCE (mathematical).
- Practitioner rule: probability of touch ≈ 2 × probability of finishing in the money ≈ 2 × |delta| for an out-of-the-money strike (e.g. a 25-delta call ≈ 50% touch); drift matters little at ~30 days; their numerical check gave 0.51 vs 2 × 0.25. — [Options Analysis Suite documentation, "Probability of Touch vs Probability of ITM"](https://www.optionsanalysissuite.com/documentation/probability-of-touch-vs-probability-itm) (date not shown) — CONVENTION/OPINION (rule of thumb; using delta as a probability is itself an approximation: in Black-Scholes delta is N(d1) while the risk-neutral ITM probability is N(d2); standard textbook result, not sourced in this session).
- Broadie, Glasserman & Kou (1997), "A Continuity Correction for Discrete Barrier Options", Mathematical Finance 7(4):325-349: a discretely monitored barrier is priced by the continuous formula with the barrier shifted *away* from spot by exp(±β σ √Δt), β = −ζ(1/2)/√(2π) ≈ 0.5826, Δt = monitoring interval; the correction removes the leading O(1/√m) discretization error (m = number of monitoring dates); secondary sources give the remaining error as O(1/m). — [RePEc record](https://econpapers.repec.org/RePEc:bla:mathfi:v:7:y:1997:i:4:p:325-349) (1997); [Howison & Steinberg, Oxford, on the correction's sign convention and range of validity](https://people.maths.ox.ac.uk/howison/papers/discbarrier.pdf) (secondary, not verified at primary) — EVIDENCE (mathematical, asymptotic).
- Own computation (zero real-world drift unless stated; continuous formula = exact GBM first-passage; "BGK" = continuous formula with the down-barrier multiplied by exp(−0.5826 σ √(1/252)); MC = 400,000 paths of daily closes):

| barrier vs spot | vol | sessions | P(finish below) | 2 × finish | continuous touch | BGK daily-close | MC daily-close |
|---|---|---|---|---|---|---|---|
| −5% | 20% | 17 | 0.168 | 0.336 | 0.332 | 0.267 | 0.271 |
| −5% | 20% | 28 | 0.231 | 0.462 | 0.453 | 0.390 | 0.392 |
| −3% | 20% | 17 | 0.288 | 0.575 | 0.566 | 0.476 | 0.477 |
| −10% | 25% | 28 | 0.111 | 0.221 | 0.217 | 0.179 | 0.181 |
| −5% | 15% | 17 | 0.097 | 0.195 | 0.193 | 0.149 | 0.152 |

  Drift effect: −5% barrier, 20% vol, 28 sessions: continuous touch 0.453 at μ = 0 vs 0.397 at μ = +10%/yr. — EVIDENCE (own computation). The "2x" rule overstates a daily-close touch by about 5-9 percentage points (roughly 20-30% relative) in these cases; BGK agrees with Monte Carlo to within 0.5 points.
- Risk-neutral densities embed risk premia; Bliss & Panigirtzoglou (2004) convert them to real-world densities via a utility (CRRA/CARA) transformation, and ex-post the real-world densities for S&P 500 and FTSE 100 were a significant improvement over the risk-neutral ones. — [summary in Lancaster Univ. eprint](https://eprints.lancs.ac.uk/id/eprint/45542/1/10.pdf); [Figlewski & Malik (NYU Stern, 2015)](https://pages.stern.nyu.edu/~sfiglews/documents/Figlewski-Malik%202015FEB15.pdf) (secondary, not verified at primary) — EVIDENCE.
- Empirical pricing kernels estimated from S&P 500 options are in places inconsistent with a rational representative agent (the "pricing kernel puzzle", U-shaped kernel). — [Figlewski, NYU Stern](https://web-docs.stern.nyu.edu/volatility/docs/Figlewski.pdf) (date not checked; secondary) — EVIDENCE.
- First-passage studies: on tick data from six futures markets the Wiener model "systematically underestimates the empirical first-passage-time probability"; GBM tails are thinner than empirical tails and volatility has long-range correlation, so GBM understates hit risk. — [arXiv physics/0608201 and related papers (2006-2009)](https://arxiv.org/abs/physics/0608201); [arXiv 0902.2735](https://arxiv.org/pdf/0902.2735) (secondary search summaries, not verified at primary; high-frequency data, not daily index closes) — EVIDENCE (with caveat on data frequency).

### Inferences
- For a QUBE call graded on closes ("closes at or below $633.93 on at least one close by 2026-12-31"; about 17 sessions from 2026-12-08), the model check should be the BGK-corrected (or daily-close Monte Carlo) rate, never the raw 2 × terminal rule. The historical empirical rate built from daily closes is already discretely monitored, so it is the right like-for-like comparison to BGK, not to the continuous formula.
- Option-implied touch odds (2 × the put's |delta|, or a priced digital/one-touch) are risk-neutral, assume continuous monitoring, and include the volatility risk premium; each of those pushes the implied touch above a real-world daily-close touch rate. The fat-tail/vol-clustering evidence pushes the other way (real hits more frequent than a GBM with the same average vol). Net direction for a given QQQ level is an empirical question the desk can answer by logging, for each call, the anchor, the BGK model rate at the then-current implied and realized vol, and the outcome.
- Volatility dominates: at a −5% barrier over 17 sessions, moving vol from 15% to 20% moves the daily-close touch from 15% to 27% (own computation). An unconditional historical rate pools regimes with very different vol; this is the quantitative reason the volatility-matched check matters.

### Gaps
- No free source found that tabulates *daily-close* barrier-hit frequencies for a major equity index against a calibrated GBM/BGK benchmark; the empirical-vs-model direction above rests on high-frequency and single-stock studies.
- No primary source retrieved on how dealers quote one-touch options on equity indices (one-touches are mostly an FX-market product); CME and other exchange sites were not used.
- The interplay of the variance risk premium (making implied vol > realized on average) with fat tails for QQQ specifically was not quantified in any source found.

## 5. Base rates and reference classes: unconditional history versus volatility-conditioned, and blending

### Takeaway
The literature frames this as the reference-class problem: the broadest class (all windows since 2004) is most stable but least relevant, the narrowest (windows with similar vol) most relevant but noisiest. Sources support using base rates and ensembling several weak outside views over picking one; formal blending (shrinkage / Bayesian weighting by sample size) is standard statistics but I found no source specific to barrier base rates.

### Cited Findings
- The reference class problem is the question of which class of past cases to use; the broadest class sits nearest the "outside view", the narrowest nearest the "inside view". — [Wikipedia, "Reference class forecasting"](https://en.wikipedia.org/wiki/Reference_class_forecasting) (accessed 2026-12-07) — CONVENTION.
- Using base rates has a positive effect on forecast accuracy; reference classes built by subjective choice are prone to availability bias. — [arXiv 2107.11133, "Reference Class Selection in Similarity-Based Forecasting of Sales Growth" (2021)](https://arxiv.org/pdf/2107.11133) — EVIDENCE (sales-growth domain).
- "It's plausibly much better to ensemble a bunch of weak outside views than to use a single brittle outside view." — [LessWrong, "Multitudinous outside views" (2020)](https://www.lesswrong.com/posts/SxpNpaiTnZcyZwBGL/multitudinous-outside-views) — OPINION.
- The reference class problem diminishes at scale (many predictions) but remains for individual predictions. — [Cambridge, "Resolving the reference class problem at scale" (2025)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A60BFD1FF068E0D1E3071C2EE8697C3E/S0031824825000170a.pdf/resolving-the-reference-class-problem-at-scale.pdf) (abstract-level) — OPINION/argument.
- GJP's training emphasized starting from base rates (outside view) before adjusting; training was one of three interventions that improved accuracy. — [Mellers et al. 2014](https://www.psychologicalscience.org/journals/psychological-science/0956797614524255/); [AI Impacts summary (2019)](https://aiimpacts.org/evidence-on-good-forecasting-practices-from-the-good-judgment-project/) — EVIDENCE (that training helped) / CONVENTION (the specific base-rate-first practice, per secondary summary).

### Inferences
- Concrete trade-off for QUBE (from section 2): the unconditional 2004+ rate has effective n ≈ 300-450 windows (SE ≈ 2-3 points under i.i.d., wider in reality); a volatility-matched subset with, say, one third of the windows has effective n ≈ 100-150 and SE ≈ 4-5 points, but section 4 shows the touch probability moves by ~12 points between 15% and 20% vol. When the current vol regime differs from the sample average, the relevance gain is larger than the precision loss; when it is near the average, the unconditional rate is the better anchor.
- A simple, pre-registrable blend: weight the vol-matched rate and the unconditional rate by their inverse variances (block-bootstrap SEs), or use a Beta prior centred on the unconditional rate with strength equal to its effective n scaled down (e.g. to ~50 pseudo-windows) and update with the vol-matched hits. A third, model-based view (BGK rate at current implied vol, and at current realized vol) is cheap and independent in method, fitting the "ensemble of outside views" advice; it is not independent in data.
- Whatever blend is used should be fixed in writing before the anchor is computed for a call (the desk already does this for odds lines), so the anchor cannot drift toward the desk's own view.

### Gaps
- No source found giving empirical guidance on shrinkage weights between unconditional and regime-conditioned base rates for market barrier events; the blending rules above are standard-statistics inferences, not sourced recommendations.
- Kahneman & Lovallo / Flyvbjerg primary reference-class-forecasting papers were not retrieved.
