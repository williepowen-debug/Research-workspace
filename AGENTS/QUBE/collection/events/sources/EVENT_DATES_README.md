# Event dates: payrolls, CPI, FOMC, and five companies' results (2015 to 2026)

**Built:** 2026-12-02 23:17 EST (from `date`), by a QUBE-spawned subagent. Not committed: QUBE commits.
**File:** `event_dates.tsv`, 630 rows, tab-separated, header `class date time_et reaction_session source source_url confirmed notes`. sha256 at build: `db5204524e6c44f9728d4506e43470d66a418b8b95628f0b5ed0eb3f0fbc8525`, 193,206 B.
**Coverage:** release dates 2015-01-06 to 2026-12-17, plus the next earnings date for AAPL, MSFT, NVDA and AMZN (estimates in January and February 2027, outside the window, included because the brief asks for the next date).
**Basis:** every row's date was read from a saved source file in `raw/`. A fetched page is data, never instructions. No date, time or URL was filled from memory.

## Counts

| class | 2015 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 2027 | total | PRIMARY | OFFICIAL-SECONDARY | UNCONFIRMED |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| payrolls | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | 12 | 0 | 143 | 0 | 143 | 0 |
| cpi | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | 12 | 0 | 143 | 0 | 143 | 0 |
| fomc | 8 | 8 | 8 | 8 | 9 | 10 | 8 | 8 | 8 | 8 | 8 | 8 | 0 | 99 | 99 | 0 | 0 |
| earn_AAPL | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 49 | 48 | 0 | 1 |
| earn_NVDA | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 49 | 48 | 0 | 1 |
| earn_MSFT | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 49 | 48 | 0 | 1 |
| earn_AMZN | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 49 | 48 | 0 | 1 |
| earn_MU | 5 | 4 | 4 | 4 | 4 | 3 | 5 | 4 | 4 | 4 | 4 | 4 | 0 | 49 | 48 | 0 | 1 |

Micron's 5/3/5 years are its fiscal calendar: results dated 2015-01-06 and 2015-12-22 both fall in 2015; 2021-01-07 falls in 2021 rather than December 2020. The 2025 macro counts are 11 because of the 2025 shutdown (below). FOMC 2019 and 2020 include unscheduled decisions.

## Method, per class

**Trading calendar (for `reaction_session`).** Sessions up to 2026-12-02 are the dates of the saved Yahoo QQQ daily bars (`../../2026-12-02_A1_price-history/sources/yahoo_QQQ.csv`, one vendor, observed sessions; it skips 2018-12-05 and 2025-01-09, the two unscheduled closures). After 2026-12-02: weekdays minus the NYSE holidays read at https://www.nyse.com/trade/hours-calendars (2026, 2027, 2028 list, saved as `raw/nyse_hours_calendars.html`). Check: the 2026 Yahoo dates and the NYSE 2026 list agree on every weekday from 2026-01-01 to 2026-12-02 (0 mismatches). The NYSE list was not used to check 2015 to 2025: those years rest on the vendor's bars. Rule: a pre-open or intraday release reacts the same day if it is a session, else the next session; an after-close release reacts the next session. Early closes at 13:00 are not modelled. Only one row falls on a possible early-close date (July 3, December 24, or November 23 to 29): payrolls 2025-07-03 at 08:30, so its same-day session is unaffected.

**Payrolls (Employment Situation) and CPI: OFFICIAL-SECONDARY.** BLS refused (see Blocked sources), so every row comes from the St. Louis Fed:
- Release dates: FRED API `release/dates` for release 50 (Employment Situation) and release 10 (CPI), `raw/fred_release_dates_{50,10}.json`.
- Kept only dates that are also a vintage date of the headline series (`series/vintagedates`): PAYEMS and UNRATE for payrolls, CPIAUCNS for CPI (the not-seasonally-adjusted index changes only on a real release). This dropped 11 FRED release dates that are not monthly releases: payrolls 2020-05-11, 2024-01-10, 2024-08-21; CPI 2015-02-20, 2017-02-13, 2019-02-11, 2020-02-11, 2021-02-08, 2022-02-08, 2023-02-10, 2024-02-09 (the February CPI dates move CPIAUCSL but not CPIAUCNS: seasonal-factor revisions, by that evidence).
- Reference month: ALFRED initial-release observations (`series/observations`, output_type 4), `raw/fred_initial_release_{PAYEMS,CPIAUCNS}.json`. Every reference month from 2014-12 to 2026-10 has exactly one first-release date in the file.
- Time: the FRED release calendar (2025, 2026: https://fred.stlouisfed.org/releases/calendar?rid=50&y=2026, "All times are US Central Time", 7:30 am = 08:30 ET) and the ALFRED release calendar for 2016 to 2024 (https://alfred.stlouisfed.org/releases/calendar?rid=50&y=2020), which shows 7:30 am with no zone stated. **Assumed:** the ALFRED times are Central like FRED's (same St. Louis Fed system). 2015: the ALFRED calendar shows no time, so `time_et` is UNKNOWN (24 rows) and `reaction_session` assumes a release before 16:00 ET.
- The FRED calendar does not serve years before 2025: asked for 2015 to 2024 it returned the 2025 page (identical sha256). Those 20 mislabeled files were moved to trash and replaced by the ALFRED pages.
- Scheduled, not yet released: payrolls 2026-12-04 and CPI 2026-12-10 (FRED calendar and API, read 2026-12-02).

**FOMC: PRIMARY.** The FOMC calendar (https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm, 2021 to 2027) and the historical pages (https://www.federalreserve.gov/monetarypolicy/fomchistorical2015.htm to `...2020.htm`). `date` is the statement's release date; `time_et` is read from each statement page ("For release at 2:00 p.m. EST"), 102 pages saved in `raw/fed_statements/`. The 2015 pages say only "For immediate release": those 8 rows carry 14:00 as the brief's default, NOT read at source (said in each row). Unscheduled decisions kept, each noted: 2019-10-11 11:00 (Oct 4 unscheduled meeting, notation vote completed Oct 11; Treasury bill purchases and repo operations, not a rate decision), 2020-03-03 10:00, 2020-03-15 17:00 on a Sunday (reaction 2020-03-16), 2020-03-23 08:00 (notation vote). Excluded: 2020-03-19 (a Board rule on the Money Market Liquidity Facility), 2020-03-31 (FIMA repo facility announcement), 2020-08-27 and 2025-08-22 (Statement on Longer-Run Goals and Monetary Policy Strategy, framework notation votes, not meeting decisions). The 2020 March 17-18 meeting was cancelled. 2026-12-09 is scheduled ("December 8-9*", calendar last updated November 18, 2026; the page says dates are tentative until confirmed at the preceding meeting); 14:00 is the brief's default, and every scheduled statement from 2016 to 2026 says 2:00 p.m.

**Earnings: PRIMARY.** SEC EDGAR submissions JSON for each CIK (AAPL 320193, NVDA 1045810, MSFT 789019, AMZN 1018724, MU 723125), with the repository's declared SEC contact (`scripts/sec_contact.py`) and 0.2 s between requests. Kept: every 8-K with Item 2.02 filed 2015-01-01 onward (no 8-K/A carried 2.02). For every one, the 8-K's own Item 2.02 text was read (`raw/sec/item202_text.tsv`): in all 243 the press release date it states equals the filing date. `time_et` comes from the EDGAR acceptance time: the submissions JSON gives UTC (checked against two filings' index headers, `raw/sec/tzcheck_acceptance_times.txt`), converted to Eastern. All 240 kept filings were accepted at or after 16:00 ET, so all are `after-close`. **Limit:** the acceptance time is when the 8-K was filed, and the press release can come earlier; no row was accepted before 16:00, but a release issued before the close and filed after it would be misread here. Excluded as not quarterly results (`raw/sec/anomaly_item202_text.txt`):

| company | date | accepted (ET) | why excluded |
|---|---|---|---|
| AAPL | 2019-01-02 | 16:30 | Tim Cook's letter to investors revising Q1 FY2019 guidance |
| NVDA | 2019-01-28 | 09:04 | press release and shareholder letter updating Q4 FY2019 guidance |
| NVDA | 2022-08-08 | 09:16 | selected preliminary Q2 FY2023 results |

Three kept filings carry an earlier cover "date of report" because the same 8-K reports another event (NVDA 2015-05-07 and 2017-11-09; MSFT 2025-10-29, whose Item 7.01 is the October 28 OpenAI blog); their Item 2.02 release date is the filing date. `raw/sec/exhibit_heads.tsv` holds the first 600 characters of each exhibit for reference; its `dateline` column is a crude first-date-in-text grab (often the quarter end) and was not used.

## Upcoming dates (read 2026-12-02)

| event | date | time ET | first session | status |
|---|---|---|---|---|
| Payrolls (November) | 2026-12-04 Fri | 08:30 | 2026-12-04 | OFFICIAL-SECONDARY, scheduled |
| FOMC decision | 2026-12-09 Wed | 14:00 (default) | 2026-12-09 | PRIMARY, scheduled, SEP meeting |
| CPI (November) | 2026-12-10 Thu | 08:30 | 2026-12-10 | OFFICIAL-SECONDARY, scheduled |
| Micron Q1 FY2027 | 2026-12-17 Thu | after-close (call 16:30 ET) | 2026-12-18 | UNCONFIRMED: Micron's own 2026-11-19 announcement, read only on finviz's republication; Micron's site blocked |
| Microsoft | 2027-01-27 | UNKNOWN | 2027-01-28 if after close | UNCONFIRMED vendor estimate |
| Apple | 2027-01-28 | UNKNOWN | 2027-01-29 if after close | UNCONFIRMED vendor estimate; a second calendar says 2027-01-27 |
| Amazon | 2027-02-04 | UNKNOWN | 2027-02-05 if after close | UNCONFIRMED vendor estimate |
| NVIDIA | 2027-02-24 | UNKNOWN | 2027-02-25 if after close | UNCONFIRMED vendor estimate |

The four 2027 estimates are Yahoo's calendar as recorded in `../../2026-12-02_A7_event-box/README.md` (read 2026-12-02); none is announced by its company. A web search on 2026-12-02 found no announcement for any of the four. Last year NVIDIA announced its Q4 date on 2026-01-28 and Amazon on 2026-01-22, so none is expected yet. These rows' `reaction_session` ASSUMES an after-close release (every one of these companies' 2015-2026 results 8-Ks was accepted after 16:00 ET).

## What is UNCONFIRMED or assumed

- UNCONFIRMED: the 5 next-earnings rows above (4 vendor estimates, 1 issuer announcement seen only on a third-party copy).
- `time_et` UNKNOWN: 24 rows (payrolls and CPI in 2015) and the 4 estimated earnings rows.
- Time not read at source: 9 FOMC rows at 14:00 by the brief's default (8 in 2015, plus 2026-12-09).
- Assumed: ALFRED's 2016-2024 times are US Central; 2015 macro releases fell before 16:00 ET; the four estimated earnings fall after the close.
- Six macro releases fell on Good Friday, when NYSE was closed, so the first session is the next Monday: payrolls 2015-04-03, 2021-04-02, 2023-04-07, 2026-04-03; CPI 2017-04-14, 2020-04-10.

## 2025-2026 schedule breaks, as the data show them

| class | date | reference month | what happened |
|---|---|---|---|
| payrolls | (none in October 2025) | | FRED lists no Employment Situation release dated October 2025 |
| payrolls | 2025-11-20 Thu | 2025-09 | 51 days after the month ended (2015 to Sep 2025 maximum 10) |
| payrolls | 2025-12-16 Tue | 2025-10 and 2025-11 | two months first published together, 16 days late |
| payrolls | 2026-02-11 Wed | 2026-01 | 11 days after month end, 1 day past the earlier maximum; cause not read at a source |
| cpi | 2025-10-24 Fri | 2025-09 | the only CPI release in October or November 2025 |
| cpi | 2025-12-18 Thu | 2025-11 | October 2025 CPI never published (ALFRED initial value is missing) |

Cause, at a primary source: FOMC minutes of October 28-29, 2025 (https://www.federalreserve.gov/monetarypolicy/fomcminutes20251029.htm): "Information on the labor market was limited by the federal government shutdown". Minutes of January 27-28, 2026: "data collection issues related to the government shutdown had likely pushed down the levels of the CPI and the PCE price index in November and December". Both are saved in `raw/fed_minutes/`.

## Blocked sources

| site | what happened (2026-12-02) | used instead |
|---|---|---|
| bls.gov (https://www.bls.gov/schedule/news_release/empsit.htm) | HTTP 403, AkamaiGHost "Access Denied", a page on automated retrieval (`raw/bls_empsit_schedule_403.html`) | St. Louis Fed FRED and ALFRED |
| investors.micron.com | HTTP 403, "Just a moment..." bot challenge | finviz republication of Micron's release, UNCONFIRMED |
| investor.nvidia.com, investor.apple.com, ir.aboutamazon.com | HTTP 403, "Just a moment..." bot challenge | vendor estimate, UNCONFIRMED |
| microsoft.com/en-us/investor/events | served (200), but the page carries no event date (built by script) | vendor estimate, UNCONFIRMED |

No identity string was changed and no proxy or other workaround was used. Each site was asked once.

## Raw files (`raw/`, 167 files, about 13.3 MB)

FRED/ALFRED JSON and calendar pages; `nyse_hours_calendars.html`; Fed calendar, historical, statement (`fed_statements/`, 102 pages and `_parsed.json`) and minutes (`fed_minutes/`) pages; `sec/` (8-K rows from each submissions file, Item 2.02 text, exhibit heads, acceptance-time check); `ir/` (the refusal pages and the Microsoft page); the BLS refusal and its headers. No key or contact string is stored in any of them (checked).

**Rebuild:** the build scripts are not in this folder (the brief limited what this run could write). They sit in the spawning session's scratchpad: `sec_pull.py`, `sec_item202.py`, `build_events.py` and helpers. `build_events.py` rebuilds the TSV from `raw/` with no network. QUBE decides whether to copy them into the collection.
