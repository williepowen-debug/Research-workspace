---
signal_id: "SIG-W-20261214-001"
date: "2026-12-14"
timestamp: "2026-12-14T13:04:11Z"
dispatched: "2026-12-14T13:04:11Z"
source: "NWS product text at forecast.weather.gov read 2026-12-14T12:59:15Z to 12:59:32Z (JAX FFW, TAE FFW, TBW CFW, MLB FLS); flood_alerts.py 12:58:31Z (alert list and NWPS gauges); registry/FLOOD_LINES.tsv"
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
entities: ["National Weather Service", "Columbia County", "Gilchrist County", "Suwannee County", "Dixie County", "Lafayette County", "Taylor County", "Levy County", "Citrus County", "St. Johns River", "DeLand", "Sanford", "Astor", "Cocoa", "Florida"]
word_count: 528
dispatch_note: "Step 7j rule (c), new Florida warnings: ROUTINE, CORAL action, AEOLUS info. Not (a): record words restate past crests. Not (b): no flash flood emergency. Not (d): no FLOOD_LINES line reached. No PRIORITY leg claimed. source: NWS primary."
event_window: "open"
---
# Florida Mon 12/14 morning: new flash flood warnings in the Suwannee valley (2 to 3.5 inches fallen, to 9:00 AM) and the Big Bend (to 8:30 AM); coastal flood warning for Levy and Citrus to 8 PM ('significant'); flood watches across central and south Florida to Tuesday evening; St. Johns no new record, no registered line reached (Astor forecast 4.3 ft vs the 4.5 homes line)

# Florida, Mon 12/14 morning: new flash flood warnings in the Suwannee valley and Big Bend, a coastal flood warning for Levy and Citrus, flood watches to Tuesday evening (NWS products read 12:59Z)

**Source:** NWS product text read once each at forecast.weather.gov, 12:59:15Z to 12:59:32Z (Jacksonville FFW 658 AM EST, Tallahassee FFW 425 AM EST, Tampa Bay Ruskin coastal hazard message 618 AM EST, Melbourne flood statement 1030 PM EST Sun 12/13); alert list and river gauges from WALTER's flood tool 12:58:31Z (api.weather.gov alerts, NWPS gauges). ⚠️ api.weather.gov was then refused to WALTER for this session (own error: a follow-up request sent without a client name drew a block page), so this session cannot re-run the alert list; product pages and gauges remain readable.

| # | Item | Status | Owner note |
|---|---|---|---|
| 1 | **Flash Flood Warning, southwestern Columbia, northern Gilchrist, southeastern Suwannee counties, 6:58 to 9:00 AM EST.** Radar: 2 to 3.5 inches have fallen, up to 1 more possible; flash flooding ongoing or expected (Fort White, Branford, Ichetucknee Spring, Bell, O'Brien, Hildreth) | NWS Jacksonville, issued 11:58Z [P] | CORAL action; same basin as the Santa Fe at Worthington Springs warning on card 20261213-002 (crest 62.0 ft Wednesday vs flood 59); a forecast revision is the follow-up |
| 2 | **Flash Flood Warning, northern Dixie, Lafayette, southeastern Taylor counties, 4:25 to 8:30 AM EST** (Mayo, Steinhatchee, Keaton Beach) | NWS Tallahassee, issued 09:25Z [P] | radar-indicated, no rainfall total given |
| 3 | **Coastal Flood Warning (upgraded from an advisory), Coastal Levy and Coastal Citrus, to 8 PM EST tonight:** 'significant coastal flooding'; numerous roads may close; low-lying homes, businesses and some critical infrastructure inundated | NWS Tampa Bay, issued 11:18Z [P] | no water-level figure in the message; high rip-current risk Pinellas to Lee through Wednesday |
| 4 | **Flood watches across central and south Florida to Tue 12/15 19:00 EST** (Orange, Seminole, Volusia, Lake, Osceola, Polk, Okeechobee, Indian River to Martin, Manatee to Lee, Hardee, Highlands, DeSoto) | alert list 12:58Z (headlines) | watch, not a warning |
| 5 | **St. Johns River, no new record and no registered line reached:** DeLand 6.0 ft at 9:30 PM Sun (major; its record crest 6.51 ft on 12/2, carded then), forecast slow decline then minor rises; Sanford 8.39 ft (11:30Z) vs the 9.5 line, forecast max 8.5 Tue; Astor 3.84 vs 4.5, forecast max 4.3 Tue 18:00Z; Cocoa 16.9 vs 17.2, forecast max 17.0 | Melbourne FLS [P]; NWPS gauges via flood tool | The 'record' word matches on the St. Johns warnings restate the early-December crests (rule (a) not met). Astor's forecast rose from 4.2 to 4.3: 0.2 ft under the homes line |

Step 7j: rule (c), a new Florida warning, ROUTINE; not (a) (no record observed or forecast now), not (b) (no flash flood emergency), not (d) (no FLOOD_LINES line reached). Forward view: the watches run to Tuesday evening, so the St. Johns forecasts (Astor 4.3 vs 4.5, Cocoa 17.0 vs 17.2) are the lines most likely to move; a forecast at either line is a (d) card and a wake to CORAL and AEOLUS.
