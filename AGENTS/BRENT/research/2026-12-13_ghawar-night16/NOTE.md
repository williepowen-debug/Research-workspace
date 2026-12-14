# Ghawar night 16 (UTC 2026-12-13): BRENT count, 2026-12-13 evening

**Written:** 2026-12-13 21:41 EST (`date` at drafting; FIRMS pulls 02:39:17–02:39:38Z 12/14), BRENT session launched by PROME (session prome-d2f, Monday-readiness sweep, desktop; DOCKET D:L1446). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Same boxes, same scripts (`night4.py`, `episodes5.py` copied unchanged from the [night-15 folder](../2026-12-12_ghawar-night15/NOTE.md)), same baseline history (`passes.tsv.gz`, D:L1348). **No method difference.**

## Answer

**Night 16 is ELEVATED in both boxes: the sixteenth unbroken elevated whole-field night, under a clear modeled sky, so a real reading.** Slightly up from night 15 on the maximum (975.7 vs 909.2 MW whole field).

| Box | Night 16 max (pass) | 60-night median | Ratio | Verdict | Night 15 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **638.2 MW** (NOAA-20, 23:33Z) | 13.1 | **48.7x** | **ELEVATED** (line about 131 MW) | 597.9 (47.1x) |
| Whole Ghawar (GHW) | **975.7 MW** (NOAA-20, 23:33Z) | 59.2 | **16.5x** | **ELEVATED**, sixteenth unbroken night (line about 592 MW) | 909.2 (15.3x) |

- **Three VIIRS night passes on UTC 12/13:** 21:52Z NOAA-20 GHW 890.9 (87 detections), UTH 602.4 (48); 22:33Z NOAA-21 GHW 532.6 (77), UTH 275.2 (37); 23:33Z NOAA-20 GHW 975.7 (58), UTH 638.2 (34). **Two of three passes are over the GHW line on their own;** the NOAA-21 pass is under it (532.6 = 9.0x). No SNPP (header only, as on nights 5 to 15).
- **Like for like:** NOAA-20 night 15 638.6 (22:09Z) → night 16 890.9 (21:52Z) and 975.7 (23:33Z): up. NOAA-21 909.2 → 532.6: down. Pass geometry again moves the single passes by a third or more; the maximum is flat to slightly up. Not evidence of repair, not escalation.
- **Context passes (not the rule's measure):** Aqua MODIS 00:24Z 12/13 GHW 808.4; daytime 12/13 GHW 491.2 (NOAA-20 09:24Z), 460.4 (NOAA-21 10:08Z), both above night 15's daytime 369.5 and 213.6. Abqaiq 1.4–1.8 MW; Khurais 0–0.4.
- **Episode tables (`episodes16.txt`):** GHW 11/28 → 12/13, **16 elevated nights, OPEN, unbroken run 16** (archive next-longest unbroken: September 2019, 7). UTH 11/28 → 12/13, 15 elevated nights (12/02 the one dip), unbroken run 11 from 12/03.
- **Nights 1 to 15 reproduced to the decimal** in both boxes against the night-15 output (`diff` of the nightly tables shows only the added 12/13 line in each box).

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2`, pulled 02:39Z 12/14 (`cloud_model.txt`): **UTC 12/13 20Z through 12/14 01Z all 0% total.** Not a cloud floor. **Night 17 (UTC 12/14) forecast, same pull:** 20Z 17% (low 18), 21Z 25% (low 25), 22Z 18% (low 15), 23Z 20% (mid 20): partial cloud, not heavy. A non-elevated night 17 would need its pass-time cloud checked before it counts.

## Episode-end test now

| Item | State |
|---|---|
| What ends the episode | Two consecutive observed non-elevated nights. Night 16 was ELEVATED, so the earliest pair is **nights 17 AND 18 (UTC 12/14 and 12/15)** |
| Night 17 (UTC 12/14) | countable from about 21:35 ET Mon 12/14; **check-by Tue 12/15 07:00 ET**; cannot end the episode alone |
| Night 18 (UTC 12/15) | countable from about 21:35 ET Tue 12/15; **check-by Wed 12/16 07:00 ET**; the earliest settle (row registered this session) |
| Method | Same calls into one raw dir: start 12/01 5 days, start 12/06 5 days, start 12/11 4 days for night 17 (5 days for night 18); check acquisition dates per file; run twice; both boxes; cloud model at pass time |
| A non-elevated reading under heavy cloud | NO READING; ends nothing (12/07 rule, unchanged) |

## Pulls

Two pulls, each of three non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 5 days, call C start 2026-12-11 for 3 days. Acquisition dates checked per file: A files hold 12/01–12/05 only, B 12/06–12/10 only, C 12/11–12/13 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical; manifests `manifest_pull{1,2}_{a,b,c}.tsv`. Call C: NOAA-20 358 rows, NOAA-21 316, MODIS 39, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Raw CSVs kept in the session scratchpad only, as before.

## Standing question (checked 02:40Z 12/14)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure | **NOT FOUND** | `aramco.com/en/news-media/news` answered HTTP 200 at 02:40Z (one ordinary request plus one parse re-request; it had given no response 12/11 and 12/12); top item the S-OIL Shaheen inauguration; nothing on Ghawar, flaring, gas or force majeure |
| Wire or other report of an Aramco force majeure or volume loss tied to Ghawar | **SEARCH-NOT-FOUND** | One standard search: background only (October fire claim, undated Newsquawk/Naya Uthmaniyah flaring headline already logged since 12/02). No force majeure, no volume |
| EIA Saudi crude estimate (re-verified tonight) | **VERIFIED at the EIA v2 API** 02:40Z 12/14: COPR_SA September 8.6, October 10.1, November 8.5 mb/d (December STEO) | Same series as the 12/10 read; an agency ESTIMATE, not a measurement; cause not stated. September at 8.6 means October 10.1 was the outlier month, not November |

Not contacted: opec.org (stop; PROME 12/05 no automated request), saudiexchange.sa, oilandgasmiddleeast.com (stops), CME (never).

## Read for the oil line (assessment, not fact)

Nothing changed for the oil line. Sixteen nights of heat, still no barrels: no operator volume, no gas force majeure found. BG-02 NOT MET. No level, operator, instrument or consequence of any gate changed. No tape read (Sunday; markets closed since the 12/11 bar).

## Forward view (unscored; nothing registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 17 (UTC 12/14), GHW | ELEVATED | ~80%; readable non-elevated ~15%; not readable ~5% | 16 nights never under 10x on the nightly maximum; two of three passes over the line tonight; partial cloud forecast | GHW under about 600 MW on a clear night |
| Episode over at the night-18 count (check-by Wed 12/16 07:00 ET) | Not over | Over ~4% | Needs two readable sub-10x nights in a row | Night 17 under the line in clear sky |
| OPEC MOMR (Mon 12/14) Saudi November, secondary sources | Lower than October 9.194 | ~60% lower (carried from 12/10, unchanged) | EIA estimate 8.5 vs 10.1; but September 8.6 says EIA's October was high, so the fall may be from an EIA outlier | MOMR Saudi November at or above 9.194 |
