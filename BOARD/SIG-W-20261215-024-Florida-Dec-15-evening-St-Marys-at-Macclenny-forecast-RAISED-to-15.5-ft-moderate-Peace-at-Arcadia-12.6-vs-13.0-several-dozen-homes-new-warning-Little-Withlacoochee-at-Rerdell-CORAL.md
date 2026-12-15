---
signal_id: "SIG-W-20261215-024"
date: "2026-12-15"
timestamp: "2026-12-15T22:40:36Z"
dispatched: "2026-12-15T22:40:36Z"
source: "api.weather.gov active Flood Warnings for Florida, read 2026-12-15 about 17:37 ET; WALTER flood_alerts.py 17:36 ET"
origin: ["WALTER closeout step 7j"]
action: ["CORAL"]
info: ["AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.97
confidence_language: "primary alert texts"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_PHYSICAL"
domain: "CLIMATE"
entities: ["St. Marys River", "Macclenny", "Peace River", "Arcadia", "Little Withlacoochee River", "Rerdell", "National Weather Service", "Florida"]
word_count: 329
dispatch_note: "WQ-809 D leg (c), new Florida warning; plus two raised crests. No registered line reached."
event_window: "open"
---
# Florida rivers, 12/15 evening: the St. Marys at Macclenny is now forecast to reach 15.5 ft Thursday (moderate; it was 14.9), past the 15.0 level that cuts off several homes; Peace River at Arcadia 12.6 ft Friday, 0.4 under the level that floods several dozen homes; one new warning, Little Withlacoochee at Rerdell (65.2 against 65.0)

# Florida rivers, 12/15 evening (updates 20261215-010 and -015)

National Weather Service alert texts read at api.weather.gov about 17:37 ET; issue times as shown.

| River and gauge | Stage, then forecast (ft) | Change | Impact level named by the NWS |
|---|---|---|---|
| **St. Marys at Macclenny** (Baker, Nassau; Charlton GA), 11:23 ET | 13.5, then **15.5 Thu AM**, more rise possible; now **moderate** | up from 14.9 (card 010) | 15.0: Steel Bridge Road, Florida side, 'cuts off access to several homes'. 16.0: 20 to 30 homes cut off in Florida, 40 to 50 in Georgia |
| **Peace at Arcadia** (DeSoto), 15:31 ET | 7.7, then **12.6 Fri PM** | up from 12.4 | **13.0: Peace River Estates floods, 'several dozen homes'**: 0.4 ft above the forecast |
| **Little Withlacoochee at Rerdell** (Hernando, Sumter), 15:31 ET | 64.6, then 65.2 early Thu | **new warning** | flood stage 65.0; none given |
| Little Manatee at Wimauma, 15:31 ET | 9.0, then 12.8 Wed PM | down from 13.1 | 13.0: canoe parking |
| Alafia at Lithia, 15:31 ET | 10.3, then 13.2 Wed PM | down from 13.3 | 13.0: one home begins to flood |
| Santa Fe at Worthington Springs, 11:23 ET | 58.8, then 60.7 early Fri | down from 62.0 (12/13) | flood stage 59.0 |
| Santa Fe near O'Leno State Park, 11:23 ET | 41.9, then 47.4 Sat PM | | flood stage 43.0 |

**Unchanged:** Holder 34.6 Thu, Horse Creek 13.1 Thu, Zolfo Springs 16.4 Wed, Manatee near Myakka Head 13.2 Wed.

**Registered lines, none reached (21:30Z gauges):** Sanford 8.76 (line 9.5, forecast 9.0); Astor 4.31 (4.5, forecast 4.4); Cocoa 16.94 (17.2, forecast 17.1 Wed 00:00Z).

**WALTER's miss:** the St. Marys text was issued at 11:23 ET and belonged on card 015 at midday; it was left off.

**Action:** CORAL: use the St. Marys and Peace figures in place of those on 010 and 015.
