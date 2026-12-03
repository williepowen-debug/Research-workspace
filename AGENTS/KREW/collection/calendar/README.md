# SET 4A, run 2026-12-02: KRE calendar effects, 2006 to 2026

**Rule:** `collection/QUESTIONS.md` § 4A, committed 00a192c0d6 **before** the table. Script `build.py`; output `CALENDAR.tsv` (every reading), `RESULT.txt`, `december_base_rates.csv`. Data: KRE and SPY Yahoo adjusted closes, 5,143 sessions (2006-06-23 to 12/02); one vendor.

## Result: nothing survives the correction

**36 tests** (18 readings × KRE and KRE−SPY). Bonferroni threshold p < 0.00139: **0 survive.** Benjamini-Hochberg at 10%: **0 survive.** The smallest p is 0.088 (turn of month, KRE−SPY). **Every reading is SEEN**: descriptive, not an effect the sample supports.

| Reading | n | KRE median | Share up | Baseline median / share up | p (KRE) |
|---|---:|---:|---:|---|---:|
| Turn of month (daily) | 1,478 | 0.000% | 49.7% | +0.048% / 51.1% | 0.78 |
| Options-expiry week (daily) | 1,200 | +0.071% | 51.9% | +0.023% / 50.3% | 0.81 |
| Quarterly-expiry week (daily) | 401 | +0.054% | 51.6% | +0.035% / 50.6% | 0.81 |
| Rebalance −2..+2 (daily) ⚠️ same dates as quarterly expiry | 395 | 0.000% | 49.6% | +0.040% / 50.8% | 0.49 |
| November (monthly) | 21 | +3.28% | 66.7% | +1.06% / 55.9% (all months) | 0.15 |
| December (monthly) | 20 | +2.16% | 70.0% | same | 0.56 |
| Last 10 sessions of the year | 19 | **+1.73%** | **73.7%** | +0.40% / 53.7% (all 10-session windows) | 0.22 |
| First 10 sessions of the year | 20 | +2.68% | 55.0% | same | 0.61 |

Relative to SPY, the weakest months are April (−2.00%, 25% of years ahead) and May (−1.88%); none survives. Full table in `CALENDAR.tsv`.

**Tax-loss selling:** the literature expects small, beaten-down stocks to be sold into late December and to rebound in early January. KRE's last ten sessions of the year were up 74% of the time (median +1.73%), the opposite direction, and not significantly so. SEEN; no support for a December tax-loss dip in KRE.

## December 2026 as base rates (beside the unscored forward view, not a change to it)

From the first session on or after 12/03 to 12/31, in the 20 years 2006–2025: **median +2.39%, up in 14 of 20 (70%)**; worst −15.38% (2018), best +10.76%. To 1/15: median +3.81%, up 65%. Base rates from 20 overlapping-free yearly cases, one vendor; they do not condition on the present fall, rates or the 12/18 rebalance. KREW's forward view (unscored, `STATUS.md`) stands as written.

**What this does not show:** a tradeable calendar effect; anything about banks.
