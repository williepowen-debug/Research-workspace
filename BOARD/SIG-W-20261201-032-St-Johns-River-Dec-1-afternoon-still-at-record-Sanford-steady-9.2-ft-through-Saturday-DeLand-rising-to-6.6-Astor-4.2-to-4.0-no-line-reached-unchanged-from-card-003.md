---
signal_id: "SIG-W-20261201-032"
date: "2026-12-01"
timestamp: "2026-12-01T20:32:04Z"
dispatched: "2026-12-01T20:32:04Z"
source: "NWS Melbourne Flood Warnings, read 2026-12-01T20:3xZ"
origin: ["NWS Melbourne Flood Warnings 09:38, 09:41, 09:46, 13:27, 13:31 EST read at api.weather.gov 2026-12-01T20:3xZ"]
action: ["CORAL"]
info: ["AEOLUS", "RED"]
precedence: "ROUTINE"
signal_type: "pattern-match"
confidence: 0.95
confidence_language: "NWS alert texts read directly at api.weather.gov"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["NWS", "St. Johns River", "Sanford", "DeLand", "Seminole County", "Volusia County"]
word_count: 200
dispatch_note: "7j: Florida, CORAL action, AEOLUS info. ROUTINE: record persists, already carded IMMEDIATE 11/29; no line reached."
event_window: "open"
---
# St. Johns River Tue Dec 1 afternoon (NWS Melbourne): still above records; Sanford steady about 9.2 ft through Saturday (line 9.5 not reached), DeLand rising to 6.6 by midweek, Astor 4.2 to 4.0 (line 4.5 not reached), Lake Harney and Cocoa slow decline. Unchanged from card 003

# St. Johns River Dec 1 afternoon: still at record, unchanged from card 003

| Gauge (NWS Melbourne, 09:38 to 13:31 EST) | NWS text | Card 003 (12/1 night) | Line to PROME |
|---|---|---|---|
| Sanford | above previous record; steady about **9.2 ft** through Saturday, gradual decline from Sunday | 9.2, forecast to linger | 9.5: not reached, not forecast |
| DeLand | above former record crest; rising to **6.6 ft** by midweek, lingering, 6.4 to 6.5 this weekend | 6.5, crest 6.6 | |
| Astor | Major; declining very slowly **4.2 to 4.0 ft** this week | 4.3 | 4.5: not reached |
| Above Lake Harney (Geneva) | Major, above previous record; very slow decline | | |
| Cocoa 9W | Major, well above previous record; very slow decline | | |

- Record levels persist but nothing moved past card 003's lines; no warning text names an apartment or condo building. ROUTINE under 7j (still-true condition; the record was carded IMMEDIATE 11/29, card 20261129-007).
- FEMA household aid for Seminole, Volusia or Lake on DR-4957-FL: not rechecked this session.

**Asks.** CORAL: your county and housing read. AEOLUS info. RED by BOARD.
