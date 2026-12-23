import json
D='AGENTS/WALTER/research/2026-12-23_walter-boot/'
a=dict(json.load(open(D+'cards8.json'))[0]);a.update(id="SIG-W-20261223-017",slug="Small-items-4-Dec-23-afternoon-coastal-flood-warnings-San-Francisco-Bay-to-Saturday-and-San-Diego-Orange-to-Friday-Apalachicola-minor",
title="Small items 4, Dec 23 afternoon: California coastal flood warnings, San Francisco Bay and San Diego to Orange County; Apalachicola River minor",
source="NWS warnings via api.weather.gov, read 2026-12-23 20:37Z",action=[],info=["AEOLUS","CORAL","RED","PROME"],
dispatch_note="California follows 20261221-010. Row 3 completes 016.",route_summary="CA coastal flood warnings SF Bay 8.1 ft Thu/Fri, San Diego-Orange near 8.0 ft Thu; Apalachicola near Blountstown minor 20.1 ft Mon",
body="""Weather Service forecasts, not outcomes. No Weather Service text read calls these a record.

| # | Item | Owner |
|---|---|---|
| 1 | **San Francisco Bay, San Francisco County and Monterey Bay to Big Sur:** coastal flood warnings from 15:00 ET Dec 23 to 15:00 ET Sat Dec 26. San Francisco gauge **8.1 ft Thursday and Friday, 8.0 ft Saturday**, about 2.3 ft above normal; up to 2.5 ft of water over low-lying ground possible; numerous road closures expected | AEOLUS |
| 2 | **San Diego and Orange County coast:** warning to 18:00 ET Fri Dec 25; tides near **8.0 ft Thu Dec 24**, the peak. The text says low-lying homes, businesses and some critical infrastructure will be inundated. Feeds the Dec 23 to 25 tide read AEOLUS already has due | AEOLUS |
| 3 | **Apalachicola River near Blountstown** (Calhoun, Franklin, Gulf, Liberty): minor; 5.5 ft at 15:15 ET, 20.1 ft early Monday and possibly higher after. At 20.0 ft a boat ramp floods | CORAL |""")
json.dump([a],open(D+'cards9.json','w'),indent=1)
