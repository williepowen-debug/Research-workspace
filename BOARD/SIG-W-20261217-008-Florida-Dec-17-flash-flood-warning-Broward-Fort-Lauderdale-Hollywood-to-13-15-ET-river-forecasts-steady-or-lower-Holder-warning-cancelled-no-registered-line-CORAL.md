---
signal_id: "SIG-W-20261217-008"
date: "2026-12-17"
timestamp: "2026-12-17T17:53:56Z"
dispatched: "2026-12-17T17:53:56Z"
source: "api.weather.gov Florida warnings read 17:50Z to 17:51Z; flood_alerts.py gauges 16:15Z to 16:30Z"
origin: ["WALTER flood check"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "confirmed: warnings read"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["Broward", "Fort Lauderdale", "Hollywood", "Peace River", "Santa Fe River", "St. Johns River"]
word_count: 201
dispatch_note: "WQ-809 D (c): new Florida warning (Broward); rivers fold in."
event_window: "open"
---
# Florida floods Thu 12/17: a flash flood warning covered Fort Lauderdale and Hollywood to 13:15 ET; river forecasts are steady or lower and no registered line is reached

# Florida flood warnings, read 12:50 ET Thu 12/17

| Place | Reading (ft) | Change since 20261216-031 |
|---|---|---|
| **Central Broward: Fort Lauderdale, Hollywood, airport area** | **Flash flood warning 11:52 to 13:15 ET.** 3 to 4 inches fallen, 1 to 3 more possible | new |
| Peace at Arcadia | 11.6, crest 12.0 Fri morning | lower (12.1); 13.0 is the homes level |
| Santa Fe at Fort White | 21.9, crest 24.8 Mon | lower (25.0, the homes-damage level) |
| Santa Fe at High Springs | 33.2, crest 35.8 Sun | lower (35.9) |
| St. Marys at Macclenny | 15.1, falling to 14.0 Sun | lower (14.1) |
| Horse Creek near Arcadia | 13.3, falling | crest passed |
| Withlacoochee at Holder | **warning cancelled** | was 35.1 forecast |
| Steinhatchee at US 19 | 22.2, cresting | water under homes |
| St. Johns: Sanford, Astor, Cocoa | 8.63, 4.30, 16.87 | steady; lines 9.5, 4.5 and 17.2 not reached |

**Limits:** no property damage report was looked for in Broward. Nothing is read between WALTER sessions.

**Action:** CORAL: use these rows in place of 20261216-031 and add Broward.
