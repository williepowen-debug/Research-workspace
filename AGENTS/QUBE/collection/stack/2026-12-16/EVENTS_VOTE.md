# Stack (Q19), 12/16: the EVENTS vote and what the stack reads after VULCAN's Nvidia grade rolls off

**Written before the 12/16 close** (stamp at the foot, from `date`; the commit is the receipt). **Seen before writing, disclosed:** 14:26 ET intraday quotes (QQQ 639.49, SMH 431.42, VIX 23.39, VIX3M 24.30) and the 12/15 high-yield cell, 391 bp. No 12/16 close.

## 1. The 12/15 reading STANDS: 2 of 4 DOWN, no fire

- **Rule (Q19, family 4):** "the owning desk's latest dated grade on an event affecting QQQ's top holdings within the past 5 or next 10 sessions: adverse DOWN, favourable UP, none or mixed NEUTRAL."
- **Which grade counts:** the LATEST dated one. VULCAN's Nvidia 10-Q grade (adverse) is dated 12/09 17:13 ET; its Oracle grade is dated 12/14 17:45 ET. Oracle is later.
- **Does Oracle qualify as an event affecting QQQ's top holdings?** It is not in the index, so this was the open point. VULCAN, the owner, answers yes (12/15 17:06 ET: Oracle buys this equipment directly, "so its print bears on them") and grades it **MIXED** for Nvidia, Micron, AMD and Broadcom as a group. MIXED is NEUTRAL by the rule.
- **Limits that stay attached:** the vote was QUBE's word on 12/15 and is now the owner's, but VULCAN says it knew MIXED meant no fire when it answered. VULCAN's Nvidia grade "stands, and it is not replaced by Oracle" as VULCAN's research; the vote takes the latest grade, it does not retire the other. Oracle's 10-Q figures (filed after the 12/15 close) are not used for the 12/15 row.

## 2. The 12/16 vote: NEUTRAL

| VULCAN's dated reads now in the window | Date | Lean for QQQ's top holdings |
|---|---|---|
| Nvidia 10-Q | 12/09 17:13 ET | adverse; **last session in the window is 12/16** (sessions 12/10, 12/11, 12/14, 12/15, 12/16) |
| Oracle results and 10-Q | 12/14, 12/15 17:06 ET | MIXED |
| Trump-Xi chips readout and the reported Nvidia China pause (KB-VULCAN-604) | 12/16 | opposite ways, "neither is an enacted instrument"; score unmoved: MIXED |
| Jabil (KB-VULCAN-603) | 12/16 | a supplier read, not a grade on a top holding: no vote |
| Micron, Thu 12/17 after the close | ahead | forward view near consensus, no adverse or favourable grade: no vote |

The latest is MIXED, so the vote is NEUTRAL. **This changes only if VULCAN publishes a new dated grade before the stack is run.** ZHAO's instruction is followed: the Beijing readout is not booked as a policy change.

## 3. After the Nvidia grade rolls off (from the Thu 12/17 close)

**Nothing changes in the count, and the disputed vote disappears.** The DOWN reading of 12/15 needed the 12/09 grade to be in the window. From 12/17 it is out, so both readings give NEUTRAL until VULCAN grades something new. The next grade is Micron's, Thursday night, first counted at the **Fri 12/18** close.

| Family | What keeps it DOWN, or turns it | 12/16 | 12/17 | 12/18 |
|---|---|---|---|---|
| Price | DOWN unless two of three parts turn. Trend needs a close over about 686.75 (+9.6% on 12/16). Flows need an up day of about 75M shares (12/15 traded 39.8M). Chips must beat QQQ by 7.1% in a day to turn the 20-session change | DOWN | DOWN | DOWN |
| Positioning and volatility | DOWN only if negative gamma AND VIX3M/VIX closes under 1.00 (1.017 on 12/15; 1.039 at 14:26 ET 12/16, intraday) | NEUTRAL expected | open | open |
| Credit | DOWN at +15 bp over 10 observations. Cell 12/15 is 391 against 351 [12/01], +40 | DOWN | DOWN if the 12/16 cell is 363 or higher (base 348 [12/02]) | DOWN if the 12/17 cell is 363 or higher (base 348 [12/03]) |
| Events | VULCAN's latest grade | NEUTRAL | NEUTRAL | Micron's grade decides |
| **Count expected** | | **2 of 4 DOWN, no fire** | **2 of 4 DOWN, no fire** | **2 of 4; 3 and a fire if VULCAN grades Micron adverse** |

- **Two ways it can fire DOWN:** the VIX curve closes inverted (any session), or an adverse Micron grade (from 12/18). Either registers one 21-session call by Q19's rule and moves no card, gate or odds line.
- **It cannot fire UP this week:** price and credit would both have to leave DOWN.
- The price thresholds are arithmetic on `collection/prices/QQQ.csv` and the 12/15 adjusted-close file, through 12/15.

**Written:** 2026-12-16 14:28:00 EST (`date`)
