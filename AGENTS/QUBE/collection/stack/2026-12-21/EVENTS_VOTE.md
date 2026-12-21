# Stack (Q19), 12/21: the EVENTS vote, and how tonight's close is read (fixed before the 12/21 close is read)

**Written before any 12/21 close was read** (stamp at the foot, from `date`). **Seen before writing, disclosed:** PROME's launch brief (no 12/21 price); FRED's 12/18 high-yield cell, read by QUBE at the keyed host (api.stlouisfed.org via `FORGE/tools/market-data/fetch.py`) at 16:02 ET: **3.65, i.e. 365 bp** (12/17 3.71; 12/04 3.55). No 12/21 QQQ price seen.

## 1. The vote: NEUTRAL

- **Rule (Q19, family 4):** the owning desk's latest dated grade within the past 5 or next 10 sessions.
- VULCAN's latest grade for QQQ's chip holdings is still **MIXED** (Micron, 12/17 16:53 ET, 614f952b6e; unchanged 12/18 15:57 ET, e0dd20f3fe). 12/17 is within the past 5 sessions. VULCAN's 12/21 commits (bb879ca1f8, 3f0acb4f49: Monarch, PUCT) grade no QQQ holding. MIXED is NEUTRAL.

## 2. How the close is read, existing rules only

| Question | Rule already on file |
|---|---|
| The three-part repair test (THESIS § 3, line 51: "the HY spread back under 365 bp"; written at v4, 5f401a9d62) | two closes over ~657 (MET), VIX3M/VIX over 1.00, high-yield spread under 365 bp. The 12/18 cell is 365: **365 is not under 365, so the credit part is NOT MET on this cell** whatever the close does. All three, or it is not met |
| Back to the lower lean | line D (608.45 by 2/25) re-anchors at 50% or more |
| Neither | NO DIRECTIONAL EDGE stands, whichever way today's close moved |
| The odds lines | THESIS § 2 rule v1 on the settled close: 7 sessions to 12/31, 17 to 1/15, 44 to 2/25; 14 to 1/12 (QUB-06, beside) |
| Credit vote | 12/18 cell 365 against 355 [12/04]: +10, under +15, so **NEUTRAL** (no longer DOWN) |
| Ex-dividend | if QQQ went ex on 12/21, the Yahoo daily Close is unadjusted and the day's change is read both raw and with the distribution added back; bands are graded on the raw close by EM README, with the distribution named beside |

**Written:** Mon Dec 21 16:02:34 EST 2026 (`date`)
