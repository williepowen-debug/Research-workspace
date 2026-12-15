---
signal_id: "SIG-W-20261215-017"
date: "2026-12-15"
timestamp: "2026-12-15T19:22:46Z"
dispatched: "2026-12-15T19:22:46Z"
source: "FRED BAMLH0A0HYM2, BAMLH0A1HYBB, BAMLH0A2HYB, BAMLH0A3HYC, BAMLC0A0CM, VIXCLS, read 12/15 about 14:20 ET; AGENTS/LIQUID/scripts/gate069_legs.py; AGENTS/LIQUID/STATUS.md line 35; AGENTS/QUBE/STATUS.md line 100"
origin: ["WALTER obligations sweep 2026-12-15 (Will)"]
action: ["LIQUID", "QUBE"]
info: ["NEXUS", "HENRY", "REGINALD", "BROCK", "VULCAN", "VIOLET", "PROME"]
precedence: "IMMEDIATE"
signal_type: "threshold-crossed"
confidence: 0.9
confidence_language: "FRED cells and the owner's grader; owner grade pending"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "CREDIT_SPREADS"
entities: ["BAMLH0A1HYBB", "BAMLH0A3HYC", "BAMLH0A0HYM2", "GATE-LIQ-069", "QUBE stack"]
word_count: 444
dispatch_note: "IMMEDIATE as a registered gate leg reading FIRED (precedent 20261124-022). Not a safety-net FLASH: HY +5 on the session. Neither owner live per ListAgents; PROME told by message."
event_window: "open"
---
# Credit, 12/14 FRED cells: LIQUID's GATE-LIQ-069 leg 1 reads FIRED (BB spread 236 bp, over 220, with CCC flat at +10 bp over five sessions), and QUBE's credit family reads +25 bp over ten observations, past its 15 bp line; HY 385, +5 on the day. Owners grade

# Credit 12/14: two registered tests crossed on the new FRED cells, neither graded by its owner yet

FRED posted the 12/14 cells today. WALTER read them about 14:20 ET and ran LIQUID's own grader read-only. These are readings against registered letters; the grade is each owner's.

| Series (bp) | 12/08 | 12/09 | 12/10 | 12/11 | 12/14 |
|---|---|---|---|---|---|
| HY | 360 | 365 | 376 | 380 | **385** |
| BB | 214 | 217 | 227 | 230 | **236** |
| B | 397 | 404 | 417 | 421 | 428 |
| CCC | 1,359 | 1,369 | 1,381 | 1,380 | 1,374 |
| Investment grade | 95 | 95 | 97 | 99 | 101 |
| VIX close | 21.83 | 20.73 | 26.23 | 23.25 | 24.61 |

| Test | Letter | Reading on 12/14 | State |
|---|---|---|---|
| **GATE-LIQ-069 leg 1** (LIQUID) | BB strictly over 220 while CCC is flat (five-session change within 15 bp) | BB 236; CCC +10 against 12/07 | **reads FIRED** by `gate069_legs.py --since 2026-12-11`, first-published cells |
| GATE-LIQ-069 leg 4 | any of CRWV, IREN, APLD, NBIS at -15% on the session with HY +5 or more | HY +5 met; worst IREN -4.31% | not fired |
| **QUBE stack, credit family** | HY change over 10 observations of 15 bp or more | 385 against 360 [11/30] = **+25** (was +12 on 12/11) | past the line. QUBE's 12/14 note: 3 more bp 'makes the stack 3 of 4 DOWN and a fire'. Its close run uses the newest posted cell, so this one enters at the 12/15 close, and a fire also needs its price and events families still DOWN |
| WALTER safety net | HY +25 bp in one session | +5 | not met |

**What it says:** since 12/08 single-B has widened 31 bp, BB 22 and CCC only 15, with CCC 6 bp tighter on 12/14. The move is in the middle and upper junk grades more than in the weakest.

**Limits:** one observation. LIQUID's STATUS counts three legs already fired (L2, L5, L4 of 11/20), so the 'two fired' consequence was reached earlier; whether a fourth leg asks for anything new is LIQUID's call. CCC was not flat on 12/10 or 12/11, so the flat reading is partly the five-session window moving on. Nothing here attributes the BB move to AI issuers.

**Action:** LIQUID: grade leg 1 on the 12/14 cell and state any consequence (NEXUS flag, discriminator re-run). QUBE: grade the credit family on the 12/14 cell and the stack.
