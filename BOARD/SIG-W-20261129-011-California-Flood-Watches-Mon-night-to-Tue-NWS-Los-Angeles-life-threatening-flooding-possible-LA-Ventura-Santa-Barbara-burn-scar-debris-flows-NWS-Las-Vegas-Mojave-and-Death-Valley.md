---
signal_id: "SIG-W-20261129-011"
date: "2026-11-29"
timestamp: "2026-11-29T19:33:56Z"
dispatched: "2026-11-29T19:33:56Z"
source: "api.weather.gov/alerts/active?area=CA&event=Flood Watch (read 2026-11-29)"
origin: ["NWS Los Angeles/Oxnard Flood Watch, sent 2026-11-29 10:56 PT, ends 2026-12-01 22:00 PT (api.weather.gov, read by WALTER)", "NWS Las Vegas Flood Watch, sent 2026-11-29 11:23 PT, ends 2026-12-02 04:00 PT (api.weather.gov, read by WALTER)"]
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
entities: ["NWS Los Angeles", "NWS Las Vegas", "Flood Watch", "Los Angeles County", "Ventura County", "Santa Barbara County", "burn scar debris flows"]
word_count: 240
dispatch_note: "ROUTINE: non-Florida flood watches, one card per state per check (charter 7j): AEOLUS action. SHADE info (insured losses), BRENT info (El Segundo area, card 005). RED, PROME by BOARD diff."
event_window: "open"
---
# California Flood Watches for a powerful storm late Mon Nov 30 night through Tue Dec 1: NWS Los Angeles says LIFE THREATENING flooding is possible in Los Angeles, Ventura and Santa Barbara counties (rain 0.5 to 1.0 in per hour, locally 1.5; dangerous debris flows near recent burn scars; mudslides); NWS Las Vegas covers Death Valley, the Mojave and Owens Valley South (0.5 to 1.5 in totals, flash flooding). Watches, not warnings; no flash flood emergency

# California Flood Watches, Monday night to Tuesday

| Office | Area | When | Hazard (NWS wording in substance) |
|---|---|---|---|
| NWS Los Angeles/Oxnard (sent 10:56 PT 11/29) | Los Angeles, Ventura, Santa Barbara counties incl. Santa Clarita Valley, Santa Ynez Valley and mountains, Cuyama Valley, Channel Islands, Catalina | late Mon night to Tue evening (ends 22:00 PT 12/1) | **'LIFE THREATENING flooding ... is possible'**; rain 0.50 to 1.00 in per hour, locally 1.50 near thunderstorms; swift-water rescues possible; rockslides and mudslides in canyons; **dangerous debris flows in and around recent burn scars** |
| NWS Las Vegas (sent 11:23 PT 11/29) | Death Valley NP, Western and Eastern Mojave, Morongo Basin, Owens Valley South | late Mon night to late Tue night (ends 04:00 PT 12/2) | prolonged moderate to heavy rain, 0.5 to 1.5 in totals locally higher; flash flooding of washes and low-water crossings; road damage |

- **So what:** a watch is a forecast of possible flooding, not an observed event. The channels are AEOLUS's (atmospheric-river and burn-scar losses outside Florida, insurance via SHADE). The same storm covers the El Segundo area two days after the 11/28 quake (card 005); nothing links them beyond geography.
- **Next IMMEDIATE on this storm:** a Flash Flood Emergency, or an observed or officially forecast record river level, per charter step 7j. Flood checks run only at WALTER boots and closeouts; nothing between sessions is covered.
