---
signal_id: "SIG-W-20261201-034"
date: "2026-12-01"
timestamp: "2026-12-01T21:51:33Z"
dispatched: "2026-12-01T21:51:33Z"
source: "NWS alerts (San Diego, Las Vegas offices), read 2026-12-01T21:46:57Z"
origin: ["NWS api.weather.gov active alerts, Flash Flood Warnings, read 2026-12-01T21:46:57Z: San Diego office 12:58, 13:18, 13:24 PST; Las Vegas office 13:21 PST (texts read)"]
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
entities: ["NWS", "San Diego County", "Orange County", "Riverside County", "San Bernardino County"]
word_count: 236
dispatch_note: "7j: CA, AEOLUS action, one card per state per check. ROUTINE: no Emergency, no record level."
event_window: "open"
---
# California flash flooding moves south Tue Dec 1 late afternoon (NWS, 12:58 to 13:24 PST): 'life threatening' warnings for San Diego County (two), Orange, Riverside and San Bernardino (flooding already occurring at Upland, 1 to 2 inches), and SE Inyo / San Bernardino (Shoshone, Baker). No Flash Flood Emergency

# California flash flooding moves south Dec 1 late afternoon: San Diego, Orange, Riverside, San Bernardino

| NWS warning (issued, until) | Rain | Wording |
|---|---|---|
| Northwestern San Diego County (San Diego office, 13:24 to 16:30 PST) | 1 to 2 in fallen, 1 to 2 in more possible, 0.5 to 0.75 in/hr | 'Life threatening flash flooding', ongoing or imminent; damage threat CONSIDERABLE |
| Orange, Riverside, San Bernardino (13:18 to 16:15 PST) | 1 to 2 in at Upland | **flash flooding already occurring**; life threatening; CONSIDERABLE |
| Southwestern San Diego County (12:58 to 16:00 PST) | 0.5 to 1.5 in, 1 to 2 in more possible | life threatening; CONSIDERABLE |
| SE Inyo and San Bernardino (Las Vegas office, 13:21 to 16:15 PST) | radar, thunderstorms | life threatening; Shoshone, Baker, Tecopa, Dumont Dunes, SR 127 |

- No Flash Flood Emergency wording and no record river level in any text, so ROUTINE under 7j. The Los Angeles, Ventura, Santa Barbara and south central Inyo warnings of card 031 expired 14:00 PST; eastern Kern runs to 17:00 PST.
- **So what:** the same storm (cards 017, 031) is now over the Inland Empire and San Diego, the densest property and logistics footprint after Los Angeles. Damage, road and rail closures and any insured-loss read are AEOLUS's.

**Asks.** AEOLUS: damage and insured-loss read across the southern counties. SHADE, RED info.
