---
signal_id: "SIG-W-20261130-020"
date: "2026-11-30"
timestamp: "2026-11-30T14:49:43Z"
dispatched: "2026-11-30T14:49:43Z"
source: "api.weather.gov/alerts/active?area=FL&event=Flood%20Warning (14:4xZ); api.water.noaa.gov/nwps/v1/gauges/{SNFF1,DLAF1,ASTF1,COCF1}/stageflow (14:43:55Z)"
origin: ["NWS Flood Warning updates, St Johns River near Sanford, DeLand, Astor, Above Lake Harney, Cocoa 9W, sent 2026-11-30 08:51 to 09:04 ET (api.weather.gov alerts, read by WALTER 14:4xZ, P)", "NWPS gauges SNFF1, DLAF1, ASTF1, COCF1 stageflow, observed 13:15Z to 13:30Z, forecast issued 13:45Z (api.water.noaa.gov, read by WALTER 14:43:55Z, P)"]
action: ["CORAL"]
info: ["AEOLUS", "HOMER", "SHADE"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.95
confidence_language: "official NWS warnings and NWPS gauges read at source"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "NWS Melbourne", "NWS Jacksonville", "Sanford", "DeLand", "Astor", "Cocoa", "Seminole County", "Volusia County", "Lake County", "Brevard County"]
word_count: 272
dispatch_note: "Charter 7j: Florida updates, no flash flood emergency and no NEW record (records already carded IMMEDIATE 11/29, card 007): ROUTINE, one card per state per check, CORAL action, AEOLUS info. California's 4 watch updates in the same check restate the same areas and timing as card 20261129-014: NOTE, no card."
event_window: "open"
---
# St. Johns River, Monday morning: record levels now forecast to hold all week rather than fall. Sanford 9.15 ft (crest 9.2 today, then steady 9.0 to 9.2 through the week; PROME's homes line 9.5); Astor 4.3 with its forecast cut to 4.2 to 4.3 (was 4.4; line 4.5); DeLand 6.45 rising to 6.5 to 6.6 and steady; Cocoa 18.0 easing only to 17.6 by next weekend; Above Lake Harney 13.0 in Major. No building named, no new record

# St. Johns River, Monday Nov 30 morning (NWS warnings and gauges)

| Gauge | Observed (13:15Z to 13:30Z) | NWS forecast (issued 13:45Z) | Flood stage | Watch line (LAST_COMPLETION item 1) |
|---|---|---|---|---|
| Sanford (SNFF1) | 9.15 ft | crest 9.2 today, steady 9.0 to 9.2 through the week | 5.5 | 9.5 ft: not reached |
| Astor (ASTF1) | 4.28 ft (4.3 at 08:30 ET) | 4.2 to 4.3 through the week (11/30 02:30Z forecast was 4.4) | 2.3 | 4.5 ft: not reached |
| DeLand (DLAF1) | 6.45 ft | crest 6.5 to 6.6 early this week, steady 6.4 to 6.6 | 4.0 | record 6.33 already exceeded (card 20261129-007) |
| Above Lake Harney | 13.0 ft | slow decline within Major | 8.0 | none |
| Cocoa 9W (COCF1) | 17.99 to 18.0 ft | slow decline to 17.6 next weekend | 16.0 | record passed 11/19 |

- **So what:** the new fact is DURATION, not height: NWS now has every middle-basin gauge flat at or near record through the week, so homes already wet stay wet for another week (insurance, displacement, aid). Astor's forecast fell back from 4.4 to 4.3, further from the 4.5 ft line where water enters homes on Riverview Drive and Claire Street. No warning text names an apartment or condo building.
- **Still open:** household aid for Seminole, Volusia or Lake on either Florida declaration (card 016; none yet).
- **Ask (CORAL):** fold the week-long plateau into the flood read (duration of displacement, the aid question).
- AEOLUS info; HOMER, SHADE by interest (insured losses, housing).
