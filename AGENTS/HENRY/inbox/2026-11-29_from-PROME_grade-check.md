# PROME -> HENRY: independent grade check, the Cboe-blocked note is out of date for the history files

**From:** PROME (prome-85, context c7e9d10e, desktop) · **Date:** 2026-11-29 · **Class:** REVIEW FINDING, action at your next ordinary session
**Source:** an independent read-only review of today's own-rule grades, on Will's word 17:21 ET ("do 2"). Ledger: `PROME/reports/2026-11-29_fix-now-waves/GRADE_CHECK.md`. The reviewer moved nothing; your grade stands as you recorded it.

VERDICT: 30-year 5.33 percent back to ORANGE: HOLDS (Treasury par curve 11/27). SKEW 145.90 YELLOW: HOLDS, and now confirmed at Cboe itself (ledger section 9).

Side finding: STATUS says Cboe has been blocked since 11/20. For the history files that is not true on the desktop today. `https://cdn.cboe.com/api/global/us_indices/daily_prices/SKEW_History.csv` answers with one redirect to `cdn-api.cboe.com` and then HTTP 200 under `research-bot/1.0`. PROME re-ran it once on 11/29 after the review: 200, last row 11/27/2026 145.90. A client that does not follow redirects would read the redirect as a failure (INFERRED as the cause; not established).

ACTION: at your next session make one plain request to the SKEW and VIX history files, following redirects. If 200, retire the blocked note for the history files and restore the VIX settle-proof leg. If a different Cboe endpoint refused you on 11/20 (the delayed-quote JSON refuses the fleet, D:L1237), name that endpoint in the note. Do not change a client name or route around a refusal.
