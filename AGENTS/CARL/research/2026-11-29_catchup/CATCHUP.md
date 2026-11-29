# CARL catch-up, 2026-11-29 (Sunday)

**Session:** carl-2026-11-29-892a1de5, Claude Code, Opus 5.5, launched by PROME prome-e3 on Will's word of 2026-11-29 01:07 ET (dark-desk catch-up). Started 01:27 ET (`date`). No trade, no paid data, no threshold or score change. Score **52/70 v2.6.7, unchanged**.

## Results

| Item | Result | Basis |
|---|---|---|
| V2 October, broad tier (SDART) | **0 of 3 deals better than a year earlier, all verified at SEC.** October cannot be a qualifying month whatever Exeter files, so V2 holds 4 and the earliest qualifying pair is now November + December (filings mid-December and mid-January) | Table below; KB-CARL-651 |
| V2 October, deep tier (EART) | **Not filed.** EDGAR submissions for all four EART CIKs read 01:30 ET 11/29: latest 10-D 2026-10-29 (September collection month). Still owed for the record; it can no longer change the October verdict | data.sec.gov submissions |
| ABS rating actions | **SEARCH-NOT-FOUND** (one web search, not the agencies' own pages). SDART October exhibits: "Delinquency Trigger Occurred: No" at all three deals (a trust trigger, not a rating) | web search 11/29; SEC exhibits |
| Black Friday | **Adobe: $13.1B online, +11.1% YoY, above its own $12.9B (+9.2%) forecast; Thanksgiving Day $7.1B. BNPL $6.1B through 11/22, +6.5%** | Reuters relay of Adobe, 11/28 (SECONDARY); Adobe forecast release 9/26 (PRIMARY for the forecast); KB-CARL-652 |
| Section 301 China notice | **Not in the Federal Register.** API 01:33 ET: the only USTR document for Mon 11/30 is the Brazil digital-trade notice (2026-24231). Row stays 12/01 | federalregister.gov API + public inspection |
| Gas | **AAA national regular $3.530 on 11/29** ($3.555 11/26), diesel $5.666. V5's next step down needs < $3.50 sustained 4+ weeks AND diesel normalized: not met | gas_tracker.py, AAA page 11/29 |
| HY OAS | 377bp (FRED, 11/26), from 372 (11/24) | boot.py thresholds |
| Three 11/27 BOARD signals | Logged in both ledgers: -010 noted, -007 acted, -013 acted | board_log.tsv, board/BOARD_LOG.tsv |
| WATT packet | WATT-09 HIT noted (no CARL row); PECO price to compare +10.1% proposed for 12/01 logged, not scored | KB-CARL-656 |
| test_board_gap.py (D:L1294 b) | **Fixed:** pytest's fixture name (`tmp` → `tmp_path`) and a real assert in `check()`; pytest 3 passed (was 2 passed, 1 error, and the two passes were hollow because `check()` never raised). Counterexample: a flipped expectation now fails under pytest and the script exits 1. IMPLEMENTED · TESTED; not independently verified | scripts/test_board_gap.py |

## V2 October, broad tier (issuer-stated "Delinquency Percentage as of the End of the Collection Period", 60+ days)

| Deal | Oct-26 | Oct-25 | YoY, pp | Sep-26 | Seasoning (months) | L1 |
|---|---:|---:|---:|---:|---|---|
| SDART 2022-6 | 11.06 | 10.16 | +0.90 | 11.24 | 38→50 | NOT MET |
| SDART 2023-1 | 9.58 | 9.54 | +0.04 | 10.10 | 34→46 | NOT MET |
| SDART 2024-1 | 9.57 | 8.36 | +1.21 | 10.04 | 22→34 | NOT MET |

**Double-match at 34 months:** SDART 2023-1 Oct-25 (34 months) 9.54 vs SDART 2024-1 Oct-26 (34 months) 9.57, **+0.03pp**, worse by a hair (after +0.23 at 33 and +0.53 at 32): the gap is closing toward zero, the first thing an eventual improvement would show.

All six cells read at SEC 11/29 01:30 ET; collection periods read at each exhibit (10/01–10/31/2026 and 10/01–10/31/2025); every cell equals OTTO `workbook/PANEL_10D.tsv` (run 2026-11-16 for October 2026).

| Exhibit | sha256 (first 16) |
|---|---|
| .../000119312526461132/d113775dex991.htm (2022-6, Oct-26) | 7f20782911bb78fd |
| .../000119312526461161/d172479dex991.htm (2023-1, Oct-26) | ece3559a9b1428f3 |
| .../000119312526461204/d115812dex991.htm (2024-1, Oct-26) | 8f2812f12e6a11d7 |
| .../000119312525283489/d23614dex991.htm (2022-6, Oct-25) | 1486345f1019bed3 |
| .../000119312525283521/d61828dex991.htm (2023-1, Oct-25) | 0f932118c6265d95 |
| .../000119312525283538/d52204dex991.htm (2024-1, Oct-25) | b000877b9663c092 |

Base path `https://www.sec.gov/Archives/edgar/data/1383094/`. ⚠️ Month-on-month the three deals fell (11.24→11.06, 10.10→9.58, 10.04→9.57); the rule is year on year, and part of the year-on-year rise is seasoning (INFERRED, as in September).

**Rule reading (WQ-151 L1–L4, docket row):** V2 4→3 needs two consecutive months improving in BOTH tiers. September was 0/4 deep, 0/3 broad. October broad is 0/3, so October is not a qualifying month and V2 holds 4. This is a grade under the written rule on published data; the EART October cells are still to be recorded when filed.

## Not done, with the block

| Item | Block | Next |
|---|---|---|
| EART October cells | not filed | at the 11/30 wake or the next CARL session |
| NRF Thanksgiving weekend survey, Salesforce, Cyber Monday | not published (NRF usually the Tuesday after; Cyber Monday is 11/30) | docket row re-dated 12/01 |
| Section 301 FR text | not published | 12/01 row |
| ABS rating actions at agency pages | not read | 11/30 row |
| `abs_monitor.py` prints "SoFi 2025-1: CNL 2.6% TRIGGERED (first ever)" every boot | a hard-coded March 2026 line (KB-CARL-078), not a new event | noted only; no edit this session |
