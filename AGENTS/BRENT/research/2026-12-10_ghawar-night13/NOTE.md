# Ghawar night 13 (UTC 2026-12-10): BRENT count, 2026-12-10 evening

**Written:** 2026-12-10 21:39 EST (`date`; FIRMS pulls 02:33:27–02:33:35Z 12/11), BRENT session woken by PROME (session prome-59, laptop; DOCKET D:L1446). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-12 note](../2026-12-10_ghawar-night12/NOTE.md). Counted inside the window (countable from about 21:30 ET 12/10, check-by Fri 12/11 07:00 ET).

## Answer

**Night 13 is ELEVATED in both boxes: the thirteenth unbroken elevated whole-field night. Both figures fell by about half from night 12, but the sky was fully covered by modeled high cloud (100% at 21Z, 22Z and 23Z, mid cloud 23–38%, no low cloud), so both are floors and the fall is not a clean decay reading.**

| Box | Night 13 max (pass) | 60-night median | Ratio | Verdict | Night 12 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **522.8 MW** (NOAA-21, 21:50Z) | 12.6 | **41.7x** | **ELEVATED** (line about 126 MW) | 878.2 (70.8x) |
| Whole Ghawar (GHW) | **873.7 MW** (NOAA-20, 22:48Z) | 59.2 | **14.7x** | **ELEVATED**, thirteenth unbroken night (line about 592 MW) | 1,824.7 (30.8x) |

- **Two VIIRS night passes on UTC 12/10, both in:** 21:50Z NOAA-21 GHW 815.3 (66 detections), UTH 522.8; 22:48Z NOAA-20 GHW 873.7 (85), UTH 406.8. No SNPP (header only, as on nights 5 to 12). No further VIIRS night pass falls on UTC 12/10, so the night is complete. Aqua MODIS 00:07Z 12/10 (GHW 1,180.5) is MODIS, context only.
- **Down from night 12:** GHW −52%, UTH −40%. GHW 873.7 is the fourth-lowest night of the episode (565.5 night 2; 689.0 night 5; 797.8 night 1) and 1.47x its line; the ratio 14.7x is the third-lowest (10.8x night 2; 12.7x night 5). UTH 41.7x stays far above its line.
- **Episode tables (`episodes13.txt`):** GHW 11/28 → 12/10, **13 elevated nights, OPEN, unbroken run 13** (archive next-longest: September 2019, 9 elevated, unbroken 7). UTH 11/28 → 12/10, 12 elevated nights (night 5 the one dip), unbroken run 8 from 12/03.
- **Nights 1 to 12 reproduced to the decimal** in both pulls (GHW 797.8 … 1,824.7; UTH 592.9 … 878.2). Abqaiq 0.8–1.5 MW; Khurais 0.
- **Daytime 12/10 (not the rule's measure):** GHW 432.7 (NOAA-21 09:24Z), 35.6 (NOAA-20 10:19Z).
- **GHW onset baseline** (60 nights before 11/28) 51.2 MW; return level (3x) 153.5 MW. Night 13 is 5.7x the return level.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2` (`cloud_model.txt`, pulled 02:33Z 12/11): **UTC 12/10 21:00Z, 22:00Z and 23:00Z all 100% total, high cloud 100%, mid 34%, 38%, 23%, low 0%.** The 14:04Z 12/10 forecast had 91%, 100%, 35%; the sky came in thicker. Cloud only lowers a fire-power reading, so 873.7 and 522.8 are floors, and part of the fall from night 12 (high cloud only, 53–86%) may be the sky. Nights 9 to 12 read ELEVATED through 86–100% high cloud; night 13 adds a mid layer.

**Night 14 (UTC 12/11) forecast, same pull: 21Z, 22Z, 23Z all 0% total.** If it holds, night 14 is the first clear-sky night since night 6, so a non-elevated reading would be a REAL reading, and the night-14 figure is the cleanest test yet of whether the fall is decay or cloud.

## Episode-end test now

| Item | State |
|---|---|
| What ends the episode | Two consecutive observed non-elevated nights. Night 13 was ELEVATED, so the earliest pair is **nights 14 AND 15 (UTC 12/11 and 12/12)** |
| Night 14 (UTC 12/11) | countable from about 21:30 ET Fri 12/11; **check-by Sat 12/12 07:00 ET**; cannot end the episode alone |
| Night 15 (UTC 12/12) | countable from about 21:30 ET Sat 12/12; **check-by Sun 12/13 07:00 ET**; the earliest settle (row registered this session) |
| Method | Same two calls into one raw dir plus a third call start 12/11 for 1 day (and start 12/12 for night 15); check acquisition dates per file; run twice; both boxes; cloud model at pass time |
| A non-elevated reading under heavy cloud | NO READING; ends nothing (12/07 rule, unchanged) |

## Pulls

Two pulls, each of two non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 5 days. Acquisition dates checked per file: call A files hold 12/01–12/05 only, call B files 12/06–12/10 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b}.tsv`. Call B: NOAA-20 612 rows, NOAA-21 601, MODIS 61, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-12 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 02:34–02:36Z 12/11, one try per site)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT REACHED** | `aramco.com/en/news-media/news`: no HTTP response (curl 000 in 0.5 s, connection failure, 02:34Z), one try, not retried. Not a block page or refusal, so not a site stop. Last read 14:04Z 12/10: newest item 11/25 |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 02:34Z, one try (every day since 12/02). Not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 163,790 B (same size as 12/10 morning), 02:35Z; no Ghawar, Uthmaniyah, Abqaiq, Shedgum, Aramco or force-majeure text in the served HTML |
| Reuters or Bloomberg citing Aramco or the ministry; feedstock force majeure | **SEARCH-NOT-FOUND** | Two standard searches (Aramco Ghawar Uthmaniyah statement December 2026; Saudi crude exports December 2026 Ras Tanura force majeure): background and mid-2026 items only; the only force majeure found is the February 2026 Ju'aymah LPG one |

Not contacted: saudiexchange.sa and oilandgasmiddleeast.com (stops for good, WQ-847 B); CME (never). No new site stop.

## New agency evidence the same evening: EIA December STEO (primary, released 12/08, forecast completed 12/03)

EIA v2 API, STEO route, pulled 21:37 EST 12/10: **Saudi crude production November 8.50 mb/d, October 10.10** (the November vintage had October at 9.3; revised up 0.8). OPEC crude November 22.41 against October 24.20 (−1.79); Saudi is most of it. Saudi capacity equals production in both months (COPC_SA = COPR_SA), so EIA carries no Saudi spare. This is an agency ESTIMATE, not a measurement, and its cause is not stated on the STEO page read. The Ghawar episode began 11/28, three days before month-end: Ghawar heat alone cannot explain a 1.6 mb/d November average fall. Cross-check: OPEC MOMR December, Mon 12/14 (secondary sources, Saudi October 9.194).

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels, still.** Thirteen nights; the halving on night 13 came under a full cloud deck, so it is not yet evidence of repair. Night 14's clear sky decides more than night 13 did.
- **Tape (vendor, not settles):** BZG27 about 89.59 at the 16:30 ET bar 12/10 and 88.69 at 21:23 ET (evening session, 12/11 bar); BZH27 86.68; February−March about +2.01; CLG27 79.78, so Brent−WTI February about 8.91, under the 10 dollar tell. Brent is down about 1.8% from 09:05 ET. The market is not pricing a Saudi loss.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 14 (UTC 12/11), GHW | ELEVATED | ~75%; readable non-elevated ~22%; not readable ~3% | Thirteen nights never under 10x; night 13's fall came under full cloud; clear sky forecast | GHW under about 600 MW on a clear night |
| Episode end | Needs nights 14 AND 15 both non-elevated; earliest settle the night-15 count, check-by Sun 12/13 07:00 ET | Over by that count ~8% | No sustained decay seen in clear sky | Two GHW nights under 10x |
| A measured or operator-stated Saudi crude output or export loss tied to Ghawar, by 12/18 | Unlikely | ~10% | Thirteen nights with no operator word; loadings reported resuming at Sidi Kerir; Brent−WTI under $10 and Brent falling | An Aramco statement with a volume; a feedstock force majeure; MOMR 12/14 Saudi November far below October with a stated cause |
| OPEC MOMR 12/14: Saudi November secondary sources below October's 9.194 | Lower | ~60% | EIA's December estimate has November 1.6 mb/d under October | MOMR flat or higher |

TERRY's locked CAL-0016 (a stated crude cut by 12/18, 0.15) remains the registered figure; BRENT does not re-grade it.
