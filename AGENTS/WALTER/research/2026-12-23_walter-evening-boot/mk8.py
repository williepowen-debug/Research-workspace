import json
D='AGENTS/WALTER/research/2026-12-23_walter-evening-boot/'
b="""Closeout re-run of the flood tool, 19:32 ET Dec 23. All three alert texts read at the National Weather Service.

| # | Item | Basis | Owner |
|---|---|---|---|
| 1 | **Panhandle flash flood warnings extended to about 20:30 to 20:45 ET, and rain totals are up.** Holmes, Jackson and north central Washington: 7 to 9 inches fallen, 1 to 3 more possible. Eastern Walton (De Funiak Springs, Freeport, Mossy Head): 6 to 9 inches, 2 to 4 more possible, reported by emergency management. Western Jackson and northeastern Washington (Chipley, Graceville, Cottondale): 6 to 8 inches, 2 to 3 more. All three say flash flooding is already occurring. **None is a flash flood emergency** | NWS alerts sent 17:43, 18:22 and 18:35 ET, read | combo:CORAL/panhandle-flood CORAL, AEOLUS |
| 2 | **Two crests are forecast close to old listed ones.** Blackwater near Baker 16.5 ft, just after midnight Central tonight, against 16.7 ft on 12/06/1953. Chipola near Altha 25.8 ft Friday morning, against 26.1 ft on 05/07/1964. The bulletins call these 'a previous crest', not the record; I did not check either river's record. These forecasts date from 11:47 and 15:31 ET, before the latest rain totals | NWS flood warnings, read | combo:CORAL/panhandle-flood CORAL, AEOLUS |
| 3 | California coastal flood warnings (San Francisco, North Bay, Monterey and Big Sur) re-issued, still to 15:00 PT Dec 26. Card 20261223-017 stands | NWS alert list; text not re-read | combo:AEOLUS/ca-coastal AEOLUS |

St. Johns River gauges at Sanford, Astor and Cocoa remain under their registered lines."""
json.dump([dict(id="SIG-W-20261223-029",slug="Small-items-8-Dec-23-night-Panhandle-flash-flood-warnings-extended-to-about-2045-ET-up-to-9-inches-fallen-no-emergency",
title="Small items 8, Dec 23 night: Panhandle flash flood warnings extended to about 20:45 ET with up to 9 inches fallen; no flash flood emergency",
source="NWS alerts read 2026-12-24T00:32Z",origin=["NWS"],action=[],info=["CORAL","AEOLUS","PROME"],precedence="ROUTINE",signal_type="event",confidence=0.9,
confidence_language="confirmed: Panhandle alert texts read at source",cluster="MISC",domain="MULTI",entities=["National Weather Service","Blackwater River","Chipola River"],
dispatch_note="Small items (WQ-622 A). Follow-up to 20261223-016 and 20261223-022.",route_origin="WALTER-SCAN",
route_summary="Panhandle FFWs extended to about 20:45 ET, up to 9 in; no emergency; Blackwater and Chipola crests near 1953 and 1964 crests",body=b)],open(D+'cards8.json','w'),indent=1)
