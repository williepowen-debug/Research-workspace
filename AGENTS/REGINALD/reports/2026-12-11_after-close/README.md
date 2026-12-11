# REGINALD after-close 2026-12-11 (D:L1501 last session; PROME prome-5b wake reginald-5b, desktop)

Written 16:41 ET (`date`). Delivery memo: `PROME/inbox/2026-12-11_from-REGINALD_after-close-12-11.md`. KB ML-REG-394 to 398.

## Files

| File | What |
|---|---|
| `grade_settled.py` | REG-38 settled grade, windows ending 12/04 to 12/11 (copy of `../2026-12-10_after-close/grade_settled.py` with the 12/11 window, the 12/10 → 12/11 day read, IWM, KBWB, KBE, XLF added; refuses before 16:15 ET) |
| `grade_settled_A.txt` | Pull 16:32:10 ET, with Nasdaq 4:00 PM witnesses (KRE $62.52, WAL $61.62) |
| `grade_settled_B.txt` | Pull 16:33:27 ET; bars identical to A (diff clean apart from the Nasdaq lines) |

## Results (figures copied from the script outputs and the session's commands)

- REG-38 window 6 (12/08 → 12/11): **+0.11%** (n=10), not TRUE. All six windows: −0.93, −1.70, −1.39, −0.55, −0.75, +0.11 (n=10 each): FALSE on the letter.
- 12/11 day: basket +0.204% (n=10); KRE −1.90% ($62.54), SPY +0.25%, IWM −0.33%, KBWB −1.18%, KBE −1.48%, XLF −0.66%, PFF −0.11%, HYG +0.22%, ^TNX 4.883, VIX 23.25.
- KRE one-year low close before 12/11: $62.62 [2026-03-18] (251 sessions 12/11/2025 to 12/10/2026).
- FRED (fetch.py, 16:32 ET): HY 3.76 [12/10]; CCC 13.81; IG 0.97; SOFR 4.15 [12/10]; IORB 4.15; DGS10 4.93, DGS2 4.78 [12/10].
- H.8 of 12/11, Table 8 SA, w/e 12/02: borrowings $299.3B (11/25 $294.0B, 11/18 $301.9B, 11/11 $298.3B); deposits $5,715.8B (11/25 $5,718.1B).
- REG-T-03 vintage: fredgraph CSV (16:33 ET) 10/14 3.25, 10/15 3.23, 10/16 3.31; minimum after 10/16 3.14 [10/28]; no close at or under 3.00 after 10/16.

## December fall decomposition (Yahoo daily bars, read 16:35 to 16:38 ET)

- 11/27 → 12/11: KRE −11.10%, SPY −3.16%, IWM −3.85%, IWN −5.43%, RSP −2.96%, KBWB −8.88%, KBE −10.50%, XLF −4.99%, PFF −1.89%, HYG −0.64%; ^TNX 4.936 → 4.883.
- Model fit 8/04 to 11/30: KRE daily return on SPY (0.486), IWM minus SPY (0.736), 10-year change in points (−0.0221), constant −0.0005; residual daily sd 0.83%. Out of sample 12/01 to 12/11: actual −9.91%, predicted −2.16%, residual sum −8.19%. Daily residuals: 12/01 −0.74, 12/02 −0.94, 12/03 −1.96, 12/04 −0.58, 12/07 −0.64, 12/08 +0.28, 12/09 −1.35, 12/10 −0.61, 12/11 −1.64.
- My 14, 11/27 → 12/11: HBAN −15.96, FLG −15.07, VLY −14.72, SSB −14.24, CUBI −14.02, WAL −13.63, EGBN −12.94, CFG −12.46, SBCF −12.29, MTB −12.02, ZION −11.65, OZK −11.16, AMTB −10.34, BKU −8.59 (median −12.7). Spearman with the 0–6 matrix score 0.00 (p 0.99).
- Base rates (same measures): any of 13 consecutive basket windows at or below −2.00%: 9.2% since 2024 (67 of 728), 5.7% since 2025 (27 of 476). KRE minimum close inside 13 sessions at or below −4.06%: 32.2% since 2024 (234 of 727), 29.9% since 2025 (142 of 475); after a ten-session fall of 8% or more, 6 of 38 days (episodes 2024-02, 2024-08, 2024-12, 2025-03, 2025-04, 2026-03). KRE maximum close inside 13 sessions at or above +9.24%: 73 of 727 since 2024.

⚠️ The decomposition scripts ran inline in the session (not saved as files); the figures above are their printed outputs. The model is a three-factor sketch, not a published method.
