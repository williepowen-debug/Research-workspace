# 4E — Earnings calendar for QQQ's largest holdings (SET 4, topic 8)

**Status:** RULES ONLY. Committed before any table; the commit is the timing receipt.

## Rule
- **Names:** the 25 largest QQQ holdings by A2's drift-estimated weight (`2026-12-02_A2_holdings/holdings_nport.csv`, column `w_est_now_pct`: N-PORT 9/30 shares x 12/01 close, an ESTIMATE). Alphabet's two classes count as one company. Anthropic (predicted to enter 12/21 at about 1.5%, `reconstitution/2026-12/`) is listed beside the 25 with its own label, not in the totals.
- **Date wanted:** each company's next quarterly results release after 2026-12-03 (for calendar-year companies that is Q4 2026; for off-calendar companies it is their next fiscal quarter), with before-open or after-close where given.
- **Labels, one per name:**
  - CONFIRMED: the company's own release or SEC filing names the date (cited, with its date).
  - ESTIMATED (vendor): a market-data calendar shows the date and the company has not confirmed it (vendor named).
  - ESTIMATED (pattern): the date last year's same quarter fell on, moved to the same weekday; said so.
- **The session it moves:** an after-close report moves the NEXT session; a before-open report moves the same session. The table by day uses the session moved.
- **Table by session:** number of companies whose results land on that session, and their summed weight (A2 estimate, in %). The three heaviest sessions are named, and each is marked before or after QUB-01's resolution (the Fri 2027-01-15 close).
- **Sources:** company investor-relations pages and SEC EDGAR (with the declared contact string). A site that refuses or challenges automated access is a stop for that site, named; the name then falls back to the next label. Nasdaq's public earnings-date endpoint (api.nasdaq.com) is the vendor calendar.
- **Reading:** descriptive. QUBE's 3B event-day study (`events/`) already found MSFT and AMZN earnings sessions probably move QQQ more than ordinary days, and NVDA and MU earnings do not; nothing here re-tests that.
