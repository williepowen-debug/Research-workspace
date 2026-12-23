import json
D='AGENTS/WALTER/research/2026-12-23_walter-boot/'
a=dict(json.load(open(D+'cards3.json'))[0]);a.update(id="SIG-W-20261223-014",slug="Florida-Panhandle-floods-Dec-23-early-afternoon-water-up-to-several-homes-at-Lake-Lorraine-6-to-10-inches-fallen-Shoal-River-near-Mossy-Head-raised-to-moderate-19.1-ft-no-emergency",
title="Florida Panhandle floods, early afternoon Dec 23: water reaching several homes at Lake Lorraine, 6 to 10 inches fallen; upper Shoal River raised to moderate",
source="NWS Mobile and Tallahassee warnings via api.weather.gov, read 2026-12-23 about 18:21Z",action=[],info=["CORAL","AEOLUS","REGINALD","PROME"],
dispatch_note="Fold of 002 and 009, whose CORAL ask stands. None of PROME's wake conditions (declaration, major stage, 250 claims, named building) met.",route_summary="Lake Lorraine water up to several homes, 6-10 in; Shoal River near Mossy Head crest 19.1 ft moderate; no emergency",
body="""# First official report of water at homes; still no flash flood emergency

Updates 20261223-002 and -009. National Weather Service text read about 13:21 ET Dec 23.

| Place | What changed |
|---|---|
| **Lake Lorraine, near Fort Walton Beach** (S Okaloosa, SE Santa Rosa), CONSIDERABLE | emergency management reported water "reaching up towards several homes" at 13:09 ET; **6 to 10 inches fallen**, 2 to 3 more possible; warning extended to 18:30 ET |
| **Shoal River near Mossy Head** (Walton) | raised from minor to **moderate**; crest **19.1 ft** late tonight; at 20.0 ft numerous homes on Planation Lane (NWS spelling) flood |
| **Washington County**, CONSIDERABLE | 5 to 7 inches fallen, extended to 15:15 ET |
| **Jefferson and Madison** | new flash flood warning to 15:30 ET: the rain is moving east |
| **Blackwater near Baker; Shoal near Crestview** | no newer statement: 16.5 ft tonight; 10.3 ft Friday |

- No flash flood emergency, major-stage river forecast or record in the Florida alerts read. No state declaration found this morning; not searched again.
- "Up towards" homes is not a report of homes flooded.

**No new ask.** The ask on 009 to CORAL stands.""")
json.dump([a],open(D+'cards6.json','w'),indent=1)
