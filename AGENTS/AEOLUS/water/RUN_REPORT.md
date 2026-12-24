# AEOLUS WATER — RUN REPORT

run_date: 2026-12-24 10:48 ET (data pulled 10:38-10:46 ET; SERIES rows stamped 10:46 ET)

**Changed direction since the 12/10 dossier:** Gatun Lake (Panama) now falling · Rhine falling again after a 12/14-16 crest · all four Mississippi/Ohio gauges falling · Upper Colorado snowpack slipping against normal · Danube and Parana up.

## observations_added
322 rows to `workbook/SERIES.tsv` (appended only; no existing row changed; no date + instrument pair repeated), 4 rows to `workbook/LOG.tsv`. DOSSIER.md rewritten (12.4 KB); the old one is verbatim at `water/archive/WATER_DOSSIER_ARCHIVE_2026-12-24_full-pre-refresh.md` (cksum 3153110333 14671). SOURCES.md section 2 gained a tested snowpack command.

## threshold_state (levels and margins; AEOLUS grades)

| Instrument | Value | Margin | State |
|---|---|---|---|
| Mead | 1,042.10 ft [12/23] | +7.10 ft vs 1,035 | NOT FIRED |
| Powell | 3,541.92 ft [12/22] | +31.92 ft vs 3,510 | NOT FIRED |
| Kaub / Duisburg-Ruhrort daily means | 148.98 / 326.68 cm [12/23] | +109.0 / +146.7 cm vs 40/180 | NOT FIRED; 0 qualifying three-day windows 12/06-12/23, and 0 at 25/153 |
| Memphis | 11.456 ft [12/23 UTC mean]; 10.95 [14Z 12/24] | `lowThreshold` -8 | level only, no grade |
| Panama TRANSITS | 33.19/day [October] | +1.19 vs the <=32 band | NOT FIRED on the latest month; November unpublished |
| Panama DRAFT / SLOTS | 49.0 ft from 12/27 / 34 a day | no band | new cut to 32 slots: none found |
| USDM CONUS D1-D4 | 32.44% [12/22] | -0.23 points on the week | no band |

## changes
- **Panama:** Gatun 86.62 ft [12/11-12] to 86.22 [12/22], about 0.041 ft a day since 12/13. Over 12/10-22 it fell 0.39 ft; in 2023 it rose 0.02 (81.54 to 81.56). Still 4.66 ft above 2023. No advisory newer than A-44.
- **Rhine:** Kaub 76.29 cm [12/09] to 228.89 [12/14] to 148.98 [12/23]; discharge 770 to 1,668 to 1,163 m3/s. Fell about 11.5 cm a day to 12/21, then flat for two days. WSV forecasts 134 cm on 12/25, then 153 on 12/26. Contargo: no euro surcharge row applies at 145 cm.
- **Mississippi / Ohio:** Memphis 15.973 ft [12/15] to 11.456; Cairo 31.672 [12/13] to 25.606; Vicksburg 25.919 [12/19] to 23.667; St. Louis (08:00 readings) 10.75 [12/11] to 2.40 [12/23]. Memphis forecast -2.1 ft by 1/21; for 12/31 it now says 9.0 (the 12/17 run said 1.4). St. Louis barge 507.8% = $20.26/t.
- **Colorado:** Mead +0.21 ft over 12/20-23 while Hoover release fell to a 4,647 cfs mean from 6,945. Lees Ferry flat near 6,800-6,870 cfs. Powell flat.
- **Snowpack:** 94.4% of median [12/10] to 83.0% [12/23], same 107 stations.
- **Danube:** Budapest 203 cm, Baja 211, Mohacs 222 [12/24]; smallest margin over a record low is now +35 cm (was +9 on 12/10).
- **Parana:** Rosario 4.95 m [12/24], from 4.85 [12/16]; 0.05 m under the 5.00 alert.

## proposed_findings (proposals; AEOLUS adjudicates)
1. **Mead's late-December rise is a release cut, not inflow.** Storage +14,596 af over 12/20-23; the Hoover cut accounts for about 13,700 af. Bears on AEO-10: the rise ends if releases return to about 6,900 cfs. Reason for the cut not found. USBR 921/42, 921/49, 921/17; USGS 09380000.
2. **Gatun is falling at about the pace a press-carried projection needs.** 84.4 ft by early February (SECONDARY) requires about 0.04 ft a day from 86.22. The 12/10-22 fall is 5th steepest of 62 years. Arithmetic, not a forecast. ACP Gatun CSV.
3. **ACP says November 2026 was the driest month in its hydrological record** (web page 12/02, PRIMARY). The 32-slot cut is still only the administrator's 12/01 remark (Latin Times 12/14, SECONDARY). pancanal.com/en/?p=57388.
4. **Upper Colorado snowpack fell 11 points against median in 13 days.** Early season; April 1 is the instrument. My computation from NRCS station data; NRCS's own regional series reads higher (87.1%) with the same direction.
5. **Rosario is within 0.05 m of its alert level:** a high-water question for grain ports, not low water. INA series 34.

## gaps
- **Yangtze:** `curl http://www.cjh.com.cn/sqindex.html` timed out three times (60, 60 and 120 s): `http=000 rc=28`. No refusal or challenge page seen. Last read 12/16. Nothing substituted.
- **Panama November transits and slots:** not in ACP's archive page or web search. Absence is not proof.
- **Rhine fall, driver:** no source states one. The dossier labels ordinary recession a HYPOTHESIS. The 12/10-14 rise is sourced to rain and thaw (wetter.net, SECONDARY).
- **Danube HTML list (vizugy.hu):** `curl: (60) SSL certificate problem: unable to get local issuer certificate`. Not bypassed; the authority's map-server layer worked and supplied the readings.
- **Cairo daily means 12/19-21:** only 10, 0 and 6 hourly readings served; not recorded.
- **Lees Ferry:** many of the 35 filled days are USGS estimates (flagged in notes).
- **Not pulled:** state drought split, CBS index, heating oil, stage at Maxau/Worms/Mainz/Emmerich (discharge is current), St. Johns (CORAL), policy dockets.

## for AEOLUS to decide
- **AGENT.md edits proposed, not made:** replace the "Open questions" section; change the Parana source to `INA-34` for Rosario; drop `UNL-FICH`; note the snowpack command now exists; add `memphis_utc_day_mean`, `gatun_elev` and `panama_max_draft_ft` to the vocabulary, since all three are in use but unlisted.
- **Split names in SERIES.tsv:** `kaub_stage` / `kaub_daily_mean`, `duisburg_ruhrort_stage` / `duisburg_daily_mean`, `mead_elev` / `mead_elevation`, `powell_elev` / `powell_elevation`. A query on one name misses rows.
- **Snowpack figure to quote:** 83.0% (matched stations) or 87.1% (NRCS regional series).
- **Yangtze:** whether to register a second route.
