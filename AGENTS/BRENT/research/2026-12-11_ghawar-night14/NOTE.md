# Ghawar night 14 (UTC 2026-12-11): BRENT count, 2026-12-11 evening

**Written:** 2026-12-11 21:36 EST (`date`; FIRMS pulls 02:34:36–02:34:57Z 12/12), BRENT session woken by PROME (session prome-85, desktop, Claude Code context 85467acc; DOCKET D:L1446, class C6). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-13 note](../2026-12-10_ghawar-night13/NOTE.md). Counted inside the window (countable from about 21:30 ET 12/11, check-by Sat 12/12 07:00 ET); the passes were posted at the first look, 21:34 ET.

## Answer

**Night 14 is ELEVATED in both boxes: the fourteenth unbroken elevated whole-field night. Under a CLEAR modeled sky (0% total cloud at 21Z, 22Z and 23Z), whole Ghawar came back up 63% from night 13 and Uthmaniyah set the episode high. Night 13's halving was mostly the cloud deck, not repair.**

| Box | Night 14 max (pass) | 60-night median | Ratio | Verdict | Night 13 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **1,058.7 MW** (NOAA-21, 23:11Z) | 12.6 | **84.4x** | **ELEVATED** (line about 126 MW); episode high (was 878.2 on night 12) | 522.8 (41.7x, full cloud) |
| Whole Ghawar (GHW) | **1,423.9 MW** (NOAA-21, 23:11Z) | 59.2 | **24.0x** | **ELEVATED**, fourteenth unbroken night (line about 592 MW) | 873.7 (14.7x, full cloud) |

- **Three VIIRS night passes on UTC 12/11, all in:** 21:31Z NOAA-21 GHW 1,144.1 (66 detections), UTH 851.2; 22:29Z NOAA-20 GHW 634.9 (74), UTH 431.1; 23:11Z NOAA-21 GHW 1,423.9 (66), UTH 1,058.7. Two NOAA-21 overpasses one orbit apart (about 100 minutes), so one of them viewed the field near the edge of the swath; the rule takes the largest pass whatever the geometry. **Every one of the three passes is over the GHW line on its own** (lowest 634.9 = 10.7x), so the verdict does not hang on the edge-of-swath pass. No SNPP (header only, as on nights 5 to 13). The next NOAA-20 pass falls on UTC 12/12 (night 15), so night 14 is complete.
- **Archive standing:** UTH 1,058.7 is the third-highest Uthmaniyah night in the 2012–2026 archive (2015-06-11 1,582.7; 2023-03-22 1,079.2). GHW 1,423.9 is the fifth-highest night of this episode (1,991.0; 1,926.3; 1,824.7; 1,424.3; then this), not a field record.
- **Episode tables (`episodes14.txt`):** GHW 11/28 → 12/11, **14 elevated nights, OPEN, unbroken run 14** (archive next-longest: September 2019, 9 elevated, unbroken 7). UTH 11/28 → 12/11, 13 elevated nights (12/02 the one dip), unbroken run 9 from 12/03.
- **Nights 1 to 13 reproduced to the decimal** in both pulls (GHW 797.8 … 873.7; UTH 592.9 … 522.8). Abqaiq 1.5–5.4 MW (5.4 the highest this episode; still tiny); Khurais 0–0.8.
- **Daytime 12/11 (not the rule's measure):** GHW 160.4 (NOAA-21 09:04Z), 117.2 (NOAA-20 10:02Z). Aqua MODIS 00:45Z 12/11 GHW 403.6 (context only).
- **GHW onset baseline** (60 nights before 11/28) 51.2 MW; return level (3x) 153.5 MW. Night 14 is 9.3x the return level.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2`, pulled 02:27Z 12/12 (`cloud_model.txt`): **UTC 12/11 16Z through 12/12 02Z all 0% total (low, mid and high 0%).** The first clear night since night 6 (12/03, the field record 1,991.0). So the night-14 figures are not cloud floors; they are as close to a true reading as this instrument gives. **Night 15 (UTC 12/12) forecast, same pull: 21Z, 22Z, 23Z all 0% total**, so night 15 should also be a real reading either way.

## Episode-end test now

| Item | State |
|---|---|
| What ends the episode | Two consecutive observed non-elevated nights. Night 14 was ELEVATED, so the earliest pair is **nights 15 AND 16 (UTC 12/12 and 12/13)** |
| Night 15 (UTC 12/12) | countable from about **21:35 ET Sat 12/12** (tonight's passes were posted by 21:34 ET); **check-by Sun 12/13 07:00 ET**; cannot end the episode alone |
| Night 16 (UTC 12/13) | countable from about 21:35 ET Sun 12/13; **check-by Mon 12/14 07:00 ET**; the earliest settle (row registered this session) |
| Method | Same calls into one raw dir: start 12/01 5 days, start 12/06 5 days, start 12/11 2 days for night 15 (3 days for night 16); check acquisition dates per file; run twice; both boxes; cloud model at pass time |
| A non-elevated reading under heavy cloud | NO READING; ends nothing (12/07 rule, unchanged) |

## Pulls

Two pulls, each of three non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 5 days, call C start 2026-12-11 for 1 day. Acquisition dates checked per file: A files hold 12/01–12/05 only, B files 12/06–12/10 only, C files 12/11 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b,c}.tsv`. Call C: NOAA-20 84 rows, NOAA-21 141, MODIS 12, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-13 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 02:27–02:30Z 12/12, one try per site)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT FOUND** | `aramco.com/en/news-media/news` HTTP 200, 523,597 B, 02:28Z; newest dated item 2026-11-25 (same as 12/10); "Ghawar" in the HTML is only the site's font name |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout (curl 000), 02:28Z, one try (every day since 12/02). Not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 163,679 B; no Ghawar, Uthmaniyah, Abqaiq, Shedgum, Aramco or force-majeure text in the served HTML |
| Reuters or Bloomberg citing Aramco or the ministry; feedstock force majeure | **SEARCH-NOT-FOUND** | Two standard searches (Aramco Ghawar Uthmaniyah gas plant December 2026; Saudi crude exports December 2026 Ras Tanura force majeure): background and earlier-2026 items only; the only force majeure found is the February 2026 Ju'aymah LPG one |

Not contacted: saudiexchange.sa and oilandgasmiddleeast.com (stops, WQ-847 B); opec.org (stop since 11/01); CME (never). No new site stop; `PROME/registry/SITE_STOPS.md` grepped before the first fetch.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels, still.** Fourteen nights and no operator word. What changed tonight is the decay story: night 13's halving came under a full cloud deck, and the first clear night since 12/03 put the field back at 24x and Uthmaniyah at its episode high. Whatever is burning off at the gas plant is not winding down on this evidence.
- **The market is going the other way.** BZG27 84.49 dollars, down 6.31% on the 12/11 bar (vendor last, read 21:27 ET 12/11, not a settle; vendor quotes run about 10 minutes behind); BZH27 82.74, so February−March about +1.75; CLG27 76.23, so Brent−WTI February about 8.26, under the 10 dollar tell. The tape is pricing an easing war premium, not a Saudi loss.
- **BG-02 is NOT MET** (heat is not lost crude). No level, operator, instrument or consequence of any gate changes.

## Forward view (unscored; nothing registered)

| Question | Expect | Odds (unscored) | Why | Meaningful alternative | Would change my mind |
|---|---|---|---|---|---|
| Night 15 (UTC 12/12), GHW | ELEVATED | ~85%; readable non-elevated ~13%; not readable ~2% | Fourteen nights never under 10x; clear-sky rebound tonight; every pass tonight over the line; clear sky forecast | A sharp drop to under about 592 MW on a clear night (repair or rerouting of the gas) | GHW under about 600 MW on a clear night |
| Episode end at the night-16 count (check-by Mon 12/14 07:00 ET) | Not over | Over ~6% | Needs two clear sub-10x nights straight after a 24x night | Two clean sub-10x nights | Night 15 under the line in clear sky |
| OPEC MOMR Mon 12/14: Saudi November crude (secondary sources) below October's 9.194 mb/d | Lower | ~60% (unchanged) | EIA's December estimate has November at 8.50, 1.6 mb/d under October; the Ghawar episode only began 11/28, so most of any fall is not this heat | Flat or higher: secondary sources may not share EIA's estimate, which states no cause | MOMR Saudi November at or above 9.194 |
| A measured or operator-stated Saudi crude output or export loss tied to Ghawar, by 12/18 | Unlikely | ~10% | Fourteen nights with no operator word; Brent down 6% on 12/11; Brent−WTI under $10 | A gas-side force majeure that takes crude with it | An Aramco statement with a volume; a feedstock force majeure; MOMR with a stated Ghawar cause |

TERRY's locked CAL-0016 (a stated crude cut by 12/18, 0.15) remains the registered figure; BRENT does not re-grade it. The opec.org site is a stop: the MOMR figure comes from Will's copy (CATALYSTS rows 21–22, PROME 12/05).
