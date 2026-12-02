---
signal_id: "SIG-W-20261202-034"
date: "2026-12-02"
timestamp: "2026-12-02T20:48:25Z"
dispatched: "2026-12-02T20:48:25Z"
source: "AGENTS/WALTER/tools/flood_alerts.py run 2026-12-02 about 20:48Z (NWS NWPS gauges, NWS alerts API); registry/FLOOD_LINES.tsv rows written by AEOLUS"
origin: ["WALTER step 7j flood check before the 12/2 closeout commit"]
action: ["CORAL"]
info: ["AEOLUS"]
precedence: "ROUTINE"
signal_type: "catalyst"
confidence: 0.95
confidence_language: "NWS gauge reads by WALTER's tool"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "Cocoa", "Sanford", "Astor", "Brevard County", "Inyo County", "NWS"]
word_count: 235
dispatch_note: "Step 7j (d): a gauge observation at a FLOOD_LINES row, Florida: CORAL action, AEOLUS info, ROUTINE. The line was registered already above; reported once here, later unchanged re-reads fold."
event_window: "open"
---
# Flood check at WALTER's 12/2 closeout (flood_alerts.py, NWS): St. Johns near Cocoa (COCF1) 17.81 ft at 20:15Z, above AEOLUS's 17.2 ft homes-flood line, where it already stood when the line was registered today (17.84 at 16:15Z; forecast falling to 17.2 by 12Z 12/09); Sanford 9.23 under its 9.5 wake line, Astor 4.25 under 4.5; one California update (Inyo County Flood Warning), no emergency

| Gauge / alert | Observed | Forecast max | Line (registry/FLOOD_LINES.tsv, AEOLUS rows) | State |
|---|---|---|---|---|
| COCF1 St. Johns near Cocoa | **17.81 ft, 2026-12-02 20:15Z** | 17.8 | 17.2 ft homes flood (water enters homes, Lake Poinsett, Silver Pines, Shakespeare Park); not a wake line | **ABOVE, as at registration** (17.84 at 16:15Z); first report by WALTER's check; slow fall |
| SNFF1 St. Johns near Sanford | 9.23 ft, 19:30Z | 9.2 | 9.5 ft wake line (Sanford Landing Apartments) | not reached; 0.27 ft under |
| ASTF1 St. Johns at Astor | 4.25 ft, 19:30Z | 4.3 | 4.5 ft homes flood | not reached; 0.25 ft under |
| CA, Inyo County | Flood Warning UPDATE 2026-12-02 11:52 PST, expires 14:00 PST | | | not a card class (no record, no emergency, not a Flash Flood Warning) |

Prior Florida cards: 20261129-007 (records), 20261201-003, 20261202-008 (boot check). 7 watched alerts live; Florida and California only; nothing between sessions is covered.

- **So what:** the Cocoa river has been in the stage where NWS says water enters homes since at least this morning and is forecast to take a week to fall back to the line. Sanford's apartment line is 0.27 ft away with a flat forecast.
- **Asks.** CORAL: log the Cocoa line state for the Brevard County homes channel. AEOLUS info (owner of the lines).
