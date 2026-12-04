---
signal_id: "SIG-W-20261203-033"
date: "2026-12-04"
timestamp: "2026-12-04T02:13:01Z"
dispatched: "2026-12-04T02:13:01Z"
source: "AGENTS/WALTER/tools/flood_alerts.py run at the walter-41 boot 2 closeout (NWS NWPS gauges, NWS alerts); NWS Melbourne Flood Warning texts 2026-12-03 20:01 to 20:09 ET read at api.weather.gov"
origin: ["WALTER walter-41 boot 2 closeout"]
action: []
info: ["CORAL", "AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.85
confidence_language: "official gauges and NWS warning text"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["St. Johns River", "Cocoa", "Geneva", "Sanford", "Astor", "DeLand", "Inyo", "San Bernardino"]
word_count: 260
dispatch_note: "Small-items fold (WQ-622). Step 7j at closeout: six alerts updated or new; the four RECORD prompts are the same record crests carded since 20261201-003 (unchanged re-reads, rule 7j folds them); no new line reached; the CA warning is a new issuance, not an emergency."
event_window: "open"
---
# Small items, Thu 12/3 evening closeout: flood re-read 01:30Z 12/4: St. Johns record crests standing (NWS 20:01 to 20:09 ET updates), Cocoa 17.73 ft still above the 17.2 homes line (already carded 12/2, slow fall), Sanford 9.21 and Astor 4.27 under their lines; new Inyo and San Bernardino CA Flood Warning to 13:00 PT 12/4, no emergency

# Small items, Thu 12/3 evening closeout (walter-41 boot 2)

Logging is not scoring (WQ-622).

| # | Theme | Item (source, observation time) | Limits | Owner |
|---|---|---|---|---|
| 1 | combo:CORAL/St. Johns flood | NWS Melbourne Flood Warning updates 20:01 to 20:09 ET 12/3: Cocoa at Major Flood Stage, 'well above its previous record flood stage'; St. Johns above Lake Harney near Geneva 'above its previous record flood stage'; Sanford 'has exceeded it Record Flood Stage'; Astor/DeLand reach (Lake, Volusia) 'risen above its former record crest and is forecast to very slowly decline'. Same record crests carded since 20261201-003; unchanged re-read | NWS warning text, quoted | CORAL, AEOLUS |
| 2 | combo:CORAL/St. Johns flood | flood_alerts.py lines: **Cocoa (COCF1) observed 17.73 ft 01:15Z 12/4, forecast max 17.7**, above the 17.2 homes line (AEOLUS row, wake NO; above since registration, carded 20261202-034 at 17.81, 20261203-019 at 17.75; slow fall). Sanford (SNFF1) 9.21 obs 01:30Z, forecast max 9.2, under 9.5 (CORAL and AEOLUS wake lines). Astor (ASTF1) 4.27 obs 01:30Z, forecast max 4.3, under 4.5 | NWS NWPS gauges | CORAL, AEOLUS |
| 3 | flood, California | New Flood Warning, Inyo and San Bernardino CA, issued 12:51 local 12/3, expires 13:00 PT 12/4 (earlier warning on 20261203-019 expired 13:00 PT 12/3). Not a flash flood emergency, no record, no multifamily building named in the alert list | NWS alert list; text not read beyond the list line | AEOLUS |

Nothing here crossed a registered line or a safety net. Nothing between sessions is covered.
