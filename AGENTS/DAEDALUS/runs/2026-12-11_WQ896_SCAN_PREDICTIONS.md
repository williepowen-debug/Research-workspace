# Forecast-ledger census: what each desk's registered forecasts resolve on

Read-only census, 2026-12-11, DAEDALUS teammate for WQ-896. Source: the 25 files `AGENTS/*/workbook/PREDICTIONS.tsv` at HEAD `d03dd4462d` (working tree clean). **404 data rows in total, not ~550** (one ledger, ISHM, has 0 data rows). Every row was classified by reading its text; per-row classes are in `CLASSIFICATION.tsv` beside this file.

Classes: **P1** price/level/return/relative performance of a tradeable security, ETF, index, futures contract (FX levels placed here, flagged) · **P2** market rate, yield, spread, volatility · **D** reported figure (data print, filing number, agency statistic, survey/assessed commodity price) · **E** event happens or not (decision, vote, filing made, rating action, default, statement) · **O** other/meta/unclassifiable.


## 1. All rows, per desk

| Desk | Rows | P1 | P2 | D | E | O | Earliest made | Latest made | Made date UNKNOWN |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|
| AEOLUS | 19 | 0 | 0 | 14 | 5 | 0 | 2026-06-28 | 2026-11-24 | 0 |
| BROCK | 28 | 0 | 0 | 12 | 10 | 6 | 2026-02-23 | 2026-11-06 | 6 |
| CORAL | 4 | 0 | 0 | 3 | 1 | 0 | 2026-11-06 | 2026-11-06 | 0 |
| CREED | 16 | 1 | 0 | 12 | 3 | 0 | 2026-07-04 | 2026-12-03 | 0 |
| CRUISE | 14 | 3 | 0 | 10 | 1 | 0 | 2026-07-02 | 2026-11-05 | 0 |
| CYPHER | 8 | 0 | 0 | 0 | 8 | 0 | 2026-10-22 | 2026-11-05 | 0 |
| FERT | 17 | 0 | 0 | 12 | 4 | 1 | 2026-03-20 | 2026-11-05 | 0 |
| FLG | 4 | 0 | 0 | 4 | 0 | 0 | 2026-08-28 | 2026-12-05 | 0 |
| GIBBS | 2 | 0 | 0 | 0 | 2 | 0 | 2026-11-19 | 2026-12-09 | 0 |
| HANS | 16 | 2 | 3 | 6 | 5 | 0 | 2026-03-04 | 2026-11-19 | 0 |
| HENRY | 69 | 21 | 14 | 29 | 3 | 2 | 2026-02-01 | 2026-12-08 | 38 |
| ISHM | 0 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| KREW | 3 | 3 | 0 | 0 | 0 | 0 | 2026-12-03 | 2026-12-03 | 0 |
| LABOR | 24 | 0 | 0 | 23 | 0 | 1 | 2026-02-18 | 2026-11-06 | 0 |
| LIQUID | 12 | 0 | 10 | 2 | 0 | 0 | 2026-02-26 | 2026-12-08 | 0 |
| MIDAS | 23 | 15 | 0 | 8 | 0 | 0 | 2026-07-11 | 2026-12-04 | 0 |
| OZK | 12 | 0 | 0 | 10 | 2 | 0 | 2026-02-23 | 2026-10-22 | 0 |
| QUBE | 6 | 6 | 0 | 0 | 0 | 0 | 2026-12-02 | 2026-12-10 | 0 |
| RED | 32 | 6 | 8 | 10 | 7 | 1 | 2026-04-02 | 2026-12-04 | 0 |
| REGINALD | 32 | 4 | 3 | 16 | 8 | 1 | 2026-02-23 | 2026-12-03 | 0 |
| VIOLET | 13 | 0 | 13 | 0 | 0 | 0 | 2026-09-02 | 2026-12-04 | 0 |
| VULCAN | 8 | 1 | 0 | 3 | 4 | 0 | 2026-07-17 | 2026-12-10 | 0 |
| WAL | 8 | 0 | 0 | 7 | 1 | 0 | 2026-02-23 | 2026-11-16 | 0 |
| WATT | 7 | 0 | 0 | 4 | 3 | 0 | 2026-08-04 | 2026-11-05 | 0 |
| ZHAO | 27 | 2 | 1 | 13 | 11 | 0 | 2026-03-03 | 2026-12-02 | 0 |
| **FLEET** | **404** | **64** | **52** | **198** | **78** | **12** | 2026-02-01 | 2026-12-10 | 44 |

## 2. Rows MADE on or after 2026-06-01, per desk (rows with an unknown made date excluded)

| Desk | Rows | P1 | P2 | D | E | O | Earliest made | Latest made | Made date UNKNOWN |
|---|---:|---:|---:|---:|---:|---:|---|---|---:|
| AEOLUS | 19 | 0 | 0 | 14 | 5 | 0 | 2026-06-28 | 2026-11-24 | 0 |
| BROCK | 9 | 0 | 0 | 4 | 5 | 0 | 2026-06-26 | 2026-11-06 | 0 |
| CORAL | 4 | 0 | 0 | 3 | 1 | 0 | 2026-11-06 | 2026-11-06 | 0 |
| CREED | 16 | 1 | 0 | 12 | 3 | 0 | 2026-07-04 | 2026-12-03 | 0 |
| CRUISE | 14 | 3 | 0 | 10 | 1 | 0 | 2026-07-02 | 2026-11-05 | 0 |
| CYPHER | 8 | 0 | 0 | 0 | 8 | 0 | 2026-10-22 | 2026-11-05 | 0 |
| FERT | 7 | 0 | 0 | 7 | 0 | 0 | 2026-09-05 | 2026-11-05 | 0 |
| FLG | 4 | 0 | 0 | 4 | 0 | 0 | 2026-08-28 | 2026-12-05 | 0 |
| GIBBS | 2 | 0 | 0 | 0 | 2 | 0 | 2026-11-19 | 2026-12-09 | 0 |
| HANS | 15 | 2 | 3 | 6 | 4 | 0 | 2026-07-16 | 2026-11-19 | 0 |
| HENRY | 23 | 5 | 2 | 14 | 2 | 0 | 2026-09-02 | 2026-12-08 | 0 |
| ISHM | 0 | 0 | 0 | 0 | 0 | 0 | — | — | 0 |
| KREW | 3 | 3 | 0 | 0 | 0 | 0 | 2026-12-03 | 2026-12-03 | 0 |
| LABOR | 10 | 0 | 0 | 10 | 0 | 0 | 2026-06-02 | 2026-11-06 | 0 |
| LIQUID | 9 | 0 | 7 | 2 | 0 | 0 | 2026-07-01 | 2026-12-08 | 0 |
| MIDAS | 23 | 15 | 0 | 8 | 0 | 0 | 2026-07-11 | 2026-12-04 | 0 |
| OZK | 8 | 0 | 0 | 6 | 2 | 0 | 2026-07-04 | 2026-10-22 | 0 |
| QUBE | 6 | 6 | 0 | 0 | 0 | 0 | 2026-12-02 | 2026-12-10 | 0 |
| RED | 13 | 1 | 3 | 4 | 4 | 1 | 2026-07-24 | 2026-12-04 | 0 |
| REGINALD | 13 | 2 | 3 | 8 | 0 | 0 | 2026-07-10 | 2026-12-03 | 0 |
| VIOLET | 13 | 0 | 13 | 0 | 0 | 0 | 2026-09-02 | 2026-12-04 | 0 |
| VULCAN | 8 | 1 | 0 | 3 | 4 | 0 | 2026-07-17 | 2026-12-10 | 0 |
| WAL | 5 | 0 | 0 | 4 | 1 | 0 | 2026-11-16 | 2026-11-16 | 0 |
| WATT | 7 | 0 | 0 | 4 | 3 | 0 | 2026-08-04 | 2026-11-05 | 0 |
| ZHAO | 17 | 1 | 0 | 7 | 9 | 0 | 2026-07-09 | 2026-12-02 | 0 |
| **FLEET** | **256** | **40** | **31** | **130** | **54** | **1** | 2026-06-02 | 2026-12-10 | 0 |

## 3. Fleet totals

- **All rows:** 404 rows: P1 64 (15.8%) · P2 52 (12.9%) · D 198 (49.0%) · E 78 (19.3%) · O 12 (3.0%)
- **Made on or after 2026-06-01:** 256 rows: P1 40 (15.6%) · P2 31 (12.1%) · D 130 (50.8%) · E 54 (21.1%) · O 1 (0.4%)
- Of the 12 O rows (all rows), 6 are BROCK REMOVED/DELETED placeholder rows with no forecast text (BRK-12, -13, -15, -17, -19, -20); excluding them, all rows = 398, P1 share 16.1%.
- 44 rows have no usable made date (HENRY 38 rows written `UNRECORDED-AS-MADE`, BROCK 6 placeholder rows `—`); they count in table 1 but in neither table 2 nor table 4. Of these, P1 = 12.

## 4. P1 rows by made-month (fleet)

| Month | P1 rows made | all rows made | P1 share |
|---|---:|---:|---:|
| 2026-01 | 0 | 0 | — |
| 2026-02 | 6 | 47 | 13% |
| 2026-03 | 1 | 27 | 4% |
| 2026-04 | 5 | 24 | 21% |
| 2026-05 | 0 | 6 | 0% |
| 2026-06 | 0 | 7 | 0% |
| 2026-07 | 9 | 44 | 20% |
| 2026-08 | 2 | 23 | 9% |
| 2026-09 | 3 | 27 | 11% |
| 2026-10 | 7 | 40 | 18% |
| 2026-11 | 9 | 93 | 10% |
| 2026-12 | 10 | 22 | 45% |
| UNKNOWN | 12 | 44 | — |

P1 rows by desk and month (made-month):

- CREED: 2026-07 1
- CRUISE: 2026-07 1, 2026-08 1, 2026-10 1
- HANS: 2026-07 1, 2026-11 1
- HENRY: 2026-02 4, 2026-09 1, 2026-11 4, UNKNOWN 12
- KREW: 2026-12 3
- MIDAS: 2026-07 5, 2026-08 1, 2026-09 2, 2026-10 6, 2026-11 1
- QUBE: 2026-12 6
- RED: 2026-04 5, 2026-11 1
- REGINALD: 2026-02 2, 2026-11 1, 2026-12 1
- VULCAN: 2026-11 1
- ZHAO: 2026-03 1, 2026-07 1

## 5. Rows whose subject is US regional banks as a group or their price (KRE, KBE, KBWB, "regional banks", or the stock price of WAL, FLG, OZK)

19 rows. Scope rule applied: (a) a regional-bank ETF/index, a basket of regional-bank securities, or the stock price of WAL/FLG/OZK (11 rows, marked PRICE); (b) a named or described SET of two or more US regional banks, resolving on any class (8 rows, marked SET). No row mentions KBE or KBWB. Single-bank fundamental rows are NOT in this list; see 5b.

| Desk | ID | Made | Class | Status | Scope | Forecast text (≤200 chars) |
|---|---|---|---|---|---|---|
| BROCK | BRK-31 | 2026-07-27 | E | OPEN | SET | At least 1 of the 11 mapped Q2-2026 banks (JPM/WFC/C/MTB/CFG/WAL/OZK/EGBN/BKU/AMTB/SSB) discloses a PC/NDFI-ATTRIBUTABLE reserve BUILD, or names a private-credit counterparty in a criticized/classifie |
| HENRY | HEN-24 | UNKNOWN (UNRECORDED-AS-MADE) | P1 | RESOLVED-DEFER | PRICE | OZK Q1 Apr 21: provision spike OR Memo Item 3 reclassification rate accelerates — stock gaps down >5% on release |
| HENRY | HEN-25 | UNKNOWN (UNRECORDED-AS-MADE) | P1 | CONFIRMED-DIRECTIONAL | PRICE | WAL Q1 Apr 21: fund-finance-as-C&I exposure surfaces; NPA/provision trajectory or guidance cut — stock gaps down >5% |
| HENRY | HEN-29 | UNKNOWN (UNRECORDED-AS-MADE) | P1 | PARTIAL-DISCONFIRM-REPLACED | PRICE | STEELMAN: OZK/WAL beat (provisions in-line, no RESG write-downs, NIM held, guide benign) triggers 10%+ short-squeeze on Apr 22; KRE bids +5%+ same session; HY OAS tightens through 280 |
| KREW | KRW-01 | 2026-12-03 | P1 | HIT | PRICE | KRE closes AT OR BELOW $65.00 (inclusive) on at least one regular-session close from 2026-12-04 through 2026-12-31 |
| KREW | KRW-02 | 2026-12-03 | P1 | OPEN | PRICE | KRE closes AT OR BELOW $60.00 (inclusive) on at least one regular-session close from 2026-12-04 through 2026-12-31 |
| KREW | KRW-03 | 2026-12-03 | P1 | OPEN | PRICE | KRE closes AT OR ABOVE $68.32 (inclusive) on at least one regular-session close from 2026-12-04 through 2026-12-31 |
| RED | RED-01 | 2026-04-02 | P1 | RESOLVED | PRICE | June puts (HYG, IWM, SOFI, KRE May) expire before thesis plays out — thesis says Q3-Q4 |
| RED | RED-07 | 2026-04-02 | D | RESOLVED | SET | At least 1 of OZK/WAL beats earnings expectations in April |
| RED | RED-11 | 2026-04-18 | D | RESOLVED | SET | WAL OR OZK beats Q1 + guides up Apr 21 |
| RED | RED-15 | 2026-04-18 | D | RESOLVED | SET | At least 3/8 Q1 bank cohort miss headline by Apr 29 |
| REGINALD | REG-06 | 2026-02-23 | E | OPEN | SET | At least one Tier 1 bank (EGBN, WAL) capital raise |
| REGINALD | REG-08 | 2026-02-23 | P1 | CONFIRMED | PRICE | KRE breaks below $65 |
| REGINALD | REG-09 | 2026-02-23 | D | RESOLVED | SET | At least one Tier 2 bank (VLY, CFG, ZION) misses Q1 earnings |
| REGINALD | REG-14 | 2026-02-23 | P1 | EXPIRED-UNGRADEABLE | PRICE | Multi-channel bank (WAL, VLY, ZION) underperforms pure-play |
| REGINALD | REG-17 | 2026-02-23 | E | RETIRED-PREDICATE-DISSOLVED | SET | At least one bank with >20% Memo3/C&I ratio has capital event |
| REGINALD | REG-29 | 2026-10-22 | D | OPEN | SET | Cohort Q4 recognition: at least 4 of SSB, VLY, HBAN, EGBN, BKU, ZION report Q4-2026 annualized net charge-offs ABOVE their Q3-2026 rate (Q3 as printed: SSB 0.09%, VLY 0.28%, HBAN 0.31%, EGBN 0.25%, BK |
| REGINALD | REG-33 | 2026-11-05 | P1 | OPEN | PRICE | Western Alliance (WAL) posts three consecutive settled closes at or above $81.90 at any point from 2026-11-06 through 2026-12-29 |
| REGINALD | REG-38 | 2026-12-03 | P1 | OPEN | PRICE | The 10-name bank preferred basket (ZIONP, WAL-PA, OZKAP, VLYPO, VLYPP, CFG-PE, HBANL, HBANM, KEY-PI, TFC-PR; the T2 basket of report 2026-11-29 §4) falls 2.00% or more over 3 sessions in any of the si |

Class mix of the 19: P1 11, P2 0, D 5, E 3, O 0. Of the PRICE rows: P1 11, P2 0, D 0, E 0, O 0.

Excluded on purpose and why: ZHA-05 ("Regional bank NPL >12% (any province)") is about Chinese regional banks; GIB-01/02 and BRK-31's JPM/WFC/C legs concern large banks (BRK-31 is kept because 8 of its 11 names are regional banks); PRED-CREED-003 is the FDIC large-bank (>$250B) segment; REG-18 (a hidden-CRE bank failure pattern) names no bank set; HEN-59 mentions KRE only in a reaction note, its forecast is payrolls.

### 5b. Single-bank fundamental rows on WAL, FLG or OZK (not price; listed for completeness, not counted in item 5)

27 rows: FLG desk 4 (FLG-01..04), OZK desk 12 (OZK-01..12), WAL desk 8 (WAL-01..07 plus a copy of REG-15), REGINALD REG-15, REG-20, REG-26. Classes: P1 0, P2 0, D 23, E 4, O 0. None resolves on a stock price. Seven further REGINALD rows are single-bank fundamentals on other regional banks (SSB REG-07, REG-27; EGBN REG-28; VLY REG-30, REG-35; PFBC REG-31; BKU REG-32), all D.

## 6. How I did it and what I could not classify

**Method.** A Python parser (`parse.py`, in this scratch directory, not the repo) split each file on newlines, dropped lines starting `#`, took the first remaining line as the header and the rest as data rows, and extracted ID, made date, status, the forecast text and (where the schema has one) the resolution-criteria column. I then read every row's forecast text (and criteria text, up to ~420 + 220 characters per row) and assigned the class by hand, row by row, into `CLASSIFICATION.tsv`; no keyword sorter assigned any class. For rows whose short text was vague (HENRY early rows, FERT-01..10, LABOR-05/07/09/10/11, LIQ-02, RED-01/07/11/15, GIBBS, VIOLET) I read the outcome/notes columns of the raw file as well. A keyword grep (KRE|KBE|KBWB|regional bank|WAL|FLG|OZK|Flagstar|Western Alliance) over the full raw rows was used only to make sure item 5 missed nothing; every hit was read.

**Column used for made date:** Date (AEOLUS, CORAL, CRUISE, CYPHER, FERT, FLG, GIBBS, ISHM, KREW, QUBE), Made_Date (BROCK), Date_Made (CREED, HANS, LABOR, LIQUID, OZK, RED, REGINALD, WAL, ZHAO, VIOLET), made (MIDAS, VULCAN, WATT), Date_Made (HENRY; ISO timestamps truncated to the date). **Status** is the Status/status column as written.

| File | Data rows parsed | `wc -l` − header − `#` lines | Match | Column-count mismatches |
|---|---:|---:|---|---:|
| AGENTS/AEOLUS/workbook/PREDICTIONS.tsv | 19 | 20 − 1 − 0 = 19 | yes | 0 |
| AGENTS/BROCK/workbook/PREDICTIONS.tsv | 28 | 29 − 1 − 0 = 28 | yes | 0 |
| AGENTS/CORAL/workbook/PREDICTIONS.tsv | 4 | 5 − 1 − 0 = 4 | yes | 0 |
| AGENTS/CREED/workbook/PREDICTIONS.tsv | 16 | 22 − 1 − 5 = 16 | yes | 0 |
| AGENTS/CRUISE/workbook/PREDICTIONS.tsv | 14 | 15 − 1 − 0 = 14 | yes | 0 |
| AGENTS/CYPHER/workbook/PREDICTIONS.tsv | 8 | 12 − 1 − 3 = 8 | yes | 0 |
| AGENTS/FERT/workbook/PREDICTIONS.tsv | 17 | 20 − 1 − 2 = 17 | yes | 0 |
| AGENTS/FLG/workbook/PREDICTIONS.tsv | 4 | 12 − 1 − 7 = 4 | yes | 0 |
| AGENTS/GIBBS/workbook/PREDICTIONS.tsv | 2 | 6 − 1 − 3 = 2 | yes | 0 |
| AGENTS/HANS/workbook/PREDICTIONS.tsv | 16 | 17 − 1 − 0 = 16 | yes | 0 |
| AGENTS/HENRY/workbook/PREDICTIONS.tsv | 69 | 70 − 1 − 0 = 69 | yes | 0 |
| AGENTS/ISHM/workbook/PREDICTIONS.tsv | 0 | 4 − 1 − 3 = 0 | yes | 0 |
| AGENTS/KREW/workbook/PREDICTIONS.tsv | 3 | 7 − 1 − 3 = 3 | yes | 0 |
| AGENTS/LABOR/workbook/PREDICTIONS.tsv | 24 | 25 − 1 − 0 = 24 | yes | 0 |
| AGENTS/LIQUID/workbook/PREDICTIONS.tsv | 12 | 13 − 1 − 0 = 12 | yes | 0 |
| AGENTS/MIDAS/workbook/PREDICTIONS.tsv | 23 | 24 − 1 − 0 = 23 | yes | 0 |
| AGENTS/OZK/workbook/PREDICTIONS.tsv | 12 | 30 − 1 − 17 = 12 | yes | 0 |
| AGENTS/QUBE/workbook/PREDICTIONS.tsv | 6 | 10 − 1 − 3 = 6 | yes | 0 |
| AGENTS/RED/workbook/PREDICTIONS.tsv | 32 | 34 − 1 − 1 = 32 | yes | 0 |
| AGENTS/REGINALD/workbook/PREDICTIONS.tsv | 32 | 42 − 1 − 9 = 32 | yes | 0 |
| AGENTS/VIOLET/workbook/PREDICTIONS.tsv | 13 | 14 − 1 − 0 = 13 | yes | 0 |
| AGENTS/VULCAN/workbook/PREDICTIONS.tsv | 8 | 9 − 1 − 0 = 8 | yes | 0 |
| AGENTS/WAL/workbook/PREDICTIONS.tsv | 8 | 14 − 1 − 5 = 8 | yes | 0 |
| AGENTS/WATT/workbook/PREDICTIONS.tsv | 7 | 8 − 1 − 0 = 7 | yes | 0 |
| AGENTS/ZHAO/workbook/PREDICTIONS.tsv | 27 | 28 − 1 − 0 = 27 | yes | 0 |

All 25 files parsed; every file ends with a newline, has no blank lines, and every data row has exactly as many tab fields as its header. No rows skipped. **Total 404.**

**Low-confidence classifications: 88 of 404** (marked L in `CLASSIFICATION.tsv` with the reason). By class: P1 25, P2 11, D 26, E 22, O 4. The main judgement calls, applied consistently:
- **Commodity prices**: exchange-traded futures (Brent, TTF, gold GC=F, copper HG=F, crack spread) = P1; survey or assessed physical prices published in a report (DTN retail fertilizer, World Bank Pink Sheet, urea NOLA, India tender offers, PJM capacity auction and LMP) = D. Moving these (plus HEN-23 retail gasoline) would shift 11 rows from D to P1.
- **FX levels** (USD/JPY HEN-26, USD/CNY ZHA-01, won ZHA-12) = P1, flagged; they could be read as P2.
- **Bank or company disclosure that something happened** (a reserve booked, a charge-off on a named credit, a going-concern statement) = E; a **disclosed number** crossing a threshold = D.
- **Counts of events** (8-K Item 1.05 filings CYP-01, KEV additions CYP-08, China bank consolidations ZHA-06) = E, low confidence (arguably D).
- **Mixed rows** were classed by the leg that decides HIT/MISS and are marked "mixed" in the notes; the conditional "if X then market moves" rows (HEN-32/33, MIDAS-04/05) were classed by the market move.
- **VIOLET** rows carry only a resolution summary (`navigation_summary`), not the original claim; classed from the instrument named in the summary (all VIX-family, P2).

**O rows (12):** BROCK BRK-12 (REMOVED placeholder row, no forecast text); BROCK BRK-13 (REMOVED placeholder row, no forecast text); BROCK BRK-15 (DELETED/SUPERSEDED placeholder row, no forecast text); BROCK BRK-17 (REMOVED placeholder row, no forecast text); BROCK BRK-19 (REMOVED placeholder row, no forecast text); BROCK BRK-20 (REMOVED placeholder row, no forecast text); FERT FERT-02 (VOID, no instrument named (inventory drawdown); unclassifiable as written); HENRY HEN-15 ('window dressing masks positioning'; no resolvable criterion); HENRY HEN-43 (meta 'withdrawal test' on an 8-row gate table); LABOR LAB-11 ('AI narrative shield breaks'; no instrument; VOID); RED RED-25 (internal statistical test result (meta)); REGINALD REG-13 (internal framework meta ('convergence channels fire')).

**Other limits.** (1) I read the forecast and criteria columns whole up to ~640 characters per row, and the notes/outcome columns only where the forecast text was ambiguous; very long cells (some >2,000 characters) were not read to the end. (2) REG-15 appears in two ledgers (REGINALD, marked TRANSFERRED-TO-WAL, and WAL, RESOLVED-FAILED) and is counted in both. (3) HENRY's 38 rows with `UNRECORDED-AS-MADE` (HEN-04 … HEN-43 range) are mostly P1/P2 calls; their text dates them from about March (HEN-07) to late July (HEN-42/43), so leaving them out understates both the spring P1 counts in table 4 and, for HEN-32..43 (June-July content), table 2. (4) The "~550 rows" in the brief does not match the files: 404 data rows at HEAD.
