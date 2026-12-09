# Q40: did the refills leave a buying footprint in KRE's holdings? (run 2026-12-09 01:2x ET)

Defined first: `collection/QUESTIONS.md` § Q40, cd9b7fb8c8 (PROME overnight round 3, K9). Data and measures: Q38's (no new fetch). Script `q40.py`, output `RESULT.txt`.

**LABELS (by the rule fixed first): December INCONCLUSIVE; November INCONCLUSIVE.** In substance, neither shows buying specific to KRE's banks:

| Day | Role | KRE | Holdings L_h (pct of matched set) | Outside banks L_c | Ratio R (pct) |
|---|---|---|---|---|---|
| 12/07 | creation ordered (+7.90M) | −1.57% | 1.025 (51) | 0.967 | 1.060 (59) |
| 12/08 | session after | −0.14% | 1.094 (**78**, just over the 75th: why INCONCLUSIVE) | **1.370** | 0.799 (**7**) |
| 11/20 | creation ordered (+5.2M) | −1.36% | 1.253 (**92**) | **1.471** | 0.852 (15) |
| 11/23 | creation ordered (+10.0M) | +1.79% | 0.906 (10) | 0.964 | 0.940 (12) |
| 11/24 | session after | +0.32% | 0.795 (10) | 0.949 | 0.837 (11) |
| *12/03* | *redemption (calibration)* | −2.09% | 1.482 (95) | 0.952 | **1.556 (100)** |
| *11/19* | *redemption (calibration)* | −1.79% | 1.130 (74) | 0.892 | 1.267 (89) |
| *11/17* | *redemption (calibration)* | −1.86% | 1.027 (43) | 0.932 | 1.101 (54) |

Matched sets: sessions with KRE's return within ±0.75 points, episodes left out (n 20 to 97).

**Reading (interpretive):** where KRE's holdings traded heavily on a refill day (11/20, and 12/08 by a hair) the large banks outside KRE traded even more heavily, so it was bank-wide trading, not KRE's basket being bought (12/08 was the Goldman conference day Citi fell on its CFO's remarks, GIBBS). **But the calibration rows limit what an absence means:** of three redemption order days only 12/03 shows the footprint; 11/17 and 11/19, redemptions of 5.6M and 7.4M, show little or none. So this test catches only the largest, most concentrated days, and "no buying footprint" is weak evidence that no bank stock was bought. Limits: one vendor's volume; one-day windows (a basket can be assembled over days, or delivered from stock a dealer already holds). Moves no odds line (rung 3).
