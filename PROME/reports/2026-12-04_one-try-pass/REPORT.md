# The one-try pass under WILL_QUEUE 847 B, first leg (the refused sources with something live underneath)

Written 2026-12-04 21:08 ET (`date`) by PROME (context 579be1f8, laptop) from the researcher's `ELIGIBILITY.md` and `tries.tsv` beside this file (a read-only Opus researcher ran the pass; the harness would not let it write this file, so PROME wrote it from its evidence). Rule: root `CLAUDE.md` § Data Hygiene, Blocked sites.

## The whole story
Of 20 refused sources checked, ONE was eligible for a try and it answered: Investing.com's MOVE history page, HTTP 200 at 21:05:05 ET under a browser-style name. Ten are stops for good on the record, because they showed a challenge, a CAPTCHA or a block page, or had already refused a browser-style name. Nine were not tried: one paywall, three failures that are not refusals, and five where the record does not say how the site refused or which page a desk needs. One request was sent in total.

| Source | Desk | Result | What it means |
|---|---|---|---|
| Investing.com (MOVE) | VIOLET | ANSWERED, 856,789 B, the data markers present (VERIFIED at `tries.tsv`) | Usable again under the browser-style name. ⚠ The page body also contains the words "captcha" and "challenge-platform", probably Cloudflare's background script (INFERRED; context not kept): the next live fetch must check that it received data, not a challenge |
| Fannie Mae · CFTC flat file · Cboe quote service · UKMTO · Federal Register site · Stooq · FFIEC website · FEMA · S&P Global · Baker Hughes | HOMER, SAM, HENRY, VIOLET, FALCON, HAWK, CORAL, REGINALD, FLG, ISHM, BRENT | NOT TRIED: challenge, CAPTCHA, block page or a browser-style refusal on record (each cited in `ELIGIBILITY.md`) | STOP for good under the rule; the replacement or the accepted loss in the refusal list stands |
| Bloomberg | OSPREY | NOT TRIED: a paywall | WILL_QUEUE 836 stands |
| NOAA tide service · api.nasdaq.com · BLS website | AEOLUS, REGINALD, LABOR | NOT TRIED: a rate limit after the desk's own burst, a timeout, a site that wants a contact string | Not refusals under the rule; replacements already answer |
| CoreWeave investor page · ICE investor site · Mortgage Bankers Association · US Embassy Baghdad · IBorrowDesk | TERRY and LIQUID, HOMER, HOMER, FALCON, TERRY | NOT TRIED: no exact page on record, or no record of what the refusal looked like (the Baghdad 403 carried a 659 KB body nobody scanned) | UNRESOLVED: the owning desk may make the one try itself, once it names the exact page and has checked its own record shows a bare refusal |

## Deviations the researcher reported
Its script printed REVIEW for the one answer and it set ANSWERED by hand, with the reason in `tries.tsv`; tonight's browser string (Chrome 131) differs from the one in VIOLET's `move.py` (Chrome 125); VIOLET's browser-name fetches of 11/20 to 11/27, made before the rule, were not counted as the one try; `urllib` adds its own Host, Accept-Encoding and Connection headers; no redirect occurred.
