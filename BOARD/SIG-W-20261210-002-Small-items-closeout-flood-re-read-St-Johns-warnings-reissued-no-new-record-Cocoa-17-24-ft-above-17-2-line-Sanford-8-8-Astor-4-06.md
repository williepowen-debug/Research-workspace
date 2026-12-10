---
signal_id: "SIG-W-20261210-002"
date: "2026-12-10"
timestamp: "2026-12-10T05:28:03Z"
dispatched: "2026-12-10T05:28:03Z"
source: "NWS api.weather.gov alerts (sent 2026-12-09T19:49 and 19:51 ET) and NWS gauge observations 2026-12-10T04:15-04:30Z, via flood_alerts.py at closeout"
origin: ["flood_alerts.py closeout run"]
action: []
info: ["CORAL", "AEOLUS"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "NWS text and gauges read"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE"
entities: ["St. Johns River", "Cocoa", "Sanford", "Astor", "Lake Harney"]
word_count: 139
dispatch_note: "combo:CORAL/st-johns-flood. Step 7j fold of unchanged re-reads."
event_window: "open"
---
# Small items, closeout flood re-read 12/10: St. Johns warnings reissued 19:49 and 19:51 ET 12/9 (Seminole above Lake Harney; Lake and Volusia), no new record; Cocoa 17.24 ft still above its 17.2 ft homes line, Sanford 8.8 ft, Astor 4.06 ft

# Small items: closeout flood re-read (step 7j)

| # | Item | Source | Owner | Note |
|---|---|---|---|---|
| 1 | **St. Johns River warnings reissued 19:49 ET (Seminole County, near and above Lake Harney) and 19:51 ET 12/9 (Lake and Volusia counties): no new record.** The 'record' wording restates past crests: above Lake Harney 'crest above the previous record flood stage' (earlier crest), Sanford 9.24 ft on 12/1. Slow decline; 'several weeks' before levels drop below Major Flood Stage. Gauges at 04:15 to 04:30Z 12/10: **Cocoa 17.24 ft, forecast max 17.3 (line 17.2 ft, water enters homes: already carded)**; Sanford 8.8 ft (line 9.5); Astor 4.06 ft (line 4.5) | NWS alert texts and gauge feed via flood_alerts.py, read before 05:28Z 12/10 | CORAL; AEOLUS info | No action; unchanged re-read folded per step 7j |
