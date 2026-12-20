# Ghawar night 22 (UTC 2026-12-19): NOT ELEVATED in both boxes, clear sky. The episode ENDS; last elevated night 12/16

**Written:** 2026-12-19, from 21:30 EST (`date`), BRENT, PROME wake prome-4c9 (laptop; DOCKET line 1446; ORCH_LOG brent-night22-4c9). Counted on time: the pull ran 21:30:05 to 21:30:27 ET (02:30Z 12/20), inside the check-by (Sun 12/20 07:00 ET). Rule and method unchanged from the [night-21 note](../2026-12-19_ghawar-night21-late/NOTE.md), the [night-20 note](../2026-12-18_ghawar-night20-late/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md): largest night pass in the box; elevated = at least 100 MW AND at least 10 times the prior-60-night median. Script: `../2026-12-19_ghawar-night21-late/pull_night22.sh`, run as dry-run this morning, unchanged.

## 1. Answer

**Night 22 = NOT ELEVATED and OBSERVED in both boxes. With night 21 (also not elevated and observed), that is two consecutive observed low nights: the episode ENDS. Last elevated night: 12/16 (night 19).**

| Box | Night 22 largest pass | Multiple of prior-60-night median | Elevated needs (100 MW and 10x) | Night 21 |
|---|---|---|---|---|
| Whole Ghawar (GHW) | **50.0 MW** (NOAA-21 22:22Z) | **0.8x** (61.9) | 619 MW | 83.5 MW, 1.4x |
| Uthmaniyah (UTH) | **17.7 MW** (NOAA-21 22:22Z) | **1.2x** (14.6) | 146 MW | 30.8 MW, 2.1x |

All three night passes agree: NOAA-20 21:37Z 41.9 and 16.1 MW; NOAA-21 22:22Z 50.0 and 17.7 MW; NOAA-20 23:20Z 35.1 and 8.6 MW (GHW and UTH). Night 22 is lower than night 21 in both boxes and below the field's own 60-night median.

**Episode, final:** 11/28 to 12/16, **18 elevated nights**, both boxes (`episodes_pull1.txt`: UTH episode 2026-11-28 to 2026-12-16, 18 elevated nights, peak 1,058.7 MW; GHW same span, 18 elevated nights, peak 1,991.0 MW; neither marked open). Over the whole watch 11/28 to 12/19: **18 elevated nights in 21 observed** (night 20, UTC 12/17, NO READING). In the 2012 to 2026 archive the next longest is 9 elevated nights (GHW, September 2019, the Abqaiq attack).

## 2. Is the low reading real?

| Check | Result |
|---|---|
| Cloud at 21Z to 23Z (Open-Meteo, modeled) | 0% total, low, mid and high at all five points (24.2N, 24.9N, 25.2N, 25.6N, 26.0N) |
| Viewing angle (median pixel width) | 0.60, 0.39, 0.49 km; elevated passes in this episode had 0.33 to 0.79 km |
| Did the satellite see small heat? | Yes: 22, 32 and 24 detections in the field; the small steady flares at their usual size (Shedgum 5.3, 6.5, 5.1 MW) |
| Wide box, "did the satellites fly" | Yes: 141 detections within 3 degrees of Ghawar at 21:37Z (684.5 MW), 153 at 22:22Z (403.3 MW), 68 and 73 at 23:18Z and 23:20Z |
| Control outside Ghawar (Gulf side, 24 to 28N, 50 to 52.5E) | 211.8, 144.2 and 318.0 MW, against 243.8 and 162.9 on night 21: the sensor was reading normally |
| Two pulls | byte-identical output and episode files (pulled 02:30Z 12/20) |
| WARN lines | none |

## 3. What this establishes, and what it cannot

- **Can say:** the extraordinary gas flaring that ran 11/28 to 12/16 has stopped, and has stayed stopped for two clear nights at or below normal levels. By the rule, the episode is over.
- **Cannot say:** why. Low heat fits the gas system repaired and the excess gas handled again, and it equally fits wells or gas feed shut in. Heat measures flaring, not barrels; it never showed a lost barrel and cannot show one now. Cause and crude effect stay UNKNOWN. No operator statement with a volume and no force majeure has been found (last search 12/19 morning; none tonight).
- The first real test of a crude loss is December Saudi production in OPEC's report of about 14 January (CATALYSTS row of 2027-01-14).

## 4. Hawiyah (Houthi 12/18 claim)

Night 22 passes within 1.5 km of the plant: 1.5, 2.1 and 2.0 MW under 0% modeled cloud, inside the 0.0 to 7.7 MW range of every night pass 12/01 to 12/16. **Adds nothing:** no large fire at those times, which does not grade the claim (FALCON does).

## 5. Forward view, graded

This morning's view was **unscored** (nothing registered), so there is no ledger grade. For the record:

| Call (12/19 10:27 ET) | Odds | Outcome |
|---|---|---|
| Night 22 ends the episode | about 90% | **happened** |
| Night 22 elevated in either box | about 6% | did not happen |
| Night 22 NO READING | about 4% | did not happen (0% cloud) |
| Stated crude loss tied to this episode by 1/15 | about 5% | open until 1/15 |

The base rate behind the 90% (since 2012, an elevated night followed by a night at 3x or less never went elevated again in the next two observed nights: 0 of 22 UTH, 0 of 14 GHW) now has one more case on the same side; still mostly short episodes, so support, not proof.

**Forward, unscored:** a new elevated run at Ghawar in the next 30 days about 5% (only a new strike or upset would do it; none is known). A stated crude loss by 1/15 stays about 5%. **Meaningful alternative:** a shut-in rather than a repair, which would show in December Saudi output, Ras Tanura or Ju'aymah loadings, or a wider front of the Brent curve, not in heat. **What would change my mind:** an operator statement with a volume, or a new elevated night.

**Investment read: none supported.** A warning light has gone out; it never showed lost supply, so there is no measured supply change to trade. Horizon: to December production data in mid-January; invalidated by an operator statement of lost output or a new elevated run. BG-02 stays NOT MET; the energy stand-down (WILL_QUEUE 192) is untouched.

## 6. Sources, limits

- NASA FIRMS near-real-time, VIIRS NOAA-20 and NOAA-21 (SNPP returned no rows; MODIS 13 rows, not the rule's measure); one API, one lineage; method author-tested only. Open-Meteo is a model, not an observation.
- Files here: `output_pull1.txt` and `output_pull2.txt` (identical), `episodes_pull1.txt` and `episodes_pull2.txt` (identical), `wide.txt`, `cloud.txt`, `geometry_hawiyah.txt`, `plants_baserate.txt`, eight manifests (key redacted). Raw downloads stayed outside the repository.
- No site refused. Only firms.modaps.eosdis.nasa.gov and Open-Meteo were asked; neither is on the site-stops list. `boot.py` was not run this session (it reaches FRED, and the bounded task did not need it).
