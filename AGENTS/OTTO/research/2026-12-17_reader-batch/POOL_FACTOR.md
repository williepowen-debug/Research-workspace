# The pool-factor rounding: its own change, after the batched repair (PROME DOCKET line 1677)

**Defect:** Santander prints its pool factor (current balance / original balance) to six decimals; the script kept four and dropped the rest, so the balance used as the denominator of `anl_pct` was a little low and the loss rate a little high. 10 of 57 cells differ at two decimals, all 0.01 point high (found by OTTO 12/16, confirmed cell by cell by the second reader).

**Conditions, written before the edit:** (P1) the factor is used as printed, all six decimals; (P2) exactly the ten cells the second reader listed change, each by −0.01; (P3) no other cell of any deal changes; (P4) the ledger is rebuilt by the script from the SEC's filings, not by hand, and the run lists each change old to new with code 3; (P5) the offline acceptance run still ends ALL PASS against the rebuilt ledger.

**Result, 2026-12-17 13:13 EST.** P1 to P5 met. Rebuilt with `panel_10d.py --backfill --only SDART` (57 filings re-read at the SEC, both controls PASS, code 3 because ten changes were listed; output in `sdart_backfill_out.txt`). Offline run after the rebuild: ALL PASS (`acceptance_out_after_pool.txt`).

| Deal | Month | `anl_pct` before | after |
|---|---|--:|--:|
| SDART 2022-6 | 2025-11 | 9.45 | 9.44 |
| SDART 2022-6 | 2026-02 | 8.87 | 8.86 |
| SDART 2022-6 | 2026-05 | 4.57 | 4.56 |
| SDART 2022-6 | 2026-11 | 9.11 | 9.10 |
| SDART 2023-1 | 2025-10 | 6.34 | 6.33 |
| SDART 2023-1 | 2025-11 | 8.65 | 8.64 |
| SDART 2023-1 | 2026-07 | 6.15 | 6.14 |
| SDART 2024-1 | 2025-09 | 10.04 | 10.03 |
| SDART 2024-1 | 2026-05 | 6.42 | 6.41 |
| SDART 2024-1 | 2026-11 | 9.37 | 9.36 |

No other cell of the 168 rows changed. These are annualised monthly loss rates; the turn rule, the same-age comparison, the matrix and every open forecast use delinquency or cumulative loss, so none is touched. TESTED by OTTO; the third read is bounded to the batched repair and does not cover this change.
