# Reproduction gate for the 10/01 CARL-DR-3 rebuild

**Written:** 2026-12-18 15:52 ET, before any rebuilt figure was computed (inputs had been downloaded, nothing else).
Target figures: `AGENTS/DEWEY/output/2026-10-01_carl-dr3-consumer-discretionary-cross-section-anomaly.md` sections 2 and 3.

| Item | Must match within |
|---|---|
| VALUE, MID, PREMIUM medians, cuts ending 7/24/26 (C0 CARL, C1, C2) | 0.5 log points each |
| Same medians, cuts ending 10/1/26 (C0 to 10/1, C0 YTD, C1b); the 10/01 pull was INTRADAY | 1.5 log points each |
| VALUE-MID permutation p, all six cuts | 0.02 for published p of 0.28 or more; 0.01 for published p of 0.022 or less |
| AZO, ORLY, YETI, WSM explained / actual / residual (C1) | 0.5 log points each |
| Factor returns over the CARL window | 0.2 log points; 10-year change exact to 1 bp |

Any VALUE/MID/PREMIUM or p failure = gate FAIL and RED's test is not run. LOWINC is reported, not gated: it is in neither test group.

## Addendum, written after the first run and before any intraday run

- **First run (10/01 FINAL CLOSE as the last row): gate FAIL**, kept in `reproduction_close.json`. The three cuts ending 7/24/26 matched to 0.1; the failures were all in cuts ending 10/1/26 (C0_EXT p 0.366 vs 0.28; C0_YTD MID -19.0 vs -22.4 and p 0.521 vs 0.39).
- **Cause to test:** the 10/01 report states its last row was intraday. Its commit (e648c590e2) is stamped 12:29 ET, so the original pull was before that.
- **Rule, fixed before looking:** try the four price points Yahoo still serves at or before about that time (the 9:30, 10:30 and 11:30 ET bar opens and the 12:30 ET bar open). Tolerances unchanged. If one or more pass, use the passing one with the smallest total absolute error on the gated medians and p-values of the three 10/1 cuts. If none pass, the 10/1 cuts stay NOT REPRODUCED. PREMIUM minus MID p-values are not computed or looked at during the choice.
- Hourly bars are not dividend-adjusted; each is scaled by that name's 10/01 adjusted/unadjusted close ratio. CRMT now trades as CRMTQ; its daily history is read from there (LOWINC only, ungated).
(addendum stamped 2026-12-18 15:52 ET)

**Input correction (second addendum):** the first intraday run put C1b off by over 100 points at every bar. Cause: MTUM and QUAL split 4:1 on 11/05/2026 (Yahoo split record); Yahoo restates daily history for a later split but not the hourly bars (gap 100*ln(4) = 138.6). `pull_prices.py` now divides each hourly bar by the splits dated after 10/01 and stops if any bar is still more than 15% from that day's close. Rule and tolerances unchanged.
