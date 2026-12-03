# QQQ realized vs implied volatility, payroll day, forward view (PROME direction 2026-12-03 15:15 ET)

**Written:** 2026-12-03 15:21 ET (from `date`; close section 16:19 ET), VIOLET, Claude Code, Opus 5.5. Directed by PROME (prome-58) on Will's word at 15:15 ET. Moves no score, gate, band or card.
**⚠️ Measured after the result was known:** every figure below was computed today, after QUBE (47%) and TERRY (46% vs 23%) had published the gap and after PROME's payroll reader check. The base-rate thresholds in (b) (gap ≥ +15 points, ratio ≥ 1.6) were chosen with today's value in view: a descriptive look-back, not a pre-registered test. The Huang-testimony line was read after the hearing.
**Inputs:** QQQ daily OHLC, yfinance auto-adjusted, 2009-09 to 2026-12-03 (`sources/qqq_yf_adjusted.csv`; the 12/03 bar is intraday and excluded from every graded figure); ^VXN close from Cboe's daily-prices History CSV (`sources/VXN_History.csv`, publisher of record, last row 12/02 26.46); payroll dates from QUBE's `collection/events/sources/event_dates.tsv` (FRED/ALFRED release calendar). Code: `rv_iv.py`, `chain.py`; output `rv_iv_out.txt`, `chain_1520.txt`, `chain_close.txt`.

## (a) Is the gap real, like for like? As of the 12/02 close

| Estimator, 21 sessions to 12/02 | Annualized % |
|---|---:|
| Close-to-close, log, demeaned std, √252 (QUBE's method) | **47.1** (reproduces QUBE) |
| Close-to-close, zero-mean RMS (variance-swap convention) | **46.0** (matches TERRY's ~46) |
| Same, without the single largest day (11/23 +6.76%) | 40.6 |
| Same, without the 3 largest days (11/05 −6.71%, 11/20 −5.84%, 11/23 +6.76%) | **26.9** |
| Close-to-close, last 10 / last 5 sessions | 50.5 / **24.8** |
| Close-to-close, 63 sessions | 31.1 |
| Intraday range only: Parkinson / Garman-Klass (no overnight) | 27.8 / 25.4 |
| Garman-Klass plus the overnight gap | 42.1 |
| Session only (open to close) / overnight only (close to open) | 33.2 / 33.6; overnight = **53%** of 21d variance |
| ^VXN close 12/02 [Cboe History] | **26.46** (27.26 [12/01]; 30.89 [11/02]) |

**Answer: the number is right, but the comparison is not like for like in two ways that matter.**
1. **Window direction.** VXN prices the *next* 30 calendar days. RV21 measures the *last* 21 sessions. The like-for-like test of whether options were cheap is ex post: VXN 30.89 on 11/02 against realized 46.0 over the 21 sessions that followed. **Options did under-price that month, by 15 points.** That is real and it is over.
2. **Concentration.** Three days make up most of the variance. Without them, the window realized 26.9%, at VXN. The last 5 sessions realized 24.8%, under VXN 26.46. On the current pace, realized is not running above implied.
3. **Close-to-close vs range.** VXN is a close-to-close variance price (options settle on closes, overnight included), so close-to-close is the right realized leg. Range estimators that omit the overnight (25–28%) understate this window because 53% of its variance came overnight (34% normal, QUBE 4F). TERRY's "about 23%" is a near-ATM option IV; VXN sits above ATM because it prices the wings. Like for like on variance, use VXN.
4. **Arithmetic ahead.** If every coming day trades at the VXN pace, RV21 reads about 41% after 12/07 (11/05 rolls off), stays near 40% through 12/21, then falls to about 35% on 12/22 and about 26% on 12/23 as 11/20 and 11/23 roll off. **A desk watching RV21 against implied will see a 15-point "gap" for two more weeks that is mostly three stale days.**

## (b) How often, and how it closed (since 2010, RV21 RMS vs same-day VXN)

Today: gap **+19.6 points**, ratio **1.74**; 99.2nd / 99.5th percentile of days since 2010. RV21 above VXN on 20.6% of days at all; gap ≥ +15 on 1.10%; ratio ≥ 1.6 on 0.71%.

| First day of episode | RV21 | VXN | 21 sessions later: RV21 / VXN | Gap closed by | Next-21 realized vs VXN at signal |
|---|---:|---:|---|---|---|
| 2011-08-29 | 48.2 | 32.11 | 23.7 / 40.76 | realized fell, implied **rose** (+8.6) | 23.7 < 32.1 |
| 2018-02-26 | 29.1 | 18.12 | 25.8 / 29.01 | implied **rose** (+10.9) | 25.8 > 18.1 |
| 2018-11-07 | 36.7 | 22.39 | 30.8 / 27.20 | both (RV −5.9, VXN +4.8) | 30.8 > 22.4 |
| 2020-03-13 | 67.4 | 51.84 | 73.2 / 38.33 | did not close (RV rose) | 73.2 > 51.8 |
| 2025-04-09 | 53.2 | 34.80 | 28.1 / 25.50 | realized fell | 28.1 < 34.8 |
| 2026-11-30 / 12-01 (now) | 47.4 / 46.2 | 30.46 / 27.26 | open | | |

- **n = 5 distinct prior episodes.** Realized fell in 4 of 5; VXN was higher 21 sessions later in 3 of 5 (2011, Feb 2018, Nov 2018: all three followed by a second leg in equities); the gap at least halved in every case but March 2020.
- **Forward realized beat VXN-at-signal in 3 of 5**, against 21.1% of all days since 2010 (median VXN premium over next-month realized +4.1 points). The pattern: when VXN was **low** at the signal (18, 22), implied rose and options proved cheap; when VXN was already high (32 to 52), it fell. Today's 26–27 sits between.
- ⚠️ Five episodes, thresholds picked after seeing today, overlapping windows: suggestive only.

## (c) Payroll day (Fri 12/04 08:30 ET)

| QQQ close-to-close abs move | n | mean | median | > 1.25% | > 2% |
|---|---:|---:|---:|---:|---:|
| Payroll days 2015–2026 | 142 | 1.15% | 1.05% | 39% | 12% |
| No-event days | 2,456 | 0.94% | 0.66% | 26% | 11% |
| Payroll days 2023+ | 46 | 1.36% | 1.17% | 46% | 17% |
| Payroll days with prior VXN ≥ 24 | 48 | 1.65% | 1.43% | 65% | |
| Payroll move ÷ VXN-implied average-day expected move (prior close) | 142 | **1.00×** | 0.87× | | |

- **Fair value from implied:** VXN 26.46 → an average day's sd 1.67%, expected absolute move 1.33%. Payroll days have historically moved 1.00× that on average → **fair Friday ≈ 1.33%** (median-based 1.16%).
- **Priced:** QQQ Dec-4 672 straddle mid 8.14 = **1.21%** of 672.03 at 15:05 ET delayed (pulled 15:20 ET; includes the last hour of 12/03, the Dec-3 0DTE time value about 0.18%, so Friday alone ≈ 1.20%). The Dec-11 straddle 2.98% for 6 sessions incl. FOMC 12/09 and CPI 12/10; Friday's share of that variance (1.20/2.98)² = 16%, an average day's share is 17%. **The market prices payroll day as an ordinary day of a week that holds the Fed and CPI.** After-close re-read: see § Close below.
- **Read: fair to slightly cheap, not rich.** About 0.1 point of spot (about $0.9 on an $8 straddle) under the mean-based fair value; inside the error of a 142-day mean with fat tails. No direction. CAL-0013 (≥ 1.25% at p 0.50): my read is about **0.50 to 0.55** (39% unconditional, 46% since 2023, 65% when prior VXN ≥ 24, n = 48 and mostly 2020–2022). The 2% tail is not lifted on payroll days (12% vs 11%).

## Forward view (unscored; through payrolls and the 12/09 FOMC, horizon to the 12/10 CPI close)

- **Expect:** implied drifts flat to lower: VIX closes in 17–21, VXN in 23–27, as realized pace stays near implied and the fade completes. Payroll moves QQQ about 1.2–1.4% either way. **VIX close under 20 on 12/10: about 60%.**
- **Meaningful alternative:** a second leg from rates (10Y 5.09% intraday 12/03) or a hot payroll/CPI pair that re-prices the Fed: **VIX close at or over 25 by 12/11: about 10%**; VXN higher on 12/11 than 26.46: about 30% (the 2011/2018 analogs say implied can rise after a gap like this one; 3 of 5).
- **Changes my mind:** VIX9D/VIX over 1.05 on a close; a payroll-day QQQ move over 2% with VIX up; first-published HY at 370 or more (348 [12/02]); VIX6M over 27.
- The RV21 gap will not close by realized falling until 12/22–12/23 (arithmetic above): reading the gap as "options cheap" before then double-counts November.

## Catalyst log lines

- **Huang Senate Banking testimony, Thu 12/03 10:00 ET (read after the event):** VIX's day high 21.87 came at 07:55 ET in global hours, **before** the hearing; VIX fell to its low 18.06 at 12:50 ET and VIX9D to 17.73 while QQQ made its high 675.47 (12:50). Volatility was sold through the testimony. The 1.05 VIX9D/VIX carrier line was not approached (0.9663 [12/02 History]; about 0.99 at 15:05 ET). NVDA 151.72 [12/02] → 149.68 at 15:20 ET (−1.3%) with QQQ +0.9% (672.18): single-name, not index vol. Cause of the pre-open bid not established.
- **Nvidia 10-Q deadline about Fri 12/04 (VULCAN owns; 12/09 with a late notice):** NVDA Dec-4 150 straddle mid 5.27 = **3.52%** of 149.59 (15:05 ET delayed), shared with payrolls; Dec-11 7.59%. QQQ's Friday 1.20%. An NVDA move inside ±3.5% is inside the price; the index-vol channel needs VIX9D/VIX over 1.05.

## Close (after 16:15 ET)

Pulled 16:17 ET (`chain_close.txt`, quotes 16:01–16:02 ET, yfinance delayed; `thresholds_close.txt`).

| Item | Close |
|---|---|
| **QQQ Dec-4 672 straddle** | call 4.15/4.21, put 3.87/3.90, mid **8.06 = 1.20%** of 672.16: Friday alone (overnight + session). Fair ≈ 1.33% (mean-based), 1.16% (median-based). **Fair to slightly cheap.** |
| QQQ Dec-11 672 straddle | 20.05 = 2.98%; Friday's variance share 16% vs 17% for an average day of the six |
| NVDA Dec-4 150 straddle | 5.24 = 3.48% of 150.57 (10-Q and payrolls share it); Dec-11 7.39% |
| VIX / VIX9D / VIX3M / VIX6M | 18.40 / 17.95 / 20.32 / 21.91 (TICK; Cboe History tonight) |
| VIX9D/VIX · VIX3M/VIX | 0.9755 · 1.1043 |
| VVIX · M1:M2 adj | 88.4 · +4.47% (12/03 settle) |
| SKEW | not published at pull; the row's 152.8 is a carried 12/02 cell (UNVERIFIED data-date) |
| ^VXN | not readable live: yfinance returns nothing and the Cboe quote feed is disabled; 12/02 History 26.46 used |
