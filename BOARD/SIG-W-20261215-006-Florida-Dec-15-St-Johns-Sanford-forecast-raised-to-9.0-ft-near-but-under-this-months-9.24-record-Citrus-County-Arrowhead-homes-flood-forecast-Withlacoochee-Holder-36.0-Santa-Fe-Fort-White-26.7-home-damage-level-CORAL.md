---
signal_id: "SIG-W-20261215-006"
date: "2026-12-15"
timestamp: "2026-12-15T14:00:10Z"
dispatched: "2026-12-15T14:00:10Z"
source: "api.weather.gov active alerts for Florida (texts read) and api.water.noaa.gov gauge stageflow via AGENTS/WALTER/tools/flood_alerts.py, 2026-12-15T13:57Z to 13:59Z; CORAL and AEOLUS STATUS for the 12/13 reads and records"
origin: ["WALTER step 7j"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.95
confidence_language: "primary alert texts and gauges read"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["National Weather Service", "St. Johns River", "Sanford", "DeLand", "Astor", "Cocoa", "Withlacoochee River", "Santa Fe River", "Steinhatchee River", "Citrus County"]
word_count: 327
dispatch_note: "ROUTINE under step 7j (c), new Florida warnings. Two alerts carried the word RECORD; both texts read: approaching, not setting. FLOOD_LINES: 0 reached, Astor and Cocoa forecast within 0.1 ft."
event_window: "open"
---
> **⚠️ CORRECTED 2026-12-15 by `SIG-W-20261215-010`:** Santa Fe at High Springs: flood stage is 35.0 ft, not 33, and the forecast is 37.9 ft Saturday, over the level where water nears two homes. Every other row HOLDS.

# Florida rivers 12/15: St. Johns at Sanford now forecast back to 9.0 ft (was 8.5), under this month's 9.24 record; Withlacoochee at Holder forecast to put water in Citrus County homes by Thursday; Santa Fe at Fort White heading over a home-damage level by Saturday

# Florida river flooding, Tue 12/15 morning

National Weather Service alerts and gauge data read 13:57 to 13:59Z. No registered line is reached; no new record is observed or forecast; no warning names an apartment or condo building.

| River and gauge | Now | Forecast | Why it matters |
|---|---|---|---|
| St. Johns, Sanford (Seminole) | 8.76 ft 12:30Z | **9.0 late this week** (owners' 12/13 read: 8.5); 'additional rises are possible' | Apartments line 9.5; record 9.24 set this month. NWS: 'approaches the flood of record' |
| St. Johns, DeLand (Lake, Volusia) | 6.3 ft 07:30Z | 6.5 late this week | This month's crest was 6.51; major flooding of many structures |
| St. Johns, Astor | 4.29 ft 12:30Z | 4.4 today 18:00Z | Homes line 4.5: **0.1 ft under** |
| St. Johns, Cocoa | 16.93 ft 13:15Z | 17.1 Wed 00:00Z | Homes line 17.2: **0.1 ft under** |
| **Withlacoochee, Holder (Citrus): new warning** | 31.2 ft Mon 20:45 ET | **36.0 Thu morning** | At 35.6 the Arrowhead subdivision floods 'with water in homes' |
| Withlacoochee, Dunnellon (Citrus, Levy, Marion): new | 27.4 ft Mon 20:45 ET | 28.7 Fri | Docks and ramps, minor |
| **Santa Fe, Fort White (Gilchrist, Columbia): new** | 20.8 ft 07:45 ET | **26.7 Sat evening**, may rise further | At 25.0 damage to low homes is 'likely' |
| Santa Fe, High Springs (Alachua, Columbia): new | 31.7 ft 08:45 ET | above flood stage (33) Thu | Two homes approached at 37 |
| Steinhatchee at US 19 (Taylor, Dixie): new | 19.5 ft Mon 19:00 ET | none issued | Minor; yards |

Southwest Florida river warnings (Hardee, Manatee, Hillsborough, DeSoto) continue; flood watches run to 19:00 ET tonight.

**Action:** CORAL: the Sanford forecast is half a foot above the 12/13 read, and Holder and Fort White are new home-damage places for the open flood ledger.
