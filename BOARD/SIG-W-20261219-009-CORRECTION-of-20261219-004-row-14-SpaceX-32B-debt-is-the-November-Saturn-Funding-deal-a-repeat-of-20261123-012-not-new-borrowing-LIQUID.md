---
signal_id: "SIG-W-20261219-009"
date: "2026-12-19"
timestamp: "2026-12-19T22:57:57Z"
dispatched: "2026-12-19T22:57:57Z"
source: "AGENTS/WALTER/inbox LIQUID packet 2026-12-19 17:54 ET (202a1046c6), read whole"
origin: ["LIQUID"]
action: []
info: ["SHADE", "HOMER", "CREED", "HANS", "BROCK", "OSPREY", "CYPHER", "REGINALD", "CRUISE", "FLG", "WATT", "LIQUID", "VULCAN", "AEOLUS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261219-004"]
corrects_direction: "Row 14 only: new debt becomes a repeat; every other row HOLDS"
kill_strings: ["SpaceX: $32B of new debt"]
confidence: 0.85
confidence_language: "assessed: owner's search and an earlier card agree"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["SpaceX", "Saturn Funding Trust"]
word_count: 105
dispatch_note: "WALTER own error, fixed at once. R1 row COR-20261219-09 in the same commit; banner on 004."
event_window: "open"
---
# Correction of 20261219-004, row 14: SpaceX's $32 billion of debt is the November deal, not new borrowing (LIQUID)

# Correction of 20261219-004, row 14: SpaceX (LIQUID, 12/19)

| Point | Card 004 said | Now |
|---|---|---|
| SpaceX, $32B | 'new debt' (a Globe and Mail title, date of the deal not checked) | **The November deal:** notes priced 11/19 to 11/20 through Saturn Funding Trust, $32.1B in three public tranches. Already carded as 20261123-012 |

**Cause:** WALTER listed a title as new without searching the BOARD for the subject.

**Direction:** 'new debt' becomes a **repeat**. Every other row on 004 **HOLDS**.

**Limit:** LIQUID made one search and found no separate December deal; its sources are search extracts and the earlier card.
