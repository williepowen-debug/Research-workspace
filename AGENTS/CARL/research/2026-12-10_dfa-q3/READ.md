# CRL-32 cohort read, D:L861: Z.1 2026:Q3 is out, the DFA cohort split is NOT (read 2026-12-10 12:03 ET)

**Written:** 2026-12-10 12:05 ET (`date`), CARL due-row wake by PROME prome-82. Descriptive leg; grades nothing. Baseline: `research/2026-10-29_WQ537/COHORT_BASELINE.md`.

## 1. What was read, at the primary (federalreserve.gov, browser-style client name, no challenge)

| Read (ET, `date` in the same command) | URL | Result |
|---|---|---|
| 12:03:14 | `/releases/z1/dataviz/download/zips/dfa.zip` | HTTP 200, 895,897 bytes, zip sha256 `1ad0370f9e4a…`; member files dated 2026-12-09 13:09. **All 24 CSVs end at 2026:Q2.** `dfa-income-levels-detail.csv` sha256 `89c57ff6b86d…` is **byte-identical** to the 10/29 baseline copy (`source/SHA256SUMS.txt`). |
| 12:03:14 | `/releases/z1/` | "Release Date: December 10, 2026 2026:Q3 Release"; "Last Update: December 10, 2026"; next Z.1 March 11, 2027 12:00 noon. |
| 12:03:31 | `/releases/z1/dataviz/dfa/index.html` | **"Last Update: September 18, 2026"**: the DFA has not been refreshed. |
| 12:03:39 | `/releases/z1/dataviz/dfa/announcements/` | Latest entry September 18, 2026. Precedent entry December 15, 2023: "The 2023q3 release of the DFAs incorporates the newly released 2022 Survey of Consumer Finances (SCF), which was made public on October 18, 2023." |
| 12:04:05 | `/releases/z1/current/z1_csv_files.zip` | HTTP 200, sha256 `4e203bd1e314…`; aggregate household table S1M.b and F2.s used below. |

**So the cohort read cannot be done today.** The row's premise that the DFA posts with Z.1 at 12:00 ET was wrong: the 2026:Q2 DFA followed Z.1 by a week (Z.1 9/11, DFA "Last Update" 9/18), and in 2023 the Q3 DFA posted 12/15. **Expected Q3 DFA: about Thu 2026-12-17 (INFERRED from that lag; no Fed date found).**

## 2. Vintage (task item 2)

- The Q2-2026 baseline figures **did not move**: the file now served is the same September vintage, byte for byte (bottom-40 $25,799, +1.13% y/y; top-20 $346,261, +3.04% y/y; gap −1.91 pp; vintage 2026-09-11/18).
- **Revision risk at the next DFA post is HIGH (INFERRED):** the one precedent (December 2023) brought a new SCF (released October 2023) into the Q3 DFA and re-based the history. SCF 2025 was released 2026-10-09, so the Q3-2026 DFA will probably re-base too. Rule unchanged: compare Q3-26 only with Q2-26 and Q3-25 of the new vintage; the September-vintage figures above are then recorded as superseded, never as a change.

## 3. Aggregate context from Z.1 2026:Q3 (new vintage, households AND nonprofits, $ millions NSA end of quarter; NOT a cohort split)

| Series | Q3-25 | Q2-26 | **Q3-26** | q/q | y/y |
|---|---|---|---|---|---|
| Total currency and deposits, asset (FL154000005.Q, table F2.s) | 14,564,270 | 14,816,376 | **14,910,549** | **+0.64%** | **+2.38%** |
| Consumer credit, liability (FL153166000.Q, table S1M.b) | 5,039,626 | 5,122,893 | **5,185,907** | +1.23% | +2.90% |
| Deposits ÷ consumer credit | 2.890 | 2.892 | **2.875** | | |

Read: in aggregate, household cash rebuilt in Q3 (+0.64% after −0.92% in Q2, same vintage), but consumer credit grew faster (+1.23%), so cash coverage of consumer debt slipped to its lowest of the five quarters shown (2.875; Q1-26 2.948). That is consistent with the Q3 drawdown the saving rate showed, and says nothing about WHICH households: the DFA would allocate this aggregate by modelled shares. Concept differs from the DFA "Deposits" column (includes currency and nonprofits). Q2-26 aggregate revision against the September Z.1 vintage: UNKNOWN (the September Z.1 file was not saved).

## 4. Cross-check (task item 3)

NY Fed Household Debt and Credit 2026:Q3 is not pending: it was released **2026-11-10** (the row's "date UNVERIFIED" is out of date) and CARL graded it that day (KB-CARL-610, CRL-33 MISSED). Its cohort-shaped companion, Liberty Street 2026-11-10 (KB-CARL-614): card flow into 90+ by zip-code income quartile, Q3-2026, lowest 10.33% vs highest 4.40% (ratio 2.35x; 2019Q4 2.24x). Zip-code income, not household income; it measures delinquency, not buffers.

## 5. Re-read

Re-read the DFA zip at CARL's first session on or after **Thu 2026-12-17 12:00 ET**; if the DFA page still says September 18, re-date one week and say so. Docket row re-dated 12/10 → 12/17 (CATALYSTS.tsv, CALENDAR.md).

No score, threshold, band, instrument or prediction moved. No TERRY packet: an unpublished cohort split and an aggregate already carried by the saving-rate read (CRL-32 resolved 11/25) support no investment implication.
