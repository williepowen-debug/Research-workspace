---
signal_id: "SIG-W-20261129-007"
date: "2026-11-29"
timestamp: "2026-11-29T18:49:06Z"
dispatched: "2026-11-29T18:49:06Z"
source: "api.weather.gov/alerts/active?area=FL (NWS Melbourne Flood Warnings 08:07 to 08:19 ET 11/29); api.water.noaa.gov/nwps/v1/gauges/DLAF1, SNFF1 stageflow observed; AEOLUS packet 10b2bba5b2"
origin: ["NWS Melbourne Flood Warning updates, St Johns River near Deland (sent 08:19 ET 11/29) and near Sanford (08:16 ET 11/29), api.weather.gov/alerts/active?area=FL (read by WALTER this session)", "NWPS observed stage series api.water.noaa.gov/nwps/v1/gauges/DLAF1 and SNFF1 /stageflow/observed (provisional; read by WALTER this session)", "AEOLUS packet to CORAL 2026-11-29 13:37 ET (commit 10b2bba5b2), AEOLUS KB-AEO-344"]
action: ["CORAL"]
info: ["AEOLUS", "SHADE", "HOMER", "REGINALD", "MARCO", "RED", "PROME"]
precedence: "IMMEDIATE"
signal_type: "threshold-crossed"
confidence: 0.9
confidence_language: "official river warnings and gauge observations (provisional)"
resources: 1
safety_net: "clear"
cluster: "CLIMATE_MACRO"
domain: "CLIMATE_MACRO"
entities: ["St. Johns River", "Sanford", "DeLand", "SNFF1", "DLAF1", "NWS Melbourne", "Seminole County", "Volusia County"]
word_count: 482
dispatch_note: "IMMEDIATE: observed record river level (ROUTING_TABLE CLIMATE_MACRO; charter 7j). CORAL action (Florida), AEOLUS info (it found it first); card 017 recipients kept. Late by about 29 hours (no WALTER session Saturday). RED, PROME by BOARD diff. Active-session alert to Will."
event_window: "open"
---
# FLOOD RECORD OBSERVED: the St. Johns River is above its flood of record at Sanford (9.1 ft observed 07:30 and 12:30 ET Sun Nov 29; record 8.96) and at DeLand (6.41 ft at 12:30 ET; record 6.33). Both first reached their records on Sat Nov 28 (Sanford 05:30 ET, DeLand 08:00 ET, NWPS provisional), while WALTER had no session. NWS: major flooding; Sanford crest 9.2 ft tonight, 9.0 to 9.2 all week; DeLand rising to 6.6 ft early this week and holding to midweek

# St. Johns River above its records at Sanford and DeLand (observed)

| Gauge | Record | First at or above record (NWPS observed, provisional) | Latest observed | NWS forecast (warnings sent 08:16 and 08:19 ET 11/29) |
|---|---|---|---|---|
| **Sanford (SNFF1)** | 8.96 ft (2022-10-09, per AEOLUS) | **8.96 at 10:30Z Sat 11/28 (05:30 ET)**; AEOLUS's first reading strictly above: 8.97 at 06:15 ET | **9.1 ft** at 17:30Z Sun 11/29 (12:30 ET); NWS: 9.1 at 07:30 ET | crest **9.2 ft tonight** (AEOLUS: about 01:00 ET 11/30), then 9.0 to 9.2 ft through this week; major flooding |
| **DeLand (DLAF1)** | 6.33 ft (2022-10-11, per AEOLUS) | **6.33 at 13:00Z Sat 11/28 (08:00 ET)**; AEOLUS's first strictly above: 6.34 at 09:00 ET | **6.41 ft** at 17:30Z Sun 11/29; NWS: 6.4 at 07:30 ET, 'has risen above its former record crest' | rising to **6.6 ft early this week**, lingering into at least midweek (AEOLUS: from about 01:00 ET 12/01 to 12/04); major flooding |
| Astor (ASTF1) | 4.81 ft (per AEOLUS) | not reached | 4.3 ft (NWS 07:30 ET) | steady 4.2 to 4.4 ft this week; major flooding |
| Above Lake Harney, Cocoa 9W | NWS: 'approaches the flood of record' / 'above its previous record flood stage' (wording differs by product) | not graded here | Harney 13.1 ft, Cocoa 18+ ft (NWS 07:15 to 07:30 ET) | slow decline within major flood stage |

**NWS impact lines (verbatim in substance):** Sanford: at 9.0 ft flooding becomes more significant to the Sanford waterfront. DeLand: at 5.3 ft major flooding to many structures and marinas, Hontoon Island area. Astor: at 4.5 ft water rescues and evacuations, most low-lying homes uninhabitable (not reached). Cocoa: at 17.2 ft water enters homes in the Lake Poinsett area, Silver Pines (Rockledge) and Shakespeare Park (Cocoa). AEOLUS: the first apartment building in the Sanford impact table, Sanford Landing Apartments, is at 9.5 ft (encroach; enters at 10.0); 9.5 is neither observed nor forecast; no warning names a condominium.

- **So what:** this is the registered line from card 017 firing on observed water, not a forecast: the river has broken its 2022 (Hurricane Ian) records at two gauges and NWS expects it to stay there all week. The Florida question (homes, insured losses, condo and HOA exposure, local banks) is CORAL's; AEOLUS draws no loss conclusion from a gauge.
- **Late:** both crossings happened Saturday morning with no WALTER session; AEOLUS caught them at 13:37 ET today and packeted CORAL directly (10b2bba5b2). This card is about 29 hours after the Sanford crossing.
- **Next IMMEDIATE on this river:** Sanford observed 9.5 ft (first apartment building in the impact table) or a new NWS forecast above 9.5; DeLand observed above 6.6 (the forecast crest). Flood checks run at every WALTER boot and closeout only; nothing between sessions is covered.
