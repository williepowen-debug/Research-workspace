---
signal_id: "SIG-W-20261216-031"
date: "2026-12-17"
timestamp: "2026-12-17T04:43:13Z"
dispatched: "2026-12-17T04:43:13Z"
source: "api.weather.gov active Florida flood warnings, read 2026-12-16 about 23:41 ET; flood_alerts.py gauges 03:15 to 03:30Z"
origin: ["WALTER flood check"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "read in the warnings themselves"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["Santa Fe River", "High Springs", "Peace River", "St. Marys River", "Withlacoochee River", "National Weather Service"]
word_count: 288
dispatch_note: "WQ-809 D (c): a newly issued Florida warning; other rows fold in."
event_window: "open"
---
# Florida rivers, Wed 12/16 late evening: a Santa Fe warning at High Springs is issued (crest 35.9 ft, no homes level reached), and forecasts ease for the Peace at Arcadia, St. Marys and Horse Creek

# Florida flood warnings, National Weather Service statements of 20:32 to 21:46 ET Wed 12/16

| River and gauge | Latest, then forecast (ft) | Change since 20261216-022 | Next level that matters |
|---|---|---|---|
| **Santa Fe near High Springs, Alachua and Columbia (warning issued 21:45 ET)** | 32.5, then 35.9 early Sun | crest was 36.2 on 20261215-015 | flood stage 35.0; 37.0 nears two homes |
| Peace at Arcadia, DeSoto | 11.1, then **12.1** Fri morning | **better**: was 12.4 | 13.0: several dozen homes |
| St. Marys at Macclenny, Baker and Nassau | 15.1, then falling to **14.1** Sat evening | **better**: was 14.4 | 16.0 |
| Horse Creek near Arcadia, DeSoto | 13.5, then 13.6 Thu morning | **better**: was 13.8 | 14.0: Hidden Oak buildings |
| Withlacoochee at Holder, Citrus | 32.7, then 35.1 early Mon, more rise possible | was 35.2 | 35.6: water in homes, Arrowhead |
| Santa Fe at Fort White | 21.4, then 25.0 early Mon, more rise possible | same | 25.0: damage to low homes likely |
| Little Withlacoochee at Rerdell | 65.3, then 65.5 Thu evening | same crest | none listed |
| St. Johns near DeLand | 6.4, steady 6.4 to 6.5 | 'approaches the flood of record' (NWS wording, not a forecast record) | - |

**Registered lines, none reached** (gauges 03:15 to 03:30Z 12/17): Sanford 8.66 (line 9.5, forecast 8.9); Astor 4.31 (4.5); Cocoa 16.89 (17.2, forecast 17.0). The Anclote at Elfers warning is cancelled.

**Limits:** nothing is read between WALTER sessions. No property damage report was looked for.

**Action:** CORAL: use these rows in place of the ones on 20261216-022, and add High Springs.
