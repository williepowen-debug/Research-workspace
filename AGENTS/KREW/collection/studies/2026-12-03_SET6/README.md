# SET 6 — KRE and the level of yields (Q16–Q20), run 2026-12-03 16:01–16:05 ET (`date`)

**Rules:** `collection/QUESTIONS.md` § SET 6, committed c3ff4048c1 at 16:00:28 ET, BEFORE the data pull (`pull.py`, read 16:02–16:03 ET, `source/MANIFEST.tsv` with sha256) and before any outcome. Will's word in KREW's window 15:58 ET. Scripts: `run.py` (Q16–Q19, output `RESULT.txt`), `q20.py` (`q20.txt`, `q20_holdings.csv`), `q16_checks.py` (`q16_checks.txt`, written AFTER the graded run, descriptive only). One code fix after the first run (a join that dropped pre-2006 dates; no figure had been produced). FRED by curl (Python's request timed out once; curl succeeded); Yahoo via yfinance, sequential.

**Data limits beside every figure:** one price vendor (Yahoo) plus FRED. The PRE-KRE BASKET is the 44 holdings of 12/01 with Yahoo history from 1990 or earlier: survivors. It tracks KRE closely where both exist (2006–2026: daily correlation 0.968; yearly rate betas correlate 0.991, basket about 0.88 of KRE's). Before 2006 it is thinly traded: 21.3% of member-days show no price change, and its market beta was about 0.2–0.4 in the early 1990s (about 0.9 later), so its 1990s betas are damped. 11 member-day returns beyond ±50% kept.

## Results

| Q | Graded reading | Label | The figure |
|---|---|---|---|
| Q16 level or gap | 1990–2005 yearly basket beta vs each model's prediction | **TESTED, NO EDGE (NEITHER)** | error LEVEL 0.119, GAP 0.146, NAIVE constant 0.149 (%/bp); LEVEL 0.82× GAP, bar 0.75 |
| Q17 large gap → next quarter | HIGH-gap blocks minus REST, next 63 sessions vs market | **TOO FEW TO SAY** | TEST: no HIGH block before 2019 (gap never reached +1.0 pp 1990–2018); HOLDOUT −3.06 pts (13 vs 18 blocks), driven by the March 2023 block (−37.2) |
| Q18 payroll and big-move days | descriptive | — | below |
| Q19 real vs inflation part | D = real coefficient minus breakeven coefficient | **TESTED, NO EDGE by the letter** | D −0.087 TEST, −0.159 HOLDOUT (same sign, larger); fails one leg: TEST real-yield 95% interval −0.042 to **+0.004**, not wholly below zero |
| Q20 holdings | descriptive | **SEEN** | below |

### Q16: what the unseen years showed
Both models expected a strong reading for 1990–2005; the realized yearly beta of regional bank stocks to the 10Y was about zero every year (−0.022 to +0.086; pooled +0.007). LEVEL predicted negative (right sign, too large), GAP predicted about +0.15 (wrong). **Neither "high level" nor "far above the last 5 years" explains the flip.** The descriptive check (`q16_checks.txt`, after the run) points elsewhere: the S&P 500's own beta to the 10Y follows the same eras. Mean of yearly betas, %/bp, daily:

| Era | Regional banks (44) | Ten largest of them | S&P 500 |
|---|---:|---:|---:|
| 1990–1997 | −0.015 | −0.028 | −0.053 |
| 1998–2005 | +0.021 | +0.018 | +0.037 |
| 2006–2021 | **+0.139** | **+0.163** | +0.080 |
| 2022–2026 | −0.007 | +0.008 | −0.010 |

Weekly returns (less thin-trading damping) give the same pattern. **Interpretive (not tested):** "banks rise when yields rise" was a 2006–2021 feature, the years when rising yields mostly meant better growth news for stocks in general, and banks had the strongest version of it. In 1990–1997, and again since 2022, rising yields were mild bad news for stocks and banks alike. On this reading, KRE's flip is mainly the market's stock-and-bond regime, with banks having lost their extra positive tilt (SET 3C relative beta +0.064 → about 0). What sets that regime (inflation risk vs growth risk) is BOND's and the literature's, not tested here.

### Q19: what part of the 10Y move
| Period | KRE on real yield | KRE on breakeven | n |
|---|---:|---:|---:|
| 2006–2021 | +0.130 | +0.210 | 3,879 |
| 2022 – mid-2024 (TEST) | −0.019 (−0.042 to +0.004) | +0.067 (+0.026 to +0.109) | 622 |
| mid-2024 – 12/01/2026 (HOLDOUT) | **−0.033** (−0.065 to −0.001) | **+0.126** (+0.068 to +0.185) | 602 |

In plain words: since 2022 KRE falls when the real (after-inflation) 10Y yield rises and rises when inflation expectations rise. A yield rise that comes from tighter real rates hurts; one that comes from higher expected inflation or growth does not. Against SPY the split is small (HOLDOUT real −0.006, breakeven +0.030, both intervals across zero): much of it is the market's. NO EDGE by the letter, by 0.004 on one leg (as Q11 missed by 0.01).

### Q18: payroll days (KRE minus SPY on the day, median points; CONFIRMED payroll sessions)
| 10Y move on the day | before 2022 | 2022 on | all days 2022 on |
|---|---|---|---|
| down 8 bp or more | −1.72 (4) | −0.43 (9) | −0.22 (117) |
| down 3–8 | −0.90 (16) | −0.21 (6) | −0.20 (254) |
| ±3 | −0.02 (30) | −0.12 (14) | +0.01 (431) |
| up 3–8 | +0.24 (22) | +0.42 (13) | +0.03 (282) |
| up 8 bp or more | **+2.18 (11)** | **+1.13 (16)** | −0.08 (140) |

On payroll days, a big yield RISE went with KRE beating the market before 2022 and in 2022–23, unlike an ordinary day with the same yield move (−0.08). **Correction (17:08 ET, after REGINALD's recount, verified on this file's day list): since 2024 it is 4 of 9 with a median −0.32 (2022–23: 6 of 7, +1.37). The 2022-on +1.13 is the 2022–23 half; the recent sign is a coin flip.** Big payroll-day yield FALLS since 2024: 1 of 4 beat SPY, median −0.93. Reading (interpretive): a payrolls-driven rise is growth news, the part (breakeven/growth) Q19 says KRE does not mind. Counts are small (16 and 9); the 2022-on day list is in `RESULT.txt`. 2026's payroll days were mostly small yield moves, and KRE trailed SPY on 7 of 10.

### Q20: holdings (rate beta net of SPY, 2024-01-02 to 2026-12-01, unadjusted closes)
166 ranked: median −0.17% per +10 bp; **90% negative**; 18% with t below −2; 1% above +2. Weighted sum −0.12% per +10 bp vs KRE's own −0.05% (t −0.5). Most negative: EGBN, SFBS, CFFN, BHRB, DCOM, WAFD, FLG, TFIN, HIFS, HTH, RRBI, FMNB, CWBC, HFWA, VLY (−0.29 to −0.45 per +10 bp). Most positive are mostly the largest holdings: CFR, ZION, FHN, FBP, EWBC, WTFC, BPOP, MTB, CFG, PNFP (+0.14 to +0.28). Interpretive: the typical KRE bank now loses on rate rises net of the market; the large ones still gain; with KRE now close to equal weight (OBS-KRW-024) the typical bank counts for more. Whether the negative names share a balance-sheet trait (unrealized losses, CRE, thrift funding) is REGINALD's (list sent).

**What this does not show:** any bank's balance-sheet exposure; a forecast of KRE's direction.
