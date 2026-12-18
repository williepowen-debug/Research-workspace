# Base-rate script, bad inputs and incomplete windows (CATO RC14-6) — acceptance conditions

**Written 2026-12-16 11:56 ET (`date`), BEFORE any code**, by DAEDALUS (PROME spawn, DOCKET line 1645). Finding: `AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md` § December 14, RC14-6 (commit 13f9187b26). File: `FORGE/tools/market-data/base_rate.py` at sha256 prefix 135928a3a2574fbb (88fd8aefd3). FORGE is committed by PROME: the change is delivered as a patch, the FORGE file is not edited here.

## The defect, in its own terms
A historical frequency can be printed as if it were sound when (1) the question is not a number, (2) the series holds a bar for a day the market was closed, or (3) a window the script counts as H sessions really covers more, because a session between its first and last close is missing. In all three the figure looks the same as a good one.

| # | Condition | How tested |
|---|---|---|
| B1 | A level that is not a finite positive number (`nan`, `inf`, `-inf`) is refused, rc 2, before any request to the source. | unit; request count 0 |
| B2 | A bar dated on a closed day of the holiday table never enters a close, a window, a volatility or a count; the output names it. With CATO's flat 2026-11-26 bar the KRE figures equal the control, 1,204 of 3,745. | CATO's replay on KREW's saved KRE file |
| B3 | A starting day whose window crosses a known missing session is not counted, in the plain and the volatility-matched figures; the output prints how many were excluded. Known missing = a table-year session with no bar, or any date the source returned with a null close. | replay without 2026-12-10; hand-counted synthetic |
| B4 | A 21-session volatility that crosses a known missing session is not used: that starting day leaves the matched subset, and if it is today's volatility the matched figures are withheld with the reason. | replay without 2026-12-10; synthetic |
| B5 | Any run whose sample reaches outside the holiday table says so in the output: there, a closed-day bar or a single missing session cannot be detected and is in the counts. No such line when the whole sample is inside the table. | unit, both directions |
| B6 | Control unchanged: on the same saved file with no defect, every figure line is byte-identical to the script before the change. | text diff of figure lines, old file against new |
| B7 | The 34 existing offline tests still pass, unedited. | run against the patched copy |

## Neighbours (WQ-229 five categories)
- **ordinary:** KRE control (B6); an ordinary series prints no new warning beyond the B5 line.
- **overlap:** two missing sessions inside one window count each starting day once; a window that ends the day before, or starts the day after, a missing session is kept; two bars with one date (the sibling of an extra closed-day bar) are refused.
- **wrong owner:** N/A. The change reads no other desk's file and takes no new input; which symbols are refused is untouched.
- **missing information:** null close on an ordinary day; a year past the end of the table (its holidays must not be read as missing sessions and must not exclude good windows); infinite close from the source refused.
- **concurrent activity:** N/A. One read-only request, no file written, nothing shared between runs.

## Not in scope, with the reason
- A holiday calendar before 2024. CATO asked for the limit to be stated, not removed, and the table is `fetch.py`'s.
- Residue W-A to W-E of the 12/12 episode. Declared there; no new evidence.

## Limit found by the reader (added 2026-12-18 17:54 ET)
- B3's "closed days excepted" for a null close holds only inside the holiday table, 2024 to 2027. Outside it, a null close on a holiday is read as a missing session and its windows are excluded. A line prints. The direction is safe.
- B7 said "unedited". The 34-test file was edited on 2026-12-18 to honour `BASE_RATE_DIR`; no test changed.
