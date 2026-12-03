# 4H — QQQ's intraday shape (SET 4, topic 11)

**Status:** RULES ONLY. Committed before any figure; the commit is the timing receipt.

## Rule
- **Overnight against session returns, 1999 on:** Yahoo daily bars, dividend-adjusted on all fields. Overnight = open / prior close − 1; session = close / open − 1. Reported: cumulative growth of $1 held only overnight against only in the session, full span and by calendar year (each year's compounded overnight and session returns); and on QUBE's event days (`events/EVENT_DAYS.tsv`, 3B), the median overnight and session return per event class beside non-event days.
- **First and last half hour, from free intraday bars:** Yahoo 5-minute bars, as far back as the vendor serves them (about 60 days), regular session only. Per session: the share of the day's high-to-low range set within 09:30–10:00 and 15:30–16:00 (the session's high or low printed in that window), and the share of the session's volume traded in each window. Median and mean across sessions, with the count.
- **⚠️ The vendor's daily open and close, written down BEFORE Mon 2026-12-07** (near-round-the-clock trading starts on NYSE Arca Sun 12/06 21:00 ET, 3D): for every session the 5-minute bars cover, compare the daily bar's Open with the first regular-session 5-minute bar's open (09:30 ET), and the daily Close with the last 5-minute bar's close (15:55–16:00 ET); count exact matches and the size of differences; and compare the 12/02 daily Close with Invesco's published closing price (4D). This states, as measured, what "open" and "close" mean in QUBE's daily series today. After 12/07 the same comparison is re-run and any change named.
- **Labels:** REPRODUCED (computed) or REPORTED-ONLY (vendor field); descriptive only, no test.
