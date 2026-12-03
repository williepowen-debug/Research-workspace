# 5E — KRE intraday shape: rules (written 2026-12-03 09:30 ET BEFORE any table; PROME packet SET 5; commit time is the receipt)

**Question.** When in the trading day does KRE (SPDR S&P Regional Banking ETF) move, set beside SPY (SPDR S&P 500 ETF) as the reference? 5C already found KRE's cumulative overnight gain of +933% against a session loss of −77% (full history). 5E puts that beside SPY and the event days; it does not re-derive 5C.

## Data

- **Daily:** `../volatility/source/KRE_ohlc.csv` and `SPY_ohlc.csv` (Yahoo, one vendor; unadjusted Open, High, Low, Close, Volume, Dividends; 2006-06-22 to the settled close of 2026-12-02). Read, never edited; their sha256 is recorded in `MANIFEST.tsv` as inputs held elsewhere.
- **Event days:** `../events/EVENT_DATES.tsv`, the `session_date` column, CONFIRMED rows only, classes PAYROLLS, CPI, FOMC, JPM_EARN, REGIONAL_PEAK (SET 3B, built 2026-12-02). Read, never edited.
- **Intraday:** Yahoo via yfinance, KRE and SPY, 5-minute bars (`period="60d"`) and 1-hour bars (`period="730d"`), regular session only (`prepost=False`). Four pulls, sequential, once, saved to `source/` before any table. The first and last bar dates actually returned are reported; the vendor's nominal limits are not assumed. Any refusal or challenge is a STOP for that site: recorded in `source/BLOCKED.tsv`, no retry, no other identity.
- Sessions after 2026-12-02 are excluded everywhere (today's session is not settled when this is built).

## Definitions

- **Overnight** = (open + dividend on that ex-date) ÷ previous close − 1. **Session** = close ÷ open − 1. **Daily** = (close + dividend) ÷ previous close − 1. As 5C: days with a missing or zero open, or an open outside that day's high–low, are dropped and counted.
- **Cumulative growth** = product of (1 + return) − 1, for overnight and session separately; full history and by calendar year; KRE and SPY.
- **Open-gap check (pre-stated, descriptive):** share of days where |overnight| > 1%, KRE and SPY, full history and by year. A higher share for KRE alone does not show the open lags; it is set beside the next check.
- **Open-lag check (descriptive, 5-minute window only):** (a) the daily file's Open against the open of the 09:30 five-minute bar (median absolute difference, in percent); (b) the share of days where the first-30-minute return (09:30 open to the 09:55 bar's close) has the same sign as that day's overnight return, KRE and SPY. If the ETF's opening print lagged its holdings, a same-sign share well above one half would be expected for KRE more than for SPY. Descriptive only.
- **Event days:** for each class, median overnight and median session return for KRE and for KRE minus SPY (each leg's own overnight and session), with counts, against baseline days = sessions in the event file's window (2015-01-02 to 2026-12-02) that belong to no class. A day in two classes counts in both (as 3B). Timing context, not a test: payrolls and CPI (08:30 ET) and JPMorgan earnings (before the open) land in the overnight window; FOMC statements (14:00 ET) land in the session; regional earnings are mapped to the session by 3B's 16:00 rule, so most land overnight. Descriptive only.
- **Full session (intraday):** a day with bars at 09:30 and at the last bar of the regular session (15:55 for 5-minute, 15:30 for 1-hour) and at least 72 of 78 five-minute bars or all 7 one-hour bars. Early-close days and incomplete days are dropped and counted.
- **First and last half hour (5-minute bars):** first = the six bars 09:30–09:55; last = the six bars 15:30–15:55.
- **Range share** = the window's own high − low (from its bars) ÷ the day's high − low (from all that day's regular-session bars). One definition, chosen here: the window's own range, not the part of it that set a new day high or low. Shares of the two windows can sum to more than 1.
- **Volume share** = the window's bar volume ÷ the sum of that day's regular-session bar volume. Descriptive check beside it: the median of summed intraday bar volume ÷ the daily file's volume (Yahoo's intraday bars may omit the closing auction print, which would understate the last half hour).
- **1-hour bars:** Yahoo's hourly bars start at 09:30, so the first half hour cannot be isolated. Reported as **first hour** (the 09:30 bar) and **last half hour** (the 15:30 bar, which covers 15:30–16:00). Named as such, never relabelled as first half hour.
- Medians with counts, KRE and SPY. Any window with fewer than 40 full sessions is labelled **TOO FEW TO SAY**.

## The one graded reading

**Does KRE's overnight share of the total move differ from SPY's?**
- Per day: overnight share = |overnight| ÷ (|overnight| + |session|). Days where both are zero are dropped and counted.
- Sample: full daily history, 2006-06-23 to 2026-12-02, days valid for both KRE and SPY.
- Test: two-sided Mann-Whitney U, KRE's daily shares against SPY's.
- **DIFFERS** if p < 0.01 AND the medians differ by at least 0.05 (5 points of share).
- Otherwise **NO DIFFERENCE THE SAMPLE SUPPORTS**. If p < 0.01 but the medians differ by less than 0.05, the label is still NO DIFFERENCE THE SAMPLE SUPPORTS, with the note "significant but under the size floor".
- ⚠️ The two samples are the same days and correlated; Mann-Whitney treats them as independent. That limit is stated beside the result, not corrected for.
- Readings tested: **1**. Everything else in 5E is descriptive (SEEN).

## Limits

- One price vendor (Yahoo), for daily and intraday.
- The daily open is the vendor's first print.
- Intraday windows are short (5-minute bars about 60 days; 1-hour bars about 730 days).
- Nothing here bears on any bank's condition.
- No strategy language.
