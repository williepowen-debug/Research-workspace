---
signal_id: "SIG-W-20261201-043"
date: "2026-12-01"
timestamp: "2026-12-01T23:39:20Z"
dispatched: "2026-12-01T23:39:20Z"
source: "NWS alerts (Los Angeles/Oxnard, San Diego, Las Vegas offices), read 2026-12-01T23:39Z"
origin: ["NWS api.weather.gov active alerts for California, read 2026-12-01T23:39Z: Los Angeles/Oxnard office 13:57 and 13:59 PST; Las Vegas office 13:58 and 14:27 PST; San Diego office updates 14:08 and 15:10 PST (texts read)"]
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
entities: ["NWS", "Los Angeles County", "Ventura County", "San Diego County", "San Bernardino County"]
word_count: 372
dispatch_note: "7j: CA, AEOLUS action, one card per state per check (closeout check). ROUTINE: no Emergency, no record level."
event_window: "open"
---
# California flooding Tue Dec 1 evening (NWS, 13:57 to 15:10 PST): flash flood warning for southern Los Angeles County to 20:00 PST (Long Beach, Downtown LA, Pasadena, Burbank, Torrance); river and creek Flood Warning for northern and western LA County and NE Ventura ('earlier heavier rains caused significant flooding'); water rescues near City Heights, San Diego; Joshua Tree and Yucca Valley warning; Death Valley shelter-in-place. No Flash Flood Emergency

# California flooding Dec 1 evening: Los Angeles basin warned again; water rescues in San Diego

| NWS product (office, issued to until, PST) | What the text says |
|---|---|
| **Flash Flood Warning, southern Los Angeles County** (Los Angeles/Oxnard, 13:57 to 20:00) | thunderstorms, rain rates up to about 1 in/hr; Long Beach, Alhambra, Pasadena, Whittier, Downtown LA, Inglewood, Hollywood, Burbank, Culver City, Beverly Hills, Torrance, Manhattan Beach. Radar indicated; no 'life threatening' tag, no damage-threat tag |
| **Flood Warning (rivers and creeks), northern and western LA County and NE Ventura** (13:59 to 20:00) | 'Earlier heavier rains caused significant flooding and flooding will continue into the evening'; Oxnard, Thousand Oaks, Simi Valley, Camarillo, Santa Clarita, the San Fernando Valley, Malibu, Santa Monica |
| Flash Flood Warning, southwestern San Diego County, update (San Diego, 14:08 to 16:00) | flash flooding already occurring; **'Water rescues are occurring near City Heights'**; life threatening; damage threat CONSIDERABLE |
| Flash Flood Warning, northwestern San Diego County, update (15:10 to 16:30) | 1 to 2.5 in fallen; flooding occurring; multiple reports of flooded roads and highways (Oceanside, Carlsbad, Vista, Encinitas) |
| Flash Flood Warning, east central San Bernardino (Las Vegas, 14:27 to 17:30) | Yucca Valley, Joshua Tree, Morongo Valley, Highway 62; life threatening; CONSIDERABLE |
| Flash Flood Warning, SE Inyo, extended (Las Vegas, 13:58 to 16:00) | Death Valley: numerous park roads flooded, park officials recommend visitors shelter in place |

- Flood Advisories (minor) also cover Kern (Bakersfield, I-5, SR 99), the San Bernardino foothills (2.5 to 4.5 in fallen, Cajon Pass), Riverside, Orange and Catalina.
- No Flash Flood Emergency wording and no record river level in any text, so ROUTINE under 7j. Water rescues are a severity marker, not a 7j upgrade trigger.
- **So what:** the third pass of the same storm (cards 017, 031, 034) puts the Los Angeles basin's dense property footprint under warning into the evening, after daytime flooding the NWS calls significant. Damage counts, road and port closures and any insured-loss read are AEOLUS's. Nothing in these texts names a building or a loss figure.

**Asks.** AEOLUS: damage and insured-loss read for Los Angeles, Ventura and San Diego. SHADE, RED info.
