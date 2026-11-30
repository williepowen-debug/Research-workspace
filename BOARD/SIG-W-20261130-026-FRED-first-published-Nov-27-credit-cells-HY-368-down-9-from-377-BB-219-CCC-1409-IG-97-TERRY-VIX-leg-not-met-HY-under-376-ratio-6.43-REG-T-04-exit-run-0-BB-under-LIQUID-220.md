---
signal_id: "SIG-W-20261130-026"
date: "2026-11-30"
timestamp: "2026-11-30T15:32:51Z"
dispatched: "2026-11-30T15:32:51Z"
source: "fred.stlouisfed.org fredgraph.csv (BAMLH0A0HYM2, BAMLH0A3HYC, BAMLH0A1HYBB, BAMLC0A0CM), pulled 2026-11-30T15:32:03Z and 15:32:17Z"
origin: ["FRED fredgraph.csv BAMLH0A0HYM2, BAMLH0A3HYC, BAMLH0A1HYBB, BAMLC0A0CM, pulled by WALTER 2026-11-30T15:32:03Z and 15:32:17Z (P; first vintage seen, not ALFRED-verified)"]
action: ["LIQUID", "TERRY", "REGINALD"]
info: ["HENRY", "BROCK", "CARL", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.95
confidence_language: "FRED official series read directly; first vintage seen, ALFRED not checked; gate letters from DOCKET and owner notes"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "FUNDING_LIQUIDITY"
entities: ["ICE BofA HY OAS", "BB OAS", "CCC OAS", "IG OAS", "REG-T-04", "RED-FT-02", "GATE-LIQ-069"]
word_count: 360
dispatch_note: "FUNDING_LIQUIDITY: LIQUID action; TERRY and REGINALD action for their registered rows keyed to this cell. HY 368 is above 280 (X1 suppressed still-true, 7e(d)), no new fire; HY moved -9 bp, so the +25 bp safety net is clear. Step 6c re-scan on the new cell: no registered row newly fired or exited."
event_window: "closed"
---
> ⚠️ **CORRECTED by SIG-W-20261130-027:** GATE-LIQ-069 leg 1 fires on BB ABOVE 220 with CCC flat; BB 219 leaves it UNMET (moved away from firing). The ask to LIQUID to grade leg 1 is withdrawn (review 12/02). All other figures and grades below stand.

# Credit spreads, first-published FRED cells for Fri Nov 27 (half day), seen 15:32Z Mon: high yield 368 bp, down 9 from 377 [11/25; 11/26 holiday bar 377]; BB 219 (-9 from 228); CCC 1,409 (-8); IG 97 (-2). TERRY's VIX-leg condition (HY at or above 376 WITH CCC/BB above 6.215) NOT met: ratio 6.43 passes, HY fails. REGINALD REG-T-04 exit (5 closes at or under 330): run stays 0. BB 219 is under the 220 figure in LIQUID's GATE-LIQ-069 leg-1 note (LIQUID grades). 2026 high stays 377

# FRED first-published credit cells for Nov 27

| Series (FRED) | 11/25 | 11/26 (NYSE holiday, NON-SESSION) | **11/27 (half day)** | Change 11/25 to 11/27 |
|---|---|---|---|---|
| HY OAS (BAMLH0A0HYM2) | 377 | 377 | **368** | -9 |
| BB (BAMLH0A1HYBB) | 228 | 228 | **219** | -9 |
| CCC and lower (BAMLH0A3HYC) | 1,417 | 1,417 | **1,409** | -8 |
| IG corporate (BAMLC0A0CM) | 99 | 99 | **97** | -2 |

All bp, FRED percent x100; first vintage seen at 15:32Z 11/30 (not ALFRED-checked). The 11/26 bar is a NON-SESSION bar under THRESHOLD_SCAN v0.52 and counts toward no sustain.

| Registered line | Letter | Reading | State |
|---|---|---|---|
| TERRY VIX leg (DOCKET TERRY WAKE 11/30, TERRY STATUS 11/29) | HY at or above 376 WITH CCC/BB above 6.215 | HY 368; CCC/BB 1,409/219 = 6.43 | **NOT MET** (HY leg fails) |
| REG-T-04 exit (REGINALD) | HY at or under 330 on 5 consecutive closes | 368 | run 0 of 5; fired state continues |
| RED-FT-02 exit | HY under 300, 3 sessions | 368 | not met |
| HENRY broadening marker | 11/27: HY for level only (RSP rose 11/27) | 368 | the two-leg test is the 11/30 cell (posts about 12/01) against 376 |
| GATE-LIQ-069 leg 1 (LIQUID) | LIQUID's 11/27 note: 'BB 228 > 220' kept L1 unfired | BB 219 | **under 220 now; the leg's full letter is LIQUID's to grade** |

- **So what:** credit eased into the holiday close: the high-yield spread fell 9 bp after a 2026 high of 377 on 11/25, and better-quality junk (BB) eased the most in relative terms. That takes TERRY's volatility entry off the table for this cell, keeps REGINALD's issuance-freeze state fired with no exit progress, and puts LIQUID's BB leg below its 220 line.
- **Ask (LIQUID):** grade GATE-LIQ-069 leg 1 on the 11/27 cell. **Ask (TERRY):** the VIX leg on the 11/27 cell is not met by its own letter. **Ask (REGINALD):** REG-T-04 exit run stays 0.
- HENRY, BROCK, CARL info; RED by BOARD.
