# Ghawar night 15 (UTC 2026-12-12): BRENT count, 2026-12-12 evening

**Written:** 2026-12-12 21:4x EST (`date` 21:39 EST at drafting; FIRMS pulls 02:38:12–02:38:19Z 12/13), BRENT session woken by PROME (session prome-e5b, laptop; DOCKET D:L1446, class C6). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Same boxes, same scripts (`night4.py`, `episodes5.py` copied unchanged from the [night-14 folder](../2026-12-11_ghawar-night14/NOTE.md)), same baseline history (`passes.tsv.gz`, D:L1348). **No method difference**, except the machine (laptop; the fleet FIRMS key was present in the laptop's `.env`).

## Answer

**Night 15 is ELEVATED in both boxes: the fifteenth unbroken elevated whole-field night, under a clear modeled sky, so a real reading.** The whole-field maximum fell 36% from night 14, but like for like the NOAA-20 pass is flat; the fall is mostly the NOAA-21 pass geometry, not a falling fire.

| Box | Night 15 max (pass) | 60-night median | Ratio | Verdict | Night 14 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **597.9 MW** (NOAA-21, 22:54Z) | 12.7 | **47.1x** | **ELEVATED** (line about 127 MW) | 1,058.7 (84.4x) |
| Whole Ghawar (GHW) | **909.2 MW** (NOAA-21, 22:54Z) | 59.2 | **15.3x** | **ELEVATED**, fifteenth unbroken night (line about 592 MW) | 1,423.9 (24.0x) |

- **Two VIIRS night passes on UTC 12/12:** 22:09Z NOAA-20 GHW 638.6 (87 detections), UTH 355.0 (40); 22:54Z NOAA-21 GHW 909.2 (73), UTH 597.9 (30). **Both passes are over the GHW line on their own** (lowest 638.6 = 10.8x, a thin margin of 47 MW). No SNPP (header only, as on nights 5 to 14).
- **Like for like:** NOAA-20 night 14 634.9 → night 15 638.6 (flat). NOAA-21 night 14's 23:11Z pass (1,423.9) is not matched tonight; tonight's single NOAA-21 pass gave 909.2. The night-to-night move in the maximum is mostly which NOAA-21 orbit viewed the field.
- **Context passes (not the rule's measure):** Aqua MODIS 01:24Z 12/12 GHW 934.4; daytime 12/12 GHW 369.5 (NOAA-20 09:43Z), 213.6 (NOAA-21 10:25Z). Abqaiq 0.9–2.9 MW; Khurais 0.
- **Episode tables (`episodes15.txt`):** GHW 11/28 → 12/12, **15 elevated nights, OPEN, unbroken run 15** (archive next-longest unbroken: September 2019, 7). UTH 11/28 → 12/12, 14 elevated nights (12/02 the one dip), unbroken run 10 from 12/03.
- **Nights 1 to 14 reproduced to the decimal** in both boxes against the night-14 output (`diff` of the nightly tables shows only the added 12/12 line).
- GHW onset baseline 51.2 MW; return level (3x) 153.5 MW. Night 15 is 5.9x the return level.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2`, pulled 02:38Z 12/13 (`cloud_model.txt`): **UTC 12/12 20Z through 12/13 01Z all 0% total (low, mid, high 0%).** Not a cloud floor. **Night 16 (UTC 12/13) forecast, same pull: 20Z to 23Z all 0%**, so night 16 should also be a real reading either way.

## Episode-end test now

| Item | State |
|---|---|
| What ends the episode | Two consecutive observed non-elevated nights. Night 15 was ELEVATED, so the earliest pair is **nights 16 AND 17 (UTC 12/13 and 12/14)** |
| Night 16 (UTC 12/13) | countable from about 21:35 ET Sun 12/13; **check-by Mon 12/14 07:00 ET**; cannot end the episode alone |
| Night 17 (UTC 12/14) | countable from about 21:35 ET Mon 12/14; **check-by Tue 12/15 07:00 ET**; the earliest settle (row registered this session) |
| Method | Same calls into one raw dir: start 12/01 5 days, start 12/06 5 days, start 12/11 3 days for night 16 (4 days for night 17); check acquisition dates per file; run twice; both boxes; cloud model at pass time |
| A non-elevated reading under heavy cloud | NO READING; ends nothing (12/07 rule, unchanged) |

## Pulls

Two pulls, each of three non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 5 days, call C start 2026-12-11 for 2 days. Acquisition dates checked per file: A files hold 12/01–12/05 only, B 12/06–12/10 only, C 12/11–12/12 only, so no pass is double-counted. `output_pull1.txt` and `output_pull2.txt` identical; manifests `manifest_pull{1,2}_{a,b,c}.tsv`. Call C: NOAA-20 187 rows, NOAA-21 218, MODIS 26, SNPP header only. Two pulls of one API are ONE measurement lineage (LESSONS 1). Raw CSVs kept in the session scratchpad only, as before.

## Standing question (checked 02:38–02:39Z 12/13)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure | **NOT REACHED** | `aramco.com/en/news-media/news`: curl 000 (no response) 02:38Z, one try. Not a refusal or challenge, so not a site stop; not retried |
| Wire or other report of an Aramco force majeure or volume loss tied to Ghawar | **SEARCH-NOT-FOUND** | One standard search (Aramco Ghawar gas plant flaring force majeure December 2026): background only, and the Newsquawk/Naya headline on Uthmaniyah flaring already logged since 12/02 (undated in the result). No force majeure, no volume |

Ministry and SPA not tried this session (one search was the brief). Not contacted: saudiexchange.sa, oilandgasmiddleeast.com (stops), opec.org (stop), CME (never).

## Read for the oil line (assessment, not fact)

Nothing changed for the oil line. Fifteen nights of heat, still no barrels: no operator volume, no gas force majeure found. The clear-sky drop from 24x to 15x is mostly satellite geometry (NOAA-20 flat), so it is not evidence of repair; it is also not escalation. BG-02 NOT MET. No level, operator, instrument or consequence of any gate changed. No tape read this session (Saturday; no new session since the 12/11 bar).

## Forward view (unscored; nothing registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 16 (UTC 12/13), GHW | ELEVATED | ~80%; readable non-elevated ~18%; not readable ~2% | 15 nights never under 10x; both passes tonight over the line, though NOAA-20 only by 47 MW; clear forecast | GHW under about 600 MW on a clear night |
| Episode over at the night-17 count (check-by Tue 12/15 07:00 ET) | Not over | Over ~5% | Needs two clear sub-10x nights in a row | Night 16 under the line in clear sky |
