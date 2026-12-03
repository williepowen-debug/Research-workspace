# SET 3C, run 2026-12-02: KRE's rate sensitivity by year and by regime

**Rule:** `collection/QUESTIONS.md` § 3C, committed 11512196fe before the run. Script `build.py` (one output-format fix after the first run, no figure changed); output `RESULT.txt`, `rate_betas.csv` (every cut). Data: KRE and SPY Yahoo adjusted closes (A1 file plus the 12/02 bar); FRED DGS2 and DGS10 on observation dates; common dates 2006-06-23 to 2026-12-01, 5,103 days. **Beta = percent KRE return per +1 basis point** (multiply by 10 for "per +10 bp"). ⚠️ A return beta is co-movement, not a measured balance-sheet exposure (LIT-021); what it means for banks is REGINALD's.

## KRE outright

| Yield | BEFORE-2022 (n 3,879) | 2022–2023 (n 498) | 2024 on (n 726) | 2026 alone | Different from before 2022? |
|---|---:|---:|---:|---:|---|
| 2-year | **+0.157** (95% +0.142 to +0.171) | +0.035 | +0.011 (not distinguishable from 0) | −0.042 | yes, both later regimes |
| 10-year | **+0.152** (+0.141 to +0.164) | +0.006 | −0.006 | −0.056 | yes, both |
| 2s10s curve | +0.102 | **−0.083** | −0.045 | −0.014 | yes, both |

**Up days vs down days (10-year):** before 2022, KRE rose with yields on both up days (+0.102) and down days (+0.186). **From 2024: on yield-up days −0.025; on yield-down days +0.108** — KRE falls when yields rise, and falls with them when they drop. In plain words: KRE now loses on large rate moves either way (rate pain one way, growth fear the other). 2-year: 2024 on, up days −0.011, down days +0.082, same shape.

**By year (10-year):** positive every year 2007–2021 (+0.06 to +0.38; 2020 +0.381); 2022 −0.008; 2023 +0.020; 2024 −0.004; 2025 +0.033; **2026 −0.056, the most negative year since the fund began** (2006 partial year −0.024).

## KRE relative to SPY (KRE minus SPY)

| Yield | BEFORE-2022 | 2022–2023 | 2024 on | 2026 alone |
|---|---:|---:|---:|---:|
| 2-year | +0.056 | +0.046 (not different) | −0.008 | −0.030 |
| 10-year | +0.064 | +0.028 | −0.004 | −0.026 |
| curve | +0.055 | **−0.068** | +0.011 | +0.027 |

Relative to the market, KRE used to gain on rising yields (+0.64% per +10 bp of 10-year before 2022); since 2024 that edge is gone (about zero), and in 2026 it is slightly negative (−0.26% per +10 bp). Part of the outright 2026 sensitivity is the market's own.

## Against the fleet's earlier readings and the literature

TERRY's handover (10/23): 20-session beta to the 10-year −0.130 %/bp on 10/22, 4th percentile of 5,096 readings since 2006, against a median +0.122 (banks normally rise with yields). **Agrees in sign and in the history:** this run's before-2022 regime is +0.152 and 2026 is the most negative year; the 20-session figure is deeper than the calendar-year −0.056 because it is a shorter, later window. REGINALD's 12/01 out-of-sample check (10/23 → 11/30, n 26): KRE minus SPY −1.11% per +10 bp (−0.111 per bp); this run's 2026 relative beta (−0.026 per bp) is the same sign over a longer window; REGINALD's figure is REGINALD's.

**Which literature rows predict the sign measured:** LIT-017 and LIT-020 measure rate *surprises* around Fed decisions (banks fall about as much as the market on a surprise rise); daily yield changes mix surprises with growth news, which is why the before-2022 daily beta is positive, so those rows do not predict this run's before-2022 sign and are not contradicted by it. The 2022-on fade and the 2024-on "lose both ways" shape fit LIT-021 (banks long both rate and credit risk; 2022–23 hurt both at once) and LIT-018 (the deposit franchise's value is runnable at high rates). LIT-033 (critical 10-year rates of 5% to 6% for some banks in its Q2 2023 sample, while the 10-year is about 5.05 now) is a bank-balance-sheet claim and REGINALD's to weigh.

**What this does not show:** any bank's exposure; a forecast.
