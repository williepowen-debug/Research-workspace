# RED-FT-06 (VIX < 16 for 5 closes, "managed decline confirmed"): retire or replace. DRAFT recommendation for Will

> **RULED 2026-12-24: WILL_QUEUE 951 A, retire, no replacement** (record `PROME/proposals/2026-12-24_wq951-956-RULED.md`). Encoded at `registry/FALSIFICATION_TRIGGERS.tsv` RED-FT-06. The decision no longer waits for 12/31. The text below is the 12/21 draft, unedited.

**Written:** 2026-12-21 11:40 EST (`date`), RED S85-e, on Will's 12/21 instruction. Due for his decision at the Thu 12/31 review. **FT-06 stays INACTIVE either way. Any replacement activation needs Will's approval; nothing here arms anything.**

## Recommendation: RETIRE FT-06. Register no replacement.

## Why (existing calm-market coverage first)

| # | Fact | Basis |
|---|---|---|
| 1 | **Calm credit is already covered twice:** FT-01 (HY OAS < 280 for 3 closes; a counter-signal recording sustained credit calm, ARMED) and FT-12 (HY OAS < 260 for 3 closes; the falsifier, base rate 0%, ARMED). Credit is the thesis's transmission channel, so calm is most meaningful there | registry, read 12/21 |
| 2 | **FT-06 does not discriminate.** Its condition held in 14–28% of recent windows, against a 5.8% credential. That is why Will's S52 guard (10/14) barred a re-arm without a re-spec | registry `rolling_base_rate`; S52 P6 |
| 3 | **Overlap with FT-01 is partial, so retiring it loses some information.** Of 166 days on which FT-06's condition held (FRED VIXCLS and BAMLH0A0HYM2, 2024-01-25 to 2026-12-18, 750 shared dates), FT-01's condition also held on 39 (23%). In the last 120 dates it was 12 of 18. So "VIX calm while credit is not" is real, mostly from 2024 | RED computation 12/21 |
| 4 | **That residual is still visible.** boot.py prints VIX every session. WL-01 (VIX > 23 for 5 closes) and WL-02 (VIX > 20) stay as display lines. VIOLET owns volatility | docket/WATCHLINES.tsv |
| 5 | **No candidate replacement is selective either:** VIX < 16 for 20 closes held 14.6% of the full sample; VIX < 14 for 5 closes held 10.7% (0% in the last 120 for both). Both are far from the 0% standard FT-12 meets | `base_rate_review.py --candidate`, 12/21 |
| 6 | **Track record:** one graded fire, CORRECT, but against an outcome rule specified retroactively (8/27, after 12 of 20 observations had elapsed). n=1 cannot carry a rate | registry/TRIGGER_OUTCOMES.tsv |

**The counter-case, stated fully.** Retiring FT-06 leaves no registered vol-side way for "managed decline" to gain weight mechanically. FT-06's exit was the one registered move that cost Managed weight on vol (−2, 11/19). So the registry's calm-side instruments become credit-only. The bull side keeps FT-01 and FT-12; the asymmetry is noted, not hidden. **If Will wants a vol leg kept,** the least-bad specific replacement is **VIX < 14 for 5 closes, Managed +2 / Stag −2, exit VIX ≥ 18 for 5 closes, display-only until base-rated below 5% on a 120-observation window.** It does not meet that bar today, which is why RED does not recommend it.

## What retiring means mechanically
- The row's state becomes RETIRED with this file and Will's word cited. The row is kept, never deleted.
- The 11/19 exit and its −2/+2 stay in the record as executed. No weight moves on retirement (nothing is armed).
- `gen_trigger_scan.py --write` regenerates WALTER's scan view.
