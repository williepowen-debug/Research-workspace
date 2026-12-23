import json
D='AGENTS/WALTER/research/2026-12-23_walter-boot/'
c=dict(json.load(open(D+'cards.json'))[1])
c.update(id="SIG-W-20261223-009",slug="Florida-Panhandle-floods-midday-update-Blackwater-River-near-Baker-raised-to-moderate-crest-16.5-ft-over-16.0-residential-flood-level-new-considerable-warnings-Walton-Holmes-Jackson-no-emergency-CORAL",
title="Florida Panhandle floods, midday Dec 23: the Blackwater River near Baker is now forecast to reach homes tonight; flash flood warnings spread east; still no emergency",
source="NWS Mobile and Tallahassee warnings via api.weather.gov, read 2026-12-23 about 17:05Z; one web search for damage",
dispatch_note="Midday update to 002, step 7j(c) and (d).",route_summary="Blackwater River near Baker crest 16.5 ft over 16.0 residential level tonight; new considerable-tag warnings Walton, Holmes, Jackson; no emergency",
body="""# A second river is now forecast to reach homes, tonight

Updates card 20261223-002. National Weather Service text read about 12:05 ET Dec 23.

| Place | What changed | Impact line |
|---|---|---|
| **Blackwater River near Baker** (Okaloosa, Santa Rosa) | raised from minor to **moderate**; 8.8 ft at 11:00 ET, crest **16.5 ft** just after midnight Central | **16.0 ft: some residential flooding** downstream of the Highway 4 bridge |
| **Shoal River near Crestview** | unchanged: crest 10.3 ft Friday morning | 10.0 ft: some trailers flood |
| **Eastern Walton** (De Funiak Springs), CONSIDERABLE | 5 to 7 in fallen, 3 to 5 more possible, to 15:30 ET | life-threatening wording |
| **Holmes, Jackson, N Washington**, CONSIDERABLE | 3 to 5 in fallen, 3 to 5 more possible, to 14:45 ET | life-threatening wording |
| **Fort Walton Beach, Shalimar, Destin, Niceville**, CONSIDERABLE | 5 to 7 in fallen; water over Eglin Parkway reported by local officials; warning ended 13:00 ET unless extended | roads |

- **No flash flood emergency** is in the alerts read. One search found no report of evacuations, rescues or flooded homes; that is not proof there are none.
- The weather service compares the Blackwater crest with 16.7 ft in December 1953. I did not check the gauge's official record.
- St. Johns River lines (Sanford, Astor, Cocoa): not reached.

**ACTION CORAL:** judge whether the Blackwater and Shoal crests touch any housing or insurance exposure you track in Okaloosa and Santa Rosa. By your next session.""")
s=dict(json.load(open(D+'cards2.json'))[0])
s.update(id="SIG-W-20261223-010",slug="Small-items-3-Dec-23-midday-EIA-crude-up-0.8M-Cushing-up-1.2M-distillates-115M-jobless-claims-181K-a-day-early-core-capital-goods-orders-down-1.5pct",
title="Small items 3, Dec 23 midday: official oil stocks rose, jobless claims came out a day early at 181,000, core equipment orders fell 1.5%",
source="Reuters via BOE Report search summary (EIA week to 12/18); LABOR and ISHM packets 2026-12-23",origin=["LABOR","ISHM","EIA"],confidence=0.8,confidence_language="claims and orders read at source by owners; oil from a search summary",
info=["BRENT","HENRY","CARL","LABOR","ISHM","RED","PROME"],dispatch_note="Completes 003 (core orders) and 008 (EIA).",route_origin="LABOR/ISHM",route_summary="EIA Cushing +1.2M, distillates 115.0M; claims 181K early; core capex orders -1.5%",entities=["EIA","DOL","Census"],
body="""# Three releases the morning cards did not have

| # | Item | Owner | Tag |
|---|---|---|---|
| 1 | **EIA oil stocks, week to Dec 18:** crude +828,000 barrels to 423.3 million (a Reuters poll expected a fall of 764,000); **Cushing +1.2 million**, so about 25.4 million (my sum on 24.234); **distillates +1.7 million to 115 million**; gasoline +877,000 to 227.2 million. Search summary of Reuters: reported, page not read; the EIA's data service still showed Dec 11 at 12:03 ET | BRENT | combo:BRENT/stocks |
| 2 | **Jobless claims 181,000, week to Dec 19,** released today, a day early. LABOR says gaps in Texas, Georgia and Mississippi filings leave it about 6,300 to 7,600 too low; not a sign of rising layoffs. LABOR owns the grade | LABOR, HENRY, CARL | combo:LABOR/claims |
| 3 | **Core capital-goods orders -1.5% in November** to $88.016 billion after +1.1%; shipments flat. Nondefense aircraft was 91% of the durable-goods fall (ISHM, Census CB 26-202). Fills the gap marked on 20261223-003 | HENRY, ISHM | combo:ISHM/capex |

**So what:** no line fires. Cushing is about 5 million barrels above its 20 million line, and distillates are about 20 million above BRT-34's 95 million line.

**No ask.**""")
json.dump([c,s],open(D+'cards3.json','w'),indent=1)
