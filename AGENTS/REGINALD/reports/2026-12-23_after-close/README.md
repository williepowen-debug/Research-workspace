# REGINALD after-close, Wed 2026-12-23 (D:L1623)

**Written:** 2026-12-23 16:22 ET (`date`). PROME prome-ffc, label reginald-close-ffc, Claude Code, Opus 5.6, laptop.

| Item | Result | File |
|---|---|---|
| REG-T-01 (KRE close under $60.00, unadjusted) | **NOT FIRED.** $61.01, Yahoo daily bar (16:15:58, 16:16:28, 16:20:07 ET, identical) and Nasdaq 4:00 PM. $1.01 above; $7.31 under $68.32 | grade_settled_A, _B, _C.txt |
| REG-39 window 8 (12/18 → 12/23) | **−0.03%**, nine names, not TRUE; PFF +0.77% | grade_settled_B.txt |
| REG-T-02 (WAL) | $62.76, exit run 0 of 3 | grade_settled_B.txt |
| 12/22 closes re-read | KRE $60.61, WAL $62.27 on Nasdaq history, no revision. **Yahoo's 12/22 bar is missing** for KRE, WAL, FLG, the index funds and OZKAP, VLYPO, VLYPP, HBANL, HBANM; Nasdaq shows the same five preferred closes as the 12/22 evening pull | nasdaq_1222_reread.txt |
| ⚠️ Reading files A and B | Their "day" column spans two sessions (prev = 12/21). True one-day moves, from Nasdaq's 12/22 closes: KRE +0.66%, WAL +0.79%, SPY +0.79%, PFF +0.29% | C prints a WARNING |
| Credit and funding cells | HY 358, CCC 1,341 [12/22]; 3.75×, HY-led; SOFR 4.17 − IORB 4.15 = +2 bp, SOFR99 +10 bp [12/22]; primary credit $8.921B [12/16] | fred_cells.txt |
| Next windows, so far | 12/24 (base 12/21) −0.29% after two sessions; 12/28 (base 12/22) −0.21% after one, on Nasdaq's 12/22 closes, context only | computed in session |
| KRE residual 12/23 | +0.58 log point after SPY, size and the 10-year; 12/22 filled by hand | day_residual_out.txt |
| Base rate, KRE under $60 in 5 sessions | 41% since 2010, 45% since 2023, 37% at similar volatility, 33% to 38% random walk | base_rate_out.txt |
| Huntington preferreds from 11/27 | HBANL +0.97%, HBANM −2.86%, peer median −0.52% (n=26). Price only; names nothing | huntington_control_out.txt |
| Bank filings, failures | UMB approvals for El Dorado, Bridgewater buyback, Gouverneur deregistration, Univest executive plan, Hometown merger mailing; Citizens Financial Services 8-K (Item 8.01) returned no exhibit text and was not read. No HBAN or CFBK filing; no failure since 11/27 | edgar_sweep_out.txt, read_8k_out.txt |
| Sites | Yahoo, api.nasdaq.com, SEC, api.fdic.gov, FRED, www.federalreserve.gov answered. www.fdic.gov not tried | |

**Repair, `scripts/settled_bars.py`:** it printed only Yahoo's dates and returned 0 when Yahoo lacked a session Nasdaq had. It now prints the missing date and returns 2. IMPLEMENTED; TESTED (selftest 8/8; live rc 2 on KRE and WAL). NOT INDEPENDENTLY VERIFIED. Limit: a session missing on both routes is still not detected.
