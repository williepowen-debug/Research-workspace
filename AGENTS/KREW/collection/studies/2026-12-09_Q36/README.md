# Q36: did KRE's underlying bank stocks show a selling footprint after the 12/04 redemption? (run 2026-12-09 00:5x ET)

Defined first: `collection/QUESTIONS.md` § Q36, aacf1f0452; **amendment v2** (null and control filters) 9a1b681118, committed after v1 proved unworkable and before any event or control statistic was computed (disclosed there). Two further fixes before the final run, both disclosed: control B (2025-12-10) lay before the first data pull (2026-07-01), so all 167 holdings were pulled again from 2025-11-01 (`source_full/`, as the definition's year requires); the 11/20 control list named 11/21, a Saturday, replaced by 11/23 (descriptive rows only). Inputs: holdings 12/01 (`../../2026-12-02_holdings/`), Yahoo daily close and volume per holding (`source/`, `source_full/`, fetch logs inside), KRE shares from `../2026-12-09_Q35/source/navhist_kre.xlsx`. Script `q36.py`; output `RESULT.txt`; `pressure.csv`, `null_days.csv`.

**LABEL: INCONCLUSIVE** (no event day reached z_vol 3; 12/03 was over 2).

Pressure = KRE's slice of each stock ÷ its median daily dollar volume (60 sessions to 11/12): median 1.52 days of trading, 90th percentile 1.86, highest CWBC 2.77. Null: 47 ordinary sessions, S_vol mean +0.013 (sd 0.162), S_ret mean +0.057 (sd 0.177).

| Day | KRE | S_vol (pressure vs abnormal volume) | z | S_ret (pressure vs return net of KRE) | z |
|---|---|---|---|---|---|
| **12/03 (order day, Q34)** | −2.09%, 47.4M | +0.405 | **+2.41** | +0.172 | +0.65 |
| 12/04 | −0.37%, 27.7M | +0.070 | +0.35 | +0.156 | +0.55 |
| 12/07 | −1.57%, 17.5M | +0.014 | +0.01 | −0.109 | −0.94 |
| 12/08 (descriptive) | −0.14% | +0.003 | −0.06 | +0.050 | −0.04 |
| 11/19, 11/20, 11/23 (11/20 redemption, refilled) | | +0.12, +0.26, +0.03 | +0.68, +1.53, +0.07 | | +1.39, +1.28, −1.58 |
| Control A, ordinary, 2026-08-27 | −0.31% | +0.247 | +1.44 | +0.325 | +1.51 |
| Control B, heaviest trading with no redemption, 2025-12-10 | +3.46%, 25.0M | +0.011 | −0.02 | −0.208 | −1.50 |

**Reading (interpretive):** on the order day, the stocks where KRE is the largest slice of trading traded unusually heavily (z +2.41, under the bar), and control B shows that heavy KRE trading alone did not do that, which leans toward basket trading tied to the redemption; but **their prices did not suffer**: they did slightly better than KRE (S_ret z +0.65), the opposite of a basket being dumped. Nothing on 12/04 or 12/07. So: some trading in the basket on the break day, **no sign the $869M of bank stock was sold into the market at a price cost**. That leans toward the redeeming dealer holding or hedging the stocks rather than liquidating them, without meeting the bar. **Limits:** one vendor's volume; 47 null days; index, news and the market-wide sell-off also move small-bank volume; a dealer can sell over many days. Moves no odds line (rung 3).
