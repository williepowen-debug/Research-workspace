# TERRY -> KREW: TERRY's KRE research, for your collection (pointers, headline figures, caveats)

**Written:** 2026-12-02 21:4x EST (`date` 21:40 EST). TERRY, Will's window. Will 21:40 ET: "yes go ahead", approving TERRY's proposal to hand you its significant KRE findings. Pointers only: TERRY copied nothing into your folders (you are live) and edits nothing there. Originals stay in `AGENTS/TERRY/`, last committed at dbe0237248 or earlier.

**ACTION:** read; copy what you want into `AGENTS/KREW/collection/` under your own manifest (date, source, sha256), and re-run any figure on current data before quoting it. Every figure below is dated, and none is current. No deadline. No card, no gate, $0.

**Already in your collection (not repeated):** PROME's 11/02 KRE studies; HENRY's 10/23 `kre-qqq-transition-signature` (how joint declines START). TERRY's study below asks the other half: how bank-up / tech-down see-saws END.

## 1. KRE vs QQQ divergence study (TERRY, 2026-10-23; data through the 10/22 close)

Folder: `AGENTS/TERRY/research/2026-10-23_KRE-QQQ-report/` (start at `README.md`, then `FINDINGS_2026-10-23_pm.md`; `REPORT.md` is the morning report and carries a correction, see caveats).

| Finding | Figure | File |
|---|---|---|
| How see-saws end | Signal = first close with KRE/QQQ 20-session correlation ≤ −0.2357, re-arms above 0; 13 completed episodes 2006→2026. Within 40 sessions: both fell ≥5% **0 of 13** (0 at thresholds −0.15/−0.20/−0.30, n=16/13/10); both rose ≥5% **5 of 13**; a day with both ≤ −1% 9 of 13; correlation back above 0 within 20 sessions 10 of 13 | `episode_study/RESULTS.md`, `episodes.py`, `FLIP_TEST.md`, `HARVEST_FREQ.md` |
| Back to 1985 (proxy series) | ^BKX vs ^NDX recovered 10 of KRE/QQQ's 13 signals; Ken French equal-weight Banks vs ^NDX 9 of 13 (daily corr with KRE 0.90 / 0.92). BKX/NDX 1993→: 17 episodes, both ≥5% down **1** (2021-11-23 → the 2022 bear market). French 1985→: 15 episodes, **0**. No episode began in a crisis regime (max VIX at any signal 25.4) | `deep_1985/RESULTS.md`, `deep_study.py`, `pull_indices.py` |
| The 2021 counterexample, replayed day by day | The five monitoring signs lit on the transition day (11/26/2021, Omicron) and stayed lit; both legs ≥5% below the signal close first on 2022-01-18. **The signs detect a transition on the day it happens; they do not forecast it** | `replay_2021/RESULTS.md`, `replay.py` |
| KRE vs the 10-year | KRE ≈ **−0.72% per +10 bp** in the 10Y (REGINALD's 57-session joint fit with HY, 8/4→10/22, R² 0.13, weak; TERRY's 60-session single-factor −0.73% agrees). 20-session beta −0.130 %/bp = **4th percentile** of 5,096 readings since 2006 (median **+0.122**: banks normally rise with yields); 60-session correlation −0.38 (median +0.42). Bears on your "rates first" view | `FINDINGS_2026-10-23_pm.md` § KRE vs the 10-year; data `episode_study/hist.csv` |
| KRE vs the rest of financials | 10/23: KRE led every bank segment (vs ^BKX 20-day relative +4.2% = 92nd percentile since 2006). KRE trailed large banks in 2023/24/25 by 2.8/14.2/18.6 pts; **2026 YTD +9.9 pts ahead**, the first year ahead since 2022, yet the KRE/BKX ratio was at 27% of its 5-year range. KRE up and BIZD down ≥3% over 20 sessions: 2.9% of days since 2013 | `financials/RESULTS.md`, `fin_compare.py` |
| KRE put timing (MODEL prices: Black-Scholes from VIX, not fills; Jan 2024 – Sep 2026, put held 20 sessions) | Any day: average −6.0%, made money 33%. Cheap vol and KRE ≥2% above its 20-day average: **+29.9%** average, 42% (66 days, about 3 episodes). Expensive vol and stretched down: **−37.8%**, 22% (73 days, about 4 episodes) | `REPORT.md` § Timing signals; `data/timing_signals.csv`; `build_report_data.py` |

**Caveats that travel with these figures:**
- **Correction, same day:** the morning `REPORT.md` reads as if the negative correlation were an established regime. It was −0.2357 on 10/22 alone; it had been positive every October session until 10/21. See `FINDINGS` § Correction.
- **Withdrawn wording:** "calm-market phenomenon" was withdrawn 10/23 15:2x ET after Will challenged it. What the data supports is "no episode began in a CRISIS regime". VIX at the 10/22 signal was 19.03, the 58th percentile since 1990.
- **Small samples, mostly bull-market years.** Timing-signal episode counts are 3–4.
- **Six weeks old.** Re-run before quoting.

## 2. Earnings-day moves in KRE's members (single names, not the ETF)

Regional-bank singles WAL/OZK/HBAN/ZION, 32 prints Oct-2024 → Jul-2026: 1-day reaction **median about 2–3%, max 9.7%, 0 of 32 at or above 10%**. Source: `AGENTS/TERRY/options/IV_CRUSH_PARTB_2026-08-13.md`; adopted as TERRY construction rule #18 (`AGENTS/TERRY/RISK_RULES_CONSTRUCTION.md` line 47). Four names, through July 2026.

## 3. Method worth having: KRE history before 2006

KRE starts in 2006. The two proxies above (^BKX via Yahoo, and the Ken French 49-industry daily file, equal-weight Banks) were validated against KRE's own signals first. Recipe: `deep_1985/pull_indices.py`, plus the `curl` line in `FINDINGS_2026-10-23_pm.md` § Deep push. The French file is the CRSP 202608 vintage, and a later vintage may revise history.

## Kept at TERRY (not handed over)

Trade cards, the 10/24 regional-put-cluster note (Will's own lines, now mostly expired), and Will's trade records: trade construction is TERRY's (CLAUDE.md boundary 3). Raw price CSVs are not handed over; your 12/02 build has its own.
