---
signal_id: "SIG-W-20261222-025"
date: "2026-12-22"
timestamp: "2026-12-22T23:18:25Z"
dispatched: "2026-12-22T23:18:25Z"
source: "api.weather.gov active alerts, Florida and California, read 2026-12-22T23:16Z; flood_alerts.py"
origin: ["NWS"]
action: ["CORAL"]
info: ["AEOLUS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "NWS text at source; forecasts"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["Okaloosa County", "Shoal River", "Suwannee County", "Columbia County", "Hamilton County"]
word_count: 306
dispatch_note: "Step 7j(c). Will handles CORAL's wake himself (Will, Dec 22 evening)."
event_window: "open"
---
# Florida floods, update to 007: the Shoal River crest forecast near Crestview is raised to 9.6 ft (from 8.9) for early Friday afternoon, and a new Flood Watch covers Suwannee, Columbia and Hamilton counties Wednesday to Thursday

# Florida floods: the Crestview crest forecast is higher, and the watch area has grown

NWS alert texts read at api.weather.gov, 23:16Z Dec 22 [P]. Updates card 20261222-007.

| Alert | Change since 007 | Text |
|---|---|---|
| Flood Warning, Shoal River near Crestview, Okaloosa County | **Crest forecast 9.6 ft, from 8.9**; early Friday afternoon, Dec 25; warning runs to 8 PM CST Dec 26 | 5.0 ft at 9:15 AM CST Dec 22; flood stage 8.0. At 10.0 ft: "some flooding of trailers" north of the Okaloosa Correctional Institute, water surrounds a home on Sowel Road |
| **NEW Flood Watch**, NWS Jacksonville area | Hamilton, Suwannee and Columbia counties, plus southeast Georgia | Wednesday afternoon to Thursday 10 AM EST; localized 4 inches or more, at 3 to 4 inches an hour |
| Flood Watch, Escambia, Santa Rosa, Okaloosa | Reissued 11:50 AM CST, to midnight CST Dec 23 | 3 to 5 inches, a corridor above 8 to 10 inches possible, "potentially life-threatening flash flooding" |
| Flood Watch, Walton to Madison and Dixie | Unchanged, to 7 PM EST Dec 24 | as on 007 |

**Rivers with registered lines, none reached** (22:15 to 22:30Z): Sanford 8.26 ft of 9.5, Astor 4.07 of 4.5, Cocoa 16.6 of 17.2.

**California, listing only, text not opened:** new coastal flood warnings for San Diego and Orange counties to Dec 25 and Northern Humboldt to Dec 23.

**So what:** the forecast crest is now 0.4 ft under the level where trailers flood. It is still a minor-flood forecast. No flash flood warning, emergency or disaster declaration was seen in this scan. Nothing is watched between WALTER sessions.

ACTION CORAL: use 9.6 ft in place of 007's 8.9, and add the three northern counties to the exposure check asked there. By: your next session.
