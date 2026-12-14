---
signal_id: "SIG-W-20261213-002"
date: "2026-12-14"
timestamp: "2026-12-14T01:15:20Z"
dispatched: "2026-12-14T01:15:20Z"
source: "api.weather.gov active alerts, area FL, read 2026-12-14T01:12:10Z (flood_alerts.py) and alert descriptions read whole; registry/FLOOD_LINES.tsv"
origin: ["WALTER flood step 7j"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "confirmed: official NWS warnings read directly; forecasts"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["National Weather Service", "Santa Fe River", "Worthington Springs", "St. Marys River", "Macclenny", "St. Johns River", "Astor", "Sanford", "Cocoa", "Florida"]
word_count: 452
dispatch_note: "Step 7j rule (c), a new Florida warning: ROUTINE, CORAL action, AEOLUS info. Not (a): the 'record' word matches name past crests, no record observed or forecast now. Not (d): no FLOOD_LINES line reached. No PRIORITY leg claimed. source: NWS primary."
event_window: "open"
---
# Florida rain event Sun 12/13 to Tue 12/15: two new north-Florida river flood warnings (Santa Fe River at Worthington Springs, crest 62.0 ft Wednesday evening against flood stage 59; St. Marys River at Macclenny, 14.5 ft early Wednesday afternoon against 12, more rises possible); flood watches across north and central Florida to Tuesday morning; St. Johns at Astor forecast back into major flood, 4.2 ft by Tue 06:00 against the 4.5 ft homes line

# Florida rain event: new north-Florida river warnings and the St. Johns lines (National Weather Service alerts read 2026-12-14T01:12Z)

**Source:** api.weather.gov active alerts for Florida, read by WALTER's flood tool at 01:12Z 12/14 and the alert texts read whole; no tornado watch or warning in force for Florida at that read (latest alerts sent 18:16 ET).

| # | Alert | Issued (ET) | What it says |
|---|---|---|---|
| 1 | **Flood Warning, Santa Fe River near Worthington Springs (Alachua and Union counties)** | 12/13 14:50 | Minor flooding forecast. Stage 54.2 ft at 14:15 Sun; to rise above flood stage (59.0) early Tuesday and crest **62.0 ft Wednesday evening**. At 60 ft a driveway near SW 102nd Court in Union County floods (impact table). Not found on the BOARD before (grep) |
| 2 | **Flood Warning, St. Marys River at Macclenny (Baker and Nassau, FL; Charlton, GA)** | 12/13 14:48 | Minor flooding forecast. Stage 8.2 ft at 13:45 Sun; above flood stage (12.0) Monday evening, **14.5 ft early Wednesday afternoon, additional rises possible**. At 14 ft the lower half of St. Mary's River Bluff Road floods, cutting off 15 to 20 homes on the Georgia side. Not found on the BOARD before |
| 3 | Flood Watches: Big Bend and Panhandle (Leon, Gadsden, Bay and others); north-east Florida (Suwannee, Baker, Nassau, Union, Bradford, Gilchrist, Flagler and others); Tampa Bay coast (Pinellas, Hillsborough, Citrus, Hernando, Pasco, Levy, Sumter); Volusia, Orange, Seminole and Lake | 12/12 23:46 to 12/13 14:39 | Through Tue 12/15 06:00 to 07:00 ET. Watches, not warnings |
| 4 | St. Johns River warnings (Sanford, above Lake Harney, DeLand, Astor, Cocoa) | 12/13 11:43 to 11:58 | Updates. The word 'record' in them refers to crests already past (Lake Harney 13.23 ft 11/25, Sanford 9.24 ft 12/1, DeLand 6.51 ft 12/2), carded at the time; **no new record is observed or forecast**. Astor: 3.9 ft at 11:30, fell briefly into moderate, **forecast to rise back into major flood stage early this week** on rain and north winds |

**Registered lines (FLOOD_LINES.tsv), at 01:12Z:** Sanford 8.41 ft (00:30Z) against 9.5 (Sanford Landing Apartments), forecast max 8.5; **Astor 3.88 ft against 4.5 (homes), forecast max 4.2 at Tue 06:00**; Cocoa 16.94 ft (00:15Z) against 17.2 (homes), forecast max 17.0. None reached. AEOLUS's 12/11 memo (DOCKET 12/14 row): 2 to 4 inches of rain, locally 6, over the upper basin Sunday night to Tuesday.

**Not covered:** the Storm Prediction Center outlook was not opened (the tornado risk on 20261212-007 row 7 is a broadcaster's post); WALTER's flood read covers only Florida and California and nothing between sessions. CORAL owns the Florida read; AEOLUS the basin and rain.
