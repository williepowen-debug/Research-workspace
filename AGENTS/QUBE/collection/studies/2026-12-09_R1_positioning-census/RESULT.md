# Overnight round 1: results (definitions in `README.md`, committed 1848527c27 at 00:48:30 ET before any result)

**Correction to the README:** its start stamp reads "00:52 EST"; that was typed, not read. `date` read 00:48:29 EST in the same command. The README also says the episode "has already held 11 sessions"; it has held 10 sessions after 11/23 (11/24 to 12/08). Neither changes a definition.

## Q-B. Line D, registered as QUB-05 (run 2026-12-09 00:48 ET)

| | Figure |
|---|---|
| Line | at least one QQQ close at or under $608.45, 2026-12-09 through **2027-02-25** (the 63rd NYSE session after 11/23; 53 sessions) |
| Anchor views (12/08 base 649.73, ^VXN 30.50) | unconditional 31.8% · volatility-matched 51.0% (404 windows) · model 60.5% → **47.8%** |
| **Registered (QUB-05)** | **50%** (rounded by the rule) |
| P12 comparator, weight 0, scored beside | 70.6% (12 of 17); 6 of 8 at today's depth |
| ^NDX check | unconditional 31.4%, matched 42.8% |
| Beside QUB-03 | QUB-03 (608.45 by 12/31) 25% is contained in line D; 50% ≥ 25%: consistent. So, by these odds, about half the chance of a close under the November low falls after year-end |

**Why P12 does not set the number:** THESIS § 2 weighs a QQQ test only if it is INFORMATIVE under the research standard (|z| ≥ 3, a holdout); P12 is not; TERRY's 12/03 check showed a driftless walk at each episode's own volatility predicts 74% for the HIGH-VOL arm, so P12 is mostly volatility arithmetic, which the anchor's model and matched views already carry; and P12 counts from an episode's first day, while this one has held 10 sessions. Its 70.6% is registered beside the line and Brier-scored at 2/25, so the record shows whether it beat the anchor.

Inputs: `inputs/QQQ.csv`, `inputs/VXN.csv`, `inputs/NDX.csv` (copies of `collection/prices/` at the run); transcript `QB_anchor.txt`.

## Q-A. QQQ's positioning beside KRE's (run 2026-12-09 00:49 to 00:53 ET)

**The correction:** QQQ's 252-session high close 759.66 on 2026-10-06 to the 12/08 close 649.73 (−14.47%); low close 608.45 on 11/20. Transcripts `QA_measures_1_3.txt`, `QA_measures_2_4.txt`; scripts `scripts/`; inputs `inputs/invesco/` (issuer files read 00:49 ET, HTTP 200), `sources/` (FINRA), `short_interest_QQQ.csv`, `short_sale_volume_QQQ_daily.csv`, and `collection/options/occ_history_2026-12-09_0050/` (OCC weekly refresh, run tonight).

| Measure | QQQ (QUBE, sources named) | Own-history percentile | KRE (KREW's figures, dated) | Positioned for a fall? |
|---|---|---|---|---|
| 1. Share count | **691.9M on 12/07** (issuer: net assets / NAV); **+2.56% since 9/30** (674.6M, N-PORT net assets / NAV), about **+$11.1B of net creations** through the correction; 12/02 → 12/07 +0.04% | at or above every one of 29 quarter-ends since 2019 (COARSE: no daily history is published) | 12/04: −13.0M shares in one day (−22.2%), the largest fall in State Street's file; no refill by 12/07 (OBS-KRW-112, -103) | QQQ **no** (money came in); KRE yes |
| 2. Short interest | **75.9M shares = 11.0% of shares** at the 11/13 settlement (the 11/30 figure is not out); +7.8% since 9/30; days to cover 1.33 | **about 45th** as a share of shares (29 quarter-ends, median 11.8%, max 16.3% in 2022-09); 89th by raw count, inflated by the fund's growth; days to cover 41st | 112.7% of shares at 11/13, KRE's own **94th** (OBS-KRW-080) | QQQ **ordinary**; KRE extreme |
| 3. Puts | open interest 7.75M (12/01 OCC) → 7.87M (12/07 OCC), +1.6%; put/call OI 1.16 → 1.13. Volume (OCC, 485 days): 20-day put/call **1.08**, 20-day mean put volume 9.43M; correction mean put/call 1.08 vs 1.12 for the whole history | OI: **UNKNOWN** (no history before 12/02). Put/call volume **31st**; put volume 97th (all options volume is high; puts are not a larger share of it); top put day 14.19M on 11/05, the record | 12/08 put/call 4.39, about the **96th** of 506 OCC sessions (cross-vendor); puts +62,747 net open interest in one day, opened at lower strikes (OBS-KRW-107, -108) | QQQ **no extra**; KRE heavy |
| 4. Short-sale share of FINRA-reported volume (a flow, not a position) | 12/01 to 12/08: 48.2, 52.8, 47.0, 46.3, 51.4, **45.2%**; 20-day mean **49.6%** (one-year median 61.1%) | daily 5th to 17th; 20-day mean **second-lowest of 253** (12/07, 49.51%, is the lowest; the script printed "0th" because one value in 253 rounds to 0; corrected 2026-12-09 00:55 ET on PROME's rerun, QUBE reproduced) | 12/02: 62.5% (30th), 20-day 69.1% (64th) (OBS-KRW-015; **stale, 12/02**; KREW has no later reading on file that QUBE found) | QQQ **least of the year**; KRE ordinary on 12/02 |

**Answer:** **QQQ's crowd is far less protected than KRE's, on every measure that can be read:** money has come INTO QQQ through the correction (+2.6% shares), its short interest is ordinary for itself (about 11% of shares, mid-history), puts are a normal share of its options volume, and short selling is about the smallest share of its trading in a year (second-lowest 20-day mean). KRE shows the opposite on all four. **UNKNOWN:** QQQ's put open interest against its own history (no data before 12/02), and QQQ's 11/30 short interest (not yet published).

**What it means (interpretive, weight 0 on the odds by THESIS § 2 rung 3):** KRE's holders have hedged or left; QQQ's have mostly stayed and added. So a further QQQ fall would land on holders who are not hedged, with little short interest to cover on a rebound. That fits a market treating this as a chip correction to buy, not an exit (P4). It does not say which way QQQ goes next. ⚠️ Short-sale volume includes market-maker hedging; the low share may reflect calmer two-way flow rather than fewer bearish bets. One vendor per measure; Yahoo's share count (393.1M on 12/02) disagrees with the issuer's own figures by about 43% and was not used.

## Q-D. QQQ after KRE's largest redemptions (run 2026-12-09 00:53 ET; definition db81db2634 before the run; transcript `QD_result.txt`)

Day 0 = the order day (the session before State Street's count date, KREW Q34). QQQ unadjusted closes. Ordinary QQQ, every session 2004–2026-09 (n 5,707): median 5 sessions +0.50%, 21 +1.72%, 63 +4.40%, worst close inside 63 −3.85%.

| KRE count date (KREW) | KRE fall | QQQ 5s | 21s | 63s | Worst close inside 63 | 21s vs ordinary |
|---|---|---:|---:|---:|---:|---|
| 2020-03-17 | −19.0% | +0.69% | +23.70% | +41.02% | never below day 0 | 100th |
| 2021-06-21 | −12.35M shares | +1.99% | +4.72% | +9.11% | never below day 0 | 75th |
| 2023-03-20 | −11.85M shares | +1.81% | +4.42% | +20.49% | never below day 0 | 73rd |
| 2025-10-17 | −16.8% | +1.77% | +1.48% | +3.55% | −2.39% | 48th |
| 2026-12-04 (today) | −22.2%, record | (order day 12/03; 3 sessions so far) | | | −4.17% so far | — |

Dated from the count date itself instead, the same picture: 21s +17.08%, +4.99%, +4.16%, −0.04%; worst inside 63 −6.41% (2020), the others within −3.02%.

**Sentence:** in all four past cases a record-class exit from KRE came with **no trouble for QQQ**: QQQ was higher 21 and 63 sessions later every time, three of four above its ordinary 21-session median, and it never fell more than about 2.4% under the order-day close (6.4% from the 2020 count date). ⚠️ Four cases, two of them (2020-03, 2023-03) dated near the bottom of a panic that had already happened; descriptive only, no odds line moves.

**Against Q7 (OBS-QUB-063):** they **agree** that banks go first and hardest and QQQ less. They **differ** on the bad branch: Q7's joint KRE/QQQ price declines split into "little" or "a 10%+ QQQ fall" (2008-09, 2010-04, 2020-02, 2022-01), while no redemption case had a QQQ fall at all. A likely reason, interpretive: Q7's episodes are dated at the start of a decline with QQQ near its high, while big KRE redemptions came late, after the selling (2020-03-16 and 2023-03-17 were near the lows). Today fits the redemption pattern's timing more than Q7's: QQQ is already 14.5% under its high. That supports, weakly, the range view's lean that the worst may be in for QQQ, while the four cases are too few to move anything.
