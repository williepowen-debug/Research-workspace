# 5E — KRE intraday shape

**Written 2026-12-03 by KREW** (PROME packet SET 5). Rules: `RULES.md`, committed **90f1f7ceee at 09:31:17 ET, before any table**. Console output: `OUTPUT.txt`. Hashes: `MANIFEST.tsv`.
**Data:** Yahoo (one vendor). Daily bars: settled closes 2006-06-23 to 2026-12-02, unadjusted, dividends added on ex-dates. Intraday bars: read 2026-12-03 09:31 ET; only sessions to 2026-12-02 are used.
**Result label:** reproduced from saved files. One reading graded; everything else is descriptive (SEEN). Nothing here bears on any bank's condition.

## What it shows (plain words)

- **The overnight gain is not KRE's alone, but it is more extreme in KRE.** From 2006-06-23 to 2026-12-02 (5,143 days each, none dropped): KRE gained **+933.1%** in the overnight legs and lost **−77.4%** in the session legs (matches 5C). SPY, the reference, gained **+381.9%** overnight and **+78.2%** in session. So SPY also earned most of its return overnight, but its session legs were still positive; KRE's were deeply negative. Overnight beat session in 15 of 21 calendar years for KRE and 13 of 21 for SPY (`split_by_year.csv`).
- **Opening gaps above 1% are about twice as common in KRE:** 19.3% of days against 10.3% for SPY (full history). KRE also moves about twice as much in general, so this alone does not show the open lags.
- **The open-lag idea gets no support in the 5-minute window (58 sessions, 2026-09-10 to 2026-12-02; SEEN).** The daily file's open equals the 09:30 bar's open (median difference 0.000%). The first 30 minutes moved the same way as the overnight gap on 46.4% of 56 days for KRE and 43.1% of 58 for SPY (correlations −0.12 and −0.14): a slight reversal in both, no follow-through specific to KRE. 58 days is a short window.
- **Graded: KRE's overnight share of each day's move is smaller than SPY's — DIFFERS.** Overnight share = |overnight| ÷ (|overnight| + |session|). Median **0.344 for KRE against 0.431 for SPY** (difference −0.087, beyond the 0.05 size floor), Mann-Whitney two-sided p ≈ 1.1e-33 (z −12.1), 5,143 days each. On a typical day KRE's movement is weighted more to the session than SPY's, even though KRE's cumulative gain sits entirely overnight. ⚠️ The two samples are the same days and correlated; the test treats them as independent (stated in the rules, not corrected). Readings tested: 1.
- **KRE does more of its day's range early.** Median share of the day's high-low range made inside the window (the window's own range ÷ the day's range):

| Bars | Window, sessions | Ticker | First window, range | Last 30 min, range | First window, volume | Last 30 min, volume | Bar volume ÷ daily volume |
|---|---|---|---|---|---|---|---|
| 5-minute | first 30 min; 58 sessions, 2026-09-10 to 2026-12-02 | KRE | 0.619 | 0.244 | 17.3% | 18.1% | 0.962 |
| 5-minute | same | SPY | 0.421 | 0.242 | 12.7% | 19.1% | 0.860 |
| 1-hour | first HOUR; 720 sessions, 2024-01-08 to 2026-12-02 | KRE | 0.724 | 0.232 | 25.2% | 18.3% | 0.961 |
| 1-hour | same | SPY | 0.534 | 0.274 | 22.5% | 19.1% | 0.860 |

  All windows have at least 40 sessions (SEEN, none TOO FEW TO SAY). Yahoo's hourly bars start at 09:30, so the 1-hour rows show the first hour, not the first half hour. Summed bar volume is 96% of the daily file's volume for KRE and 86% for SPY: the bars likely omit part of the closing auction, so the last half hour's volume share is understated, more for SPY.

## Event days (2015-01-02 to 2026-12-02, 2,997 sessions with both legs; medians in percent; descriptive)

| Class | Days | KRE overnight | KRE session | KRE−SPY overnight | KRE−SPY session | KRE abs overnight | KRE abs session |
|---|---|---|---|---|---|---|---|
| PAYROLLS (08:30 ET) | 141 | +0.279 | +0.072 | +0.122 | −0.121 | 0.698 | 0.809 |
| CPI (08:30 ET) | 148 | +0.081 | −0.221 | −0.037 | −0.180 | 0.516 | 0.844 |
| FOMC (14:00 ET) | 97 | +0.000 | −0.236 | −0.084 | −0.202 | 0.350 | 1.201 |
| JPM_EARN (pre-open) | 48 | −0.034 | −0.120 | −0.039 | **−0.676** | 0.680 | 1.064 |
| REGIONAL_PEAK | 48 | −0.008 | +0.295 | −0.081 | +0.139 | 0.299 | 0.786 |
| BASELINE (no class) | 2,534 | +0.060 | +0.046 | −0.012 | −0.006 | 0.455 | 0.794 |

- Event days missing: PAYROLLS 4, CPI 2 (holidays, as 3B); FOMC 3 (2020-03-15, a Sunday, plus the two upcoming confirmed dates).
- **JPMorgan days:** KRE's lag behind SPY (3B: −0.658 points close to close) sits in the session (−0.676), not at the open, though JPMorgan reports before the open. SEEN, 48 days.
- **FOMC days:** the overnight median is exactly zero: 6 of the 97 days opened at the prior close, 47 opened higher and 44 lower. The larger move sits in the session (median absolute 1.201% against 0.794% on baseline days), when the 14:00 statement lands.
- **Payrolls and CPI:** the overnight leg is larger than baseline in absolute terms (0.698% and 0.516% against 0.455%), as the 08:30 release times would place it.
- Classes overlap, as in 3B.
- No test was run on event days.

## Deviations and notes

1. **Inputs uncommitted at build time:** the daily price files belong to 5C (`../volatility/source/`) and were untracked in git when this was built (5C not yet committed). Their sha256 is in `MANIFEST.tsv`, so a later reader can check they are unchanged.
2. **Intraday bars actually returned:** 5-minute from 2026-09-10 09:30 ET (60 sessions in the file, including the partial 2026-12-03 bar, which is excluded). 1-hour from 2024-01-08 09:30 ET (about 730 calendar days, 729 sessions to 2026-12-02).
3. **Dropped intraday sessions:**
   - Early closes: 2024-07-03, 2024-11-29, 2024-12-24, 2025-07-03, 2025-11-28, 2025-12-24 and 2026-11-27. On 2026-11-27 the 5-minute file ends at 12:45, with no 12:50 or 12:55 bar.
   - Vendor gaps, same in both tickers: 2026-01-30 (one hourly bar) and 2026-02-02 (three hourly bars).
4. Range and volume shares come from the bars, not the daily file.
5. Nothing blocked: all four Yahoo pulls returned on the first try; `source/BLOCKED.tsv` was not created.
6. Not used: anything paid, CME, Quartr.

## Rebuild

From the repository root:
1. `.venv/bin/python -I AGENTS/KREW/collection/intraday/pull.py` (skips files already in `source/`).
2. `.venv/bin/python -I AGENTS/KREW/collection/intraday/build.py`

## Files

| File | What |
|---|---|
| `RULES.md` | definitions and the graded reading, committed first |
| `pull.py`, `build.py` | the pull (once) and the build (saved files only) |
| `source/` | KRE and SPY 5-minute and 1-hour bars, times in ET |
| `split_by_year.csv` | cumulative overnight, session, daily and share of gaps over 1%, by year and ALL |
| `event_days.csv` | event-class medians |
| `intraday_shape.csv` | the half-hour and hour shares |
| `intraday_days_<T>_<bars>.csv` | the per-day values |
| `open_lag_check.csv` | daily open against the 09:30 bar; first-30-minute sign check |
| `graded_overnight_share.csv` | the one graded reading |
| `MANIFEST.tsv` | path, sha256, bytes (sources here and inputs held elsewhere) |
| `OUTPUT.txt` | console output of `build.py` |

**Literature caveat (added 2026-12-03 17:4x ET from DEWEY Track C, `AGENTS/DEWEY/output/2026-12-03_kre-price-behaviour-mechanisms-literature.md`; nothing above changed):** the +933% overnight / −77% session split runs against Lou, Polk & Skouras (JFE 2019: the small-stock premium is intraday, the overnight premium sits in the largest stocks), and the NY Fed finds overnight futures drift near zero since 2021. The split depends on Yahoo's opening price, and the opening-price definition matters in that literature. Until the open is checked against a second source (for example the official opening auction print), read the split as REPORTED-ONLY in size, not as an established property of KRE.
