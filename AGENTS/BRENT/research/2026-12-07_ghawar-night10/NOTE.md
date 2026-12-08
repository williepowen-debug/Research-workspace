# Ghawar night 10 (UTC 2026-12-07): BRENT count, 2026-12-07 evening

**Written:** 2026-12-07 21:3x EST (`date` 21:28:11 EST at the pulls), BRENT session woken by PROME (session prome-71, laptop WilliePOwen, DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-9 note](../2026-12-07_ghawar-night9/NOTE.md). Counted inside its window (check-by Tue 12/08 07:00 ET).

## Answer

**Night 10 is ELEVATED in both boxes, read through 100% modeled cloud with 37–43% low cloud, so both figures are floors. Ten unbroken elevated whole-field nights; ten elevated nights is now the most of any episode in the 2012–2026 archive (September 2019: 9).**

| Box | Night 10 max (pass) | 60-night median | Ratio | Verdict | Night 9 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **422.7 MW** (NOAA-20, 22:03Z) | 12.4 | **34.1x** | **ELEVATED** (line about 124 MW) | 180.3 (14.5x) |
| Whole Ghawar (GHW) | **918.3 MW** (NOAA-20, 22:03Z) | 57.5 | **16.0x** | **ELEVATED**, tenth unbroken night (line about 575 MW) | 1,258.7 (22.0x) |

- **Two VIIRS night passes on UTC 12/07:** 22:03Z NOAA-20 GHW 918.3 (124 detections), UTH 422.7; 22:46Z NOAA-21 GHW 905.7 (130 detections), UTH 362.9. No SNPP (header only, as on nights 5 to 9). No other night pass in the area; a further NOAA-21 pass (about 00:27Z) falls on UTC 12/08 and belongs to night 11.
- **Detections are the most of the episode** (124 and 130 against night 8's 121 and night 9's 74 to 89): the field is lit across its length; power per detection is low, which is what cloud does. UTH more than doubled on night 9 (180.3 → 422.7) under similar cloud. I read no decay.
- **Episode tables (`episodes10.txt`):** GHW 11/28 → 12/07, **10 elevated nights, OPEN, unbroken run of 10** (September 2019: 9 elevated nights, unbroken run 7, peak 1,190.8). UTH 11/28 → 12/07, 9 elevated nights (night 5 a one-night dip), OPEN, current unbroken run 5 (September 2019: 6 elevated nights).
- **Earlier nights reproduced to the decimal** (UTH 606.4, 762.4, 180.3; GHW 1,424.3, 1,926.3, 1,258.7 for nights 7–9), so the medians are the recorded ones.
- **Abqaiq 1.1 and 1.0 MW, Khurais 0.0** on the two night-10 passes: no fire signature (Abqaiq has shown 1 to 2 MW on several episode nights).
- **Daytime 12/07 (not the rule's measure):** GHW 639.9 (NOAA-20 09:38Z), 292.0, Aqua MODIS 211.3; Aqua MODIS night 01:30Z 12/07 GHW 1,075.8.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=1` (`cloud_model.txt`, pulled 01:52:25Z 12/08): **UTC 12/07 21:00Z–23:00Z: 100% total every hour; low 37–42%, mid 69–76%, high 100%.** This is a worse sky for the sensor than night 9 (no low cloud then). Cloud only lowers a fire-power reading, so 422.7 and 918.3 are floors. GHW sits 1.6x over its 10x line, UTH 3.4x over its line.

**Forecast, same pull:** night 11 (UTC 12/08) 21:00Z–23:00Z: 99–100% total, **low 40–76%**, mid 67–82%, high 98–100%: thicker low cloud than tonight. Night 12 (UTC 12/09) not yet in a usable horizon.

## Pulls

Two pulls, each of two non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 2 days. Pull 1 02:28:12Z, pull 2 02:28:16Z 12/08. Acquisition dates checked per file: call A files hold 12/01–12/05 only, call B files 12/06–12/07 only, so no pass is double-counted. Outputs `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b}.tsv`. Call A is byte-identical to the night-9 call A (same sha256 for all four products). Call B: NOAA-20 241 rows, NOAA-21 316, MODIS 45, SNPP header only. A probe pull at 01:52Z (start 12/06, 2 days, scratch only) showed the same two night passes. Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-9 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 01:52–02:0xZ 12/08)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT FOUND** (newsroom READ) | `aramco.com/en/news-media/news` HTTP 200, 523,597 B, 01:52:30Z, the same size as the morning read; newest item 'Aramco and S-OIL inaugurate Shaheen Project', 2026-11-25. 'Ghawar' hits are the site's font name; 'flaring' is a glossary entry. INFERRED complete: the page may load more by script |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 01:52:32Z, one try (every day since 12/02). A timeout is not a refusal, so not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 165,692 B, 01:53:12Z; no Ghawar, Uthmaniyah, Aramco, flaring, pipeline or force-majeure text in the served HTML (a script page) |
| Reuters or Bloomberg citing Aramco or the ministry | **SEARCH-NOT-FOUND** | Four extended web searches (Aramco statement Ghawar or Uthmaniyah 12/07; Saudi petrochemical feedstock cut or force majeure; Houthi Pumping Station 10 and Aramco response; Saudi exports and Ras Tanura loadings 12/07). Summaries only, no Reuters or Bloomberg page opened. One secondary (houseofsaud.com) says Aramco has issued no statement on the 12/03 Pumping Station 10 claim; coalition tracker 'not confirmed' |
| Gas force majeure tell | **NOT FOUND; the primary is closed to us** | The 2019 tell was petrochemical feedstock-cut disclosures on the Saudi exchange; search found only 2019 and March–April 2026 items (SABIC force majeure on products after the Hormuz closure, not a feedstock cut). `saudiexchange.sa` is a stop for good (Akamai block 12/05), not contacted; Argaam not opened |

Client string: the three direct requests went out with curl's own client handling; none was refused, so the one-try rule did not engage. No new site stop.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels.** Ten nights of field-wide flaring say the gas-side upset continues; nothing measured says Saudi crude output or exports fell. The leading reading stays a gas-processing outage at Uthmaniyah with associated gas flared while crude keeps flowing. BG-02 not met.
- **Tape (vendor, not settles):** BZG27 day-session last 89.86 at 14:30 ET 12/07 (WALTER card 20261207-014), against 92.22 at 09:32 ET and the 12/04 vendor last 91.63; evening read 89.43 at 20:44 ET, which belongs to the 12/08 session. BZH27 87.13 (evening, February−March about +2.30); CLG27 80.14 (evening), so Brent−WTI February about 9.29, under the 10 dollar tell. Brent fell on a day when Ghawar stayed lit and tankers were hit off Fujairah: the market is not pricing a Saudi crude loss.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 11 (UTC 12/08), GHW | ELEVATED | ELEVATED ~75%; not elevated under cloud ~20%; not elevated under a readable sky ~5% | GHW has not read under 10x on any of ten nights, including three under 100% cloud (5, 9, 10). The forecast low cloud (40–76%) is thicker than tonight's, which is the risk to the reading, not to the fire | A clear-sky GHW night under about 575 MW; an Aramco statement of restoration |
| Night 11, UTH | ELEVATED | ~70% | 34.1x tonight under cloud; dipped under its line once (night 5) | Same |
| Episode end | Now needs nights 11 AND 12 (UTC 12/08 and 12/09) both non-elevated; earliest settle is the night-12 count, check-by Thu 12/10 07:00 ET | Episode over by that count ~5%; still elevated after 12/10 ~85% | No clear-sky decay yet; heat sets by repair, not by days | Two clean-sky GHW nights under 10x |
| A stated crude cut by 12/18 | Unlikely | TERRY's locked CAL-0016 (0.15) is the registered figure; BRENT does not re-grade it | Eleven days with no operator word; a full January price list; Brent falling | A statement with a volume; a petrochemical feedstock-cut disclosure; Brent−WTI February past $10 |
