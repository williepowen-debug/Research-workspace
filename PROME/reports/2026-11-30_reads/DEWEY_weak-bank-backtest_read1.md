# Independent read 1: DEWEY weak-bank sets backtest 2006-2026

**Reader:** independent reader spawned by PROME, read-only against the repository. Started 2026-11-30 ~22:47 ET, ledger written 22:51 ET (`date`).
**Under review:** `AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md` at commit `9163257352`; pre-registration `82582dc0bc`, addendum `a4baaf6488`.
**Method:** I wrote my own loader and set logic in `/tmp/dewey_read/` from the PREREG § A text. I did not import `pool.py` or `backtest.py`. Failure matching, the outcome windows, the exit labels, the concentration screen and every recount below are my own code, run against DEWEY's saved raw pulls (83 quarters, 2006-03-31 to 2026-09-30), the failed-bank CSV and `institutions-inactive.json.gz`.

## Verdict: DEFECT FOUND (1 blocking, 6 minor)

Every headline count reproduces exactly from independent code. The one blocking defect is in the wording of the key-finding sentence: the post-hoc lead-time figure is stated as "at least four quarters ahead" and carries no POST-HOC label. It counts quarter-ends, not quarters, so the true lead is 9 to 12 months, not 12. Read as written, the figure is 463 of 552, not 498. The conclusion ("a good watch list, a poor warning tool") holds once that sentence is corrected.

## Recomputed figures beside the author's (VERIFIED: my own code, author's saved inputs)

| Figure | Author | Mine | Status |
|---|---|---|---|
| Union, all years, 4 q: flagged / failed / did not fail | 23,233 / 2,045 / 91.2% | 23,233 / 2,045 / 91.2% | match |
| Union, all years, 8 q | 22,964 / 3,424 / 85.1% | 22,964 / 3,424 / 85.1% | match |
| 2008-2012, 4 q: flagged / failed / base / lift | 14,109 / 1,793 / 1.205% / 10.5 | 14,109 / 1,793 / 1.205% / 10.5 | match |
| 2013-2026, 4 q: flagged / failed / base / lift | 5,573 / 215 / 0.093% / 41.3 | 5,573 / 215 / 0.093% / 41.3 | match |
| Outcome split, all years, 4 q (survived / merged / voluntary / other) | 19,892 / 1,131 / 150 / 15 | 19,892 / 1,131 / 150 / 15 | match |
| Per-set flagged and did-not-fail, 4 q (1a, 1b, 1c, 1d, 2, 3, 4) | as in the report table | identical counts; 1c is 45.8% (report says 45.9%) | match except one rounding |
| ERA sensitivity, union 4 q | 22,783 / 91.0% / 20.6 | read from `era-summary.tsv` only | not recomputed |
| Union at last report | 540 / 555 | 540 / 555 | match |
| Ever in the union before closing | 542 | 542 | match |
| Failures of $1B or more at last report, union held | 69 / 72, misses = the 3 deposit runs | 69 / 72, misses certs 59017, 57053, 24735 | match |
| Union at 9/30/2026 | 43 (1.02%) | 43 of 4,205 (1.02%) | match |
| Concentration screen at 50%, G1+G2, 4 q | 412 flagged, 1 failed | 412 flagged, 1 failed | match |
| Concentration mass flag at 6/30/2025 | 364 | 364 | match |
| **Headline robustness:** merged, voluntary and other exits treated as UNKNOWN (dropped) | — | did not fail 90.7% (4 q) / 83.5% (8 q); lift 20.7; 2008-12 lift 10.8; 2013-26 lift 43.3 | headline survives |
| **Bound:** every merged flagged bank-quarter counted as a failure | — | did not fail 86.3% (4 q) / 76.5% (8 q) | "mostly false alarms" survives |
| Lead time: union in quarter-ends 4 to 8 before closing (POST-HOC) | 498 / 552 | 498 / 552 | match on the author's definition |
| Lead time: union at a quarter-end ≥ 365 days before closing (inside the last 8) | — | **463 / 552** | what "at least four quarters ahead" means |
| Lead time: ≥ 410 days before closing (one year plus about 45 days to publication) | — | **451 / 552** | — |
| Distinct banks 2008-12: did not fail (author: 8 q of the first flag in the era) | 88.8% (303 failed of 2,711) | 88.8% | match |
| Distinct banks 2008-12: failed within 8 q of ANY flag in the era | — | 500 of 2,711 failed → **81.6%** did not | alternative |
| Distinct banks 2008-12: failed at any time after the first flag | — | 528 of 2,711 → **80.5%** did not | alternative |
| Distinct banks 2013-26 (same three measures) | 95.1% | 95.1% / 93.4% / 93.5% | — |

## Pre-registration and code (VERIFIED unless marked)
- The PREREG was committed at 22:30:42 ET (`82582dc0bc`), with nothing else in that commit. The addendum and the pull scripts followed at 22:41:03 (`a4baaf6488`). `backtest.py` and the outputs followed at 22:46:01 (`9163257352`). `git diff a4baaf6488 9163257352 -- PREREG` is empty, so no definition changed after the addendum. VERIFIED.
- `pool.py` sha256 is `875cafe2…e2883e`, equal to the PREREG value, and `backtest.py` asserts it before running. VERIFIED.
- `backtest.py` was not committed before the results. Its mtime is 22:34, the output mtimes are 22:42, and the raw pulls ran until 22:40. A complete run before the 22:41 addendum is therefore implausible. INFERRED; it cannot be proven from git.
- Outcome code against PREREG § D: the window is (q-end, q+H quarter-end]; a quarter is counted only if q+H ≤ 2026-09-30; the classes run FAILED → SURVIVED → exit code; lift is pooled. All match. I found no right-censoring defect. The failure CSV was read on 11/30/2026, which covers every window. VERIFIED.
- Matching is by FDIC certificate. All 555 failures closing after 3/31/2006 have at least one report in the data under the cert on the failed-bank list, so no failure is lost through a cert change. VERIFIED.
- Concentration screen code against PREREG § E (dynamic band membership, contribution needs the bank present at q−1, share only when the band change is > 0): matches. VERIFIED.

## Findings

### B1 — BLOCKING: the key-finding lead-time figure is overstated as worded and lacks its POST-HOC label
- **Claim:** "498 of 552 at least four quarters ahead" (key finding). The same wording appears in "only 9 of 552 four or more quarters ahead" (set 1d).
- **Artifact:** `AGENTS/DEWEY/output/2026-12-01_weak-bank-sets-backtest.md` line 7 and line 50. The method is `posthoc_lead.py`, window `qs[-8:-3]`, which means quarter-ends 4 to 8 before closing.
- **Check:** `/tmp/dewey_read/check2.py` measures the days from the 4th quarter-end before closing to the closing date for all 552 failures, and recounts the union using calendar thresholds.
- **Observed:** the 4th quarter-end before closing falls 274 to 365 days before closing (median 310). On the author's definition the count is 498. With a flag at least 365 days before closing it is **463 / 552 (83.9%)**. With 365 days plus about 45 days of publication lag it is **451 / 552 (81.7%)**. Line 7 carries no POST-HOC label, although PREREG line 5 requires one for anything decided after seeing results. The table headers at lines 39 and 55 do carry the label; lines 7 and 50 do not. VERIFIED.
- **Proposed change:** line 7 should read "498 of 552 were in the union at one of the 4th to 8th quarter-ends before closing (POST-HOC; about 9 to 12 months ahead; 463 were at least a full year ahead)". Make the same correction at line 50. The conclusion stands either way.

### M1 — MINOR: the 540 of 555 "at last report" figure is close to automatic, and the key finding does not say so
- **Claim:** 540 of 555 at their last report, offered in the key finding as evidence for a "good watch list".
- **Artifact:** report line 7. Partial disclosure appears only at line 50 ("already on the regulator's closing path") and line 121.
- **Check:** `/tmp/dewey_read/check2.py`, run on each failure's last report.
- **Observed:** 511 of the 540 were already below "adequately capitalized" or at the ≤ 2% tier-1 proxy (sets 1b, 1c or 1d) at that report, which is the zone where prompt corrective action applies. Publication lag is not the explanation: using the last report at least 60 days before closing, the union still holds 534 of 555. So the number is robust but close to automatic. The non-trivial evidence for "watch list" is the lead-time figure (B1). VERIFIED.
- **Proposed change:** add to line 7: "511 of these were already below adequately capitalized at that report, so this mostly confirms the regulator's own view; the useful evidence is the lead-time figure."

### M2 — MINOR: the distinct-bank correction is anchored on the first flag, which overstates bank-level false alarms
- **Claim:** "88.8% did not [fail]", and "The distinct-bank figures … say the same thing" / "corrects for that".
- **Artifact:** report lines 25, 116 and 123. Output `out/distinct-banks.tsv`.
- **Check:** `/tmp/dewey_read/check3.py`.
- **Observed:** the measure follows PREREG § D exactly (8 quarters from the FIRST flag in the era). Of the 2,711 banks flagged in 2008-12, though, 500 failed within 8 quarters of SOME flag and 528 failed at some point after their first flag. That puts bank-level "did not fail" at 81.6% or 80.5%, not 88.8%. The anchor counts as did-not-fail any bank first flagged in 2008 that failed in 2010-11. The direction still holds: most flagged banks did not fail. VERIFIED.
- **Proposed change:** keep 88.8% as the pre-registered figure and add the any-flag figure (81.6%) beside it, labelled POST-HOC. Do not say the distinct-bank figure "corrects for" the bank-quarter weighting. 71.8% of union bank-quarters come from banks flagged 8 or more quarters (my count), which is why that weighting matters.

### M3 — MINOR: the concentration screen's 99.8% comes mostly from one quarter, and its 8 q column uses a different sample
- **Claim:** "412 | 1 | 99.8% | 97.9%".
- **Artifact:** report line 103; `out/era-summary.tsv` rows conc50_G1G2 (412 at 4 q, 48 at 8 q).
- **Check:** `/tmp/dewey_read/check3.py` recounted both, plus the components of the 6/30/2025 band change.
- **Observed:** 364 of the 412 flagged bank-quarters (88%) come from 6/30/2025. That quarter the $1-10B band's net change in noncurrent loans was +$0.6M across 890 banks; the same-bank changes summed to +$2.5M, offset by −$1.8M from banks entering and leaving the band. The 8 q figure (97.9%) rests on 48 flags, because 6/30/2025 is censored at 8 q. Excluding that quarter, the 4 q record is 48 flags and 1 failure. The finding "no demonstrated value" holds. The headline percentage is one quarter's artifact. VERIFIED.
- **Proposed change:** add "(364 of the 412 from 6/30/2025; 8 q column on 48 flags)" to the table.

### M4 — MINOR: "outside the wave" refers to 2013-2026 only
- **Claim:** "outside the wave it is about 40 times as likely … 96 of every 100 flags do not fail".
- **Artifact:** report line 7.
- **Check:** compared against my own era recount.
- **Observed:** 2006-07 is also outside the wave, with lift 13.4 and 99.0% did not fail. The figure 41.3 applies to 2013-2026 only. VERIFIED.
- **Proposed change:** "after the wave (2013-2026)".

### M5 — MINOR: one percentage rounded twice
- **Claim:** 1c "45.9%".
- **Artifact:** report line 43; the TSV holds 45.85.
- **Check:** my count is 1,005 of 2,192 did not fail.
- **Observed:** 45.85% rounds to 45.8%; 45.9% comes from rounding twice. VERIFIED.
- **Proposed change:** 45.8%.

### M6 — MINOR: successor-cert failures are not traced
- **Claim:** merged = did not fail.
- **Artifact:** report lines 23 and 122; the `backtest.py` `outcome()` function.
- **Check:** `/tmp/dewey_read/check1.py`, with exits treated as unknown and with merged counted as failed.
- **Observed:** the exit file carries no successor cert, so a weak bank merged into an acquirer that later failed counts as "merged". The size of this effect is UNKNOWN, but the bounds hold the headline: 90.7% (exits unknown) and 86.3% (all merged counted as failed) of 4 q flags did not fail. The report does not show either bound. INFERRED for the effect, VERIFIED for the bounds.
- **Proposed change:** add the two bounds in one line under the headline table.

## Outside-reader notes (no finding)
- The report keeps "flagged bank-quarters" and "banks" apart in the tables and in line 116. The key-finding phrase "nine of every ten banks it flags in a given quarter" is acceptable. VERIFIED.
- Line 122's 85.6% survived-only rate equals 19,892 / 23,233. VERIFIED.

## Not checked
- The 2006-2018 pulls against the FDIC API (no re-fetch). Payload hashes against the metas were not re-verified by me.
- The per-period recall table (lines 57-61), the yearly table (lines 75-94) and the 15 named misses, beyond the totals 540, 542 and the $1B count.
- The ERA sensitivity (taken from the author's TSV, not recomputed); the G0 and G3 extension bands; the "possibly not public" 60-day counts per set; the Corus spot check.
- Exit-code labels against the FDIC history API (the code descriptions were taken as given).
- Whether `backtest.py` was run before the addendum was committed (git cannot show this; mtimes argue against it).

Scratch code: `/tmp/dewey_read/load.py`, `check1.py` to `check5.py` (not committed).
