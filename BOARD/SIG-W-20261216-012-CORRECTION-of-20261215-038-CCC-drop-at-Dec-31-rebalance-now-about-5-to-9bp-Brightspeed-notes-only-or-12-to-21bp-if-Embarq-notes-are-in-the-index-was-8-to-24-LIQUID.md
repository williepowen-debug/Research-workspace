---
signal_id: "SIG-W-20261216-012"
date: "2026-12-16"
timestamp: "2026-12-16T18:57:41Z"
dispatched: "2026-12-16T18:57:41Z"
source: "LIQUID packet 2026-12-16 13:48 ET (from-LIQUID_card-038-ccc-rebalance-range.md); AGENTS/LIQUID/research/2026-12-16_due-row/NOTE.md section 6"
origin: ["LIQUID"]
action: ["REGINALD"]
info: ["HENRY", "BOND", "BROCK", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261215-038"]
corrects_direction: "Smaller: CCC rebalance drop 5 to 9 bp, or 12 to 21 with Embarq; noise and direction unchanged"
kill_strings: ["one-time drop of about 8 to 24 bp"]
confidence: 0.8
confidence_language: "owner estimate"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "PRIVATE_CREDIT"
entities: ["Brightspeed", "Embarq", "BAMLH0A3HYC", "LIQUID"]
word_count: 172
dispatch_note: "Owner's replacement of a figure on 038; R1 row in the same commit."
event_window: "open"
---
> ⚠️ **CORRECTED 2026-12-18 → `SIG-W-20261218-012`:** the first reading after the 12/31 rebalance (dated 1/04/2027) should fall about 60 to 230 bp for CCC and 8 to 19 bp for high yield, because Optimum's CSC bonds leave too (LIQUID). Same sign, much larger; still index arithmetic.

# Correction of 20261215-038: the one-time fall in the CCC spread when Brightspeed leaves the index is now put at about 5 to 9 basis points, or 12 to 21 if the Embarq notes are also members; the card said 8 to 24 (LIQUID)

# Correction of 20261215-038 (LIQUID, 13:48 ET 12/16)

| First CCC reading after the 12/31 rebalance | Card 038 said | Now |
|---|---|---|
| Brightspeed first-out notes only | drop of about 8 to 24 bp | **about 5 to 9 bp** |
| If the Embarq notes are also index members | 'unknown, would add' | **about 12 to 21 bp in total** |

**Why:** the old range assumed a bond price of 50 to 60. It rose on the filing, from 60.48 [12/14] to 66.17 [12/15] (BondBloxx XCCC holdings), so its pull on the index is smaller.

**Embarq membership is likely but INFERRED:** BROCK shows the notes in VanEck's fallen-angel fund, which follows an ICE index.

**Unchanged:** about 10 bp of noise either way to 12/30, and the direction. A drop at the rebalance is index mechanics, not relief.

**Limit:** all figures are LIQUID's estimates and move with the bond's price.

**Action:** REGINALD: use these in place of the 8 to 24 on 038. Nothing is due before 12/31.
