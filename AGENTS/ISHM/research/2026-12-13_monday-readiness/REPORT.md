# ISHM — Monday-readiness sweep, Sunday 2026-12-13

**Written:** 2026-12-13 21:07 ET (`date`). **Session:** ISHM (Claude Code, Opus 5.5), launched by PROME prome-d2f as label ishm-d2f; brief `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md` § 5 ISHM. No print was read; nothing graded.

## 1. Inbox

`python3 PROME/tools/inbox_census.py ISHM`: top-level 1 (PROTOCOL.md only, not an item), WALTER/ 0, before and after. Nothing to drain.

## 2. J2 base-rate row (CATALYSTS 2026-12-14), the part doable tonight

| Item | Value | Basis |
|---|---|---|
| August 2026 HY OAS monthly mean | 2.701429% (21 obs) | FRED BAMLH0A0HYM2 (ICE BofA US High Yield OAS), latest-revised, FRED API via FORGE/tools/market-data/fetch.py, pulled 2026-12-13 ~21:04 ET |
| November 2026 HY OAS monthly mean | 3.481429% (21 obs) | same |
| August forward three-month change | **+78.0 bp** | November mean minus August mean |
| August freight state | Cass shipments +2.06% y/y, freight-UP | sample CSV (unchanged) |
| Effect on counts | none: August enters no freight-down denominator. Forward 28/33 at <=25 bp, 19/33 at <=0, 31/33 at <=50; trailing 26/30 | `J2_BASE_RATES_2026-12-13.json` |
| Reconciliation | API monthly means equal the sample's April-October HY column to 0.000 bp | same JSON |
| December to date | 3.5825% mean (8 obs); 3.76% on 2026-12-10 (newest) | same pull, latest-revised |

Reading: the July window (+47.9 bp) and August window (+78.0 bp) both widened while Cass shipments were rising y/y (August +2.06%, September +1.92%, October +5.92%). The widening is not led by freight volumes. Credit reads are LIQUID's and RED's. No band, threshold or verdict. The November Cass month is left for 2026-12-14 (report page 404 tonight).

Reproduce: `.venv/bin/python3 AGENTS/ISHM/research/2026-12-13_monday-readiness/j2_august_window.py` from the repository root (reads `sources/BAMLH0A0HYM2_api.json`).

## 3. Access tests, one request each (ACCESS_LOG.txt)

| Host / page | Result (UTC) | Use Monday-Thursday |
|---|---|---|
| fred.stlouisfed.org fredgraph.csv (keyless) | 02:02:43Z transport error (HTTP/2 stream not closed cleanly); one HTTP/1.1 transport retry 02:04Z timed out at 60 s, 0 bytes. Not a refusal or challenge; boot.py's keyless leg reached FRED at 21:00 ET | Use the keyed FRED API (FORGE fetch.py), which answered |
| cassinfo.com november-2026 report | 02:02:44Z HTTP 404 (not yet posted) | Cass November, Mon 12/14 by the issuer's rule |
| federalreserve.gov json/calendar.json | 02:02:44Z HTTP 200: "G.17 - Industrial Production and Capacity Utilization", 2026-12-16, 9:15 a.m. | G.17 November, Wed 12/16 |
| newyorkfed.org Empire overview | 02:02:45Z HTTP 200: calendar shows DEC 15 report | Empire December, Tue 12/15 |
| philadelphiafed.org MBOS page | 02:02:45Z HTTP 200: "Dec 17 2026 December Manufacturing Business Outlook Survey 8:30 a.m." | Philadelphia December, Thu 12/17 |
| kansascityfed.org manufacturing survey | 02:03:25Z timed out after 40 s, 0 bytes (transport; the build recorded the same curl timeout and a working web-reader route) | KC December, Thu 12/17: use the web reader |
| actresearch.net Class 8 blog | 02:03:25Z HTTP 200; newest post still the 12/03 preliminary | ACT November final, about 12/17 |

No site in this table is on `PROME/registry/SITE_STOPS.md` (searched by host before the first request). S&P Global (stopped) and CME were not contacted.

## 4. Calendar corrections

Four federal rows (12/23 durables advance and BEA Q3 third estimate; 1/7/2027 FT-900 November and full M3 November) carried CONDITIONAL on the December 11 funding deadline. Cleared: H.R. 1520 signed Sat 12/12, appropriations through 2027-03-19 (WALTER card SIG-W-20261212-005, read by WALTER at the White House notice; PROME DOCKET line 1507 RESOLVED). ISHM read the card, not the primary (relayed).
