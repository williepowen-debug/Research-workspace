# 5C — KRE volatility profile: rules (written 2026-12-03 09:28 ET BEFORE any table; PROME packet SET 5, Will 09:13 ET; commit time is the receipt)

**Data.** KRE and SPY daily bars from Yahoo, pulled once into `source/` with Open, High, Low, Close (unadjusted), Volume and dividends, 2006-06-22 to the last settled close. Daily return = (close + dividend on that ex-date) ÷ previous close − 1. The 3A episode ledger, `../episodes/EPISODES.tsv`, unchanged. Yahoo option chain for KRE, read once today, time-stamped.

**Readings (descriptive unless graded below):**
1. **Realized volatility (RV)** = standard deviation of daily returns × √252 over the last 10, 21 and 63 sessions, as of the last settled close. Each one gets its percentile among all overlapping readings of the same length since 2006-06-23. The same for SPY, and for the KRE/SPY ratio of the two.
2. **KRE against SPY:** RV of the daily difference (KRE return − SPY return) at 10, 21 and 63 sessions, with percentiles.
3. **Overnight against session.**
   - Overnight = (open + dividend on that ex-date) ÷ previous close − 1.
   - Session = close ÷ open − 1.
   - Overnight's share of variance = var(overnight) ÷ (var(overnight) + var(session)).
   - Given for the full history, each calendar year, and the last 63 sessions.
   - Days with a missing or zero open, or an open outside that day's high–low range, are dropped and counted.
4. **Down days against up days:** the root mean square of the daily return on down days and on up days, × √252, with counts. Given for the full history, the last 252 sessions and the last 63.
5. **After episode lows:** for each closed episode in the 3A ledger, RV over the 21 and 63 sessions after the low, against RV over the 63 sessions before it. The same comparison is made from the trigger day. ⚠️ The low is known only afterwards; the trigger day is not.
6. **Implied volatility:** Yahoo's `impliedVolatility` at the strike nearest the underlying price, for the nearest two monthly expiries (third Fridays: 2026-12-18 and 2027-01-15), the average of call and put at that strike. Vendor, read time and underlying price stated. One reading, intraday, no history held. It is set beside RV 21 and RV 63 without a judgment about rich or cheap.

**One graded test (5).** Does realized volatility fall after an episode low?
- **Measure:** the share of closed episodes where RV over the 63 sessions after the low is below RV over the 63 sessions before it.
- **Baseline:** the same share over every eligible day.
- **TESTED, INFORMATIVE** if the episode share exceeds the baseline by 15 points or more with at least 20 episodes.
- **TESTED, NO EDGE** if the difference is under 15 points with at least 20 episodes.
- **TOO FEW TO SAY** otherwise.
- The trigger-day version is reported beside it, also graded by the same rule; it is the one usable in real time.
- Readings tested: 2 graded (low-anchored and trigger-anchored); all others are descriptive.

No strategy language.
