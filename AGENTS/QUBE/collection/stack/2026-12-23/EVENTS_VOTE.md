# Stack (Q19), 12/23: the EVENTS vote and how tonight's close is read (fixed before QUBE read the 12/23 close)

**Written before QUBE read QQQ's 12/23 close** (stamp at the foot, from `date`), but after the market closed. **Seen before writing, disclosed:** REGINALD's after-close table (SPY +0.79%, KRE +0.66% against Nasdaq's 12/22 closes), VIOLET's brief (VIX about 15.7, vendor, provisional), VULCAN's 10:40 ET morning prices (Nvidia +0.2%, Applied Materials -3.1%). So an up day for the market was known; QQQ's own close, ^VXN and VIX3M were not. FRED's 12/22 high-yield cell, read by QUBE at the keyed host at 16:33 ET: **3.58, i.e. 358 bp** (12/21 3.57; 12/08 3.60).

## 1. The vote: NEUTRAL

- **Rule (Q19, family 4):** the owning desk's latest dated grade within the past 5 or next 10 sessions.
- VULCAN's latest grade for QQQ's chip holdings is still **MIXED** (Micron, 12/17 16:53 ET); 12/17 is 4 sessions back. MIXED is NEUTRAL. The 12/24 close is its last session in the window.
- VULCAN on the chip export bill (packets of 12/22 16:45 and 12/23 10:43 ET): **NO GRADE** until it becomes law; MIXED if it does. No vote from it.

## 2. The lean's exits, at their own lines (THESIS § 3, fixed 602ce6f241)

| Exit | Before tonight's close | What tonight can do |
|---|---|---|
| Two closes in a row under 657 | none (669.19 on 12/22) | at most a first close |
| One close with VIX3M/VIX under 1.00 | 1.16 on 12/22 | ends the lean if under 1.00 |
| Two HY cells in a row at 365 bp or higher | 358 [12/22]: NOT MET | nothing: the cell is in, 7 bp under |

Line D at 50% or more, or a close under 600.41, re-cuts lower. An up close does not strengthen the lean: no rule says so.

## 3. Other existing rules

| Question | Rule already on file |
|---|---|
| The odds lines | THESIS § 2 rule v1 on the settled close: 5 sessions to 12/31, 15 to 1/15, 42 to 2/25; 12 to 1/12 (QUB-06, beside) |
| Credit vote | 358 against 360 [12/08]: minus 2, so **NEUTRAL** |
| DAY bands EM-QUB-0099 to 0102 | graded on the unadjusted settled close, base 669.19 (two vendors on 12/22) |

## 4. The vendor fault

Yahoo's daily history lacks 12/22 for many tickers. QUBE's running price files already hold their own 12/22 rows and only append, so they are not affected; any fresh history pull (the stack's adjusted closes and VIX pair) is checked for a 12/22 row before its reading is used.

**Written:** Wed Dec 23 16:33:46 EST 2026 (`date`)
