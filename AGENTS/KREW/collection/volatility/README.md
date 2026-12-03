# 5C — KRE volatility profile

**Written 2026-12-03 by KREW** (finished 09:39 ET, `date`) (PROME packet SET 5, Will 09:13 ET). Rules: `RULES.md`, committed **6fefc3f1c6 at 09:27:51 ET, before any table**. Console output: `OUTPUT.txt`. Hashes: `MANIFEST.tsv`.

**Data:** Yahoo daily bars (one vendor), settled closes to **12/02/2026**, from 2006-06-23. Returns include dividends on their ex-dates.

## What it shows (plain words)

- **KRE is unusually calm, and calmer than the S&P 500 fund.** Realized volatility is 17.3% over 10 sessions, 18.6% over 21 and 17.5% over 63. Those are the 29th, 29th and 20th percentiles since 2006; the median is about 23–24%. SPY's is 34.8%, 31.4% and 19.9% (95th, 95th and 78th percentiles).
- **KRE's volatility relative to SPY's is the lowest ever measured.** The ratio is 0.50, 0.59 and 0.88 at the three windows, the 0.0th to 0.04th percentile; the usual is about 1.7–1.8. The November selloff was led by tech (11/20: SPY −3.64%, QQQ −5.67%; TERRY's 11/21 note agrees with the vendor), and KRE moved less (−1.36% that day). This is the same picture as the low KRE–SPY correlation (0.466 over 63 sessions, `workbook/RELATIONSHIPS.tsv`). The KRE-minus-SPY daily difference is moderately active: 19.5–23.7%, the 58th to 76th percentile.
- **Down days are no more violent than up days.** Root mean square on down days against up days: 0.96 over the full history, 0.92 over the last 252 sessions, 0.93 over the last 63. There is no sign of the downside asymmetry usually associated with stress.
- **Overnight gaps carry about a quarter to a third of the variance.** The overnight share was 29.2% over the full history, 25.4% over the last 252 sessions and 26.9% over the last 63; by year it ranged from 25.1% to 47.2% between 2020 and 2026 (2020 47.2%, 2023 38.9%). ⚠️ Cumulatively, all of KRE's gain since 2006 came overnight: +933% from close to open against −77% from open to close. An ETF's opening print can lag its holdings' own opens, so part of this may be how the open is measured rather than when value moves. 5E tests it further.
- **Volatility after an episode low does not reliably fall** (graded). The 63 sessions after the low were calmer than the 63 before in 59% of 63 episodes, against 54% on all days: **TESTED, NO EDGE**. The same comparison from the trigger day, which is knowable in real time, gives 57% against 54%: **TESTED, NO EDGE**. Medians around the lows: before 36.2%, after 21 sessions 39.4%, after 63 sessions 37.4%, against an all-day median of 24.4%. Volatility stays high after a fall; it does not mark the end. ⚠️ The low is hindsight; the episode classes are pooled (they are separated in `episodes_rv.csv`).

## Implied volatility

**No usable reading today.** The free Yahoo chain was read twice, at 09:27 ET (pre-open) and 09:38 ET (after the open). Both returned zero bids and asks at every near-the-money strike, `impliedVolatility` values near zero, and last prices out of line with the underlying ($66.50 at 09:38). Both files are kept as `source/kre_iv_read_2026-12-03_*_UNUSABLE.csv`. KREW computes no implied volatility of its own: implied-volatility reads are VIOLET's (charter § BOUNDARIES). For now the reference is realized volatility: 18.6% over 21 sessions and 17.5% over 63, to 12/02.

## Limits

- One price vendor.
- The open is the vendor's first print.
- Realized volatility is backward-looking.
- No implied-volatility figure is held: the free chain fields were unusable today.
- Nothing here bears on any bank's condition.
- Descriptive only.

## Rebuild

From the repository root:
1. `.venv/bin/python -I AGENTS/KREW/collection/volatility/pull.py` (skips price files present; reads the option chain each run)
2. `build.py`, run the same way
