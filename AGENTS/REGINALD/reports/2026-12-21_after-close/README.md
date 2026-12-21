# REGINALD after-close, Mon 2026-12-21 (D:L1623)

**Written:** 2026-12-21 16:22 ET (from `date`). Session reginald-1623b-4f8 (PROME prome-4f8), Claude Code, Opus 5.5, desktop.

| Item | Result | File |
|---|---|---|
| REG-T-01 (KRE close under $60.00, unadjusted) | **NOT FIRED.** Yahoo daily bar $60.70 (pulls 16:16:01 and 16:17:01 ET, identical); Nasdaq 4:00 PM $60.70 (later pull only). $0.70 above the line | grade_settled_A.txt, grade_settled_B.txt |
| KRE dividend | **$0.471904**, ex and record 12/21, payable 12/23 (State Street spdr-etf-historical-distributions.xlsx, sha256 b1d13279834d, read 16:16:54 ET). Close plus dividend **$61.17** vs $61.19 [12/18]. Yahoo had not posted it at 16:17 ET; Nasdaq's net change (−0.0181) uses the adjusted base | site_log.txt |
| KRE residual 12/21 | −0.77 log points, equal to the dividend; cumulative 11/30 to 12/21 −12.14 (unadjusted closes) | day_residual_out.txt |
| REG-39 window 6 (12/16 → 12/21) | **+0.84%**, nine names (KEY-PI redeemed), not TRUE; PFF +2.16% | grade_settled_B.txt |
| REG-T-02 (WAL) | $62.88, exit run 0 of 3; one row in registry/REG_T02_EXIT_LOG.tsv | grade_settled_B.txt |
| Credit and funding cells | HY 365 [12/18]; CCC 1,349 [12/18]; CCC/HY 3.70×, count 2 of 3, HY-led; SOFR 4.18 − IORB 4.15 = +3 bp [12/18]; primary credit $8.921B [12/16] (no H.4.1 yet this week) | fred_cells.txt |
| Huntington preferreds from 11/27 | HBANL +0.85%, HBANM −3.40%, HBANP −2.27%; peer median +0.33% (n=26). Price only; names nothing | huntington_control_out.txt |
| Bank filings | EDGAR 8-K feed back to 12/17 08:03: no HBAN or new CFBK filing; 12/21 bank 8-Ks are a dividend raise (ServisFirst), merger approval (Northrim), buyback (Colony) | edgar_sweep_out.txt, read_8k_out.txt |
| Failures | none since 11/27 United Fidelity (api.fdic.gov 16:18 ET) | site_log.txt |
| KRE holdings, CFR | file served 16:16 ET is dated 18-Dec-2026; CFR in it at 1.117692% (361,594 shares). The 12/21 file was not posted | site_log.txt |
| Sites | www.fdic.gov 403 (16:19:16 ET) and www.mass.gov 403 (16:18:17 ET): one ordinary request each, not retried, stops for this session | site_log.txt |

Grader: `grade_settled.py` is the 12/18 copy with the 12/21 window added to W39 and an env switch (NO_NASDAQ=1) used on pull A so each Nasdaq URL was asked once. Selftest PASS before the pulls.
