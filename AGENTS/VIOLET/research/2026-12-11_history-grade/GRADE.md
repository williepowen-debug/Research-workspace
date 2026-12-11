# 12/11 wake: VIO-PRED-12 and -13 on Cboe History, the +30% and inversion lines on History, 12/11 close

**Session:** violet-5b, PROME spawn (prome-5b), Tier 1 due-row wake on D:L1463 and D:L1464. Fri 2026-12-11, started 16:03 ET (`date`).
**Fetch:** Cboe daily-prices History CSVs, one pull each, client `research-bot/1.0` (the desk's standing client, unchanged), 16:03:57 ET 12/11; all HTTP 200, no challenge. Excerpts (header + last 10 rows, with full-file size and sha256) in `raw/`. File stamps (Last-Modified): VIX 21:21 ET 12/10; SKEW 21:10 ET 12/10; VIX9D, VIX3M, VIX6M, VVIX 17:30 ET 12/10; COR1M 17:30 ET 12/10. So the VIX row for 12/10 posted between my 18:00 ET look and 21:21 ET on 12/10.
**Letters:** `research/2026-12-04_nvda-nt10q-payrolls/GRADE.md` §6 (frozen 12/04). Series = `VIX_History.csv` CLOSE, first published; a VIX row without companion rows is a holiday phantom.

## 1. VIO-PRED-12: FALSE (FALSIFIED)

| Read | Value | Line | Verdict |
|---|---:|---|---|
| `VIX_History.csv` row `12/10/2026` CLOSE | **26.23** | strictly under 20.00 ⇒ TRUE | **FALSE** |
| Companion rows 12/10 (VIX9D 28.34, VIX3M 25.83, VIX6M 25.84, VVIX 115.52, SKEW 140.11) | present | phantom test | a real session |

- Made at **40%** on 12/04. Brier **0.16**. The vendor TICK close (26.3) pointed the same way; the grade is the History row, not the tick.
- Why it failed: the 12/10 session ran from a low of 19.89 (09:41 ET, under the line) to 26.53 (13:40 ET) in a chip-led correlation shock (KB-VIO-434). The letter's own "why mine differs" column had priced the scheduled events as a reason to sit under the 53% base rate; the event that mattered was unscheduled.

## 2. VIO-PRED-13: TRUE (CONFIRMED)

| Session | VIX CLOSE (Cboe History) | ≥ 25.00? |
|---|---:|---|
| Mon 12/07 | 23.26 | no |
| Tue 12/08 | 21.83 | no |
| Wed 12/09 | 20.73 | no |
| Thu 12/10 | **26.23** | **yes** |
| Fri 12/11 | not published at 16:03 ET 12/11 | not needed |

- Published rows: 12/07 to 12/10. **The 12/11 row is not needed:** the letter is "highest close at 25.00 or higher", so one qualifying close settles TRUE and no later row can undo it.
- Made at **25%** (the base rate). Brier **0.5625**.

## 3. +30% in 5 sessions with credit flat (🔴 HENRY, RED): **NOT MET; the VIX leg met, the credit leg did not**

| Leg | Start | End | Change | Line | Grade |
|---|---:|---:|---:|---|---|
| VIX (Cboe History) | 18.46 [12/03] | 26.23 [12/10] | **+42.09%** | over +30% in 5 sessions | MET |
| HY OAS (FRED BAMLH0A0HYM2) | 348bp [12/03, first published 12/04, my cache commit 37d22c175a] | **376bp [12/10, read 16:04 ET 12/11, first day the cell is on FRED]** | **+28bp** | no wider than +25bp (≤ 373bp) | **NOT MET** (credit widened) |

- Five sessions 12/04, 12/07, 12/08, 12/09, 12/10 on both legs.
- ⚠️ Basis of the 376: FRED's graph CSV on the cell's first day; my 12/10 16:19 ET cache commit (c1e0d24711) ends at 12/09, so 376 is the first value I have seen for 12/10. I did not query ALFRED's initial-release vintage (INFERRED first-published). LIQUID owns the figure.
- **Meaning, and a correction to my 12/10 read.** On 12/10 I wrote that credit had not joined (HY 365 [12/09], HYG −0.5%). The 12/10 cell says it did: **+11bp on the day to 376**, which is also the 11/20 peak level (KB-VIO-406). So 12/10 is not a clean "vol moved alone" (Path B) day. HY 376 also meets the "first-published HY 370 or more" item on my 12/10 what-would-change-my-mind list. The closed KB-VIO-328 watch is not reopened (precedent 11/23, KB-VIO-406). Credit widening of 28bp in a week is small next to the thesis's 100bp size condition; it is a join, not a credit event.
- Other buckets 12/10 [FRED, my pull]: CCC 13.81 (13.59 [12/08]), B 4.17, BB 2.27, IG 0.97.
- Window ending 12/11: base 21.67 [12/04]; needs a 12/11 close of 28.17 or more. Not met on the tick (section 6).

## 4. VIX3M/VIX inversion (🔴 LIQUID, HENRY, peak-marker): **MET on History**

| Date | VIX3M | VIX | VIX3M/VIX | Grade |
|---|---:|---:|---:|---|
| 12/09 | 22.08 | 20.73 | 1.0651 | not inverted |
| **12/10** | **25.83** | **26.23** | **0.9848** | **INVERTED** |

- Read as a peak marker, not an onset (553 events, 2.2% hit rate for +50% follow-through, mean −5% forward; KB-VIO-034). VIX9D/VIX **1.0804** [12/10].
- Broadcast through NEXUS_BRIEF CROSS-DOMAIN (not acute; no outbox file).

## 5. Cboe History 12/10 against my TICK row

`backfill.py --spot-only --spot-days 10`: 2892 cells agreed, **6 corrected**, 12/10 stamped SETTLE.

| Series | TICK (12/10 16:17 ET) | History | Diff |
|---|---:|---:|---:|
| VIX | 26.30 | **26.23** | −0.07 |
| VIX9D | 28.54 | 28.34 | −0.20 |
| VIX3M | 25.84 | 25.83 | −0.01 |
| VIX6M | 25.79 | 25.84 | +0.05 |
| VVIX | 115.68 | **115.52** | −0.16 (120 line NOT MET) |
| SKEW | 137.02 (carried 12/09) | **140.11** | +3.09 (back over 140) |
| COR1M | 26.19 | **26.25** | +0.06 (over 25 on one History close) |

## 6. 12/11 close (vendor TICK, read 16:32 ET; Cboe History not posted, it grades)

| Series | 12/11 TICK | 12/10 History | Change |
|---|---:|---:|---:|
| VIX | **23.25** | 26.23 | **−11.4%** |
| VIX9D / VIX3M / VIX6M | 23.29 / 24.22 / 24.89 | 28.34 / 25.83 / 25.84 | |
| VIX3M/VIX | **1.0417** (not inverted) | 0.9848 | inversion lasted one History close |
| VIX9D/VIX | 1.0017 | 1.0804 | front premium mostly out after the NVDA 12/11 expiry |
| VVIX | 106.25 | 115.52 | 120 line not met |
| COR1M | 22.11 | 26.25 | under 25: the "two closes over 25" test fails on the tick |
| VX Z6 / F7 settle (Cboe settlement CSV, 12/11) | **23.2551 / 22.6516** | 24.7949 / 23.4098 | M1:M2 **−2.60%** (was −5.59%), still backwardation |
| SKEW | not published for 12/11 (140.11 is 12/10) | 140.11 | |
| MOVE | 87.61 (yfinance only, UNCORROBORATED) | 86.07 | |
| SPY / QQQ / NVDA / HYG (vendor, 16:22 ET) | 705.36 (+0.26%) / 640.57 (+1.26%) / 127.53 (+1.56%) / 76.12 (+0.22%) | | HENRY owns index; context |

- **Read:** the fade started on day 2. The curve is back in contango at 3 months, the correlation premium is coming out, and the December future settled 23.26, about where spot closed. HYG up a little on 12/11; FRED's 12/11 HY cell posts next week.
- Window for the +30% row ending 12/11 (base 21.67 [12/04]): +7.3% on the tick. NOT MET.

## 7. The 12/10 "what would invalidate the fade view" list (sent to TERRY 12/10), checked

| Item | State | Basis |
|---|---|---|
| First-published HY OAS 370 or more | **MET: 376 [12/10]** | FRED, read 16:04 ET 12/11 |
| VVIX closing over 120 | not met | 115.52 [12/10 History], 106.25 [12/11 TICK] |
| COR1M over 25 on two closes | one close (26.25 [12/10 History]); 12/11 tick 22.11 | not met on the tick |
| VIX3M/VIX under 1.00 on two Cboe closes | one close (0.9848 [12/10]); 12/11 tick 1.0417 | not met on the tick |
| MOVE rising with yields | MOVE 87.61 (+1.8%, yfinance only); yields not read | not established |

One of five met, and it is the credit one. The 12/11 tape moved the other way (VIX −11%). Forward view, unscored, to the 12/16 expiry close: **23 or lower about 50%** (was 45% for 21-23), **23 to 28 about 40%** (unchanged), **28 or higher about 10%** (was 15% for 30+). Why: the futures price 12/16 at about 23.3 and the curve has normalized; against it, credit widened on 12/10 and its 12/11 cell is not out. What would change my mind: HY's 12/11 cell at 380 or more; a VIX close back over 26; VIX3M/VIX under 1.00 again.
