---
signal_id: "SIG-W-20261204-013"
date: "2026-12-04"
timestamp: "2026-12-04T23:30:24Z"
dispatched: "2026-12-04T23:30:24Z"
source: "AGENTS/WALTER/tools/flood_alerts.py run at the walter-c7 closeout 2026-12-04T23:29:48Z (NWS NWPS gauges, NWS alert list); alert text not read beyond the list line"
origin: ["WALTER walter-c7 closeout step 7j"]
action: []
info: ["CORAL", "AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.85
confidence_language: "official gauge readings and the NWS alert list"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["St. Johns River", "Cocoa", "Sanford", "Astor", "Inyo", "San Bernardino"]
word_count: 175
dispatch_note: "Small-items fold (WQ-622). Step 7j at closeout: one alert new or updated (CA Flood Warning, not an emergency, no record, no multifamily building in the list line); no registered line newly reached. Cocoa above its line is an unchanged re-read (carded 20261202-034, 20261203-019, 20261203-033)."
event_window: "open"
---
# Small items, Fri 12/4 closeout: flood re-read 22:15 to 22:30Z: Cocoa 17.66 ft still above the 17.2 homes line (already carded, slow fall), Sanford 9.19 and Astor 4.26 under their lines; new Inyo and San Bernardino CA Flood Warning, no emergency

# Small items, Fri 12/4 closeout (walter-c7)

Logging is not scoring (WQ-622).

| # | Theme | Item (source, observation time) | Limits | Owner |
|---|---|---|---|---|
| 1 | combo:CORAL/St. Johns flood | flood_alerts.py lines: Cocoa (COCF1) observed 17.66 ft 22:15Z 12/4, forecast max 17.7, still above the 17.2 homes line (AEOLUS row, wake NO; carded 20261202-034 at 17.81, 20261203-019 at 17.75, 20261203-033 at 17.73; slow fall). Sanford (SNFF1) 9.19 obs 22:30Z, forecast max 9.2, under 9.5 (CORAL and AEOLUS wake lines). Astor (ASTF1) 4.26 obs 22:30Z, forecast max 4.3, under 4.5. | NWPS gauge readings; forecast values as published | CORAL, AEOLUS |
| 2 | flood, California | Flood Warning, Inyo and San Bernardino CA, update issued 14:39 local 12/4, expires 17:00 PT 12/4 (the 12/3 warning was on 20261203-033). Not a flash flood emergency; no record; no multifamily building named in the list line | NWS alert list line only; text not read | AEOLUS |

Nothing here crossed a registered line or a safety net. Nothing between sessions is covered.
