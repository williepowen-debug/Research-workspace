# The 10-year move against bank stocks, Tue 2026-12-01

**Written:** 2026-12-01 14:31 ET, REGINALD (Claude Code, Opus 5.5, session 2cd83c92), on Will's ask in the REGINALD window ("dig into the 10-year move against bank stocks").
**Data:** Yahoo daily bars via yfinance (pulled 14:29 ET; the 12/01 row is INTRADAY, not a close); 10-year = vendor ^TNX (Cboe index; 86 shared days against FRED DGS10: mean level gap −0.2bp, max 4.8bp, daily-change correlation 0.97); HY OAS = FRED `BAMLH0A0HYM2` via `fetch.py` (through 11/30). FRED DGS10 posted through 11/27 only at the pull. Scripts and inputs: `source/` (`analyze.py`, `robust.py`; run `python3 source/analyze.py <dir holding closes.csv and the FRED txt files>`).
**Prior test this re-runs:** `reports/2026-10-23_boot/REPORT.md` §4 (8/4 → 10/22, n=57): KRE −0.72% per +10bp, correlation −0.36, R² 0.13; HY no effect. Because that fit was written on 10/23, the 10/23 → 11/30 window is out of sample.

## 1. Today (intraday, ~14:29 ET; not settled)

| | 11/30 close → now |
|---|---|
| 10-year (^TNX) | 4.923% → 5.052%, **+12.9bp** |
| KRE | −0.63% |
| SPY | +0.84% |
| KRE minus SPY | **−1.47 pts** |
| KBWB (large banks) | +0.41% |
| IWM | +0.79% |

Rate-fit prediction for KRE minus SPY on +12.9bp: −1.4 pts (out-of-sample slope −1.11 per 10bp). **Today's lag is about what the rate fit predicts.** No bank-specific news found: the 8-K monitor is clean for 9 names since 11/24 (boot.py, 12/01 ~14:16 ET); HYG flat (−0.01%). Yield drivers named by WALTER today (secondary, not checked against the original sources): oil about +4.5% on IRGC tanker-mine claims (card -023; FALCON's correction -024 limits what a confirmed mine would mean), ISM manufacturing 55.4 with new orders up (card -022), JOLTS openings up (card -021). Linking those to the yield move is my inference. Single names today: OZK −2.26%, FLG −2.34%, MTB −2.06%, VLY −1.53%, CUBI −1.38%, WAL −0.55%, EGBN −0.16%. Today's single-name moves do not sort by the betas in §3 (n=1 day).

## 2. Did the 10/23 rate fit hold out of sample?

| Window | n | KRE per +10bp 10Y | KRE minus SPY per +10bp | corr(KRE, Δ10Y) | 10Y change | KRE | SPY |
|---|---|---|---|---|---|---|---|
| A: 8/4 → 10/22 (registered) | 57 | −0.72% (se 0.26) | −0.48% (0.28) | −0.36 | +33bp | −7.0% | −1.0% |
| **B: 10/23 → 11/30 (out of sample)** | 26 | −0.87% (0.48) | **−1.11% (0.40)** | +0.08 | −7bp | −4.2% | −3.6% |
| C: 8/4 → 11/30 | 83 | −0.65% (0.23) | −0.71% (0.23) | −0.19 | +30bp | −10.8% | −5.0% |

- **Held, in the relative form.** On the 8 days the 10-year moved 8bp or more (8/4 → 11/30), KRE moved against SPY in the opposite direction to yields on **7 of 8**. Leave-one-out on window B: slope −0.94 to −1.33 (the extreme is set by dropping 11/20).
- **Weakened in the outright form.** In B, the market itself rose on rate-up days (SPY +1.27% per +10bp, corr +0.41), so KRE's outright correlation with the 10-year fell to about zero.
- ⚠️ **Confound, B window:** daily 10-year and HY changes correlate −0.66 (yields up on the days spreads tightened, i.e. risk-on days led by large caps). Fitted jointly, KRE minus SPY loads −0.20 per +10bp on the 10-year and +0.81 per +10bp on HY. **In Oct–Nov I cannot separate "higher yields hurt regional banks" from "regional banks lag tech-led rallies".** Window A, where the two were nearly independent (corr −0.17), is the cleaner evidence for the rate channel itself.

## 3. Which names carry the rate exposure (8/4 → 11/30, n=83; return on SPY and Δ10Y)

| Name | % per +10bp, beyond the market (se) | Market beta |
|---|---|---|
| EGBN | −1.36 (0.43) | 0.32 |
| FLG | −1.22 (0.32) | 0.58 |
| VLY | −1.10 (0.27) | 0.51 |
| WAL | −1.05 (0.25) | 0.84 |
| BKU | −0.96 (0.23) | 0.45 |
| SBCF | −0.75 (0.25) | 0.46 |
| OZK | −0.62 (0.29) | 0.34 |
| KRE | −0.54 (0.20) | 0.46 |
| SSB | −0.53 (0.20) | 0.36 |
| MTB | −0.52 (0.21) | 0.52 |
| AMTB | −0.41 (0.24) | 0.28 |
| CUBI · ZION · CFG · HBAN | −0.35 · −0.35 · −0.33 · −0.27 (0.23 to 0.31) | 0.59 to 0.85 |
| KBWB | −0.21 (0.18) | 0.79 |

*(Qualified 15:43 ET by §3b: beyond KRE the name-specific group is EGBN, FLG, VLY and BKU; WAL's extra is not distinguishable from a typical regional bank. The read below is kept as first written.)* Read: the rate sensitivity sits at the CRE- and multifamily-heavy names my matrix already ranks highest (FLG 6, EGBN 5) plus VLY and WAL, at about twice KRE's. Large banks are near zero. This fits the mechanism (refinancing pressure on CRE and rent-regulated multifamily, deposit cost, AOCI), but the fit does not prove the mechanism; HY is not controlled here, and the §2 confound applies to the Oct–Nov part.

### 3b. What makes those names exposed (added 2026-12-01 15:43 ET, on Will's follow-up; `source/why4.py`, run from `AGENTS/REGINALD`)

Same data and window (8/4 → 11/30, n=83), % per +10bp:

| Name | Beyond SPY | Beyond SPY + IWM (se) | Beyond KRE (se) | CRE conc [6/30] |
|---|---|---|---|---|
| EGBN | −1.36 | −0.89 (0.44) | −0.74 (0.32) | 258% |
| FLG | −1.22 | −0.89 (0.33) | −0.67 (0.28) | 328% |
| VLY | −1.10 | −0.64 (0.26) | −0.48 (0.14) | 320% (~292% ex co-ops) |
| WAL | −1.05 | −0.62 (0.24) | **−0.31 (0.18)** | 161% |
| BKU | −0.96 | −0.66 (0.24) | −0.43 (0.13) | 194% |
| SBCF · OZK · SSB | −0.75 · −0.62 · −0.53 | −0.39 · −0.23 · −0.20 | −0.18 · −0.10 · −0.06 | 230 · 260 · 281% |
| CFG · HBAN · ZION | −0.33 · −0.27 · −0.35 | −0.08 · −0.03 · −0.06 | +0.42 · +0.39 · +0.26 | 95 · 83 · 152% |

- **Small-cap share:** controlling for IWM cuts the four names' rate sensitivity by about 35–45%; order mostly holds, but **BKU (−0.66) sits with them**. The "top four" is a top five, not separated within error.
- **Beyond KRE:** EGBN, FLG, VLY and BKU carry clear extra sensitivity. **WAL's extra (−0.31, se 0.18) is not distinguishable from a typical regional bank.** This qualifies §3 and §6 and the TERRY packet's "about twice as hard as KRE" for WAL.
- **Cross-section (n=14 matrix cohort, Spearman, rate beta beyond SPY):** CRE concentration (SR 07-1, Call Report 6/30/2026) **−0.74 (p<0.01)**; AOCI hit to CET1 (`workbook/AOCI_COHORT_2026Q2.tsv`, 6/30) +0.10 (p=0.73, none); log assets +0.45 (p=0.11); price change 7/27 → 11/30 −0.12 (none). Unrealized securities losses do not explain the ranking: ZION, HBAN, CFG carry the largest AOCI hits and are among the least rate-sensitive. n=14, one window, association only.
- **Per name (6/30/2026 Call Report unless stated):** FLG: CRE 327.5%, largest NYC rent-regulated multifamily book ($8.9B >50% regulated), ACL/nonaccrual 29%, FHLB 12.4% of liabilities (`FUNDING_COHORT_2026Q2.tsv`). EGBN: CRE 258%, DC office, cohort-max MI3 10.77%, brokered 31.9% of deposits, interest-bearing deposit cost 3.60% period-end basis. VLY: CRE 319.5% (~292% ex co-ops), NYC non-co-op multifamily DSCR 1.24× [Q2 deck s30], rent-regulated ~1/6 of FLG's; VLY funding not in the 6-bank baseline. WAL: CRE 161%, does not fit the CRE pattern; issuer-disclosed +100bp ramp NII +3.2% but earnings-at-risk +0.8% because ECR deposit costs (70% beta) and mortgage banking offset (`reports/2026-10-13_WAL_rate-funding-reconciliation.md`).
- **Inference, not tested:** a ~10% equity move per +100bp is far larger than any disclosed earnings effect (WAL's is near neutral), so the price sensitivity looks like the market pricing refinancing/credit risk at CRE-heavy lenders plus a small-cap factor, not net interest income.

## 4. Scale against my lines

- **`REG-T-01` (KRE < $60):** from $69.02 (intraday) is −13%. At −0.65% per +10bp outright (window C), rates alone would need roughly +200bp. **The 10-year alone does not plausibly fire REG-T-01**; a fire needs a credit or deposit cause.
- **`REG-T-02` exit (WAL ≥ $81.90 ×3):** +16.6% from $70.23 [11/30]. At −1.05% per +10bp relative, rate relief alone would need roughly −160bp. The exit depends on something other than rates.
- The 10-year is 26bp under the window's vendor high (5.311% [10/05]).

## 5. Forward view (unscored; no registered row)

- **Expect:** while yields keep rising on oil and firm data, KRE keeps lagging SPY by about 1 point per +10bp, most at FLG, EGBN, VLY and WAL. That is a valuation pressure, not bank transmission, and it moves no trigger. Horizon: through Fri 12/04.
- **Meaningful alternative:** the oil move reverses (the mine claims are unconfirmed; FALCON's correction), yields give back the move and the lag reverses within days, as on 10/22 (−19bp, KRE +3.7 pts over SPY).
- **What would change my mind (the tell to watch):** KRE falling on a day the 10-year FALLS, or lagging while HY widens. Either would point to a credit or deposit cause, not rates; the second is the T2 question that decides Wed 12/02.

## 6. Disposition

Descriptive; no trigger, threshold, score or prediction moved. TERRY tradeability packet sent (`AGENTS/TERRY/inbox/2026-12-01_from-REGINALD_10Y-vs-banks.md`). The 10/23 falsifier line still stands, sharpened: for a regional-bank put, a falling 10-year works against the trade, and it hits FLG, EGBN, VLY and WAL about twice as hard as KRE. **Corrected 15:43 ET (§3b; TERRY addendum `AGENTS/TERRY/inbox/2026-12-01_from-REGINALD_10Y-vs-banks_addendum.md`):** the name-specific exposure is EGBN, FLG, VLY and BKU; for WAL, rate moves act mostly through the regional-bank and small-cap factors.
