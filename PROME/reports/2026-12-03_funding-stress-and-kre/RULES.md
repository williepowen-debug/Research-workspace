# Does funding stress lead KRE lower? Rules, written before any outcome is read

**Written:** 2026-12-03 19:13:58 ET (`date`), PROME prome-58 (context c2692a8f), on Will's 19:13 ET word ("Okay can you investigate more thoroughly?") after his recollection of SOFR and liquidity problems before a regional-bank sell-off in November. A reader's descriptive check by PROME, not a desk's test: KREW owns KRE's record and LIQUID owns funding; the result goes to both.

## Data
- FRED daily: SOFR, IORB (starts 2021-07-29), RPONTSYD (the standing repo facility's Treasury operations, $B). Latest-revised. Pulled through `FORGE/tools/market-data/fetch.py` functions.
- Yahoo daily adjusted closes: KRE, SPY, from 2021-07-01.
- Sample: 2021-07-29 to the last common date.

## Signals (fixed here)
- **S1, spread:** SOFR minus IORB at or above +10 bp. 
- **S2, facility:** RPONTSYD at or above 5.0 ($B).
- An **episode** starts on the first signal day that follows at least 10 sessions with no signal day of that kind. Episodes are also split by whether the start day is within 2 sessions of a month-end (calendar pressure) or not.
- **Entry:** SOFR and the facility figure for day D are published on D+1, so returns start from the CLOSE of D+1.

## Outcomes
- KRE minus SPY total return over the next 5 and the next 20 sessions from entry (primary: 20 sessions, relative).
- KRE's own return over the same windows (secondary).
- The same relative return over the 5 sessions BEFORE day D (is funding stress coincident with or after bank weakness, not ahead of it).

## Comparison and bar
- Baseline: the same forward returns from every session in the sample.
- Report the mean and median per signal, the count of episodes, the share negative, and a t statistic of the episode mean against the baseline mean (episode standard error).
- **Bar to call it informative: at least 8 episodes AND |t| at or above 3, KREW's own bar.** Fewer than 8 episodes is TOO FEW whatever the numbers look like.
- Also listed, not tested: each episode start with its date, the spread, the facility figure and the forward returns, so the 2025 cases can be read one by one.

## What would count against the idea
A mean near zero, a share negative near the baseline's, or a negative pre-signal return with no forward drift (stress arrives with or after the bank move).
