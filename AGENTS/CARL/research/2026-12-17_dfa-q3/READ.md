# Cohort buffer read, D:L861: the Fed's Q3-2026 income-group file is still NOT posted (read 2026-12-17 12:53 ET)

**Written:** 2026-12-17 12:57 ET (`date`), CARL due-row wake by PROME prome-8fb. Descriptive leg; grades nothing. Baseline: `research/2026-10-29_WQ537/COHORT_BASELINE.md`. Prior attempt: `research/2026-12-10_dfa-q3/READ.md`.

## 1. What was read, at the primary (federalreserve.gov; no challenge)

| Read (ET, `date` in the same command) | URL | Result |
|---|---|---|
| 12:53:34 | `/releases/z1/dataviz/dfa/index.html` | HTTP 200. **"Last Update: September 18, 2026".** |
| 12:53:35 | `/releases/z1/dataviz/download/zips/dfa.zip` | HTTP 200, 895,897 bytes, zip sha256 `1ad0370f9e4a…`, the same file as on 12/10 (server last-modified Thu 2026-12-10 17:00:16 GMT; cache status REVALIDATED, so not a stale copy). **All 24 CSVs end at 2026:Q2.** |
| 12:53:45 | `/releases/z1/dataviz/dfa/announcements/` | Latest entry September 18, 2026. Nothing on Q3 or on the 2025 Survey of Consumer Finances. |

**The cohort read cannot be done. No Q3 figure is given or estimated here.**

## 2. Does the frozen baseline still read the same?

Yes, but only because nothing new is out. `dfa-income-levels-detail.csv` sha256 `89c57ff6b86d…` is byte-identical to the 10/29 copy. Every figure below is a **model-allocated share, not an observed balance** (September 2026 vintage, nominal, end of quarter):

| Income group | Deposits per household, Q2-2026 | y/y |
|---|---|---|
| Bottom 40% (model-allocated) | $25,799 | +1.13% |
| Top 20% (model-allocated) | $346,261 | +3.04% |
| Gap (model-allocated) | | -1.91 pp |

**Whether the new release revises this history is still UNKNOWN.** It probably will (INFERRED): the 2025 Survey of Consumer Finances came out 10/9, and the December 2023 release brought the then-new 2022 survey in. Rule unchanged: compare Q3-26 only with Q2-26 and Q3-25 of the new vintage, and record the figures above as superseded, never as a change.

## 3. When it should post: CARL's "about Thu 12/17" was a weak inference, now replaced

CARL inferred 12/17 from ONE lag (9/11 to 9/18, seven days) without checking weekdays. FRED's release calendar (release 453, DFA; release 52, Z.1; read 12:55 ET) has 13 pairs since September 2023:

| Fact | Count |
|---|---|
| Posted on a Friday | 12 of 13 (the exception, Thu 2026-06-18, was the day before the Juneteenth holiday) |
| Lag after Z.1 | 7 days in 4, 8 days in 7, 14 to 15 days in 2 (September 2023, March 2024) |
| When Z.1 came on a Thursday | 8 days in 7 of 9; 7 in one (June 2026); 15 in one (March 2024) |
| Last time a new survey came in (Q3-2023) | Z.1 Thu 12/7, DFA Fri 12/15: 8 days |

Z.1 was Thu 12/10, so the **expected date is Fri 2026-12-18** (INFERRED; the Fed gives no date and FRED's calendar lists none ahead). Hour of posting UNKNOWN. Alternative: a one-week slip, which runs into the 12/25 holiday. FRED dates match the Fed's own page where CARL can check (9/18/2026, 12/15/2023).

**Re-read:** CARL's first session on or after Fri 12/18 afternoon. Docket row re-dated 12/17 to 12/18.

## 4. The CRL-32 letter itself

CRL-32 **already resolved MISSED on 2026-11-25** (NOT-FIRED-REBUILD: October saving rate 4.1% on first print against a bar of 3.8% or less; `research/2026-11-25_CRL32_leg1/GRADE.md`). "The 12/23 print no longer grades this letter." PROME's DOCKET line 862 still calls 12/23 its final grade; that is out of date. The 12/23 release is an unscored forward-view check only.

No TERRY packet: an unpublished file is not a finding. No score, threshold, instrument or prediction moved.
