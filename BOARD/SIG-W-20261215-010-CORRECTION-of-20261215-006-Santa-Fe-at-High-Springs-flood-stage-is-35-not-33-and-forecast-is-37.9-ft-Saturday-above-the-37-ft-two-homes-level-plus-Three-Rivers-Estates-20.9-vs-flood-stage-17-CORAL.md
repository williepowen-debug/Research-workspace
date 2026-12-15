---
signal_id: "SIG-W-20261215-010"
date: "2026-12-15"
timestamp: "2026-12-15T14:03:38Z"
dispatched: "2026-12-15T14:03:38Z"
source: "api.weather.gov active Florida flood warnings, texts read 2026-12-15 about 14:02Z"
origin: ["WALTER step 7j"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261215-006"]
corrects_direction: "High Springs row worsens: flood stage 35 not 33, forecast 37.9 passes the two-homes level; every other row holds"
kill_strings: ["above flood stage (33) Thu"]
confidence: 0.95
confidence_language: "primary warning texts read"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["Santa Fe River", "High Springs", "Three Rivers Estates", "Worthington Springs", "St. Marys River", "Black Creek", "National Weather Service"]
word_count: 255
dispatch_note: "Self-correction within minutes of 006 (Will 12/3 rule). R1 row COR-20261215-10 same commit; banner on 006. Recipients = 006's lines."
event_window: "open"
---
# CORRECTION of 20261215-006: Santa Fe River at High Springs has a 35 ft flood stage, not 33, and is forecast to 37.9 ft by Saturday, above the level where water nears two homes; Three Rivers Estates also forecast well over flood stage

# CORRECTION of 20261215-006 (Florida rivers)

**What 006 said (wrong):** Santa Fe at High Springs 'above flood stage (33) Thu'. WALTER took the first impact level (33.0 ft, docks and boat ramps) for the flood stage and did not carry the forecast crest.

**What the warning says** (National Weather Service Jacksonville, 08:56 ET 12/15 [P]): flood stage **35.0 ft**; now 31.7; over flood stage late Thursday morning, **37.9 ft Saturday morning**, additional rises possible. At 37.0 ft water begins to approach two residences at Southeast Resort Circle; at 39.0 access to the subdivision is restricted.

**Direction: worse than 006 read, not better.** The home level is forecast to be passed by 0.9 ft.

**Added from the 08:55 to 08:57 ET updates, not in 006:**

| Gauge | Now | Flood stage | Forecast |
|---|---|---|---|
| Santa Fe, Three Rivers Estates (Columbia, Gilchrist, Suwannee) | 11.0 | 17.0 | **20.9 Sat evening**, may rise further |
| Santa Fe, Worthington Springs | 58.6 | 59.0 | 62.4 Thu |
| Santa Fe, O'Leno State Park | 41.8 | 43.0 | 49.1 Fri |
| St. Marys, Macclenny | 12.8 | 12.0 | 14.9 Thu |
| North Fork Black Creek, Middleburg (Clay) | 17.0 | 15.0 | 17.6 tonight |

The impact text for all but O'Leno mentions homes or residences; WALTER did not match each forecast to each home level.

**What survives, unchanged:** every other row of 006 (Sanford, DeLand, Astor, Cocoa, Holder, Dunnellon, Fort White, Steinhatchee); no registered line reached; no new record.
