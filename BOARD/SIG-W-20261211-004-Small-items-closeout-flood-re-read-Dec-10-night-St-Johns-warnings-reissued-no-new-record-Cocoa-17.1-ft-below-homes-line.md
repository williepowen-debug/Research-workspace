---
signal_id: "SIG-W-20261211-004"
date: "2026-12-11"
timestamp: "2026-12-11T04:45:55Z"
dispatched: "2026-12-11T04:45:55Z"
source: "NWS api.weather.gov alerts (sent 2026-12-10 19:50 to 21:20 ET) and NWS gauge observations 2026-12-11T03:30 to 04:15Z, via flood_alerts.py at closeout"
origin: ["WALTER closeout step 7j"]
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
entities: ["St. Johns River", "Cocoa", "Sanford", "Astor", "DeLand", "Lake Harney"]
word_count: 199
dispatch_note: "Small-items (WQ-622 A) closeout flood re-read; ROUTINE, no new record, no line reached."
event_window: "open"
---
# Small items, closeout flood re-read 12/10 night: St. Johns warnings reissued 19:50 to 21:20 ET, no new record; Cocoa 17.13 ft, now under its 17.2 ft homes line; Sanford 8.71 ft, Astor 4.09 ft

# Small items, closeout flood re-read 12/10 night: St. Johns warnings reissued, no new record; Cocoa 17.13 ft under its 17.2 ft homes line

# Small items: closeout flood re-read (step 7j)

| # | Item | Source | Owner | Note |
|---|---|---|---|---|
| 1 | **St. Johns River warnings reissued 19:50 ET (Sanford), 19:55 ET (DeLand), 20:02 ET (Cocoa), 20:04 ET (above Lake Harney) and 21:20 ET (Astor), Thu 12/10: no new record.** The record wording restates earlier crests (Sanford 9.24 ft on 12/1, DeLand 6.51 ft on 12/2, above Lake Harney earlier). Above Lake Harney 11.8 ft at 19:30 ET, 24-hour max 12.0, forecast crest 11.9; slow decline, several weeks to leave Major Flood Stage | NWS alerts [P] | CORAL (AEOLUS info) | combo:CORAL/flood; repeat of 20261210-002 |
| 2 | **Registered lines, none reached.** Cocoa 17.13 ft (04:15Z), forecast 17.1, under its 17.2 ft homes line (it was 17.24 ft, above the line, on the 12/10 closeout read); Sanford 8.71 ft vs 9.5 ft; Astor 4.09 ft vs 4.5 ft, forecast crest 4.1 | NWS gauges via flood_alerts.py [P] | CORAL, AEOLUS | line rows unchanged |

Rows are logged, not scored. Owners grade.
