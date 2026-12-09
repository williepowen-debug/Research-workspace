# Ghawar night 11 (UTC 2026-12-08): BRENT count, 2026-12-08 evening

**Written:** 2026-12-08 21:37 EST (`date`; pulls 02:34:30Z 12/09), BRENT session woken by PROME (context e287ef16, peer prome-92, desktop; DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-10 note](../2026-12-07_ghawar-night10/NOTE.md). Counted inside its window (check-by Wed 12/09 07:00 ET).

## Answer

**Night 11 is ELEVATED in both boxes, read through 100% modeled cloud (high cloud 100%, no low cloud at the peak pass), so both figures are floors. Eleven unbroken elevated whole-field nights, the longest run in the 2012–2026 archive by four nights. Uthmaniyah rose for the second night running.**

| Box | Night 11 max (pass) | 60-night median | Ratio | Verdict | Night 10 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **706.7 MW** (NOAA-20, 21:46Z) | 12.4 | **57.0x** | **ELEVATED** (line about 124 MW) | 422.7 (34.1x) |
| Whole Ghawar (GHW) | **1,087.7 MW** (NOAA-20, 21:46Z) | 58.2 | **18.7x** | **ELEVATED**, eleventh unbroken night (line about 582 MW) | 918.3 (16.0x) |

- **Three VIIRS night passes on UTC 12/08:** 21:46Z NOAA-20 GHW 1,087.7 (95 detections), UTH 706.7; 22:29Z NOAA-21 GHW 1,044.1 (96), UTH 582.6; 23:26Z NOAA-20 GHW 759.9 (67), UTH 263.5. No SNPP (header only, as on nights 5 to 10). The next pass (Aqua MODIS about 00:30Z) falls on UTC 12/09 and belongs to night 12.
- **No decay.** Both boxes rose from night 10 under a similar sky (night 10 had 37–42% low cloud; night 11's peak pass had none). UTH 706.7 is the episode's fourth-highest night (765.4 night 6, 762.4 night 8). The two later passes are lower, which is what thickening low cloud (51% from 23:00Z) does.
- **Episode tables (`episodes11.txt`):** GHW 11/28 → 12/08, **11 elevated nights, OPEN, unbroken run 11** (September 2019: 9 elevated, unbroken 7). UTH 11/28 → 12/08, 10 elevated nights (night 5 a one-night dip), unbroken run 6.
- **Earlier nights reproduced to the decimal** (UTH 422.7, 180.3, 762.4, 606.4, 765.4; GHW 918.3, 1,258.7, 1,926.3, 1,424.3, 1,991.0).
- **Abqaiq 0 to 1.2 MW, Khurais 0** on the three passes: no fire signature.
- **Daytime 12/08 (not the rule's measure):** GHW 623.1 (NOAA-20 09:17Z), 380.5, 96.6; Aqua MODIS night 00:30Z 12/08 GHW 213.7.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=1` (`cloud_model.txt`, pulled 02:34Z 12/09): **UTC 12/08 21:00Z and 22:00Z: 100% total, low 0%, mid 55% and 42%, high 100%; 23:00Z: low 51%.** Cloud only lowers a fire-power reading, so 706.7 and 1,087.7 are floors. GHW sits 1.9x over its line, UTH 5.7x.

**Forecast, same pull: night 12 (UTC 12/09) 21:00Z–23:00Z: 0% total, every layer.** The first clear forecast at pass hours since night 6 (0%, the archive record 1,991.0). A non-elevated reading under that sky would be a real reading, not a cloud artefact.

## Pulls

Two pulls, each of two non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 3 days. Pull 1 02:34:2xZ, pull 2 02:34:3xZ 12/09. Acquisition dates checked per file: call A files hold 12/01–12/05 only, call B files 12/06–12/08 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b}.tsv`. Call B: NOAA-20 434 rows, NOAA-21 432, MODIS 49, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-10 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 02:35–02:45Z 12/09)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT FOUND** (newsroom READ) | `aramco.com/en/news-media/news` HTTP 200, 523,597 B, 02:35:24Z, the same size as 12/07; newest item 2026-11-25. 'Ghawar' hits are the site's font name. INFERRED complete: the page may load more by script |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 02:35:25Z, one try (every day since 12/02). A timeout is not a refusal, so not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 162,675 B, 02:35:25Z; no Ghawar, Uthmaniyah, Aramco, pipeline or force-majeure text in the served HTML (a script page; 'Riyadh' hits are the King's biography) |
| Reuters or Bloomberg citing Aramco or the ministry on Ghawar | **SEARCH-NOT-FOUND** | Two extended searches (Aramco statement Ghawar or Uthmaniyah December 2026; Saudi petrochemical feedstock force majeure December 2026). Results: Sentinel-2 damage claims (tilt.now 12/02, an X account) already in the night-5 note; no Aramco word; no December feedstock force majeure (latest found: SABIC product force majeure in March–April 2026, Hormuz-related) |
| Saudi Mediterranean loadings (WALTER card 20261208-019 row 5) | **REPORTED, NOT CONFIRMED** | Bloomberg 12/08 headline 'Saudi Arabia to Resume Oil Loadings From Mediterranean in Days' (search summary only, page not opened): unnamed people say Sidi Kerir loadings restart within two to three days. Reason for the pause not in the results. Not a loading loss on BRT-32's letter (Yanbu, not Sidi Kerir); it reads as crude being placed |

Not opened: saudiexchange.sa and oilandgasmiddleeast.com (stops for good, WQ-847 B); Argaam; any Reuters or Bloomberg page. The three direct requests went out under curl's own client handling; none was refused. No new site stop.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels.** Eleven nights of field-wide flaring, now rising again at Uthmaniyah, say the gas-side upset is not being repaired yet. Nothing measured says Saudi crude output or exports fell; the Sidi Kerir report and the full January price list point the other way. BG-02 not met.
- **Tape (vendor, not settles):** BZG27 11:00 ET 12/08 89.49 (WALTER card 008); evening read 90.95 at 21:24 ET, which belongs to the 12/09 session; BZH27 88.62 (21:22 ET), so February−March about +2.33; CLG27 81.60 (21:25 ET), so Brent−WTI February about 9.35, under the 10 dollar tell. Brent is up about 1.5 dollars on last night's evening read (89.43): not a Saudi-loss price.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 12 (UTC 12/09), GHW | ELEVATED, likely well above night 11 | ELEVATED ~85%; readable non-elevated ~12%; not readable ~3% | Eleven nights never under 10x; UTH rising two nights; forecast 0% cloud at pass hours (night 6, the last clear night, set the record) | A clear-sky reading under about 585 MW; an Aramco restoration statement |
| Night 12, UTH | ELEVATED | ~85% | 57.0x tonight under high cloud | Same |
| Episode end | Now needs nights 12 AND 13 (UTC 12/09 and 12/10) both non-elevated; earliest settle is the night-13 count, check-by Fri 12/11 07:00 ET | Episode over by that count ~5%; still elevated after 12/11 ~85% | No decay; heat ends with repair | Two clean-sky GHW nights under 10x |
| A stated crude cut by 12/18 | Unlikely | TERRY's locked CAL-0016 (0.15) is the registered figure; BRENT does not re-grade it | Twelve days with no operator word; loadings reported resuming at Sidi Kerir | A statement with a volume; a feedstock-cut disclosure; Brent−WTI February past $10 |
