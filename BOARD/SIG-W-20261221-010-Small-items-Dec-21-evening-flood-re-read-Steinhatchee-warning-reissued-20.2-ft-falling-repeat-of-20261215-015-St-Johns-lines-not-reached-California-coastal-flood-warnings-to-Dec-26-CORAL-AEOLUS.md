---
signal_id: "SIG-W-20261221-010"
date: "2026-12-21"
timestamp: "2026-12-21T22:16:17Z"
dispatched: "2026-12-21T22:16:17Z"
source: "AGENTS/WALTER/tools/flood_alerts.py run 2026-12-21T22:15Z; api.weather.gov FL alerts, one request 22:16Z (Steinhatchee text); NWPS gauges via the tool"
origin: ["flood_alerts.py closeout run"]
action: []
info: ["CORAL", "AEOLUS"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "very likely: NWS alert text and gauge readings read through the tool"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["Steinhatchee River", "Dixie County", "Taylor County", "St. Johns River", "Sanford", "Astor", "Cocoa", "San Francisco Bay"]
word_count: 340
dispatch_note: "Step 7j closeout run; WQ-622 A small-items fold; unchanged re-reads and a reissued warning, no card-of-its-own test met."
event_window: "open"
---
# Small items Dec 21 evening flood re-read: Steinhatchee River warning reissued 1:12 PM EST (20.2 ft at noon, flood stage 19.5, slowly falling; repeat of 20261215-015); 9 Florida updates; St. Johns lines not reached (Sanford 8.32, Astor 4.13, Cocoa 16.64); three California coastal flood warnings to Dec 26

# Small items Mon 12/21 evening: flood re-read before the closeout commit (step 7j)

`flood_alerts.py` run 2026-12-21T22:15Z: 16 watched alerts live, 13 new or updated since the last mark; 5 registered lines live, none reached. No RECORD, EMERGENCY or multifamily prompt.

| # | Item | Read how | Owner |
|---|---|---|---|
| 1 | **Steinhatchee River near Steinhatchee (US 19), Dixie and Taylor counties:** NWS Tallahassee reissued the Flood Warning at 1:12 PM EST ('continues'). Stage 20.2 ft at 12:00 PM EST Monday; 24-hour maximum 21.0 ft; flood stage 19.5 ft; 'slowly falling since late last week'; no forecast available. At 19.5 ft water floods downstream at Steinhatchee Falls Park, minor road flooding on River Road NE, and water begins to encroach on yards in the Ancient Oaks Community. A repeat: the warning was first carded 20261215-015; the tool listed it as new because the reissue carries a new alert ID | NWS alert text read at api.weather.gov [P] (one request, the tool's ordinary client) | combo:CORAL/florida-rivers CORAL; AEOLUS |
| 2 | **Florida updates (9):** Lake and Volusia (2), Seminole (2), Brevard, Pasco (to 19:00 ET 12/21), DeSoto (2, to 12/22 and 12/23), Sarasota (to 12/22 13:00 ET): updates of existing river warnings; no new county | tool listing [P] | combo:CORAL/florida-rivers CORAL |
| 3 | **St. Johns registered lines:** Sanford (SNFF1) 8.32 ft at 21:30Z against 9.5; Astor (ASTF1) 4.13 against 4.5; Cocoa (COCF1) 16.64 against 17.2; forecast maxima 8.3, 4.1 and 16.6; **none reached** | NWPS gauges via the tool [P] | combo:CORAL/florida-rivers CORAL, AEOLUS |
| 4 | **California: three new Coastal Flood Warnings** to 15:00 PST Sat 12/26: San Francisco; North Bay Interior Valleys and San Francisco Bay Shoreline; Southern Monterey Bay and Big Sur Coast. Text not opened; no record-tide prompt from the tool | tool listing [P], alert text not read | combo:AEOLUS/california-coast AEOLUS |

No item meets a card-of-its-own test (step 7j): no record level, no flash flood emergency, no new Florida warning, no line reached, no multifamily building named.
