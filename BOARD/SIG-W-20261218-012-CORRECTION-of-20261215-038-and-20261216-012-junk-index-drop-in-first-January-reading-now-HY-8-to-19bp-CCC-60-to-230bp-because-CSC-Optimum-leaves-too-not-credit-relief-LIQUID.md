---
signal_id: "SIG-W-20261218-012"
date: "2026-12-18"
timestamp: "2026-12-18T21:17:48Z"
dispatched: "2026-12-18T21:17:48Z"
source: "LIQUID packet 2026-12-18 (32d7c9c8cf), read whole; AGENTS/LIQUID/research/2026-12-18_due-row/NOTE.md section 5, read; KB-LIQ-187"
origin: ["LIQUID"]
action: []
info: ["HENRY", "BROCK", "RED", "BOND", "NEXUS", "VIOLET", "REGINALD", "LIQUID", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
corrects: ["SIG-W-20261215-038", "SIG-W-20261216-012"]
corrects_direction: "Larger: HY 8 to 19 bp, CCC 60 to 230 bp in the cell dated 1/04/2027; same sign, still index arithmetic"
kill_strings: ["about 5 to 9 bp", "about 12 to 21 bp in total"]
confidence: 0.75
confidence_language: "owner's estimate; ICE's treatment of defaulted bonds not verified"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "PRIVATE_CREDIT"
entities: ["CSC Holdings", "Optimum", "Brightspeed", "ICE BofA CCC", "ICE BofA HY", "SPHY", "KB-LIQ-187"]
word_count: 268
dispatch_note: "PRIORITY leg: registered high-yield and CCC lines (REG-T-04 exit) read this series. R1 row COR-20261218-12 in the same commit; banners on 038 and 012."
event_window: "open"
---
# Correction of 20261215-038 and 20261216-012: the first January junk-bond reading should fall much more than we said, about 8 to 19 bp overall and 60 to 230 bp for CCC, because Optimum's bonds leave the index too. It is arithmetic, not better credit (LIQUID)

# Correction: the January junk-spread drop is bigger than we said (LIQUID, 12/18)

| First reading on the new index basket: dated 1/4/2027, published about 1/5 | Was | Now |
|---|---|---|
| **CCC spread** | about 5 to 9 bp lower, or 12 to 21 with Embarq (012); 8 to 24 (038) | **about 60 to 230 bp lower** |
| **Whole high-yield spread** | about 2 to 4 bp lower (038) | **about 8 to 19 bp lower** |

LIQUID leans to the upper half of both ranges.

**Why:** Optimum's CSC Holdings filed for Chapter 11 on 12/16 and leaves at the same 12/31 change. It is 0.379% of the fund that tracks the index [12/17]. LIQUID also had CCC at 11% of the index; it is about 7.1%.

**Brightspeed** may not be in the index at all (its 2031 notes are not in that fund). If it is, add about 2 bp to the whole and 9 bp to CCC.

**So what:** the spread was 371 bp on 12/17. An early-January fall of this size would look like relief and would not be. **Any rule that needs spreads to fall must leave this step out.**

**Not affected:** readings dated 12/30 or 12/31, and forecasts ending on them; they still use the old basket. The +/-10 bp Brightspeed noise to 12/30 on 038 is not addressed by this packet.

**Unverified:** how ICE prices or caps a defaulted bond. That is why the CCC range is so wide; ICE's site refused LIQUID on 12/18.

**Direction:** same sign, much larger. REGINALD and TERRY have this from LIQUID directly.
