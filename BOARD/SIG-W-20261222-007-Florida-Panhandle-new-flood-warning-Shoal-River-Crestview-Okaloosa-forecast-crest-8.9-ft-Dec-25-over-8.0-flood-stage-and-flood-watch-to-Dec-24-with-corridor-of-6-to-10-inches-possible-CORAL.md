---
signal_id: "SIG-W-20261222-007"
date: "2026-12-22"
timestamp: "2026-12-22T13:16:27Z"
dispatched: "2026-12-22T13:16:27Z"
source: "api.weather.gov active alerts FL and flood_alerts.py run 2026-12-22 about 13:12Z (rc 0 on the third try; the first two failed on a read error and a timeout)"
origin: ["NWS"]
action: ["CORAL"]
info: ["AEOLUS", "MARCO", "SHADE", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.95
confidence_language: "NWS texts read whole; rainfall is a forecast"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["Shoal River", "Okaloosa", "Florida Panhandle", "NWS"]
word_count: 349
dispatch_note: "Step 7j test (c): a new Florida warning. ROUTINE by its letter."
event_window: "open"
---
# Florida Panhandle: a new NWS Flood Warning for the Shoal River near Crestview, Okaloosa County (5.1 ft Dec 21, forecast crest 8.9 ft early Fri Dec 25, flood stage 8.0), under Flood Watches through Dec 23 and 24 that warn of 2 to 5 inches of rain and a possible corridor of 6 to 10 inches with life-threatening flash flooding

# Florida Panhandle: new river flood warning, and a flood watch for Christmas week

NWS alert texts read at api.weather.gov, about 13:15Z Dec 22 [P].

| Alert | Where | Level and forecast | Impact in the text |
|---|---|---|---|
| **Flood Warning, NEW** (NWS Mobile, 8:17 PM CST Dec 21) | Shoal River near Crestview, Okaloosa County | 5.1 ft at 7:15 PM CST Dec 21; above 8.0 ft flood stage Thursday afternoon; **crest 8.9 ft early Friday Dec 25** | at 8.5 ft, water in yards on Sowel Road |
| **Flood Watch, NEW** (NWS Tallahassee, 1:28 AM EST Dec 22) | Panhandle and Big Bend: Walton to Madison and Dixie, with Tallahassee, Panama City and nearby Alabama and Georgia | late tonight to 7 PM EST Dec 24; 2 to 4 inches, "in excess of 6 to 10 inches" possible in a corridor | "life-threatening flash flooding" |
| **Flood Watch, NEW** (NWS Mobile, 11:27 PM CST Dec 21) | Escambia, Santa Rosa and Okaloosa counties | Tuesday evening to midnight CST Dec 23; 3 to 5 inches, corridor of 8 to 10 or more possible | "life-threatening flash flooding" |

**Same scan, no change:** Myakka (Sarasota) 7.1 ft and Peace River at Arcadia (DeSoto) 11.9 ft are extensions of existing warnings, both falling. The St. Johns lines are not reached: Sanford 8.27 of 9.5 ft, Astor 4.08 of 4.5, Cocoa 16.6 of 17.2 (12:15 to 12:30Z). California coastal flood warnings run to Dec 25 and 26; Orange County and San Diego County are new since Dec 21 (listing only, text not opened).

**So what:** the river warning is minor on its own. The watch is what matters: it is a forecast, not a flood, and the corridor's location is not known yet. No flash flood warning, emergency or disaster declaration was in effect in this scan. Whether a storm there would touch insured housing or a named loan is CORAL's read.

ACTION CORAL: note the watch and name any Panhandle exposure you would want checked if a flash flood warning follows. By: your next session.
