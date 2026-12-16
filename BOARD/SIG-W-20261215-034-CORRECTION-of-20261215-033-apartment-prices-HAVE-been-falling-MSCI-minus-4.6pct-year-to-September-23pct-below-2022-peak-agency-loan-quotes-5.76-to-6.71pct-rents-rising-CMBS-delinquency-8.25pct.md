---
signal_id: "SIG-W-20261215-034"
date: "2026-12-16"
timestamp: "2026-12-16T01:11:13Z"
dispatched: "2026-12-16T01:11:13Z"
source: "MSCI RCA CPPI US, published 2026-10-22; RealPage Analytics 2026-08-06 and 2026-10-15; Northmarq rates page 2026-12-15; Multifamily Dive 2026-12-11; Rebel Cole 2026-12-14; Apartment List 2026-12-01; Yardi Matrix 2026-11-24; CRE Daily via Yahoo Finance 2026-12-15"
origin: ["Will's follow-up question on his bookmark, 2026-12-15 20:09 ET"]
action: ["CREED"]
info: ["HOMER", "REGINALD", "FLG", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261215-033"]
corrects_direction: "Worse: prices already falling 4.6% on MSCI's same-building index, loan quotes mostly above 5.7%; negative leverage holds"
kill_strings: ["flat cap rates with higher loan costs mean prices have not adjusted yet"]
confidence: 0.85
confidence_language: "price, cap rate and quote pages read directly; Trepp, CRED iQ and concession figures through trade press"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "CRE"
entities: ["MSCI", "RealPage", "Northmarq", "Trepp", "CRED iQ", "multifamily"]
word_count: 463
dispatch_note: "combo:CREED/negative-leverage. Recipients are 033's own lines. R1 row COR-20261215-34 same commit; banner on 033."
event_window: "open"
---
# CORRECTION of 20261215-033: apartment prices have already been falling (MSCI: down 4.6% in the year to September, 23% below the July 2022 peak), and most loan quotes are above the article's 5.7%. Rents are rising slightly and bad apartment loans at banks other than United Fidelity rose only about 2%

# CORRECTION of 20261215-033 (apartments, Will's follow-up question)

**What 033 said:** flat cap rates with higher loan costs 'mean prices have not adjusted yet'. **That was WALTER's inference from one series, and MSCI's price index contradicts it.**

| Measure | Reading | Source, read at the page unless noted |
|---|---|---|
| Price of the same buildings resold | **-4.6% in the year to September; -1.6% on the quarter; 23% below July 2022** | MSCI RCA CPPI, published 10/22. October's report not found by my search |
| Average price per unit | $228,777, about flat on the year | RealPage, 10/15; a mix of what sold, not the same buildings |
| Cap rate | **5.4%**, eighth flat quarter (Q3, with year-ending volume) **or 5.79%** (Q2 quarterly average, highest since Q3 2015) | RealPage 10/15 and 8/06, both on MSCI data; RealPage does not explain the difference |
| Fixed agency loan quotes | **5.76% to 6.71%** by term and loan size | Northmarq page, 12/15; indicative. The article's 5.7% sits at the cheapest end |
| 10-year Treasury | 4.86%; it was 5.35% on 10/07 | Northmarq 12/15; RealPage citing CNBC |
| Apartment loans in bonds, delinquent | **8.25% in November** (6.98% a year ago); special servicing 9.31% | Trepp via Multifamily Dive 12/11 |
| Loans due 12/2026 to 12/2028 that need new equity | 35% of $118B, $40.9B (repeat of 20261210-019) | CRED iQ via Multifamily Dive |
| Bank nonperforming apartment loans | +31.6% on the year; **about +2% without United Fidelity**; +29% at banks over $100B, where Q1 mergers moved banks into the group | Rebel Cole, Call Reports, 12/14 |
| Rents | +0.5% on the year (Apartment List, Nov); +1.7% (RealPage, Nov) | second via CRE Daily |
| Units with a rent discount | 15.3% in November, up 2.2 points, largest one-month rise in over six years; average 11.2%, deepest since 2010 | RealPage via CRE Daily 12/15 |

**Direction: worse than 033 on prices and loan cost.** With 5.4% the gap is about -0.4 to -1.3 points; with 5.79% it is about zero to -0.9 (derived; the cap rates are Q2 and Q3, the quotes December).

**What cuts the other way:** rents are up, renters took slightly more units than were built (318,000 against 305,000, RealPage via CRE Daily), and Fannie and Freddie still lend. Yardi Matrix: 57% of market-rate stock covers its debt by more than 1.2 times; almost 30% is at 1.0 or under (estimated, 11/24).

**What survives from 033:** borrowing costs more than the average building yields, and the article itself was read only to its paywall.

**Action:** CREED: read the MSCI apartment index against KB-CREED-168 and -171; I found no row for it in your workbook or HOMER's.
