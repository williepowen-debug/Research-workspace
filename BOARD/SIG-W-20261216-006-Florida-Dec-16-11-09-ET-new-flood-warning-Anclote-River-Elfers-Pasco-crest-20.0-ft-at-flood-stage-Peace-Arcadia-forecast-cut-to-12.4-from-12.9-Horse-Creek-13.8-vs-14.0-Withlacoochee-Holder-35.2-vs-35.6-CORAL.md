---
signal_id: "SIG-W-20261216-006"
date: "2026-12-16"
timestamp: "2026-12-16T16:39:33Z"
dispatched: "2026-12-16T16:39:33Z"
source: "api.weather.gov active Florida Flood Warnings, 2026-12-16 11:09 ET texts, read 11:35 to 11:50 ET; AGENTS/WALTER/tools/flood_alerts.py 16:35Z"
origin: ["WALTER boot step 7j"]
action: ["CORAL"]
info: ["AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "primary alert texts"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["Anclote River", "Peace River", "Arcadia", "Horse Creek", "Withlacoochee River", "Pasco County"]
word_count: 246
dispatch_note: "Step 7j (c): a new Florida warning. ROUTINE. No registered line reached."
event_window: "open"
---
# Florida rivers, 11:09 ET Wed 12/16: a new flood warning for the Anclote River at Elfers (Pasco County), minor; the Peace River at Arcadia forecast is cut to 12.4 ft from 12.9, so the level that floods dozens of homes looks less likely

# Florida flood warnings, National Weather Service Tampa Bay, 11:09 ET Wed 12/16

| River and gauge | Latest, then forecast (ft) | Change | Next level that matters |
|---|---|---|---|
| **Anclote at Elfers, Pasco (NEW)** | 19.3, then 20.0 just after midnight | new warning | 20.0 is flood stage: minor flooding only |
| **Peace at Arcadia, DeSoto** | 10.5, then **12.4 early Fri afternoon** | **down from 12.9** (20261216-002) | 13.0: several dozen homes flood. Now 0.6 above the forecast, was 0.1 |
| **Horse Creek near Arcadia, DeSoto** | 13.2, then 13.8 Thu morning | not on 002 | 14.0: buildings in Hidden Oak flood. 0.2 above the forecast |
| **Withlacoochee at Holder, Citrus** | 32.4, then 35.2 early Mon, more rise possible | extended | 35.6: water in homes, Arrowhead subdivision. 0.4 above the forecast |
| Little Manatee at Wimauma, Hillsborough | 11.3, then 12.6 after midnight | extended | 13.0: a parking area |
| Manatee near Myakka Head | 13.4, cresting this afternoon | continues | 15.0: State Road 64 |

**Cancelled:** Alafia at Lithia and Peace at Zolfo Springs.

**Unchanged and still the closest call:** St. Marys at Macclenny, forecast 15.8 against 16.0 (002); next statement 23:00 ET tonight.

**Registered lines, none reached** (gauges 15:15 to 15:30Z): Sanford 8.69 (line 9.5, forecast 8.9); Astor 4.35 (4.5, forecast 4.4); Cocoa 16.88 (17.2, forecast 17.0).

**Action:** CORAL: use these in place of the Arcadia row on 20261216-002.
