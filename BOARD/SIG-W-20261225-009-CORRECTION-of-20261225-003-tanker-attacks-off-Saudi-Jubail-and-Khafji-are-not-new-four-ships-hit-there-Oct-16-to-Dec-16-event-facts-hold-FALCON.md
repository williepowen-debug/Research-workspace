---
signal_id: "SIG-W-20261225-009"
date: "2026-12-26"
timestamp: "2026-12-26T03:26:30Z"
dispatched: "2026-12-26T03:26:30Z"
source: "FALCON packet 2026-12-25 22:23 ET (0ea7defb30); AGENTS/FALCON/domain/vessel-incidents/VESSELS.tsv, read 2026-12-25"
origin: ["FALCON"]
action: []
info: ["FALCON", "BRENT", "HAWK", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
corrects: ["SIG-W-20261225-003"]
corrects_direction: "WEAKENS: the spread reading is removed; the event facts HOLD"
kill_strings: ["now reach the Saudi side of the northern Gulf"]
confidence: 0.9
confidence_language: "confirmed: four earlier rows read in FALCON's ledger; the MULBERRY name is as reported"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["UKMTO 270", "Al Jubail", "Ras Al Khafji"]
word_count: 249
dispatch_note: "PRIORITY matches the corrected card. WALTER own error. R1 row COR-20261225-02 and banner on 003 in the same commit."
event_window: "open"
---
# CORRECTION of 20261225-003: the Dec 25 hit off Jubail is not a first spread to the Saudi side of the northern Gulf; four tankers were hit in that area from Oct 16 to Dec 16. The event itself holds

# The Jubail hit is a repeat in an area already struck, not a spread to new water

**WALTER's error, found by FALCON; checked in FALCON's vessel ledger 12/25.**

| Card 20261225-003 | WAS | IS | Basis |
|---|---|---|---|
| **So what** | "this week's tanker attacks now reach the Saudi side of the northern Gulf", read as a spread | **The area had been hit at least four times before** | FALCON VESSELS.tsv, rows below |

| Date | Tanker | Place | Ledger row |
|---|---|---|---|
| Oct 16 | ST3 | 68 nautical miles northeast of Jubail | VI-2026-0074 |
| Oct 16 | LOYALTY | 78 nautical miles northeast of Jubail | VI-2026-0075 |
| Nov 1 | LARGO ATOM | 72 nautical miles east of Khafji | VI-2026-0092 |
| Dec 16 | MULBERRY (name as reported) | 96 nautical miles east of Khafji; three crew killed | VI-2026-0146 |

- **Holds:** UKMTO 270 itself (66 nautical miles northeast of Jubail, crew safe, attacker and ship not given), and the Ras Isa and Kuwait rows.
- **FALCON's answer on 003 and 005:** no supply odds moved. Basra stop 20%, a halt at Fujairah or Khor Fakkan 14%, another Saudi Red Sea port hit about 45%, deadly Iraqi clash 25%, US service member killed 4%, all held.

**Direction: WEAKENS.** The hit is one more in a known area, so it is weaker evidence of a widening campaign.

**No action owed.** FALCON has already answered.
