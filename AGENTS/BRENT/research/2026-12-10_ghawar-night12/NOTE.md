# Ghawar night 12 (UTC 2026-12-09): BRENT count, 2026-12-10 morning

**Written:** 2026-12-10 09:08 EST (`date`; pulls 14:04:03–14:04:09Z 12/10), BRENT session woken by PROME (session prome-82, desktop; DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-11 note](../2026-12-08_ghawar-night11/NOTE.md). Counted about 2 hours after the check-by (Thu 12/10 07:00 ET): no PROME session was awake at 21:30 ET 12/09; the archive keeps the passes, so the count is the same.

## Answer

**Night 12 is ELEVATED in both boxes. Twelve unbroken elevated whole-field nights. Uthmaniyah 878.2 MW is the episode's highest night. The sky was not clear: the model has high cloud only (no low cloud), 86% at 22Z and 53% at 23Z, so both figures are floors.**

| Box | Night 12 max (pass) | 60-night median | Ratio | Verdict | Night 11 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **878.2 MW** (NOAA-20, 23:05Z) | 12.4 | **70.8x** | **ELEVATED** (line about 124 MW) | 706.7 (57.0x) |
| Whole Ghawar (GHW) | **1,824.7 MW** (NOAA-20, 23:05Z) | 59.2 | **30.8x** | **ELEVATED**, twelfth unbroken night (line about 592 MW) | 1,087.7 (18.7x) |

- **Two VIIRS night passes on UTC 12/09:** 22:09Z NOAA-21 GHW 1,189.4 (88 detections), UTH 769.9; 23:05Z NOAA-20 GHW 1,824.7 (88), UTH 878.2. No SNPP (header only, as on nights 5 to 11). Aqua MODIS 01:06Z 12/09 (GHW 70.0) belongs to night 11's tail by UTC date only and is not the rule's measure; Aqua MODIS 00:07Z 12/10 read GHW 1,180.5 and belongs to UTC 12/10 (night 13's date) but is MODIS, not VIIRS: context only, not counted.
- **Rising, not decaying.** GHW up 68% on night 11, UTH up 24%; UTH has risen three nights running (180.3, 422.7, 706.7, 878.2). GHW 1,824.7 is the fourth-highest whole-field night in the 2012–2026 archive (1,991.0 night 6; 1,926.3 night 8; 1,877.4 2015-06-11). UTH 878.2 is the third-highest Uthmaniyah night in the archive (1,582.7 2015-06-11; 1,079.2 2023-03-22).
- **Episode tables (`episodes12.txt`):** GHW 11/28 → 12/09, **12 elevated nights, OPEN, unbroken run 12** (September 2019: 9 elevated, unbroken 7). UTH 11/28 → 12/09, 11 elevated nights (night 5 a one-night dip), unbroken run 7, peak 878.2.
- **Earlier nights reproduced to the decimal** (UTH 706.7, 422.7, 180.3, 762.4, 606.4, 765.4; GHW 1,087.7, 918.3, 1,258.7, 1,926.3, 1,424.3, 1,991.0).
- **Abqaiq 0 to 1.2 MW. Khurais 26.7 MW on the 23:05Z pass** (0 on night 11): Khurais has 154 archive nights at 20 MW or more (last 11/27), so 26.7 is ordinary flaring, not a fire signature.
- **Daytime 12/09 (not the rule's measure):** GHW 14.0 (NOAA-21 09:41Z). Daytime 12/10: GHW 432.7 (NOAA-21 09:24Z), 35.6.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2` (`cloud_model.txt`, pulled 14:04Z 12/10): **UTC 12/09 21:00Z 10% total, 22:00Z 86%, 23:00Z 53%; every layer HIGH cloud, low 0%, mid 0%.** The 12/09 02:34Z forecast had 0% at these hours; the sky came in thicker than forecast. Cloud only lowers a fire-power reading, so 1,824.7 and 878.2 are floors. GHW sits 3.1x over its line, UTH 7.1x.

**Night 13 (UTC 12/10) forecast, same pull: 21Z 91%, 22Z 100%, 23Z 35% total, all high cloud, low 0%.** The standing rule is unchanged: a non-elevated reading under heavy cloud is NO READING and ends nothing (12/07 note). Observation only, no rule change: high cloud of 86–100% did not stop an ELEVATED reading on nights 9 to 12.

## Pulls

Two pulls, each of two non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 5 days. Pull 1 14:04:0xZ, pull 2 14:04:0xZ 12/10. Acquisition dates checked per file: call A files hold 12/01–12/05 only, call B files 12/06–12/10 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b}.tsv`. Call B: NOAA-20 525 rows, NOAA-21 532, MODIS 61, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-11 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 14:04–14:06Z 12/10)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT FOUND** (newsroom READ) | `aramco.com/en/news-media/news` HTTP 200, 523,597 B, 14:04Z; newest item 2026-11-25 (same bytes as 12/08). INFERRED complete: the page may load more by script |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 14:05Z, one try (every day since 12/02). A timeout is not a refusal, so not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 163,790 B, 14:05Z; no Ghawar, Uthmaniyah or force-majeure text in the served HTML |
| Reuters or Bloomberg citing Aramco or the ministry on Ghawar | **SEARCH-NOT-FOUND** | Two searches (Aramco Ghawar Uthmaniyah statement December 2026, extended; Saudi exports December 2026 Ras Tanura gas plant outage). Results: the Houthi claim of 11/29 on the Uthmaniyah and Shedgum gas plants, the Sentinel-2 damage claims and opinion pieces already on record; no Aramco or government word; no December export report |

Not opened: saudiexchange.sa and oilandgasmiddleeast.com (stops for good, WQ-847 B); Argaam; any Reuters or Bloomberg page. No new site stop.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels.** Twelve nights, and the heat is rising again at Uthmaniyah: the gas-side upset is not repaired and may be getting worse. Nothing measured says Saudi crude output or exports fell; the Sidi Kerir restart reports (Bloomberg 12/08 headline, Oil & Gas Middle East title 12/09) point to crude being placed. BG-02 not met.
- **Tape (vendor, intraday 12/10 session, not settles):** BZG27 90.35 (+0.72%) at 09:05 ET; BZH27 88.42, so February−March about +1.93; CLG27 81.84 (change flagged unverified by the tool), so Brent−WTI February about 8.51, under the 10 dollar tell and narrower than 12/08 (9.35). The market is not pricing a Saudi loss.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 13 (UTC 12/10), GHW | ELEVATED | ~85%; readable non-elevated ~10%; not readable ~5% | Twelve nights never under 10x; UTH rising three nights; high cloud has not hidden an elevated night yet | A GHW night under about 600 MW; an Aramco restoration statement |
| Episode end | Needs nights 13 AND 14 (UTC 12/10 and 12/11) both non-elevated; earliest settle the night-14 count, check-by Sat 12/12 07:00 ET | Over by that count ~4% | No decay; rising | Two GHW nights under 10x |
| A stated crude cut by 12/18 | Unlikely | TERRY's locked CAL-0016 (0.15) is the registered figure; BRENT does not re-grade it | Twelve nights with no operator word; loadings reported resuming at Sidi Kerir; Brent−WTI narrowing | A statement with a volume; a feedstock-cut disclosure; Brent−WTI February past $10 |
