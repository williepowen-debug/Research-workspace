# 12/08 credit cell and funding print: LIQUID, Wed 2026-12-09

**Launched by:** PROME (session prome-e4) 11:14 ET 12/09 on DOCKET line 1527 (Tier 1, class C6). **Written:** 2026-12-09 from 11:17 ET (`date`). Grades by written letter only; no gate, threshold, score or prediction changed.

## 1. The 12/08 credit cell (FRED first-published, `gate069_legs.py --since 2026-12-07`, read 11:14 ET 12/09)

| Tier | 12/07 | **12/08** | d/d | 15-session (latest-revised, `transmission_check.py --asof 2026-12-08`) |
|---|---:|---:|---:|---|
| HY | 363 | **360** | −3 | +26, 88th pct |
| BB | 217 | **214** | −3 | +18, 87th |
| B | 399 | **397** | −2 | +40, 92nd |
| CCC | 1,364 | **1,359** | −5 | +49, 82nd |
| IG | 96 | **95** | −1 | +5, 87th |
| BBB | 121 | **120** | −1 | +8, 89th |
| B − BB gap | 182 | 183 | +1 | +22, 94th |

Equity, raw closes (yfinance `auto_adjust=False`): S&P 500 7,222.54 [12/07] → **7,257.08 [12/08], +0.48%**; chip index ^SOX 8,991.85 → **8,933.82, −0.65%**; VIX 21.83, MOVE 93.51 [12/08 close].

## 2. Grades, each by its written letter

| Gate / test | Letter (short) | 12/08 grade |
|---|---|---|
| GATE-LIQ-069 L1 | BB > 220 while CCC flat (5-session CCC change within ±15) | **NOT FIRED**: BB 214, 6 bp under; CCC 5-session +6 (flat YES). BB is the binding half |
| GATE-LIQ-069 L4 | a cohort name −15% with HY +5 or more on the session | **NOT FIRED**: HY −3 (NO); worst APLD −1.97% |
| GATE-LIQ-069 total | ANY 1 of 5, leg counted once | legs fired still 3 (L2, L5, L4 of 11/20); no new consequence. L2 12/07 DTCC file owed Thu 12/10 (D:L1497) |
| RED decoupling test | BB new high above 229 with VIX below 35.89, or BB wider on an S&P up day | **NOT MET**: S&P up 0.48% and BB **tighter** by 3; no BB high above 229 |
| GATE-HY-REKILL | HY < 260 on two first-published observations | **NOT FIRED**, 0 of 2 (360, 100 above) |
| GATE-LIQ-076 W3 | MOVE > 85 while VIX < 20 | **NOT MET** 12/08 (VIX 21.83) and 12/09 intraday (VIX 21.27, 11:14 ET). Window 12/01 to 12/14 still 1 of 3 |
| GATE-LIQ-079 | SOFR99 − IORB ≥ +30 on two consecutive non-calendar days arms | **NOT ARMED**: +9 bp [12/08] (99th 3.99, IORB 3.90) |
| GATE-LIQ-072 leg 2 | IG > 94 | IG 95: above the line; the leg FIRED 11/20, consequence taken 11/24; a repeat adds no consequence |
| >320 persistence (WQ-444) | first observation at or below 320.0 resets | continues (360) |

**What the 12/08 day says.** PROME's launch framed 12/08 as the first test of whether credit has started to follow the chip stocks. On 12/08 the chips fell (−0.65%) while the S&P rose (+0.48%), and every credit tier tightened 1 to 5 bp. Credit followed the broad market, not the chips: the reading my 12/08 note favoured (about 60/40 concentration over lag). One day is one observation; it does not move the 60/40 by any rule of mine.

## 3. Funding, 12/08 (NY Fed API, read 11:14 ET 12/09)

| Item | 12/07 | **12/08** |
|---|---|---|
| SOFR (1st / 75th / 99th) | 3.91 (3.86 / 3.96 / 3.99) | **3.91 (3.86 / 3.96 / 3.99)**, volume $3,221B |
| SOFR99 − IORB (IORB 3.90) | +9 | **+9** |
| EFFR / TGCR | 3.89 / 3.89 | **3.89 / 3.89** |
| Standing repo, accepted | $0 (08:15), $0.008B (13:30) | **$0 (08:15), $0.106B (13:30; $0.104B Treasury)**; 12/09 08:15: $0.008B |
| Overnight reverse repo | $0.686B | $0.481B |
| 4-week bill (Treasury daily bill rates, bank discount) | 4.10 | **4.10** (4.10 to 4.13 since 12/01); 13-week 4.26 |

**Plain-words read for Will.** On Tuesday 12/08 the overnight lending market was quiet: banks and funds borrowed against Treasuries at 3.91%, one hundredth over what the Fed pays banks on reserves, and even the most expensive 1% of trades paid only 3.99%. The Fed's emergency-style backstop (the standing repo facility, which lends at 4.00% to anyone who needs cash overnight) lent $106 million all day, which is nothing; at the November month-end it lent $41.7 billion in one day. The warnings he has seen are about the month-end and year-end pinch points, which are real (11/30 was the busiest month-end of 2026), but they faded within four days and nothing on an ordinary day shows a shortage. The next tests are the 12/15 tax and coupon-settlement date and 12/31.

## 4. FOMC 14:00 ET (NEXUS point J3)

NOT READ: the session closed before the decision (the launch said not to wait). The implementation note's reserve-purchase and standing-repo lines are read on Thu 12/10 with D:L1497. PENDING; no pre-grade.

## 5. WQ-864 watch lines (Will 11:09 ET 12/09: no new owner, keep the two lines)

| Line | Level | Reading | State |
|---|---|---|---|
| Strategy's STRC preferred | under $87.06 (its 12/04 low) | $89.79 [12/08 close]; $92.50 [12/09 11:14 ET intraday, +3.0%] | not tripped |
| Treasury bills | jumping beyond hike pricing | 4-week 4.10 [12/08], flat for seven sessions | not tripped |

No evidence today of the crypto fall reaching funding or credit. No packet to PROME under the ruling.
