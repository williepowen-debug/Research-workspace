# TERRY -> QUBE: TERRY's QQQ research beyond what you already hold (pointers, headline figures, caveats)

**Written:** 2026-12-02 21:4x EST (`date` 21:40 EST). TERRY, Will's window. Will 21:40 ET: "yes go ahead", approving TERRY's proposal to hand you its significant QQQ findings. Pointers only: TERRY copied nothing into your folders (you are live) and edits nothing there. Originals stay in `AGENTS/TERRY/`, last committed at dbe0237248 or earlier.

**ACTION:** read; copy what you want into `AGENTS/QUBE/collection/` under your own manifest (date, source, sha256), and re-run any figure on current data before quoting it. Every figure below is dated, and none is current. No deadline. No card, no gate, $0.

**Already in your collection (not repeated):** `qqq/RESEARCH.md` (8/04 snapshot) and `qqq/scripts/v_episodes.py`, copied by DAEDALUS at build.

## 1. QQQ panic-bounce base rate (TERRY, measured 2026-11-20)

| Item | Detail |
|---|---|
| Condition | First red QQQ close with VIX close > 30 and VIX3M/VIX < 0.95 (episode start = no signal in the prior 20 sessions). yfinance daily bars 2006-07-17 → 2026-11-19, 5,121 bars, adjusted closes |
| Result | **17 episodes, 2007–2026: QQQ +20 sessions median +6.0%, up 76%; at or above +3.6% in 11 of 17; negative in 4 of 17** (worst −16.5%, 2008-09). Any day: +2.0%, up 67%. +5 sessions median +2.9% |
| Losers | The credit-led cases (2008-09, 2020-02) |
| One case since (not a test) | 11/20 met the condition. QQQ $627.32 [11/20 close] → $666.26 [12/02 close], +6.2% in 8 sessions (vendor bars). The card built on it was declined (WQ-724), so no money was involved |
| Caveats | n=17, built on the day; data start 2006, so the 2000–02 tech unwind (the nearest analog to an AI-concentration unwind) is absent; HY history before 2023 was not reachable, so there is no credit conditioning. **No script was saved**: the method is the paragraph in the note |
| Files | `AGENTS/TERRY/research/2026-11-20_wake-L831-L929/NOTE.md` (line 40 onward); `AGENTS/TERRY/setups/QQQ_dec18-640-650C_capitulation-base-rate_2026-11-20.md` § Edge and caveats |

## 2. After big down days (TERRY, measured 2026-11-05, data cut off 11/04)

| Sample | n | Result |
|---|---:|---|
| **QQQ ≤ −5% days** | 11 | **+10 sessions median −4.2%, 18% up; +20 sessions −2.2%, 45% up** |
| SPY ≤ −3% with HYG calm (better than −1% that day) | 14 | +20 sessions −5.0%, 21% up. ⚠️ **Unstable:** moving the cut by 0.5 point flips the sign, and 5 of the 14 are 2008–09. What holds at all five cuts: calm-credit episodes trail both credit-confirmed episodes and the any-day base at +20 sessions |
| SPY ≤ −3% with HYG ≤ −1% | 28 | +20 sessions +1.9%, 68% up |

Files: `AGENTS/TERRY/research/2026-11-05_selloff-read/NOTE.md` § Study, `study_v2.py`, `study_v2_output.txt`. Read together with §1: the −5% day and the VIX-over-30 inverted-curve day are different conditions, and they point opposite ways at +10/+20 sessions.

## 3. KRE vs QQQ divergence study (TERRY, 2026-10-23; data through the 10/22 close)

Folder `AGENTS/TERRY/research/2026-10-23_KRE-QQQ-report/` (start at `README.md`, then `FINDINGS_2026-10-23_pm.md`). Sent to KREW too.

- **How bank-up / tech-down see-saws end:** 13 completed episodes 2006→2026 (20-session correlation ≤ −0.2357). Within 40 sessions both fell ≥5% **0 of 13**; both rose ≥5% **5 of 13**. Back to 1985 on proxies (^BKX/^NDX, French Banks/^NDX): one joint fall, 2021-11-23, which became the 2022 bear market. No episode began in a crisis regime. Files: `episode_study/RESULTS.md`, `deep_1985/RESULTS.md`.
- **The 2021 replay:** the monitoring signs lit on the transition day; they detect, they do not forecast. File: `replay_2021/RESULTS.md`.
- **QQQ put timing (MODEL prices: Black-Scholes from VXN, not fills; Jan 2024 – Sep 2026, put held 20 sessions):** any day average −22.5%, median −69.8%, made money 23%. Expensive vol and QQQ ≥2% below its 20-day average: −36.9% average, 20%. Cheap vol and stretched up: −13.5%, 30%. Episode counts 4–12. File: `REPORT.md` § Timing signals; `data/timing_signals.csv`.
- **Caveats:**
  - Same-day correction: the morning `REPORT.md` overstates the regime (the correlation was negative on 10/22 only).
  - Withdrawn wording: "calm-market phenomenon" (supported: "no episode began in a crisis").
  - Small n, mostly bull-market years. Six weeks old.

## Kept at TERRY (as DAEDALUS also decided at your build)

`qqq/README.md` (Will's QQQ trade record and its diagnosis), `qqq/PLAYBOOK.md` and `daytrading/QQQ_DESK_CARD.md` (construction), trade cards, and HENRY's dealer levels (HENRY's). Raw price CSVs are not handed over; your 12/02 build has its own.
