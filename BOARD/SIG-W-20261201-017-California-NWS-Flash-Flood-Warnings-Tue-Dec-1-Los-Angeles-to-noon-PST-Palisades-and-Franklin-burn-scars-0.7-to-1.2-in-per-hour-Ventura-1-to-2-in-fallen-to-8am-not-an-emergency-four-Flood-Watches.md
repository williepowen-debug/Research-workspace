---
signal_id: "SIG-W-20261201-017"
date: "2026-12-01"
timestamp: "2026-12-01T14:35:07Z"
dispatched: "2026-12-01T14:35:07Z"
source: "api.weather.gov active alerts read 2026-12-01T14:33:37Z; flood_alerts.py 14:33:32Z"
origin: ["NWS API api.weather.gov/alerts/active?area=CA&event=Flash Flood Warning, read by WALTER 2026-12-01T14:33:37Z (P)", "flood_alerts.py output 2026-12-01T14:33:32Z (four Flood Watches: Kern and San Joaquin south end to 19:00 PST, Kern River Valley and Mojave slopes, San Diego County, Inland Empire to 12/2)", "FT title in the Research-Intake lane 12/1: 'Los Angeles braces for life-threatening storms and flash floods' (title only)"]
action: ["AEOLUS"]
info: ["SHADE", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.95
confidence_language: "official NWS alert text read directly; no damage reports read"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["National Weather Service", "Los Angeles County", "Ventura County", "Palisades burn scar", "Franklin burn scar"]
word_count: 279
dispatch_note: "CLIMATE_MACRO, step 7j: one card per state per check; outside Florida AEOLUS action. ROUTINE: warnings, no Flash Flood Emergency and no record level (the IMMEDIATE lines). SHADE info for the California property-insurance channel."
event_window: "open"
---
# California storm, Tue Dec 1 (NWS, read 14:33Z): Flash Flood Warning for Los Angeles County until 12:00 PST (radar, 0.7 to 1.2 in per hour; Malibu, Santa Monica, San Fernando Valley, Santa Clarita, Antelope Valley; Palisades and Franklin burn scars named, debris flows); Ventura County until 08:00 PST (1 to 2 in fallen; Oxnard, Thousand Oaks, Simi Valley, Naval Base Ventura County). Warnings, not a Flash Flood Emergency; no record level. Flood Watches over San Diego, the Inland Empire and Kern to Dec 2

# California flash flood warnings, Tue Dec 1: Los Angeles burn scars under warning to noon

| Alert (NWS Los Angeles/Oxnard) | Issued | Until | Basis | Places named |
|---|---|---|---|---|
| Flash Flood Warning, Los Angeles County | 05:49 PST | 12:00 PST | radar; 0.7 to 1.2 in per hour expected | Malibu, Santa Clarita, Chatsworth, Northridge, Van Nuys, Woodland Hills, Encino, North Hollywood, Agoura Hills, Santa Monica, Lancaster, Palmdale, Sylmar; **Palisades and Franklin burn scars** (rock slides, mud slides, debris flows) |
| Flash Flood Warning, Ventura County | 05:14 PST | 08:00 PST | radar and gauges; 1 to 2 in fallen | Oxnard, Thousand Oaks, Simi Valley, Camarillo, Fillmore, Moorpark, Santa Paula, Port Hueneme, Naval Base Ventura County |
| Flood Watches (4) | 03:40 to 04:31 PST | 12/1 19:00 PST to 12/2 04:00 PST | forecast | Kern and southern San Joaquin Valley, Kern River Valley and Mojave slopes, San Diego County, Inland Empire and San Bernardino mountains |

- **Severity:** NWS tags both warnings Severe / Likely with no damage-threat tag. Neither is a Flash Flood Emergency, so the 7j IMMEDIATE line is not met; a debris flow that closes Pacific Coast Highway or damages homes on the Palisades scar is the escalation to watch. The Ventura warning expires at 08:00 PST (16:00Z).
- **So what:** the burn scars of the January 2025 fires are the property channel (insurance, recovery rebuilds). This is the event card 20261130-029 forecast. AEOLUS owns the climate-to-economy read; WALTER has no damage figure.

**Asks.** AEOLUS: log the event and say whether anything here moves a channel row. SHADE info (California property insurance). RED by BOARD.
