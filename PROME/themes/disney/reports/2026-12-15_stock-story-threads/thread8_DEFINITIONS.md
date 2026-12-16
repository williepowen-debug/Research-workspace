# Thread 8: event definitions, fixed before any result was computed

Written 2026-12-15 22:36 ET (`date`), before `thread8_rotation.py` was first run. Not changed afterwards. Any later deviation is listed in REPORT.md as a deviation, with the reason.

## Data

- Vendor: Yahoo Finance via yfinance 1.4.1, daily closes adjusted for splits and dividends (`auto_adjust=True`), 2014-01-02 to the last complete bar (2026-12-14; the 2026-12-15 bar was empty at the time of the pull, as CATO also found).
- Symbols: DIS, SPY (S&P 500 fund), RSP (equal-weighted S&P 500 fund), XLK (technology fund), XLP (consumer staples fund), media peers CMCSA, NFLX, FOXA (from 2019-03), WBD and the Paramount successor if the vendor holds a history (checked: WBD and PSKY return one row each from this vendor; the ticker PARA now belongs to an unrelated company; all three are excluded and the exclusion is a stated limit), and the nine-stock travel basket RCL, CCL, NCLH, MAR, HLT, DAL, UAL, BKNG, EXPE (equal-weighted mean daily return, as in CATO's work).

## (a) Technology rebound event

1. Walk XLK closes forward from the first date. Keep a running peak (highest close since the start or since the last event).
2. A decline is "qualified" when a close is 15% or more below the running peak.
3. Once qualified, keep a running trough (lowest close since the qualifying close, including it).
4. The EVENT is the first close at or above 1.10 times the running trough. The event date is that close; it is observable at that close.
5. After an event, reset: the running peak restarts at the event close, and a new event needs a fresh 15% decline from a new peak.
6. The "preceding decline" is the period from the peak close to the trough close.

## (b) Measurement after each event

- Start: the event close (day 0). Horizons: 20 and 60 trading sessions later (close of day 20, close of day 60).
- Measures: DIS total return minus SPY total return (percentage points); DIS minus RSP. Also reported for context, not tested: DIS minus the media peer mean (available peers only), DIS minus the travel basket, XLK return, XLP minus SPY.
- A window that runs past the last available close is marked INCOMPLETE and excluded from counts and medians.

## (c) Split

- By whether DIS outperformed SPY over the preceding decline (DIS return from the peak close to the trough close greater than SPY's over the same dates): group "DIS led in the decline" versus "DIS lagged in the decline".

## Earnings flag

- Disney's earnings dates from yfinance `get_earnings_dates` (2014 to 2026). The reaction session is the release date if released before 09:30 ET, otherwise the next trading session. A window is FLAGGED if a reaction session falls in days 1 to N. Results are reported both with all cases and with flagged windows excluded.

## Summary statistics

- For each horizon and measure: number of cases, number with DIS behind (negative), median. No significance test is claimed; overlapping and clustered windows make one meaningless at this sample size.

## Current episode

- Same rules applied to XLK up to 2026-12-14: report the current running peak, decline and trough, and whether an event (10% rebound from the trough) has already fired. Report DIS against SPY and RSP from the XLK peak to the latest close.

## Rolling relationship

- Daily excess returns: DIS minus SPY, XLK minus SPY. 60-session rolling correlation and rolling beta (slope of DIS excess on XLK excess), from 2025-01-02 to the latest close, with the full-history (2014 onward) distribution of the same rolling correlation for context. A negative correlation means Disney has traded as an anti-technology holding against the market.

---

## Definition B (robustness check), added 2026-12-15 22:38 ET (`date`) on PROME's instruction, BEFORE any Definition B result was computed

Definition A above was written at 22:36 ET and its results were computed at about 22:37 ET, before this addition. Definition B is fixed here and not changed after its first run.

1. A close on day s is a "20-session low" if it is the lowest XLK close of the 20 sessions ending at s (s and the 19 sessions before it). This is observable at s.
2. The EVENT is the first close t with 1 <= t - s <= 10 at which XLK closes at or above 1.07 times the close on a 20-session low day s. If several 20-session low days qualify, use the lowest of them.
3. After an event, no new event may fire in the next 60 sessions (so 60-session windows do not overlap).
4. Measurement, earnings flag and statistics: identical to (b) and the earnings flag above (start at the event close; 20 and 60 sessions; DIS minus SPY, DIS minus RSP; context columns as above; incomplete windows excluded).
5. Split (c) under Definition B: "the preceding decline" is from the highest XLK close in the 60 sessions before the low day s, to s. DIS "led" if its return over those dates beat SPY's.
6. No depth requirement on the preceding decline. Definition B therefore catches many shallower rebounds than Definition A; it tests whether any result depends on A's 15% and 10% thresholds.
