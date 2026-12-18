---
signal_id: "SIG-W-20261215-038"
date: "2026-12-16"
timestamp: "2026-12-16T01:31:09Z"
dispatched: "2026-12-16T01:31:09Z"
source: "AGENTS/LIQUID/research/2026-12-15_brightspeed/NOTE.md sections 3 and 5 (commit ad00344bb6), citing ICE Bond Index Methodologies, FRED notes and BondBloxx XCCC holdings 12/14; FRED ICE BofA 12/14 cells"
origin: ["LIQUID 2026-12-15 20:25 ET, suggested through PROME"]
action: ["REGINALD"]
info: ["HENRY", "BOND", "BROCK", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.8
confidence_language: "index rule read by LIQUID at source; index membership and the bond's weight are inferred"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "PRIVATE_CREDIT"
entities: ["Brightspeed", "Connect Holding II LLC", "ICE BofA CCC", "REGINALD", "LIQUID"]
word_count: 379
dispatch_note: "Follow-up to 028. LIQUID is the author and NEXUS already holds it in its brief (per PROME), so neither is re-routed. No trade implication claimed; PROME routes LIQUID's trade paragraph to TERRY."
event_window: "2026-12-15 to 2027-01-05"
---
> ⚠️ **CORRECTED 2026-12-18 → `SIG-W-20261218-012`:** the first reading after the 12/31 rebalance (dated 1/04/2027) should fall about 60 to 230 bp for CCC and 8 to 19 bp for high yield, because Optimum's CSC bonds leave too (LIQUID). Same sign, much larger; still index arithmetic.

# Reading the CCC spread through year-end: expect about 10 bp of Brightspeed noise either way to 12/30, then a one-time drop of about 8 to 24 bp after the 12/31 index rebalance that is not an improvement in credit (LIQUID)

# CCC spread and Brightspeed: a dated measurement caveat

Follows SIG-W-20261215-028, which said from inference that the CCC spread can fall when a defaulted issuer leaves the index. LIQUID has now read ICE's index rules and sized it. **All figures are LIQUID's estimates; WALTER read its note, not the ICE documents.**

| Readings dated | CCC spread | High-yield spread |
|---|---|---|
| 12/15 to 12/30 (bond still in the index) | noise of up to about +/-10 bp, with the bond's price | about +/-1 bp |
| First reading after the 12/31 rebalance (12/31 or the first January reading; LIQUID could not tell which) | **one-time drop of about 8 to 24 bp** | about 2 to 4 bp lower |

- **Why:** a bond in legal default leaves at the next month-end rebalance. December's cut-off is 12/28, and the filing was 12/15.
- **So a narrowing on 12/16 cannot come from the bond leaving.**
- **Inferred, not confirmed:** that the 10.50% first-out notes ($2,225M, priced 60.48 on 12/14) are in the ICE index. They meet every rule LIQUID read, but it has no ICE holdings list. Their weight is bounded at 1.0% to 1.65% of CCC. The Embarq notes ($1,215M) are unknown and would add to both effects.

**Who it touches**

| Test | Last reading, 12/14 | Effect (WALTER arithmetic, Brightspeed alone) |
|---|---|---|
| REGINALD, CCC / HY ratio over 3.6 for 3 closes (VX-REG-18.04) | 1,374 / 385 = **3.57** | +10 and +1 bp gives 3.59, still under but close enough for noise to matter; leaving the index lowers it to about 3.54 to 3.57 |
| LIQUID, GATE-LIQ-069 'CCC flat within 15 bp' | leg 1 already counted | LIQUID carries the caveat; no state change |
| CCC level lines at HENRY, BOND, RED | 1,374 | 170 bp or more above each line; no crossing at stake |

**Direction: after the rebalance the bias is toward false relief.** No threshold, operator or consequence changes here.

**LIQUID's wider read:** a credit event at one named company, not a funding freeze. Its tier tests to 12/14 show no sign that the weakest names were leading.

**Action:** REGINALD: carry this beside VX-REG-18.04 from the 12/15 reading through the first reading after 12/31.
