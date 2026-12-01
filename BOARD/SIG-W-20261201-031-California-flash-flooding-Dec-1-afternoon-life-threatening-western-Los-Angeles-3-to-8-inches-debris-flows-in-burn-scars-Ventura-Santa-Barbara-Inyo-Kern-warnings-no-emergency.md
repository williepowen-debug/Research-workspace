---
signal_id: "SIG-W-20261201-031"
date: "2026-12-01"
timestamp: "2026-12-01T20:32:04Z"
dispatched: "2026-12-01T20:32:04Z"
source: "NWS alerts (Los Angeles/Oxnard, Las Vegas, Hanford), read 2026-12-01T20:3xZ"
origin: ["NWS api.weather.gov active alerts read 2026-12-01T20:3xZ: Flash Flood Warnings LOX 11:43 and 12:00 PST, VEF 11:42 PST, HNX 10:56 PST (texts read)"]
action: ["AEOLUS"]
info: ["SHADE", "RED"]
precedence: "ROUTINE"
signal_type: "pattern-match"
confidence: 0.95
confidence_language: "NWS alert texts read directly at api.weather.gov"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["NWS", "Los Angeles County", "Ventura County", "burn scars"]
word_count: 276
dispatch_note: "7j: CA, AEOLUS action, one card per state per check. ROUTINE: no Emergency, no record level."
event_window: "open"
---
# California flash flooding Tue Dec 1 afternoon (NWS, 10:56 to 12:00 PST): 'life threatening' in western Los Angeles County (3 to 8 inches, gauges) and south central Inyo; debris flows in recent burn scars; Ventura creeks flooding; Santa Cruz Island 5 to 7 inches; eastern Kern to 17:00 PST. No Flash Flood Emergency

# California flash flooding Dec 1 afternoon: life-threatening in western Los Angeles County, debris flows in burn scars

| NWS warning (issued or extended 10:56 to 12:00 PST, to 14:00 PST unless noted) | Rain fallen | Wording |
|---|---|---|
| Western Los Angeles County (LOX, 11:43) | 3 to 8 in, gauges | **'Life threatening flash flooding'**, already occurring |
| West Central LA and East Central Ventura (11:43) | 4 to 8 in | flash flooding, rockslides, mudslides; **debris flows in recent burn scars** |
| Southwestern Ventura (11:43) | 3 to 7 in | already occurring |
| Southeastern Ventura (11:43) | 2 to 4 in | Conejo Creek, Arroyo Simi, Arroyo Las Posas (Moorpark) flooding, multiple reports |
| Northeastern, East Central and Southern LA (11:43, 12:00) | 1 to 5 in | ongoing or imminent |
| Santa Cruz Island, Santa Barbara County (11:43) | 5 to 7 in | already occurring |
| South Central Inyo (Las Vegas office, 11:42) | 0.75 to 1.5 in | 'Life threatening flash flooding' |
| Eastern Kern (Hanford, 10:56, to 17:00 PST) | 1.5 to 3.5 in, 1 to 3 more possible | ongoing or imminent |

- No Flash Flood Emergency and no record river level in these texts, so ROUTINE under 7j (an Emergency would be IMMEDIATE). Follow-up of card 017 (morning warnings to noon PST).
- **So what:** the storm card 20261130-029 anticipated is producing burn-scar debris flows (Palisades and Franklin scars per 017). Damage, road closures and any insured-loss read are AEOLUS's.

**Asks.** AEOLUS: damage and insured-loss read; next check at the warnings' 14:00 PST expiry. SHADE, RED info.
