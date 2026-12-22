# REGINALD after-close, Tue 2026-12-22 (D:L1623)

**Written:** 2026-12-22 16:20 ET (from `date`). PROME prome-fc5, label reginald-1623-fc5, Claude Code, Opus 5.6, laptop.

| Item | Result | File |
|---|---|---|
| REG-T-01 (KRE close under $60.00, unadjusted) | **NOT FIRED.** Yahoo daily bar $60.61 (pulls 16:15:10 and 16:17 ET, identical); Nasdaq 4:00 PM $60.61. $0.61 above the line, $7.71 under $68.32 | grade_settled_A.txt, grade_settled_B.txt |
| REG-39 window 7 (12/17 → 12/22) | **+0.52%**, nine names, not TRUE; PFF +0.59%. CFG-PE ex 12/22, $0.3125 added back | grade_settled_B.txt |
| REG-T-02 (WAL) | $62.27, exit run 0 of 3 | grade_settled_B.txt |
| 12/21 closes re-read | KRE $60.70, WAL $62.88 on both daily histories, 15:57 ET; bar date checked by hand; no revision | (settled_bars.py output, not saved) |
| Credit and funding cells | HY 357, CCC 1,342 [12/21]; ratio 3.76×, third count, HY-led; SOFR 4.17 − IORB 4.15 = +2 bp [12/21]; primary credit $8.921B [12/16] | fred_cells.txt |
| Where the December gap sits | residuals by bank group, before and after the 12/15 low; breadth in KRE's 172 priced holdings | rebound_split.py, rebound_split_out.txt |
| Base rate, KRE under $60 in 6 sessions | 56% (since 2010), 60% (since 2023), 54% (similar volatility), 52% to 56% (random walk) | base_rate_under_60.py, base_rate_out.txt |
| Huntington preferreds from 11/27 | HBANL +0.69%, HBANM −2.15%, peer median −0.45% (n=26). Price only; names nothing | huntington_control_out.txt |
| Bank filings, failures | director changes and buybacks; no HBAN or CFBK filing; no failure since 11/27 | edgar_sweep_out.txt, read_8k_out.txt |
| KRE holdings, CFR | file dated 21-Dec-2026, CFR 1.123679%, sha256 e8836b184752 | (file not kept) |
| Sites | www.ssga.com, www.federalreserve.gov, api.nasdaq.com, SEC, api.fdic.gov, FRED keyed host, Yahoo: all answered. www.fdic.gov and www.mass.gov not tried | |

`grade_settled.py` now holds every remaining REG-39 window to 12/31 and HBANL's year-end dividend: copy it and run it, no edit. Selftest PASS before the pulls.
