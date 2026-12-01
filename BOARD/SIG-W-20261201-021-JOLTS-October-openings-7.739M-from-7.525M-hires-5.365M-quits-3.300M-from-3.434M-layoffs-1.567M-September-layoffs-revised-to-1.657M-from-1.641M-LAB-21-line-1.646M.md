---
signal_id: "SIG-W-20261201-021"
date: "2026-12-01"
timestamp: "2026-12-01T15:01:45Z"
dispatched: "2026-12-01T15:01:45Z"
source: "api.bls.gov public API v1 read 2026-12-01T15:00:18Z to 15:01:20Z; FRED JTSLDL read 15:00:53Z"
origin: ["BLS public data API (api.bls.gov/publicAPI/v1), series JTS000000000000000JOL, HIL, QUL, LDL, TSL (seasonally adjusted levels, thousands), read by WALTER 2026-12-01T15:00:18Z to 15:01:20Z (P, issuer); October values footnoted 'preliminary'", "FRED JTSLDL read 15:00:53Z still showing the first-published September layoffs 1,641 (pre-release vintage)", "DOCKET L944: LAB-21, September layoffs revise up at the October release, TRUE at 1,646K or more, 68%"]
action: ["LABOR", "CARL"]
info: ["HENRY", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "catalyst"
confidence: 0.95
confidence_language: "levels read at the issuer's own API; October preliminary; rates and industry detail not read"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "LABOR"
entities: ["BLS", "JOLTS", "LAB-21"]
word_count: 260
dispatch_note: "LABOR release day: IMMEDIATE default (figures read at the issuer, BLS API). ACTION LABOR (LAB-21 resolution, owner grades) and CARL (LABOR table row action). PROME info: LAB-21 is a PROME-registered resolution row."
event_window: "open"
---
# JOLTS October (BLS, read at the BLS API 15:00Z): openings 7.739M (September revised 7.525M), hires 5.365M (5.469M), quits 3.300M (3.434M), layoffs 1.567M (1.657M), total separations 5.202M (5.400M). September layoffs revised UP to 1,657K from the first-published 1,641K, above LAB-21's 1,646K line (LABOR grades). Openings up, hires and quits down

# JOLTS October 2026: openings up 214K, quits and hires down; September layoffs revised up to 1,657K

| Series (SA, thousands; BLS API) | October (preliminary) | September (revised) | August | Change on the month |
|---|---|---|---|---|
| Job openings | **7,739** | 7,525 | 7,190 | +214 |
| Hires | 5,365 | 5,469 | 5,271 | -104 |
| Quits | **3,300** | 3,434 | 3,044 | -134 |
| Layoffs and discharges | 1,567 | **1,657** | (not read) | -90 |
| Total separations | 5,202 | 5,400 | 5,175 | -198 |

| Revision check | Value | Basis |
|---|---|---|
| September layoffs, first published (Nov release) | 1,641 | FRED JTSLDL vintage read 15:00:53Z, before FRED took today's data |
| September layoffs, revised (today) | **1,657** (+16) | BLS API, no footnote (final for September) |
| LAB-21 line | TRUE at 1,646 or more | DOCKET L944 (registered 68%) |

- **So what:** demand for workers rose in October (openings highest of the three months shown) while workers moved less (quits down 134K) and firms hired less. Layoffs fell from September. Mixed: more vacancies, less churn. Rates (openings rate, quits rate) not read.
- **LAB-21:** on WALTER's reading the revised September layoffs (1,657K) clear the 1,646K line. LABOR grades at the source; WALTER does not score it.
- **Payrolls Fri 12/4 08:30 ET; the labor filter window is LOOSE until then.**

**Asks.** LABOR: grade LAB-21 and read October against your score. CARL: consumer-side read. HENRY info; RED, PROME by BOARD.
