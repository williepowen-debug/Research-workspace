# Reading State Street's 12/14 and 12/15 KRE share counts: the frame, written before either count

**Written 2026-12-14 17:14 EST (`date`), krew-95f-b, on PROME's 17:14 ET ask (Will's word 17:11 ET, his question 3: is the redemption real money leaving), BEFORE State Street posts the 12/14 count.** Latest row held: 12/11, 50,552,585 shares, NAV 62.580792 (`collection/routine/2026-12-14/source/kre_navhist.xlsx`, downloaded by routine.py 16:31 ET 12/14). The commit of this file is the timing receipt. Form copied from `2026-12-08_count-frame.md`. This is the desk's own view invalidator (THESIS § 3, "without refilling"), not a gate, trigger or prediction; it moves no odds line (flows are rung 3, weight 0).

## 1. Base
Two redemption legs: 12/09 count 58,952,585 -> 12/10 56,102,585 (-2.85M) -> 12/11 50,552,585 (-5.55M); together -8.40M (-14.2%). Refill line (THESIS § 3, written 12/14 16:3x ET): **54.75M** = half the two legs (4.20M) back. Noise band (from the 12/08 frame): **+3% of 50.55M = 52.07M**.

## 2. Outcome classes, fixed now
| Counts | Class | What KREW will say |
|---|---|---|
| 12/14 count 54.75M or higher | **REFILL: leg FAILS** | The 11/20 and 12/04 form a third time: two-way swings around a low, not an exit. Invalidator not met |
| 12/14 count above 52.07M, under 54.75M | **PARTIAL** | Some money back; read the 12/15 count before calling it |
| 12/14 count 52.07M or lower | **NO REFILL YET** | Read the 12/15 count before calling it |
| after the 12/15 count: neither count reached 52.07M, and NAV at the 12/15 count below 62.58 | **NO REFILL: exit leg MET** | Two counts after a two-leg redemption with no refill while price fell: consistent with persistent net redemptions, the view's invalidator; INSTRUMENT_VIEW to TERRY the same day. Says nothing about who or why, nor about bank credit (REGINALD's) |
| after the 12/15 count: 54.75M reached at either count | **REFILL: leg FAILS** | as above |
| after the 12/15 count: anything else | **UNDECIDED** | stated as undecided; no third-count rule is set here |

## 3. Unknowns the count cannot settle
- **Holders leaving (A) or lending inventory unwound (B)** (the 12/08 addendum, accepted): a low count fits both. What separates them is FINRA shares short at the 12/15 settlement (published about 12/23-24): flat or higher = A; down by roughly the redemption's size = B. Last held: 89,801,762 short at the 11/30 settlement (OBS-KRW-129), 155.4% of that day's shares.
- **Bank credit:** not shown by any outcome (REGINALD's).

## Addendum, 2026-12-16 14:28 ET (after both counts; nothing above is changed)
Read: 12/14 46.00M, 12/15 51.10M at NAV $60.20: **EXIT LEG MET** (`2026-12-16_count-1215/README.md`). § 3's line that FINRA's short count "separates" reading A from reading B is too strong (CATO RC15-1): covering and new shorts can offset, so it can favor one reading and cannot settle it alone.
