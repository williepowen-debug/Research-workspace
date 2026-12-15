# Ghawar night 17 (UTC 2026-12-14): BRENT count, 2026-12-14 evening

**Written:** 2026-12-14 21:34 EST (`date`), BRENT resident session brent-95f (PROME prome-95f, desktop; DOCKET D:L1446). Claude Code, Opus 5.5. Rule and method UNCHANGED from the [night-16 note](../2026-12-13_ghawar-night16/NOTE.md) and the [baseline](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. `night4.py` and `episodes5.py` copied unchanged.

## Answer

**Night 17 is ELEVATED in both boxes: the seventeenth unbroken elevated whole-field night**, under a partly cloudy modeled sky (16–29% at pass hours), so a real reading that is at most slightly low.

| Box | Night 17 max (pass) | 60-night median | Ratio | Verdict | Night 16 |
|---|---|---|---|---|---|
| Whole Ghawar (GHW) | **1,036.9 MW** (NOAA-20, 21:31Z) | 59.2 | **17.5x** | **ELEVATED** (line about 592 MW) | 975.7 (16.5x) |
| Uthmaniyah (UTH) | **717.6 MW** (NOAA-20, 21:31Z) | 13.4 | **53.4x** | **ELEVATED** (line about 134 MW) | 638.2 (48.7x) |

- **Three VIIRS night passes, UTC 12/14:** 21:31Z NOAA-20 GHW 1,036.9 (79 px), UTH 717.6 (48); 22:16Z NOAA-21 GHW 588.3 (91), UTH 334.5 (50), just under the GHW line (9.9x); 23:13Z NOAA-20 GHW 622.7 (97), UTH 352.8 (57), over it (10.5x). No SNPP (header only, as nights 5 to 16).
- Like for like: NOAA-20 best pass 975.7 → 1,036.9, NOAA-21 532.6 → 588.3: both slightly up from night 16. Flat to slightly up; no decay.
- Context passes (not the rule's measure): Aqua MODIS 01:02Z 12/14 GHW 423.0; daytime 12/14 GHW 573.4 (NOAA-21 09:47Z), 262.2 (NOAA-20 09:06Z). Abqaiq at most 1.6 MW, Khurais at most 0.7 (both normal).
- **Episode (`episodes17.txt`):** GHW 11/28 → 12/14, **17 elevated nights, OPEN, unbroken run 17** (archive's next-longest unbroken run: September 2019, 7). UTH 16 elevated nights (12/02 the one dip), unbroken run 12 from 12/03.
- **Nights 1 to 16 reproduced** in both boxes against the night-16 output (`diff` shows only the two added 12/14 lines).

## Pulls

Two pulls (02:33–02:34Z 12/15), each three non-overlapping FIRMS NRT area calls into one raw directory: start 12/01 5 days, 12/06 5 days, 12/11 4 days. Acquisition dates checked per file: 12/01–12/05, 12/06–12/10, 12/11–12/14 only. `output_pull1.txt` = `output_pull2.txt` (byte-identical); manifests saved. Two pulls of one API are ONE lineage. Raw CSVs in the session scratchpad only.

## Cloud (modeled, not observed)

Open-Meteo at 25.2N 49.28E, pulled 02:34Z 12/15 (`cloud_model.txt`): UTC 12/14 20Z 26% total (low 10, mid 18), 21Z 16% (mid 16), 22Z 25% (mid 25), 23Z 29% (mid 29). Partial mid cloud, not a heavy cover. **Night 18 forecast (UTC 12/15), same pull:** 20Z 43%, 21Z 51% (low 51), 22Z 39%, 23Z 20%: cloudier; a non-elevated night 18 needs its pass-time cloud read before it counts.

## Episode-end test now

| Item | State |
|---|---|
| What ends it | Two consecutive observed non-elevated nights. Night 17 was ELEVATED, so the earliest pair is now **nights 18 AND 19 (UTC 12/15, 12/16)**; the earliest settle moves from Wed 12/16 to **Thu 12/17 07:00 ET** |
| Night 18 (UTC 12/15) | countable from about 21:35 ET Tue 12/15; check-by Wed 12/16 07:00 ET; cannot end the episode alone |
| Night 19 (UTC 12/16) | countable from about 21:35 ET Wed 12/16; check-by Thu 12/17 07:00 ET; earliest the episode can end. Pull: 12/01 5 days, 12/06 5 days, 12/11 5 days, 12/16 1 day |
| A non-elevated reading under heavy cloud | NO READING; ends nothing |

## Standing question (checked 02:34Z 12/15)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure | NOT REACHED this time | aramco.com/en/news-media/news: one request, no response (curl 000, not an HTTP refusal; it answered 02:40Z 12/14 with nothing on Ghawar) |
| Report of force majeure or volume loss tied to Ghawar | SEARCH-NOT-FOUND | one standard search: March 2026 background only |
| OPEC and EIA on Saudi November | see research/2026-12-14_pre-open/NOTE.md §4 | OPEC (relayed): Saudi production 9.30, supply to market 9.53; EIA 8.5 |

## Read for the oil line

No change. Seventeen nights of heat and still no barrels: no operator volume and no gas force majeure found. November output figures contain at most three of these nights. BG-02 NOT MET; WQ-192 stands. No gate, level or consequence changed.

## Forward view (unscored; nothing registered)

| Question | Expect | Odds | Why |
|---|---|---|---|
| Night 18 (UTC 12/15), GHW | ELEVATED | ~75%; readable non-elevated ~13%; not readable ~12% | 17 nights never under the line on the maximum, but a cloudier forecast (about 40–50% low cloud at 20–22Z) |
| Episode over at the night-19 count (Thu 12/17 07:00 ET) | Not over | Over ~4% | needs two readable non-elevated nights in a row |
