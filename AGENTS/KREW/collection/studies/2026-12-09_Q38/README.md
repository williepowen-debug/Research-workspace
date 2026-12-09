# Q38: on the break, did KRE's bank stocks trade unusually heavily even for a day that size, and more than banks KRE does not hold? (run 2026-12-09 01:0x ET)

Defined first: `collection/QUESTIONS.md` § Q38, 09733a6cd0 (PROME overnight round 2, K7; the written-at stamp corrected to the clock in 93fdf085a9). Inputs: Q36's holdings bars (`../2026-12-09_Q36/source_full/`, Yahoo); the 11 control banks fetched once (`source_control/`, log inside); `../../prices/KRE.csv`. Script `q38.py`; output `RESULT.txt`; table `down_days.csv`.

**Part 1, PROME's figure: VERIFIED.** On 12/03 the typical KRE holding traded 1.511 times its median volume (fixed base 2026-08-20 to 11-12), the 97.5th percentile of 276 sessions; excess dollar volume $1.99B on a normal $4.74B, against the $0.87B redeemed basket. Only expiry and index days ran higher (6/26 3.86, 9/18, 3/20, 6/18, 12/19/2025, 7/23).

**Part 2, LABEL: SOLD IN SIZE** (by the rule fixed first; descriptive, one event):

| Rolling 60-session base | 12/03 | 23 KRE down days of 1.5%+ (median / 75th / 90th) | 12/03 percentile |
|---|---|---|---|
| L_h, median KRE holding | 1.482 | 1.115 / 1.242 / 1.353 | 91 (log z +1.84) |
| L_c, median of 11 banks KRE does not hold | 0.952 | 0.967 / 1.249 / 1.349 | 48 |
| R = L_h ÷ L_c | **1.556** | 1.119 / 1.231 / 1.267 | **100: highest of the set** (next 4/24 1.489; log z +2.24) |

**Reading (interpretive):** on the break the stocks inside KRE traded far more than usual, even for a down day that size, while the large banks outside KRE traded normally. That separates "KRE's basket changed hands" from "all banks traded heavily". With Q36 (no price cost to the most-pressured names) the joint picture is: the basket was traded in size on 12/03, about twice the redeemed amount in excess dollar volume, **and absorbed without a visible price cost**. This revises the plain-words "the bank stocks weren't dumped" from round 1 to "they were traded heavily, but the selling didn't push their prices down relative to KRE".
**Limits:** one event; both z under 3, so not a research-standard result; the controls are mostly large banks with a different investor base; one vendor's volume (Yahoo); the excess also includes ordinary trading on a −2.09% day. Moves no odds line (rung 3).
