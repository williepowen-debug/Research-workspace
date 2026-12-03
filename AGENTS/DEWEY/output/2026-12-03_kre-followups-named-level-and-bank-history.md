# KRE research follow-ups: the named $67 / $55 level, and US bank-stock falls since 1926
**Date:** 2026-12-03 (written 17:53 ET, from `date`) | **Mode:** Cold | **Confidence:** High on the bank-history arithmetic (primary data, reproducible); Low on the named level (still unconfirmed).

**Asked by:** Will, in DEWEY's window, 17:51 ET: *"okay lets do it"*, approving the two follow-ups DEWEY recommended at about 17:47 ET after Tracks A to D. Parents: Track D `output/2026-12-03_kre-published-technical-views.md` and Track B `output/2026-12-03_kre-bank-stocks-as-warning-signal-literature.md`. **Not a WALTER REQ.** No trade recommendation (TERRY constructs). This file adds no conditional forward odds: those are tests, and KREW defines its tests before reading outcomes.

## Key finding
1. **The $67 / $55 level is still UNCONFIRMED and should be treated as weak.**
   - Seeking Alpha still refuses access.
   - A fresh search summary of the same 11/27 article mentions the Buy rating and valuation but **no levels**.
   - The analyst's own StockCharts posts from 10/14 to 12/02 do not discuss KRE.
2. **In US data since 1926, a 30% fall in bank stocks came *with* recessions, not ahead of them, and missed more than half of them.**
   - The equal-weighted US bank portfolio is a close stand-in for KRE: daily correlation **0.924** over 2006–2026.
   - Its 11 falls of 30% or more:
     - **7 came during recessions**, triggered 0 to 5 months *after* the recession began. **None** triggered in the 12 months before a start.
     - **4 came with no recession within 24 months**: 1941, 1962, 1998 and 2023.
   - Of 16 recessions since late 1926, **9 had no such fall**: 1926–27, 1945, 1948–49, 1953–54, 1957–58, 1960–61, 1980, 1981–82 and 2001.
   - As a *recession* warning, the 30% line in US bank stocks was coincident, not leading.
   - That does not contradict Track B. Baron, Verner & Xiong find crashes lead banking *panics*, which is a different event from a recession.

## 1. The named level (Track D follow-up)

| Check | Result |
|---|---|
| Seeking Alpha article 4972645 (11/27/2026) | still refused (403 with a CAPTCHA in Track D); not retried |
| A fresh search summary of the exact title (DEWEY, extended search) | describes a Buy on valuation (about 11x forward earnings), the separation from the AI trade, and rates and the curve. **No price levels mentioned** |
| The analyst's StockCharts author feed (`articles.stockcharts.com/author/mike-zaccardi/feed/`, 200) | 15 posts 10/14 to 12/02; none titled on banks or KRE |
| Bodies of the 5 latest posts (11/18 to 12/02) | fetched (200); **0 mentions** of KRE, regional banks, $67 or $55 |

**Reading:** the "$66–$67 support; a breach of $67 targets about $55" text appeared in Track D's search summaries twice, but it cannot be found anywhere readable. It may be in the article and simply not summarized this time, or it may be a summarizer's addition. **Status: UNCONFIRMED; do not use it as a level.** TERRY's information stub from Track D is superseded by the stub below.

## 2. US bank stocks, 1926–2026 (Track B follow-up)

**Data:** Ken French Data Library, 49 industry portfolios, daily ("Banks" industry, value- and equal-weighted total returns; the file says it was built from CRSP 202609, so it ends 2026-09-30), fetched 2026-12-03 without refusal [PRIMARY: CRSP via Ken French]. Recessions: FRED `USREC` (NBER) [PRIMARY]. KRE: KREW's `prices/KRE.csv` (Yahoo, unadjusted). All are saved with the script in `AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/` (`build.py`, `RESULT.txt`).

**Is it a fair stand-in for KRE?** Daily-return correlation with KRE, 2006-06-23 to 2026-09-30 (n = 5,099): **0.924 equal-weighted**, 0.891 value-weighted. The equal-weighted series is the closer match to KRE's design.

**Rule** (the same as DEWEY's KRE count in Track B): an episode starts at the first close 30% under the running high and ends at the first close back at that high.

| Equal-weighted banks: trigger (first close 30% down) | Low | Fall | NBER recession? |
|---|---|---|---|
| 1929-10-28 | 1932-06-01 | −84.1% | in recession (began 1 month before) |
| 1937-10-18 | 1938-03-31 | −44.5% | in recession (began 4 months before) |
| 1941-12-13 | 1941-12-29 | −36.0% | **none within 24 months** |
| 1962-05-28 | 1962-10-23 | −37.0% | **none within 24 months** |
| 1970-01-30 | 1970-05-26 | −45.0% | in recession (began the same month) |
| 1973-12-03 | 1974-09-13 | −50.9% | in recession (began the same month) |
| 1990-09-24 | 1990-10-31 | −33.5% | in recession (began 1 month before) |
| 1998-10-08 | 1998-10-08 | −31.9% | **none within 24 months** |
| 2008-06-09 | 2009-03-09 | −60.6% | in recession (began 5 months before) |
| 2020-03-12 | 2020-03-23 | −43.2% | in recession (began the same month) |
| 2023-05-02 | 2023-05-04 | −35.8% | **none within 24 months** |

**Value-weighted banks** (bigger banks dominate): 12 episodes; 8 during recessions (1927, 1929, 1937, 1970, 1974, 1990, 2008, 2020) and 4 with none (1962, 1987, 1998, 2002). The 2008 trigger was 2008-01-04, the month the recession began.

**Recessions with no 30% fall** (from 12 months before the start to 6 months after the end), equal-weighted: 1926–27, 1945, 1948–49, 1953–54, 1957–58, 1960–61, 1980, 1981–82, 2001; **9 of 16**. Value-weighted: 8 of 16 (the same list without 1926–27, which the value-weighted series did catch).

**Where things stood at the data's end (2026-09-30):** equal-weighted −7.7% and value-weighted −9.6% under their 252-session highs. KRE has fallen further since: −14.0% at the 12/03 close (Track B), and this file does not run past 9/30.

**Differences from KRE's own count:** KRE's unadjusted closes crossed −30% in December 2018. The equal-weighted bank portfolio, with dividends, did not, so its next episode starts from the December 2019 peak. In 2023 KRE crossed on 3/9 while the broad equal-weighted bank portfolio crossed on 5/2: the broad portfolio holds many more banks and includes dividends.

## What this means for KRE (descriptive)
- **A 30% bank-stock fall has not been an early recession signal in US data.** When it came with a recession, the recession had already started; and more than half of recessions came without one. Bank-led trouble without a recession (1962, 1998, 2023) is as common in this record as bank falls inside recessions.
- **The figure TERRY's card needs is not in this file:** how often a fall the size of today's (about 14%) went on to 30%. That is a conditional test, and the data are now held for KREW to define and run (see the stub). KRE's own history has only three 30% episodes; this series has 11 since 1926 (equal-weighted).

## Counter-evidence and limits
- **Composition:** "Banks" is a SIC-based CRSP industry, not KRE's index. It includes money-centre banks; the equal-weighted version includes many tiny banks. Membership changes over time, and it is rebuilt each June.
- **Return basis:** total return (with dividends) against KRE's price-only file, so falls look slightly smaller here than in a price series.
- **Recession dating** is NBER's, set after the fact; "in recession at the trigger" was not knowable on the day.
- **Small sample:** 11 episodes over 100 years, several of them in a very different banking system (before deposit insurance, before 1980s deregulation).
- **Track B's literature still stands:** across 46 countries, crashes predicted lower output and preceded panics (BVX). The US recession record is one country and a narrower event.

## Process report
**Run:** DEWEY directly, with no sub-agents. 3 web searches (two standard, one extended) and about 9 fetches (the StockCharts feed and 5 posts, the Ken French zip, FRED by `scripts/fred_pull.py`).
**Blocked sites:** none new. Seeking Alpha was not retried (already refused in Track D). mba.tuck.dartmouth.edu and articles.stockcharts.com served normally.
**Reproduce:** `.venv/bin/python -I AGENTS/DEWEY/research/2026-12-03_bank-portfolio-long-history/build.py` from the repo root; it rewrites `RESULT.txt`.
**Confidence:** High (arithmetic on primary data; proxy validated at 0.924); the conclusions are limited by sample size.
**Tradeable?** No edge here. TERRY gets an information stub: the $67 line is unconfirmed (it supersedes the Track D stub), and the long bank-stock series now exists for KREW to test tail odds on.
