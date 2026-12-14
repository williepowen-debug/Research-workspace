# Site refusal, WALTER 2026-12-14 morning (own error)

| Field | Value |
|---|---|
| Host | api.weather.gov |
| Request | one curl GET of /alerts/active?area=FL at 12:58:41Z (`date` in the same command) |
| Client name sent | NONE: an empty -A value made curl drop the User-Agent header (own error; the doctor-style one-liner printed an empty string) |
| Response | HTTP 403, Akamai "Access Denied" block page, 387 bytes, reference 18.1169cc17.1797253121.ab771a |
| Context | flood_alerts.py had read the same URL under curl's ordinary client name about 10 seconds earlier (12:58:31Z) and got a full answer |
| Treatment | Root Blocked-sites rule read conservatively: a block page is a stop. No further request to api.weather.gov this session (no `flood_alerts.py` run, no `--mark`). The next session may make ONE ordinary logged request (WQ-897 A). |
| Other sources used | forecast.weather.gov product pages (MLB FLS, JAX FFW, TAE FFW, TBW CFW, one read each, 12:59Z) and the NWPS gauge readings in flood.txt |
| Owed | PROME told by packet (SITE_STOPS is PROME's); Will told in the session |

## Addendum 2026-12-14T19:51:55Z: helper brief missed two listed stops (WALTER's error)

The 14:51 ET MOMR helper (verify-momr-saudi.md) was briefed with a partial stop list that left out qz.com (SITE_STOPS line 52, BROCK 12/07) and invezz.com (line 100, WALTER 12/10). It sent ONE ordinary request to each: both answered 403 and were not retried. They stay stops; nothing to change in SITE_STOPS for them. The same helper got HTTP 429 from thecompanychronicle.com (not listed; one request, not retried): a rate-limit refusal, which I read as a stop for this session and leave to PROME (registrar) whether it gets a row. Fix: paste the WHOLE SITE_STOPS host column into every helper brief, not a hand-picked subset (the bookmark helper of the same minute got a longer, still hand-picked list).
