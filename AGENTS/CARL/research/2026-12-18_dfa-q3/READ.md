# Cohort buffer read, D:L861: Fed Distributional Financial Accounts, Q3 2026 (posted 2026-12-18, re-based on the 2025 survey)

**Read:** 2026-12-18 15:42 ET (`date`), CARL wake by PROME prome-f62. Descriptive leg; grades nothing. Baseline it replaces: `research/2026-10-29_WQ537/COHORT_BASELINE.md`.

## 1. Source and vintage

| Item | Value |
|---|---|
| Page | federalreserve.gov `/releases/z1/dataviz/dfa/index.html`, HTTP 200, "Last Update: December 18, 2026" |
| File | `dfa-income-levels-detail.csv` in `dfa.zip` (zip sha256 `94a3b1a4510c…`, CSV `2778d69b4f0c…`), saved in `source/`; ends 2026:Q3 |
| Fed's own note (announcements page, 12/18) | The release "incorporates the newly released 2025 Survey of Consumer Finances". Quarters between 2022Q3 and 2025Q3 "are now interpolated between the 2022 and 2025 SCFs, while the quarters after 2025Q3 are extrapolated" |

⚠️ **Every figure is a model-allocated share of an aggregate, not an observed balance.** Survey-anchored points are 2022Q3 and 2025Q3. The Q3-2026 split, and every change since Q3-2025, is an extrapolation.

## 2. Deposits per household, new vintage only (nominal, end of quarter)

| Income group | Q3-25 | Q2-26 | **Q3-26** | q/q | **y/y** | y/y after CPI (+3.72%) | Deposits ÷ consumer credit, Q3-25 → Q3-26 |
|---|---|---|---|---|---|---|---|
| **Bottom 40%** | $22,362 | $22,611 | **$22,732** | +0.54% | **+1.65%** | −1.99% | 1.110 → 1.095 |
| Bottom 20% | $13,946 | $14,007 | $14,036 | +0.21% | +0.65% | −2.96% | 1.083 → 1.073 |
| Middle (40–80%) | $74,152 | $75,101 | $75,565 | +0.62% | +1.91% | about −1.7% | 1.593 → 1.570 |
| **Top 20%** | $319,994 | $326,864 | **$330,237** | +1.03% | **+3.20%** | −0.50% | 6.004 → 6.002 |
| **Gap, bottom 40 minus top 20** | −3.61 pp | −1.69 pp | | | **−1.55 pp** | | |

- Nobody drew deposits down in Q3 in nominal terms, on this model. CPI rose 1.12% June to September (seasonally adjusted), so every group slipped a little in real terms.
- The gap has been negative for 11 quarters (since Q1-2024) and has narrowed since Q3-2025 (−3.61 → −1.55 pp).
- Bottom-40 deposit coverage of consumer credit, 1.095, is the lowest since 2016:Q4. Consumer credit per bottom-40 household rose 3.09% on the year, deposits 1.65%.
- With money-market funds added, bottom 40 +2.97% y/y, top 20 +4.93%.

## 3. The bigger news is the re-base, not the quarter

| Deposits per household | Old vintage Q2-26 | New vintage Q2-26 | Revision | Change 2022Q3 → 2025Q3, old model | **Same, new survey-anchored** | Same, deposits + money funds |
|---|---|---|---|---|---|---|
| Bottom 20% | $17,618 | $14,007 | −20.5% | +0.5% | **−20.5%** | −15.4% |
| Next 20% | $33,982 | $31,214 | −8.2% | −5.3% | **−12.6%** | −2.7% |
| **Bottom 40%** | $25,799 | $22,611 | **−12.4%** | −3.4% | **−15.2%** | −7.0% |
| 40–60% | | $60,031 | | −8.5% | **+10.6%** | +17.5% |
| 60–80% | | $90,172 | | −5.7% | **+11.4%** | +28.9% |
| Middle (40–80%) | $63,738 | $75,101 | +17.8% | | | |
| **Top 20%** | $346,261 | $326,864 | −5.6% | −8.7% | **−13.0%** | −0.1% |

The old figures are superseded, not "changed": $25,799 and $346,261, and the −1.91 pp gap (−1.69 pp for the same quarter now).

**What it says.** The old model had the bottom fifth's deposits flat after 2022. The new survey says they fell by a fifth in dollars (about 27% after inflation). The middle built deposits. The top 20%'s fall is matched by a rise in its money funds (about $48,000 each way per household). For the bottom 40% money funds offset about half of the fall, and for the bottom 20% under a fifth.

**What it does to CARL's thesis, both ways.**
- For: the lowest-income 40% hold a thinner cash cushion than CARL was carrying, against more consumer debt.
- Against: CARL's framework assumes 60% of households are fragile. On this measure the break is at 40%: the 40–60% group's deposits rose. The 60% share stays an assumption, and this is evidence against it, for liquid buffers only.

**Limits.** Two survey points, with sampling error CARL has not computed; the top 1% moved −29% between surveys, which shows how noisy a small cell can be. Income groups are re-formed in each survey, so these are not the same households. The drawdown happened between 2022 and 2025; nothing here dates it inside that window or shows it continuing.

## 4. Forward view (unscored)

| | |
|---|---|
| Expect (about 70%) | Q4-2026 shows bottom-40 deposits per household up 1% to 3% on the year in dollars, below inflation, with the gap to the top 20% still negative |
| Why | After Q3-2025 the model moves all groups with total deposits (q/q +0.5, +0.6, +1.0% this quarter); it cannot show a sudden low-income drain |
| Alternative (about 20%) | Bottom-40 growth reaches inflation because incomes outrun prices as gasoline falls |
| Horizon | Next file about Fri 2027-03-19 (INFERRED from the March pattern; the Fed gives no date) |
| Would change CARL's mind | Observed data, not this file: saving rate (12/23), card flow into 90+ for the lowest-income quartile (about February) |

## 5. Not re-checked

The Fed's note says the 2025 survey was made public October 19, 2026; CARL's earlier notes say 10/9. The date changes no figure. The survey microdata was not opened.
