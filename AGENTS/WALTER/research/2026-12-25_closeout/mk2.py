import json
b="""# A North Florida river is now forecast to reach major flood stage Tuesday, and the Chipola forecast rose again

Update to 20261224-011. No forecast below reaches a record. WALTER read the Weather Service warnings and gauge pages about 11:31 ET Dec 25.

| River | Forecast crest | Before | What that level does |
|---|---|---|---|
| **Withlacoochee near Pinetta** (Madison, Hamilton) | **83.6 ft Tue afternoon, MAJOR (83.0)**, may rise further | NEW | from 81 ft homes in northeast Madison County can flood; at 83 ft significant impacts to structures. Now 61.3 ft; record 87.84 (2009) |
| **Chipola at Marianna** (Jackson) | **23.9 ft Sun afternoon**, moderate | NEW | at 23.0 ft homes on Angela Drive are surrounded; major 26, record 27 |
| **Chipola near Altha** (Calhoun) | **28.6 ft Tue**, moderate | 26.0 ft | from 23.0 ft water starts to affect houses and mobile homes; major 30, record 33.55 |
| **Ochlockonee near Concord** (Gadsden, Leon) | **42.2 ft early Sun**, moderate | 43.9 ft (CORAL, Dec 24 16:18 ET) | 38.6 ft now; at 38.5 ft County Highway 12 may close; major is 44 |
| Ochlockonee near Havana; near Bloxham | 31.2 ft Sun; 22.3 ft Mon | 32.3; 23.7 | backyards near US-90; at 22.0 ft more homes on Crooked Road affected |
| **Choctawhatchee near Bruce** | **19.0 ft Sun** | 19.7 ft Sat | several homes on BH Reddick Road flood at 19; some from 16 |
| Choctawhatchee at Caryville | 16.2 ft Sat | 17.9 ft | below the 18.0 ft at which structures begin to flood |
| **Shoal near Crestview** | **highest reading 12.9 ft by 08:15 ET, now falling** | 13.0 ft Fri | stopped 0.1 ft under the level at which homes begin to flood; south-bank homes are cut off from 12.0 |
| Shoal near Mossy Head | falling below flood stage this afternoon | 21.8 ft | **gauge still silent: whether homes flooded there is UNKNOWN** |
| **St. Marys at Macclenny** (Baker, Nassau) | 15.1 ft early Sun, now moderate | minor | at 15.0 ft access to several homes is cut off |
| Santa Fe (two gauges); Horse Creek and Peace at Arcadia; Apalachicola at Blountstown | minor | mostly NEW | parks, camps, low roads |

- **St. Johns:** Sanford 8.07 ft, Astor 4.14, Cocoa 16.47; none at a registered line. Astor is up from 3.95 yesterday (line 4.5) and forecast to peak near 4.2.
- **California:** coastal flood warnings to Saturday 3 PM Pacific for San Francisco Bay and Monterey (tide about 8.0 ft at San Francisco).
- **Losses, home counts, emergency orders:** not searched for this card.

**So what:** the risk has moved east and later. The western Panhandle rivers are cresting at or under forecast; the ones to watch now are the Withlacoochee and the Chipola, Sunday to Tuesday.

**ACTION CORAL:** add Pinetta and Marianna to the open flood record, and say whether either needs a registered line. By Sunday, Dec 27."""
json.dump([dict(id="SIG-W-20261225-002",slug="Florida-rivers-Dec-25-Withlacoochee-near-Pinetta-forecast-major-83.6-ft-Tuesday-Chipola-Altha-raised-to-28.6-Marianna-new-23.9-Concord-lowered-42.2-Crestview-peaked-12.9-CORAL",
title="Florida rivers, Dec 25: the Withlacoochee near Pinetta is forecast to reach major flood stage Tuesday at 83.6 ft; the Chipola near Altha rises to 28.6 ft and a new warning covers Marianna; the Shoal near Crestview peaked at 12.9 ft, just under the level that floods homes",
source="National Weather Service warnings issued 2026-12-24 21:45 ET to 2026-12-25 11:27 ET and NWPS gauge pages, read about 11:31 ET Dec 25; CORAL packet 2026-12-24 16:58 ET",
origin=["National Weather Service","CORAL"],action=["CORAL"],info=["AEOLUS","REGINALD","PROME"],precedence="ROUTINE",signal_type="event",
confidence=0.95,confidence_language="forecasts and gauge readings read at the Weather Service; effects are its impact tables, not observed damage",
cluster="CLIMATE_MACRO",domain="CLIMATE_PHYSICAL",entities=["Withlacoochee River","Chipola River","Ochlockonee River","Choctawhatchee River","Shoal River","Madison County"],safety_net="clear",
dispatch_note="Updates 20261224-011; new Florida warnings under charter 7j (c), one card for the state for the day. Forecast changes, not correction-class.",
route_origin="NWS",route_summary="FL rivers 12/25: Withlacoochee near Pinetta forecast major 83.6 ft Tue; Chipola Altha 28.6, Marianna 23.9 new; Concord lowered 42.2; Crestview peaked 12.9; no record",body=b)],
open('AGENTS/WALTER/research/2026-12-25_closeout/cards2.json','w'),indent=1)
