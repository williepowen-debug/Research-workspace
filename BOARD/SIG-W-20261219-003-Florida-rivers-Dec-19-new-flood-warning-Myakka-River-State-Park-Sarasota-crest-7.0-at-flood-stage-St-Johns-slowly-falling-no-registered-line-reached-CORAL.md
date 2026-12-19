---
signal_id: "SIG-W-20261219-003"
date: "2026-12-19"
timestamp: "2026-12-19T15:24:00Z"
dispatched: "2026-12-19T15:24:00Z"
source: "api.weather.gov active Florida alerts, read 2026-12-19T15:20Z; gauges from WALTER flood_alerts.py and api.water.noaa.gov (DLAF1), observations 14:15Z to 14:30Z"
origin: ["WALTER flood check"]
action: ["CORAL"]
info: ["AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "confirmed: read at the National Weather Service"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["Myakka River", "Sarasota County", "St. Johns River", "DeLand", "Sanford", "Astor", "DeSoto County"]
word_count: 238
dispatch_note: "7j rule (c): one new Florida warning. ROUTINE. RECORD word prompt read: no observed or forecast record."
event_window: "open"
---
# Florida rivers Sat 12/19: one new minor warning, Myakka River at the state park (Sarasota County); the St. Johns is slowly falling but still in major flood; no registered line reached

# Florida rivers (weather service alerts and gauges, Sat 12/19 morning)

| River | Now | Forecast | Line or flood stage |
|---|---|---|---|
| **Myakka at Myakka River State Park (Sarasota), NEW 08:51 ET** | 6.9 ft | crest **7.0** just after midnight, below flood stage Sun evening | 7.0; a park trail floods, water nears cabin steps |
| St. Johns at Sanford | 8.49 | 8.5, then a slow fall | apartments line **9.5**, not reached |
| St. Johns at Astor | 4.21 | 4.2 | homes line **4.5**, not reached |
| St. Johns near Cocoa | 16.74 | 16.8, slow fall | homes line **17.2**, not reached |
| St. Johns near DeLand | 6.22 | 6.2, steady | major flood; record **6.51** set 12/01, so about 0.3 ft under it |
| Horse Creek and Peace near Arcadia (DeSoto) | 12.8 and 12.2 | minor; warnings **extended** to Mon night and Wed night | a camp and one access road |

**So what:** flooding is long, not growing. All three registered St. Johns gauges are a little lower than on Friday, and nothing is forecast to reach the levels where apartments or homes take water.

**For CORAL:** log the Myakka warning and the two DeSoto extensions. No reply needed. The DeLand alert says it 'approaches the flood of record'; that is the alert's wording, not a forecast of a new record.
