---
signal_id: "SIG-W-20261201-025"
date: "2026-12-01"
timestamp: "2026-12-01T16:31:14Z"
dispatched: "2026-12-01T16:31:14Z"
source: "FRED (BAMLH0A0HYM2, BAMLH0A1HYBB, BAMLH0A3HYC, BAMLC0A0CM, VIXCLS) via FORGE fetch.py, first seen 2026-12-01T16:30:31Z"
origin: ["FRED via FORGE fetch.py (polled every minute from 15:03Z; first seen 2026-12-01T16:30:31Z): BAMLH0A0HYM2 3.60 [2026-11-30], BAMLH0A1HYBB 2.13, BAMLH0A3HYC 13.71, BAMLC0A0CM 0.96, VIXCLS 21.96 [2026-11-30]; prior cells 3.68 / 2.19 / 14.09 [11/27]", "DOCKET L1305 (HENRY: credit-led broadening only if HY is over 376 on a day RSP fell; RSP fell 11/30), L1301 (REGINALD REG-T-04 exit: 5 straight closes at or under 330, run 0)", "TERRY STATUS (VIX leg: HY past 376, or at or above 376 with CCC/BB rising, on the RSP-down branch; window to 12/04)"]
action: ["HENRY", "REGINALD", "LIQUID"]
info: ["BROCK", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.95
confidence_language: "FRED cells read directly on the day they first posted (latest-revised path, equal to first-published at first sight)"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "FUNDING_LIQUIDITY"
entities: ["ICE BofA US High Yield Index", "FRED", "VIXCLS", "REG-T-04", "HENRY two-leg test"]
word_count: 319
dispatch_note: "FUNDING_LIQUIDITY: the cell three desks grade today. PRIORITY: no registered row newly fired or exited; the tests named are owners' to grade. TERRY by BOARD (BOARD-only)."
event_window: "open"
---
# FRED first-published 11/30 credit cells (posted late, first seen 11:30 ET, usually about 10:20): high-yield spread 360 bp (from 368 on 11/27), BB 213 (219), CCC 1,371 (1,409), investment grade 96 (97); VIXCLS 21.96. All tighter. HENRY's two-leg test NOT met (HY under 376 on RSP's down day); TERRY's VIX leg NOT met; REG-T-04 exit needs 330 or under (run 0); 11/30 was the index's month-end rebalance

# FRED 11/30 credit cells: HY 360, all tighter; the two-leg tests are not met

| Series (FRED, first-published, 11/30) | 11/30 | 11/27 | Change |
|---|---|---|---|
| High-yield OAS (BAMLH0A0HYM2) | **360** | 368 | -8 |
| BB OAS | 213 | 219 | -6 |
| CCC OAS | 1,371 | 1,409 | -38 |
| Investment-grade OAS (BAMLC0A0CM) | 96 | 97 | -1 |
| CCC / BB ratio | 6.44 | 6.43 | about flat |
| VIXCLS (Cboe close) | 21.96 | 23.81 | -1.85 |

Posted late: first seen at the 16:30:31Z poll (11:30 ET); the 11/27 cells posted 10:21 to 10:26 ET.

| Registered test (owner grades) | Letter | On these cells |
|---|---|---|
| HENRY broadening marker (DOCKET L1305) | credit-led only if HY over 376 on a day RSP fell (RSP fell 11/30) | 360: NOT met |
| TERRY VIX leg (window to 12/04) | HY past 376, or at or above 376 with CCC/BB rising, RSP-down branch | 360: NOT met |
| REG-T-04 exit (REGINALD) | HY at or under 330 on 5 straight closes | 360: run stays 0 |
| REG-T-03 / RED-FT-02 exits | at or under 300 (x5 / x3) | not near |
| LIQUID BB line | above 220 | 213: under |

- **So what:** credit kept tightening into month-end while equities rose; the stress readings that would confirm a credit-led break are moving away. **Caveat that travels (REGINALD's own):** 11/30 was the ICE index's month-end rebalance, which can lower the index mechanically; one tightening day across a rebalance is weak evidence either way.
- No safety-net crossing (HY did not widen 25 bp in a session).

**Asks.** HENRY: grade the two-leg test on this cell. REGINALD: REG-T-04 exit count (rebalance caveat yours). LIQUID: your HY and BB lines. BROCK info. TERRY, RED, PROME by BOARD.
