---
signal_id: "SIG-W-20261130-029"
date: "2026-11-30"
timestamp: "2026-11-30T22:19:11Z"
dispatched: "2026-11-30T22:19:11Z"
source: "api.weather.gov/alerts/active?area=CA (read 2026-11-30T22:18Z)"
origin: ["NWS Los Angeles/Oxnard Flood Watches, sent 2026-11-30 11:29 PT, end 2026-12-01 22:00 PT (api.weather.gov, read by WALTER 22:18Z, P)", "NWS Las Vegas Flood Watches, sent 2026-11-30 13:54 PT, end 2026-12-02 04:00 and 16:00 PT (api.weather.gov, read by WALTER 22:18Z, P)", "NWS Hanford Flood Watch updates 12:49 PT (unchanged areas)"]
action: ["AEOLUS"]
info: ["SHADE", "BRENT", "RED"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.95
confidence_language: "official NWS watches read at source"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["NWS Los Angeles", "NWS Las Vegas", "Flood Watch", "Los Angeles County", "Ventura County", "San Luis Obispo County", "Santa Barbara County", "Colorado River", "Arizona"]
word_count: 263
dispatch_note: "Charter 7j: non-Florida watches, one card per state per check; AEOLUS action. Follows 20261129-011 and -014. No flash flood emergency in the CA alert feed at 22:18Z."
event_window: "open"
---
# California storm, late Mon night to Tue (watches, not warnings; no flash flood emergency at 22:18Z): NWS Los Angeles now says 'high risk for dangerous and potentially LIFE THREATENING flooding' in Los Angeles, Ventura and southern Santa Barbara counties (swift-water rescues, road closures, rockslides) and adds a new watch for San Luis Obispo County and northern Santa Barbara ('moderate to high risk'); NWS Las Vegas extends watches to the Las Vegas Valley, Colorado River Valley and northwest Arizona through Wed afternoon

# California storm: watches raised and widened

| Office | Area | When | Wording (substance) |
|---|---|---|---|
| NWS Los Angeles (11:29 PT) | Los Angeles, Ventura, southern Santa Barbara, Catalina, Santa Clarita | late tonight to Tue evening (ends 22:00 PT 12/1) | **high risk** of dangerous and **potentially life-threatening** flooding; swift-water rescues; several lane and road closures; rockslides and mudslides (card 011 of 11/29 said 'life threatening flooding is possible') |
| NWS Los Angeles (11:29 PT), **new** | San Luis Obispo County (beaches, inland, Santa Lucia Mountains, southern Salinas Valley) and northern Santa Barbara (Cuyama, Santa Ynez) | same | moderate to high risk of dangerous flooding |
| NWS Las Vegas (13:54 PT) | Las Vegas Valley, Colorado River Valley, Lake Havasu, Lake Mead and Mohave (Arizona side), Cadiz Basin, Mojave, Death Valley | Tue morning to Wed afternoon (ends 16:00 PT 12/2) | increasing risk of flooding with thunderstorms; washes over roads |
| NWS Hanford, NWS San Diego | unchanged from card 20261129-014 | through Tue night | as before |

- **So what:** the Southern California storm is now forecast at a higher risk level for the Los Angeles basin overnight into Tuesday, with the watch area extended north to San Luis Obispo and east into Arizona. Watches, not warnings; the IMMEDIATE line is a flash flood emergency or a record river level (charter 7j), checked again at closeout.
- **Ask (AEOLUS):** storm read for the insured-loss and road-closure channel. BRENT info (Southern California refineries in the watch area, card 20261129-005); SHADE info (insured losses).
