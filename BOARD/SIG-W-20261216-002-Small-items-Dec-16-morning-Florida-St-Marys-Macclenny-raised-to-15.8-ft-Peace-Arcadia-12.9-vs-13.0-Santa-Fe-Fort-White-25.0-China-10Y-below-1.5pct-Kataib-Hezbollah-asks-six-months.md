---
signal_id: "SIG-W-20261216-002"
date: "2026-12-16"
timestamp: "2026-12-16T15:12:11Z"
dispatched: "2026-12-16T15:12:11Z"
source: "api.weather.gov active Florida Flood Warnings and api.water.noaa.gov gauges, read 2026-12-16 about 10:10 ET; RESEARCH-INTAKE data/2026-12-16/news.json (collected 2026-12-16T07:25Z)"
origin: ["WALTER closeout step 7j", "RESEARCH-INTAKE 2026-12-16 batch"]
action: ["CORAL"]
info: ["AEOLUS", "ZHAO", "BOND", "FALCON", "OSPREY", "YURI", "SAM", "VULCAN", "OTTO", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.85
confidence_language: "row 1 primary alert texts and gauges; other rows are title-only leads"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "META"
entities: ["St. Marys River", "Macclenny", "Peace River", "Arcadia", "Santa Fe River", "Fort White", "China 10-year yield", "Kataib Hezbollah", "Nvidia", "Vroom"]
word_count: 472
dispatch_note: "Small-items (WQ-622 A); ROUTINE. ACTION CORAL: use the row 1 figures in place of 20261215-024. No registered line reached."
event_window: "open"
---
# Small items, Wed 12/16 morning: two Florida rivers are now forecast to crest 0.1 to 0.2 ft under levels that flood or cut off dozens of homes (Peace at Arcadia, St. Marys at Macclenny); China's 10-year yield reported below 1.5%; Kataib Hezbollah asks for six months to leave its base

# Small items, Wed 12/16 morning (81 lane titles read; flood alerts 10:09 ET)

Logging is not scoring (WQ-622 A).

**1. Florida rivers, forecasts raised (updates 20261215-024).** National Weather Service texts and gauges [P]. CORAL action.

| River and gauge | Latest, then forecast (ft) | Was (024) | Impact level named by the NWS |
|---|---|---|---|
| **St. Marys at Macclenny** | 15.1 (08:45 ET), then **15.8 early Thu** | 15.5 | 16.0: 20 to 30 homes cut off in Florida, 40 to 50 in Georgia. **0.2 above the forecast** |
| **Peace at Arcadia** | 10.3 (09:30 ET), then **12.9 Fri** | 12.6 | 13.0: several dozen homes flood. **0.1 above the forecast** |
| **Santa Fe at Fort White** | 20.9 (Tue 21:45 ET), then **25.0 Sun evening**, more rise possible | not on 024 | 25.0: damage to low homes likely; flood stage 23.0 |
| Steinhatchee at US 19 | 22.2, slowly rising, no forecast | not on 024 | 23.0: water under all houses on River Road NE; equals the 2014 crest |

**Registered lines, none reached:** Sanford 8.69 (line 9.5, forecast 8.9); Astor 4.35 (4.5, forecast 4.4); Cocoa 16.88 (17.2, forecast 17.0). The warnings for Sanford and DeLand now say 'approaches the flood of record'; that is not a new record, and Sanford's forecast is under this month's 9.24.

| # | Item | Owner | Theme | Grade |
|---|---|---|---|---|
| 2 | China's 10-year yield below 1.5% on easing bets (Bloomberg, 12/16); 1.53% on 20261211-016. One search did not confirm the level | ZHAO, BOND | combo:ZHAO/yields | title only |
| 3 | Kataib Hezbollah asks for six months to leave Jurf al-Sakhar (Kurdistan24, 12/15); on 20261215-032 it refused to leave | FALCON | combo:FALCON/iraq-militias | title only |
| 4 | Trump closes the G20 saying Putin wants a deal and Zelensky does not; FT says the US rebuffed Ukraine | OSPREY, YURI | combo:OSPREY/ceasefire | title only |
| 5 | Trump-Xi dinner: outcome still not found by my search, about 10:10 ET. Truce ends 2027-01-10 | ZHAO | combo:ZHAO/truce | search only |
| 6 | Korean won down 1% as investors sell tech and bank shares (Bloomberg) | SAM | combo:SAM/fx | title only |
| 7 | Nvidia has halved from its October record (FT); a second FT title asks what Lutnick could face 'over Nvidia scandal' | VULCAN | combo:VULCAN/nvidia-governance | title only |
| 8 | Vroom sells $292.06M of subprime auto loans into a securitization | OTTO | combo:OTTO/abs-issuance | title only |
| 9 | Martin County, Florida: 'fire fee' and possible firefighter layoffs | CORAL | combo:CORAL/local-fiscal | title only |

**Repeats:** Brightspeed, Iraq brigades order, CoreWeave $4.3B, Japan's record yen oil bill (20261215-027), Russia's LPG limit, Boeing notices, gasoline, Lennar preview.
