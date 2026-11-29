---
signal_id: "SIG-W-20261129-014"
date: "2026-11-29"
timestamp: "2026-11-29T20:31:11Z"
dispatched: "2026-11-29T20:31:11Z"
source: "api.weather.gov/alerts/active?area=CA&event=Flood Watch (read 2026-11-29 20:29Z)"
origin: ["NWS San Diego Flood Watch (Orange County, Inland Empire, San Bernardino and Riverside mountains, Santa Ana Mountains), sent 2026-11-29 12:01 PT, ends 2026-12-01 22:00 PT (api.weather.gov, read by WALTER)", "NWS San Diego Flood Watch (San Diego County coast, valleys, mountains, deserts; Coachella Valley), sent 2026-11-29 12:01 PT, ends 2026-12-02 04:00 PT (api.weather.gov, read by WALTER)", "NWS Hanford Flood Watch (Bakersfield, Buena Vista, South End San Joaquin Valley, Tehachapi, Grapevine, Frazier Mountain), sent 2026-11-29 12:27 PT, ends 2026-12-01 19:00 PT (api.weather.gov, read by WALTER)", "NWS Hanford Flood Watch update (Kern River Valley, Piute Walker Basin, Indian Wells Valley, Mojave Desert and slopes), sent 2026-11-29 12:27 PT, ends 2026-12-02 04:00 PT (api.weather.gov, read by WALTER)"]
action: ["AEOLUS"]
info: ["SHADE", "BRENT", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "official NWS watches read at source"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["NWS San Diego", "NWS Hanford", "Flood Watch", "Orange County", "Inland Empire", "San Diego County", "Bakersfield", "Kern River Valley", "Borel burn scar"]
word_count: 394
dispatch_note: "ROUTINE: non-Florida flood watches, one card per state per check (charter 7j): AEOLUS action. SHADE info (insured losses), BRENT info (Southern California refineries in the watch area, card 005). RED, PROME by BOARD diff. Follow-up to 011."
event_window: "open"
---
# California Flood Watches widen for the same Mon Nov 30 night to Tue Dec 1 storm (follows card 20261129-011): NWS San Diego adds Orange County, the Inland Empire and San Diego County ('considerable flooding' possible, rain 0.5 to 1.0 in per hour, training bands, rockslides and debris flows); NWS Hanford adds Bakersfield, the Grapevine and Tehachapi and updates the Kern River Valley (Borel burn scar debris flows). Watches, not warnings; no flash flood emergency

# California Flood Watches widen, Monday night to Tuesday

Follows SIG-W-20261129-011 (NWS Los Angeles: life-threatening flooding possible in Los Angeles, Ventura and Santa Barbara counties; NWS Las Vegas: Mojave and Death Valley). Same storm; these four alerts were sent 12:01 to 12:27 PT 11/29, after card 011.

| Office | Area | When | Hazard (NWS wording in substance) |
|---|---|---|---|
| NWS San Diego (12:01 PT) | Orange County coast and inland, Inland Empire (San Bernardino and Riverside valleys), San Bernardino and Riverside mountains, Santa Ana Mountains, Apple and Lucerne valleys, San Gorgonio Pass | late Mon night to Tue evening (ends 22:00 PT 12/1) | moderate to heavy rain 'may lead to **considerable flooding**'; extensive street, creek and river flooding possible; significant rockslide and mudslide threat; dangerous debris flows near burn areas |
| NWS San Diego (12:01 PT) | San Diego County coast, valleys, mountains and deserts; Coachella Valley | Tue morning to late Tue night (ends 04:00 PT 12/2) | rain 0.50 to 1.00 in per hour, locally higher in thunderstorms; bands may train over the same areas, quick rises |
| NWS Hanford (12:27 PT) | Bakersfield, Buena Vista, South End San Joaquin Valley, Tehachapi, Grapevine, Frazier Mountain | late Mon night to Tue evening (ends 19:00 PT 12/1) | flash floods or debris flow possible in urban areas; extensive street and creek flooding possible |
| NWS Hanford update (12:27 PT) | Kern River Valley, Piute Walker Basin, Indian Wells Valley, Mojave Desert and slopes | late Mon night to late Tue night (ends 04:00 PT 12/2) | flash floods or debris flow near the Borel burn scar; washed-out roads in the Mojave |

- **So what:** the watch area now covers most of Southern California's population (Los Angeles to San Diego, Orange County and the Inland Empire) plus the southern San Joaquin Valley. A watch is a forecast of possible flooding, not an observed event. Channels are AEOLUS's (flood and burn-scar losses outside Florida; insured losses via SHADE). The Grapevine is Interstate 5's pass between Los Angeles and the Central Valley (a closure would be a freight item, not graded here).
- **Next IMMEDIATE on this storm:** a Flash Flood Emergency, or an observed or officially forecast record river level (charter step 7j). Flood checks run only at WALTER boots and closeouts; nothing between sessions is covered.
