# SET 3B — KRE on event days (built 2026-12-02 ET)

**Rule:** `AGENTS/KREW/collection/QUESTIONS.md` § SET 3 / "3B — Event-day table rule", committed 11512196fe before any table was built. Will's word 2026-12-02 22:40 ET, relayed in PROME's SET 3 packet.
**Result label:** reproduced (computed here from saved files; one price vendor, Yahoo). Descriptive only: co-movement on dated days, not a forecast, not a gate, not a statement about bank health.

## Results in plain words

Window 2015-01-02 to 2026-12-02: 2,997 sessions with both KRE and SPY returns (Yahoo adjusted closes; the 2026-12-02 bar was read 22:44 ET, after the close, so it is a settled close). 463 sessions belong to at least one class; the other 2,534 are the baseline. A typical baseline day moves KRE 0.957% either way (median absolute move), and KRE ends 0.734 points away from SPY (median absolute gap).

| Class | Days | Median KRE move, either way | vs baseline | KRE up | Median KRE minus SPY | Reading, KRE move | Reading, KRE vs SPY gap |
|---|---|---|---|---|---|---|---|
| PAYROLLS | 141 | 1.060% | 1.11x (p 0.12) | 54.6% | -0.007 pts | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS (1.16x, p 0.067) |
| CPI | 148 | 0.970% | 1.01x (p 0.52) | 45.3% | -0.195 pts | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS (0.98x, p 0.55) |
| FOMC | 97 | 1.227% | 1.28x (p 0.0052) | 44.3% | -0.300 pts | **DIFFERS** | **DIFFERS** (1.45x, p 0.00036) |
| JPM_EARN | 48 | 1.349% | 1.41x (p 0.11) | 37.5% | -0.658 pts | NO DIFFERENCE THE SAMPLE SUPPORTS | **DIFFERS** (1.43x, p 0.0036) |
| REGIONAL_PEAK | 48 | 0.871% | 0.91x (p 0.54) | 54.2% | +0.031 pts | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS (1.04x, p 0.93) |
| BASELINE | 2,534 | 0.957% | 1.00x | 50.7% | -0.023 pts | | |

What this says:
- **Fed decision days are the one class where KRE itself moves more than on an ordinary day** (median 1.227% against 0.957%, 1.28 times, p 0.0052), and KRE also separates from SPY more than usual (median gap 1.45 times the baseline's, p 0.00036; the largest difference in the table). On those days KRE trailed SPY by a median 0.300 points and rose on 44.3% of them. Both pre-stated tests are passed, but the price-move test clears the 1.25x bar narrowly (1.28x).
- **JPMorgan earnings days:** KRE's own move is not distinguishable from an ordinary day under the rule (1.41x, but p 0.11 on 48 days), yet KRE's gap to SPY is larger than usual (1.43x, p 0.0036) and leans one way: KRE trailed SPY by a median 0.658 points and rose on only 37.5% of those days. 11 of the 48 JPM days are also CPI days.
- **Payrolls, CPI and the regional-bank earnings peak day show nothing the sample supports.** The peak regional day is, if anything, quieter than a normal day (0.91x). That class is thin by construction: in many quarters only 3 to 4 of the 20 banks reported on the same session (EVENT_DATES.tsv notes).
- Nothing here says which way KRE will go on the next such day. Direction figures (share up, median gap) were not part of the pre-stated test; they are descriptive.

## Pre-stated reading (copied from the rule)

A class DIFFERS if the two-sided Mann-Whitney test of its absolute KRE return against the baseline's gives p < 0.01 (five classes, Bonferroni) AND its median absolute move is at least 1.25 times the baseline's; the same test is run on the absolute KRE minus SPY return. Otherwise NO DIFFERENCE THE SAMPLE SUPPORTS. In EVENT_DAYS.tsv, `reading` is the KRE-move test and `reading_rel` is the KRE-minus-SPY test.

## Upcoming dates

| Event | Date | Status | Where |
|---|---|---|---|
| Payrolls (Employment Situation) | Fri 2026-12-04, 08:30 ET | EXPECTED | on FRED's release calendar (release 50); BLS's own schedule page refused this client (HTTP 403, see Blocked), so not confirmed at BLS |
| CPI | Thu 2026-12-10, 08:30 ET | EXPECTED | FRED release calendar (release 10); BLS not reached |
| FOMC decision | Wed 2026-12-09 (meeting Dec 8-9, with projections), 14:00 ET statement | CONFIRMED | federalreserve.gov FOMC calendar, saved `source/fed_fomccalendars.htm` |
| FOMC decision | Wed 2027-01-27 (meeting Jan 26-27) | CONFIRMED | same page |
| JPMorgan Q4 2026 earnings | 2027-01-12 to 2027-01-15 window | EXPECTED | not announced on a saved primary page (JPM's IR page is script-rendered; its HTML holds no 2027 date). Window = range of JPM's January 8-K sessions 2015-2026, acceptances 06:39-07:54 ET |
| Regional peak day | 2027-01-20 to 2027-01-28 window | EXPECTED | range of past January REGIONAL_PEAK sessions; no bank's own date checked |

## How the dates were built (build_dates.py, saved sources in `source/`, MANIFEST.tsv)

- **PAYROLLS, CPI:** FRED `release/dates`, release 50 (API name checked: "Employment Situation") and release 10 ("Consumer Price Index"). 08:30 ET release, that session. FRED's list holds the dates actually published: it has no Employment Situation date between 2025-09-05 and 2025-11-20 (76 days) and no CPI date between 2025-10-24 and 2025-12-18 (55 days), consistent with the 2025 federal shutdown delays (the cause is not taken from a saved source); FRED lists the dates on which releases actually came out, so a delayed release appears on its actual date and a scheduled date that passed without a release does not appear. 11 months carry two FRED dates (22 rows, flagged MULTI-DATE MONTH): FRED does not say which is the headline release (the other is likely a revision or seasonal-factor date); all are kept because the rule names FRED's calendar. Sensitivity below.
- **FOMC:** statement days from federalreserve.gov: the historical pages for 2015-2020 (`fomchistorical2015.htm` to `2020`) and the calendar page for 2021-2027 (the 2021+ historical pages return 404). A day counts when a meeting's link is the policy Statement. 100 rows: 97 used, 1 dropped, 2 upcoming. Unscheduled statements included: 2019-10-11, 2020-03-03, 2020-03-15 (a Sunday, dropped), 2020-03-23.
- **JPM_EARN:** JPMorgan Chase (CIK 0000019617) 8-K filings with item 2.02 in EDGAR submissions JSON (recent block plus the older pages it lists). 48 filings, four a year. **EDGAR's `acceptanceDateTime` is UTC despite looking like local time:** checked against the filing index page of 0001628280-26-065582 (JSON 10:30:38Z, index page "Accepted 2026-10-13 06:30:38", ET). Times are converted to ET before the 16:00 rule.
- **REGIONAL_PEAK:** the 20 largest holdings by Weight in the 2026-12-01 holdings file, tickers mapped to CIKs with SEC's company_tickers.json. Per calendar quarter of the session, the session to which the most of these names' 8-K item 2.02 filings map. Ties go to the earliest session (noted per row).

Coverage of the 20 names (SEC_COVERAGE.tsv, from the script):

```
ticker	n_8k_item_2.02_since_2014-12	first_filing	last_filing
UCB	49	2015-01-21	2026-10-20
VLY	48	2015-01-29	2026-10-22
EBC	24	2021-01-29	2026-10-22
GBCI	51	2015-02-03	2026-10-22
UBSI	48	2015-01-29	2026-10-22
PB	48	2015-01-23	2026-10-28
WTFC	49	2015-01-15	2026-10-19
NIC	47	2015-01-20	2026-10-20
EWBC	48	2015-01-22	2026-10-20
FIBK	51	2015-01-27	2026-10-22
OZK	0		
WSFS	51	2015-01-30	2026-10-22
FULT	54	2015-01-20	2026-10-21
TXCP	48	2015-03-11	2026-10-21
ASB	47	2015-01-22	2026-10-22
PNFP	4	2026-01-21	2026-10-21
COLB	48	2015-01-30	2026-10-22
HOMB	51	2015-01-15	2026-10-14
SSB	48	2015-01-27	2026-10-21
ABCB	48	2015-01-29	2026-10-22
```

## Deviations from the rule

1. **FOMC links that are not policy statements were left out:** 2020-03-31 (notation vote, linked as "Press Release": a repo facility), 2020-08-27 and 2025-08-22 (notation votes, "Statement on Longer-Run Goals and Monetary Policy Strategy"). The rule says "statement days"; these are statements of a different kind, so the closest reading is to keep policy-decision statements only. Logged by build_dates.py.
2. **2020-03-15, a Sunday unscheduled FOMC statement, is dropped** as a non-trading day (instruction). It is not rolled to Monday: the 2020-03-16 session (KRE -13.66%) therefore sits in the baseline. The Mann-Whitney test uses ranks, so one day moves little, but the reader should know.
3. **Two columns added to EVENT_DAYS.tsv:** `ratio_median_rel_abs_vs_base` and `reading_rel`, because the rule runs the same two-part test on KRE minus SPY and the requested columns hold only the first part's ratio and one reading. A third added column, `dropped_non_trading`, counts the event sessions dropped.
4. **Classes overlap** (CPI & FOMC 7 sessions, CPI & JPM_EARN 11, CPI & REGIONAL_PEAK 1). The rule does not say how to treat overlaps; each class keeps all its days and is tested against the same baseline (days in no class). The classes are therefore not independent of one another.
5. **REGIONAL_PEAK details the rule leaves open:** "quarter" = calendar quarter of the session (January sessions carry Q4 results); ties to the earliest session; any 8-K item 2.02 counts (not checked as an earnings release by reading it); one count per name per session.
6. **Names with short or no history (counted as they exist):** OZK has no 8-K item 2.02 on EDGAR (its SEC record, CIK 0001569650, formerly "Bank of the Ozarks", shows 13F and 13G forms only; where it files instead was not checked here); PNFP's current CIK (0002082866, formerly "Steel Newco Inc.") has 4 filings from 2026-01-21, the predecessor's history was not added; EBC's history starts 2021-01-29. So 16 to 19 of the 20 names filed in any one quarter (EVENT_DATES.tsv notes). ⚠️ Survivorship: today's top 20 are used for all twelve years.
7. **JPM 2015-10-13:** the 8-K was accepted at 16:15 ET, so the rule maps it to 2015-10-14. The press release itself may have come earlier; not checked. Following the rule as written.
8. **Multi-date FRED months kept** (see above). Sensitivity, not the rule, from build.py: PAYROLLS without them n=135, median 1.057%, 1.10x, p 0.18; CPI n=132, median 1.017%, 1.06x, p 0.3. Neither reading changes.
9. **Payrolls 2026-12-04 is EXPECTED, not CONFIRMED,** because BLS's own schedule page refused this client; FRED's release calendar lists it.

## Blocked

| Time (ET) | Site | URL | Response |
|---|---|---|---|
| 2026-12-02T23:10:57-05:00 | BLS | https://www.bls.gov/schedule/news_release/empsit.htm | HTTP 403 Forbidden |

Stopped at the first refusal; the CPI schedule page was not tried, no other identity was used, and later runs do not retry a site in `source/BLOCKED.tsv`. Not used: CME, Quartr, anything paid or behind a login.

## Script output (pasted)

`build_dates.py --parse`:
```
FRED release 50: Employment Situation
FRED release 50: gap of 76 days between 2025-09-05 and 2025-11-20
FRED release 10: Consumer Price Index
FRED release 10: gap of 55 days between 2025-10-24 and 2025-12-18
FOMC link EXCLUDED (not a policy statement link): 2025-08-22 'Statement on Longer-Run Goals and Monetary Policy Strategy' under 'August 22 (notation vote) 2025' (fed_fomccalendars.htm)
FOMC link EXCLUDED (not a policy statement link): 2020-03-31 'Press Release' under 'March 31 (notation vote) - 2020' (fed_fomchistorical2020.htm)
FOMC link EXCLUDED (not a policy statement link): 2020-08-27 'Statement on Longer-Run Goals and Monetary Policy Strategy' under 'August 27 (notation vote) - 2020' (fed_fomchistorical2020.htm)
TZ check: JSON 2026-10-13T10:30:38.000Z -> ET 2026-10-13 06:30:38; EDGAR index page 'Accepted' 2026-10-13 06:30:38: MATCH
EVENT_DATES rows by class: {'CPI': 151, 'FOMC': 100, 'JPM_EARN': 49, 'PAYROLLS': 146, 'REGIONAL_PEAK': 49}
```

`build.py`:
```
prices yahoo_KRE.csv sha256 c4077f77eecfd4af
prices yahoo_SPY.csv sha256 e6cc1a2e11a370b7
window sessions with KRE and SPY returns: 2997 (2015-01-02 to 2026-12-02)

EVENT_DAYS (KRE adjusted close-to-close, percent; rel = KRE minus SPY, percentage points)
class | count | dropped_non_trading | median_abs_kre_pct | share_up | top3 | median_kre_minus_spy | mean_kre_minus_spy | mannwhitney_p_abs | ratio_median_abs_vs_base | mannwhitney_p_rel_abs | ratio_median_rel_abs_vs_base | reading | reading_rel
PAYROLLS | 141 | 4 | 1.060 | 0.546 | 2023-05-05: +6.29%; 2023-06-02: +6.16%; 2020-06-05: +5.79% | -0.007 | 0.135 | 0.12 | 1.11 | 0.067 | 1.16 | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS
CPI | 148 | 2 | 0.970 | 0.453 | 2023-11-14: +7.36%; 2020-03-11: -6.95%; 2020-06-10: -6.66% | -0.195 | -0.277 | 0.52 | 1.01 | 0.55 | 0.98 | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS
FOMC | 97 | 1 | 1.227 | 0.443 | 2020-03-23: -7.72%; 2020-06-10: -6.66%; 2023-12-13: +5.86% | -0.300 | -0.238 | 0.0052 | 1.28 | 0.00036 | 1.45 | DIFFERS | DIFFERS
JPM_EARN | 48 | 0 | 1.349 | 0.375 | 2016-04-13: +3.80%; 2025-07-15: -3.51%; 2024-10-11: +3.46% | -0.658 | -0.564 | 0.11 | 1.41 | 0.0036 | 1.43 | NO DIFFERENCE THE SAMPLE SUPPORTS | DIFFERS
REGIONAL_PEAK | 48 | 0 | 0.871 | 0.542 | 2021-04-23: +4.02%; 2026-01-23: -3.32%; 2021-10-20: +2.62% | 0.031 | -0.136 | 0.54 | 0.91 | 0.93 | 1.04 | NO DIFFERENCE THE SAMPLE SUPPORTS | NO DIFFERENCE THE SAMPLE SUPPORTS
BASELINE | 2534 | 0 | 0.957 | 0.507 | 2020-03-09: -15.49%; 2020-11-09: +15.43%; 2020-03-16: -13.66% | -0.023 | 0.010 |  | 1.00 |  | 1.00 |  | 

baseline median |KRE-SPY|: 0.734

dropped (event session not a trading day in the price file):
  PAYROLLS: 4 ['2015-04-03', '2021-04-02', '2023-04-07', '2026-04-03']
  CPI: 2 ['2017-04-14', '2020-04-10']
  FOMC: 1 ['2020-03-15']
  JPM_EARN: 0 []
  REGIONAL_PEAK: 0 []

overlap: sessions shared between classes
  CPI & FOMC: 7
  CPI & JPM_EARN: 11
  CPI & REGIONAL_PEAK: 1
sessions in at least one class: 463; baseline sessions: 2534

sensitivity (descriptive, not the rule): PAYROLLS/CPI without any date in a multi-date FRED month
  PAYROLLS: n=135 (removed 6), median |KRE| 1.057, ratio 1.10, p 0.18
  CPI: n=132 (removed 16), median |KRE| 1.017, ratio 1.06, p 0.3
```

## Files

| File | What |
|---|---|
| `build_dates.py` | fetches sources into `source/` (MANIFEST.tsv: file, url with no key, read time from `date`, sha256), then parses only saved files; `--parse` skips the network |
| `build.py` | the table, from saved files only |
| `EVENT_DATES.tsv` | class, event_date, session_date, source, confirmed, notes (upcoming rows included) |
| `EVENT_DAYS.tsv` | the table |
| `SEC_COVERAGE.tsv` | 8-K item 2.02 count per top-20 name |
| `source/` | saved FRED JSON, Fed pages, SEC JSON, JPM IR page, MANIFEST.tsv, BLOCKED.tsv |

Rebuild from the repository root: `.venv/bin/python -I AGENTS/KREW/collection/events/build_dates.py --parse && .venv/bin/python -I AGENTS/KREW/collection/events/build.py`.

**KREW check before commit (2026-12-02 23:15 ET):** FOMC, JPM_EARN and PAYROLLS readings recomputed by KREW from `EVENT_DATES.tsv` and the SET2C price files: identical (baseline 2,534 days, median absolute 0.957%; FOMC 1.28×, p 0.0052, relative 1.45×, p 0.00036; JPM_EARN relative 1.43×, p 0.0036, median KRE−SPY −0.658). The FRED key is in no file (checked). The CPI "two dates in a month" rows are every February (likely the annual seasonal-factor revision date, not a CPI print); kept, as the agent reports removing them changes no reading.

**Test count (PROME's note on reading, 2026-12-02 23:19 ET; no rerun):** five classes × two readings (absolute move, absolute KRE−SPY gap) = 10 tests. At a 10-test Bonferroni threshold (p < 0.005), **only the FOMC gap (p 0.00036) survives clearly.** The FOMC move (p 0.0052) and the JPMorgan gap (p 0.0036) sit at the line: the JPMorgan gap passes 0.005 narrowly and the FOMC move misses it narrowly. The rule as written used a 5-test threshold (0.01); both readings are kept and labelled near the line.
