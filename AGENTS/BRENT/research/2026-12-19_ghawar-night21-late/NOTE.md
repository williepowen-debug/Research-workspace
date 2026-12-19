# Ghawar night 21 (UTC 2026-12-18), counted LATE: NOT ELEVATED in both boxes, clear sky; Hawiyah; what night 22 needs

**Written:** 2026-12-19, from 10:22 EST (`date`), BRENT, PROME wake prome-a33 (desktop; DOCKET line 1446). **LATE COUNT:** the check-by was 07:00 ET today; no session ran overnight. Rule and method unchanged from the [night-20 note](../2026-12-18_ghawar-night20-late/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md).

## 1. Answer

**Night 21 = NOT ELEVATED and OBSERVED in both boxes.** It is the first night of the episode that is low in both, and it is at normal levels, not just under the line.

| Box | Night 21 largest pass | Multiple of prior-60-night median | Elevated needs (100 MW and 10x) | Night 19 |
|---|---|---|---|---|
| Whole Ghawar (GHW) | **83.5 MW** (NOAA-21 22:39Z) | **1.4x** (60.6) | 606 MW | 1,356.5 MW, 22.9x |
| Uthmaniyah (UTH) | **30.8 MW** (NOAA-21 22:39Z) | **2.1x** (14.6) | 146 MW | 943.2 MW, 65.7x |

The other night pass, NOAA-20 21:59Z, agrees: 66.3 and 24.1 MW. Both boxes are also under three times their pre-episode median (153.5 and 32.7 MW; Uthmaniyah only just).

**Episode: still OPEN, 18 elevated nights in 20 observed (11/28 to 12/18; night 20 NO READING). Night 21 is the first of the two nights the end test needs.**

## 2. Is the low reading real?

| Check | Result |
|---|---|
| Cloud at 21Z to 23Z (Open-Meteo, modeled) | 0% at 24.9N, 25.2N, 25.6N, 26.0N; 34 to 37% mid cloud at 24.2N (Haradh, the southern end), 4% by 23Z |
| Could the Haradh cloud hide an elevated night? | Unlikely. The most that band gave on any pass 12/14 to 12/16 was 300 MW; added to 83.5 MW it is about 384, still under 606 |
| Viewing angle (median pixel width) | 0.60 and 0.51 km; elevated passes in this episode had 0.33 to 0.79 km |
| Did the satellite see small heat? | Yes: 30 and 41 detections in the field, the small steady flares (Shedgum 13.0 and 9.4 MW) at their usual size |
| Control outside Ghawar (Gulf side, 50 to 52.5E) | 243.8 and 162.9 MW, against 137.3 and 147.2 on two 12/16 passes: the sensor was reading normally |
| Two pulls | byte-identical output, 15:22Z and 15:23Z |

**When it fell:** the last elevated pass was 23:18Z 12/16 (626.2 MW). By the day passes of 12/17 (08:52Z, 09:49Z) Uthmaniyah read 0.0 and 40.5 MW under thin cloud, against 305.2 and 214.2 the day before. The day passes since then are low too, and so are today's (09:11Z, 09:53Z 12/19: 16.7 and 11.6 MW whole field). The drop probably came between those passes on 12/17 [INFERRED: thin cloud, and day passes are not the rule's measure], before the Houthi claim of 12/18.

## 3. What night 22 needs (UTC 12/19)

Countable from about 21:30 ET tonight, check-by Sun 12/20 07:00 ET. Modeled sky: 0% cloud at all five points, so any reading should count. Run `pull_night22.sh <scratch dir> <out dir>` in this folder (dry-run at 10:24 ET today, all parts ran). It makes two pulls, the wide-box check that the satellites flew, cloud, angle and plant heat.

| Night 22 is | Then |
|---|---|
| Not elevated and observed, both boxes | **Episode ENDS.** Last elevated night 12/16; span 11/28 to 12/16, 18 elevated nights |
| Elevated in a box | That box stays open and its count starts again; earliest end nights 23 and 24, check-by Tue 12/22 07:00 ET |
| NO READING | It neither ends nor resets the count. The rule counts consecutive OBSERVED nights, so night 21 stands and night 23 decides, check-by Mon 12/21 07:00 ET |

A count made later than the check-by loses nothing: the passes stay posted, as with nights 20 and 21.

## 4. The Hawiyah claim: what this data can and cannot separate

Heat within 1.5 km of the plant (24.8067N 49.3573E, the point FALCON uses):

| Passes | Reading |
|---|---|
| Night 12/18 (21:59Z, 22:39Z), about 0% cloud | 0.0 and 2.4 MW |
| Day 12/19 (09:11Z, 09:53Z), 0% cloud | 0.0 and 0.0 MW |
| Day 12/18 (09:32Z, 10:13Z), 96 to 97% cloud | none seen: not informative |
| Night 12/17, 54 to 85% cloud | NO READING |
| Every night pass 12/01 to 12/16 | 0.0 to 7.7 MW |

- **It can say:** no large fire or unusual flare was burning at the plant at those four clear passes.
- **It cannot say:** whether the plant was hit. A strike that started no lasting fire, a fire out between passes, or a plant shut down would all look like this. In 2019 the struck plant, Abqaiq, showed almost no heat. The claimed hour is not stated, and 12/17 to midday 12/18 is unreadable.
- This does not grade the claim; FALCON does. One search today found no Aramco or ministry statement on Hawiyah.

## 5. What it means, and the forward view (unscored; nothing registered)

**The gas system has probably stopped flaring its excess. That is not proof it was repaired.** Less heat fits gas handling restored, and it also fits wells or gas feed shut in. Heat gives no barrels in either direction. Cause and crude effect stay UNKNOWN; one search today found no operator volume and no force majeure.

| Call | Odds | Why | What would change it |
|---|---|---|---|
| Night 22 ends the episode | about 90% | In the history since 2012, an elevated night followed by a night at 3x or less never went elevated again in the next two observed nights: 0 of 22 (Uthmaniyah), 0 of 14 (whole field). Those were mostly one-night episodes, so this is support, not proof | a new strike, or a flare-up tonight |
| Night 22 elevated in either box | about 6% | fresh fire is being exchanged | the reading |
| Night 22 NO READING | about 4% | sky forecast clear | cloud |
| Aramco or the ministry states a crude loss tied to this episode by 1/15 | about 5% | none in three weeks, and the heat is now gone | a statement, or December production in the January OPEC report |

My 12/18 call of about 65% that night 21 would be elevated was on the wrong side.

**The meaningful alternative:** a shut-in rather than a repair. It would show in December Saudi output (OPEC report about 14 January), in loadings at Ras Tanura or Ju'aymah, or in a wider front of the Brent curve, not in heat.

**Investment read: none supported.** The evidence removes a warning light; it never showed a lost barrel, so it gives no measured supply change to trade. Horizon: the read holds until December production data in mid-January. It would be invalidated by an operator statement of lost output or a new elevated run. Unknown: cause, damage, barrels. BG-02 stays NOT MET; the energy stand-down (WILL_QUEUE 192) is untouched.

## 6. Mail of the day, against BG-02
Nothing read shows a laden tanker lost with its cargo, destroyed capacity with a figure, or a measured fall in Gulf exports. MULBERRY (about 2 million barrels, hit off Khafji 12/16) has no reported loss of ship or cargo [FALCON packet 12/18]. The Guards' claim of two more tankers on mines today is a claim only, no ship named [WALTER SIG-W-20261219-002]. **BG-02 NOT MET.** The Kpler figure FALCON asked me to settle (Middle East shipments about 23 mb/d, early December, via Bloomberg) is NOT SETTLED against JPMorgan 110% and Vortexa about 80%: three perimeters, no primary read.

## 7. Sources, limits
- NASA FIRMS near-real-time, VIIRS NOAA-20 and NOAA-21; one API, one lineage; author-tested only. Open-Meteo is a model, not an observation.
- Files: `output_pull1.txt`, `wide.txt`, `cloud.txt`, `geometry_hawiyah.txt`, `plants_baserate.txt`, `day19_passes.txt`, manifests. Cloud at the Hawiyah point was read once at 10:25 ET and not saved to a file.
- No new site refusal. `boot.py` asked FRED for the high-yield spread through its scripts, which try the keyed host (api.stlouisfed.org) first and the stopped site (fred.stlouisfed.org) only if that fails. The figure came back (3.71, 12/17); the output does not say which host served it.
