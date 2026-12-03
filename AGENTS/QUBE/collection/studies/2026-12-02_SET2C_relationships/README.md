# SET 2C — QQQ's relationships to single names, rates, credit, bitcoin, small caps and breadth (run 2026-12-02)

**Definitions:** `collection/QUESTIONS.md` Q4–Q7, commit 2a9c51e745 (22:48 ET), before any result was read. **Run:** `fetch.py` and `fetch_holdings.py` (22:48–22:5x ET, Yahoo adjusted closes + FRED; saved in `sources/`), then `run.py` offline; full output `result.txt`, tables `Q4_*.csv`, `Q5_*.csv`, `Q6_episodes.csv`. One vendor per leg throughout. Today's holdings are applied backwards (survivorship).
**One fix before results were used:** the first run normalized contribution weights over only the 23 study names, so the contributions did not reconcile with QQQ (−4.29 vs −2.18 pp). `fetch_holdings.py` pulls every A2 holding, and the reconstruction now lands within 0.18 pp (21 sessions) and 0.49 pp (63). The definition is unchanged; this was an implementation error.

## Q4 — single names (as of 12/02)

**Contribution (VULCAN's current-share basis, percentage points of QQQ's move):** over 63 sessions QQQ fell 5.96%. The 16 semiconductor holdings contributed **−6.24 pp, more than the whole decline**; NVDA alone gave −2.80 pp. The other ~84 holdings were net slightly positive (AAPL +0.62, TSLA +0.57, WMT +0.44). Over 21 sessions: semis −3.29 pp of −2.18%. **This correction is a chip correction.**
**Beta and correlation drift (63 sessions vs 2025):** AAPL has decoupled (beta 0.23, correlation 0.33, against 1.00 and 0.73 in 2025), and so has MSFT (correlation 0.35 vs 0.74). WMT runs against QQQ (−0.16). The semis' betas have risen: MU 2.53 (2025 1.94), AMD 2.47 (1.81), INTC 2.46 (1.27), LRCX 2.24 (1.65). QQQ now behaves more like a leveraged chip basket than it did a year ago.
**Lead/lag at QQQ's 34 breaks of a prior 63-session low (2004–2026), SEEN with counts:** AMD broke its own low first in 19 of 34 (median 7.5 sessions early); NXPI 12 of 23; INTC, MRVL 16 of 34. AAPL led least (7 of 34; median +1.5 sessions, i.e. it lags), then AMZN (9 of 34) and META (5 of 20). ⚠️ There is no null baseline: a volatile name breaks its own lows more often, so "led" partly measures volatility, not foresight. KREW ran the same test on KRE with a binomial check and found no name beat chance; QUBE ran no such check, so nothing here is a lead signal.

## Q5 — macro relationships, 2010–2026 by year

| Series | Full-sample corr | Years same sign | Now (63s) | Label | Shape |
|---|---|---|---|---|---|
| 10-year (bp) | +0.19 | 71% of 17 | +0.31 | **REGIME-BOUND** | positive every year 2010–2020; ≤0 in 2021–2024 and 2026; flipped positive again **2026-11-03** (22 flips since 2010; prior negative regime 230 days) |
| 2-year (bp) | +0.11 | 82% | +0.32 | STABLE by the rule, but weak (0.11, near the 0.10 floor) | about zero 2021–2024 |
| Broad dollar | −0.27 | 88% | −0.04 | STABLE | dollar up, QQQ down; currently near zero |
| High-yield spread (bp) | −0.60 | 3 of 3 | −0.75 | STABLE, ⚠️ **3 years only** (FRED serves 2023-12 on) | spread wider, QQQ down; now at its strongest |
| Bitcoin | +0.24 | 77% of 13 | +0.64 | **REGIME-BOUND** | about zero 2014–2019; +0.18 to +0.58 each year since 2020 |
| Small caps (IWM) | +0.79 | 100% | +0.81 | STABLE | |

## Q6 — breadth at rebound points, repairs vs failures (since 2006)

12 past corrections with a rebound point (QQQ ≥10% under its high, then +8% off the low while still ≥5% under): **8 REPAIR, 4 FAILURE (2008, 2018, 2020, 2022). TOO FEW TO SAY** on all three measures (a pre-stated minimum of 5 per arm). Medians: QQEW/QQQ 63s −1.24 (repairs) vs −0.71 (failures); RSP/SPY −0.60 vs −0.15; ex-tech minus SPY +0.24 vs +1.68. The current episode's rebound point is **2026-11-30** (low 608.45, OPEN).
**Today has no precedent in the set:** breadth inside the Nasdaq-100 is narrow (QQEW/QQQ −3.97%, lower than all but three past rebound points: 2011 and 2024 repaired, 2020 failed), while breadth outside tech is the strongest of all 13 (RSP/SPY +4.18%; ex-tech minus SPY +5.97 pp). The broad market is not in a correction; QQQ's chips are.

## Q7 — QQQ's side of KREW's KRE/QQQ re-run (KREW, 12/02 22:47 ET, `AGENTS/KREW/collection/studies/2026-12-02_Q7_kre-qqq-rerun/README.md`)

KREW reports the KRE–QQQ 20-day correlation at **+0.71 on 12/02 (−0.24 on 10/22)**, the lockstep all nine past joint declines started from. Its early-warning table still beats chance by no usable margin. QQQ's side agrees with KREW's caveat and sharpens it: in all nine episodes QQQ was within 3.5% of its high at day 0 (KREW quoting HENRY's 10/23 report), while on 12/02 QQQ is 12.29% under its 759.66 high close of 10/06. QQQ's own decline has already happened. The nine-episode template describes a joint decline that starts from QQQ near its highs, so it does not fit the present state on QQQ's side. Lockstep now says the two are moving together again; it does not say which way. H4 is HENRY's and nothing here moves it. QUBE's own Q5 has the related read: QQQ against the high-yield spread is at its strongest negative correlation of the 3-year record (−0.75), so a credit move would carry QQQ with it.
