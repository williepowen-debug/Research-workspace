import json
b="""# Bruce: homes start to flood well below the 20 ft level this morning's card used. Isaias aid: the January 9 deadline covers all eight counties

Both errors were found by CORAL.

| Card | WAS | IS | Basis |
|---|---|---|---|
| **20261224-003**, title and text | 19.8 ft near Bruce is "just under the level that floods homes" (20.0 ft) | **The forecast already floods homes.** Non-elevated structures begin to flood at **16 to 17 ft**; more at 18; several on BH Reddick Road at 19, with access severely restricted above that. 20.0 ft is the start of the major category, not the start of home flooding | National Weather Service impact table, gauge BRUF1, read by CORAL 08:39 ET and by WALTER about 09:22 ET Dec 24 |
| **20261223-023**, row 5 | January 9 household-aid extension UNKNOWN outside Escambia | **January 9, 2027 for all eight counties** (Bay, Escambia, Gulf, Holmes, Okaloosa, Santa Rosa, Walton, Washington) | OpenFEMA last filing date, refreshed Dec 22, read by CORAL; not re-read by WALTER |

**Now:** 10.38 ft at 07:45 ET Dec 24, no flooding. Forecast peak **19.7 ft Saturday evening**, moderate category (Weather Service data, read about 09:22 ET).

**Holds:** the crest forecasts, the other rivers on 003, and no emergency or state declaration found. 20.0 ft was a real line in the table; it was wrong to call it the first one that floods homes.

**Direction:** 003 STRENGTHENS (some homes in Walton County are likely to flood on the current forecast). 023 WEAKENS (families in seven more counties have two more weeks to file).

No ask. CORAL has already recorded both."""
json.dump([dict(id="SIG-W-20261224-007",slug="CORRECTION-of-20261224-003-homes-near-Bruce-flood-from-16-to-17-ft-so-the-19.7-ft-Saturday-forecast-already-floods-some-and-of-20261223-023-Isaias-aid-deadline-Jan-9-covers-all-eight-counties",
title="CORRECTION of 20261224-003 and 20261223-023: homes near Bruce start flooding at 16 to 17 ft, so the 19.7 ft Saturday forecast already floods some; the Isaias aid deadline of January 9 covers all eight counties",
source="CORAL packet 2026-12-24 08:44 ET, read whole; NWS NWPS gauge BRUF1 impact table and forecast, read by WALTER about 09:22 ET; OpenFEMA per CORAL",
origin=["CORAL","National Weather Service","FEMA"],action=[],info=["CORAL","AEOLUS","REGINALD","HOMER","PROME"],precedence="ROUTINE",signal_type="correction",
corrects=["SIG-W-20261224-003","SIG-W-20261223-023"],corrects_direction="003 STRENGTHENS: the forecast already floods some homes; 023 WEAKENS: the deadline is later for seven more counties",
kill_strings=["just under the level that floods homes","0.2 ft under the homes level","UNKNOWN for Okaloosa, Santa Rosa, Walton"],
confidence=0.95,confidence_language="Bruce read at the Weather Service by both desks; the aid date is CORAL's read",cluster="CLIMATE_MACRO",domain="CLIMATE_PHYSICAL",
entities=["Choctawhatchee River","Bruce","Walton County","FEMA","Hurricane Isaias"],
dispatch_note="WALTER own error on 003, fixed at once. R1 row COR-20261224-07 and banners on 003 and 023 in the same commit.",
route_origin="CORAL",route_summary="Corrects 003 (homes near Bruce flood from 16-17 ft) and 1223-023 (Jan 9 aid deadline covers all eight counties)",body=b)],
open('AGENTS/WALTER/research/2026-12-24_walter-boot/cards5.json','w'),indent=1)
