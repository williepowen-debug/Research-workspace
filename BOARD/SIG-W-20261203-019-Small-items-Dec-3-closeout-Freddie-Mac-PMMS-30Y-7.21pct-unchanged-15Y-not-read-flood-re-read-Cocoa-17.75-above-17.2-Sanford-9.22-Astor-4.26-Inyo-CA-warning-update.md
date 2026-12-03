---
signal_id: "SIG-W-20261203-019"
date: "2026-12-03"
timestamp: "2026-12-03T19:24:39Z"
dispatched: "2026-12-03T19:24:39Z"
source: "Freddie Mac PMMS 2026-12-03 (GlobeNewswire); AGENTS/WALTER/tools/flood_alerts.py run at the walter-41 closeout (NWS NWPS gauges, NWS alerts)"
origin: ["WALTER walter-41 closeout"]
action: ["HOMER"]
info: ["CORAL", "AEOLUS", "PROME"]
precedence: "ROUTINE"
signal_type: "small-items"
confidence: 0.8
confidence_language: "release relay and official gauges"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Freddie Mac", "PMMS", "St. Johns River", "Cocoa", "Sanford", "Astor", "Inyo"]
word_count: 208
dispatch_note: "Small-items fold (WQ-622). PMMS owed from the hand-over list. Flood step 7j at closeout: no new line reached (Cocoa above since registration); unchanged re-reads folded."
event_window: "closed"
---
# Small items, Thu 12/3 closeout: Freddie Mac PMMS 30-year 7.21%, unchanged from last week (year earlier 6.19%); flood re-read 18:30Z: Cocoa 17.75 ft still above the 17.2 homes line (slow fall, already carded 12/2), Sanford 9.22 and Astor 4.26 under their lines; Inyo and San Bernardino CA warning updated

# Small items, Thu 12/3 closeout (walter-41)

Logging is not scoring (WQ-622).

| # | Theme | Item (source, date) | Limits | Owner |
|---|---|---|---|---|
| 1 | combo:HOMER/mortgage rates | Freddie Mac PMMS released Thu 12/3 12:00 ET: **30-year fixed 7.21%, unchanged from the prior week**; a year earlier 6.19% (Freddie Mac release via GlobeNewswire, read about 12:01 ET; freddiemac.com/pmms). Fortune 12/3 'rates continue heading up' is daily lender data, a different series. 15-year not read. Intake lane already suppresses MORTGAGE30US 7.21 red as still true | release relay; 15-year and the commentary not read | HOMER |
| 2 | combo:CORAL/St. Johns flood | flood_alerts.py at closeout: **Cocoa (COCF1) observed 17.75 ft 18:15Z, forecast max 17.8**, above the 17.2 homes line (AEOLUS row, wake NO): already above at registration, carded 20261202-034 (17.81 then); slow fall, unchanged re-read. Sanford (SNFF1) 9.22 obs 18:30Z, forecast max 9.2, under 9.5 (CORAL wake line). Astor (ASTF1) 4.26 obs, forecast max 4.3, under 4.5 | NWS gauges | CORAL, AEOLUS |
| 3 | flood, California | Flood Warning update, Inyo and San Bernardino CA, issued 10:46 PT, expires 13:00 PT 12/3 (also on 20261202-034) | NWS | AEOLUS |

Nothing here crossed a registered line or a safety net.
