import json
C=[dict(id='SIG-W-20261216-022',
 slug='Florida-Dec-16-15-54-ET-new-flood-warning-Little-Withlacoochee-Rerdell-Hernando-Sumter-crest-65.5-vs-65.0-backyards-St-Marys-Macclenny-now-forecast-to-fall-14.4-other-crests-unchanged-CORAL',
 title="Florida rivers, 15:54 ET Wed 12/16: new minor flood warning for the Little Withlacoochee at Rerdell (Hernando and Sumter counties), backyards affected; the St. Marys at Macclenny, the closest call this morning, is now forecast to fall",
 body="""# Florida flood warnings, National Weather Service, read about 16:55 ET Wed 12/16

| River and gauge | Latest, then forecast (ft) | Change since 20261216-006 | Next level that matters |
|---|---|---|---|
| **Little Withlacoochee at Rerdell, Hernando and Sumter (NEW, 15:54 ET)** | 65.3, then 65.5 early Thu afternoon | new warning | 65.0 (already passed): water in backyards on both banks. No higher level listed in the warning; no flood history |
| **St. Marys at Macclenny, Baker and Nassau** | 15.2, then **falling to 14.4 Sat morning** (statement of 11:59 ET) | **better**: was forecast 15.8 | 16.0 |
| Horse Creek near Arcadia, DeSoto | 13.4, then 13.8 Thu morning | same crest | 14.0: buildings in Hidden Oak flood, 0.2 above the forecast |
| Peace at Arcadia, DeSoto | 10.8, then 12.4 early Fri afternoon | same crest | 13.0: several dozen homes |
| Withlacoochee at Holder, Citrus | 32.6, then 35.2 early Mon, more rise possible | same | 35.6: water in homes, Arrowhead |
| Santa Fe at Fort White | 21.1, then 25.0 Mon, more rise possible | same crest as 20261216-002 | flood stage 23.0 |

**Registered lines, none reached** (gauges 20:30 to 21:15Z): Sanford 8.68 (line 9.5, forecast 8.9); Astor 4.34 (4.5, forecast 4.4); Cocoa 16.87 (17.2, forecast 17.0).

**Limits:** nothing is read between WALTER sessions. No property damage report was looked for.

**Action:** CORAL: add the Rerdell row, and use the St. Marys row in place of the one on 20261216-002 and -006.
""",
 source='api.weather.gov active Flood Warnings for Florida, NWS Tampa Bay and Jacksonville, read 2026-12-16 about 16:55 ET; flood_alerts.py about 16:55 ET',
 origin=['NWS flood check'],action=['CORAL'],info=['AEOLUS','RED','PROME'],
 precedence='ROUTINE',signal_type='event',confidence=0.95,confidence_language='confirmed: National Weather Service warnings; crests are forecasts',
 cluster='CLIMATE_MACRO',domain='CLIMATE_MACRO',entities=['Little Withlacoochee River','Rerdell','Hernando County','Sumter County','St. Marys River','Macclenny'],
 dispatch_note='ROUTINE: a new Florida flood warning (WQ-809 D, case c). No registered line reached.',route_origin='WALTER-SWEEP',
 route_summary='New FL flood warning, Little Withlacoochee at Rerdell, minor; St. Marys now forecast to fall')]
json.dump(C,open('AGENTS/WALTER/research/2026-12-16_walter-evening/cards3.json','w'),indent=1)
