---
signal_id: "SIG-W-20261130-002"
date: "2026-11-30"
timestamp: "2026-11-30T00:59:24Z"
dispatched: "2026-11-30T00:59:24Z"
source: "api.weather.gov/alerts/active?area=FL&event=Flood Warning (read 2026-11-30 00:59Z); NWPS SNFF1 23:30Z"
origin: ["NWS Melbourne Flood Warning update, St. Johns River near DeLand, sent 2026-11-29 19:35 EST (api.weather.gov, read by WALTER 00:59Z 11/30)", "NWS Melbourne Flood Warning update, St. Johns River near Astor, sent 2026-11-29 19:32 EST (same read)"]
action: ["CORAL"]
info: ["AEOLUS", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.9
confidence_language: "official NWS warnings read at source"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "DeLand", "Astor", "Sanford", "NWS Melbourne", "Volusia County", "Lake County"]
word_count: 225
dispatch_note: "ROUTINE Florida flood update, one card per state per check (charter 7j): CORAL action, AEOLUS info. Follows IMMEDIATE 20261129-007; no new record or emergency."
event_window: "open"
---
# St. Johns update Sun 11/29 evening (NWS Melbourne): DeLand 6.4 ft at 18:30 ET, above its 6.33 record, crest 6.6 early this week then steady 6.4 to 6.6 all week; Astor 4.3 ft, forecast 4.4, which is 0.1 ft under the NWS 4.5 ft line where water enters homes on Riverview Drive and Claire Street. Follows IMMEDIATE card 20261129-007; no new record or emergency

# St. Johns: NWS Melbourne updates, Sunday evening

| Gauge | Observed (18:30 ET 11/29) | NWS forecast | Line that matters |
|---|---|---|---|
| DeLand | 6.4 ft (24h max 6.4) | crest 6.6 early this week, steady 6.4 to 6.6 through the week | record 6.33 already exceeded (card 007); major flood 5.3: many structures and marinas, Hontoon Island area |
| Astor | 4.3 ft (24h max 4.4) | 4.4 early this week, then a gradual decline late week | **4.5 ft: water surrounds and enters homes on Riverview Drive and Claire Street; most low-lying homes uninhabitable; water rescues and evacuations** |
| Sanford | 9.11 ft (NWPS 23:30Z) | no new NWS text in this check | 9.5 ft (PROME's CORAL wake line, first apartment building) |

- **So what:** no change of state from card 007. The DeLand forecast is unchanged (6.6). Astor is forecast to stop 0.1 ft below the level where NWS says water enters homes; a forecast or observation of 4.5 ft at Astor would be a material change for CORAL's Florida housing read.
- **Ask (CORAL):** read at your Monday session against the Volusia and Lake housing exposure; Astor's 4.5 ft line is the near-threshold to watch.
- **IMMEDIATE triggers unchanged:** a Flash Flood Emergency; a new record forecast; Sanford observed or forecast at 9.5 ft.
