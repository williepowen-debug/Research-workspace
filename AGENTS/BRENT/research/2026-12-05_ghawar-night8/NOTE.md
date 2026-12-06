# Ghawar night 8 (UTC 2026-12-05): BRENT count, 2026-12-05 21:3x EST

**Written:** 2026-12-05 21:38 EST (`date`), BRENT session woken by PROME (session 6b63fab7, peer prome-ba, DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): the night value is the largest single VIIRS night pass (by the UTC date of the pass); ELEVATED = at least 100 MW AND at least 10× the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-7 note](../2026-12-05_ghawar-night7/NOTE.md).

## Answer

**Night 8 is ELEVATED in both boxes. Eight unbroken elevated whole-field nights: the longest unbroken run in the 2012–2026 archive (September 2019 ran 7 unbroken). The heat rose again: whole Ghawar 1,926.3 MW is the second-hottest night in the archive, behind only night 6.**

| Box | Night 8 max (pass) | 60-night median | Ratio | Verdict | Night 7 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **762.4 MW** (NOAA-21, 23:24Z) | 12.1 | **63.3×** | **ELEVATED** | 606.4 (51.6×), elevated |
| Whole Ghawar (GHW) | **1,926.3 MW** (NOAA-21, 21:44Z) | 56.0 | **34.4×** | **ELEVATED**, eighth unbroken night | 1,424.3 (25.4×), elevated |

- **Three VIIRS night passes on UTC 12/05, all high:** 21:44Z NOAA-21 GHW 1,926.3 (121 detections), UTH 730.8; 22:41Z NOAA-20 GHW 738.8 (99), UTH 279.1; 23:24Z NOAA-21 GHW 1,569.5 (55), UTH 762.4. The two boxes take their maximum from different passes; the rule is per box. The low 22:41Z NOAA-20 reading sits between two high NOAA-21 readings, so it reads as a viewing-geometry or sampling difference, not a fall in flaring.
- **Up from night 7:** GHW +35%, UTH +26%. Night 7 was read under about 28% modeled cloud (its note said part of its 28% drop might be cloud); night 8 supports that.
- **Archive rank (`passes.tsv.gz`, 5,310 pre-episode nights since 2012-01-20, plus the episode):** GHW 1,926.3 is second of all nights (night 6 1,991.0 first; the pre-episode high is 1,877.4 on 2015-06-11). UTH 762.4 is fifth (1,582.7 on 2015-06-11; 1,079.2 on 2023-03-22; 806.5 night 3; 765.4 night 6).
- **Episode tables (`episodes8.txt`):** GHW episode 11/28 → 12/05, **8 elevated nights, OPEN, unbroken run of 8** (September 2019: 9 elevated nights 9/14–9/23 with an unbroken run of 7, peak 1,190.8). UTH episode 11/28 → 12/05, 7 elevated nights (night 5 a one-night dip), OPEN, above September 2019's 6.
- **Earlier nights reproduced to the decimal** (UTH 356.0, 97.2, 765.4, 606.4; GHW 1,408.4, 689.0, 1,991.0, 1,424.3 for nights 4–7), so the medians are the recorded ones.
- **Abqaiq and Khurais boxes:** ABQ 0.0–1.9 MW, KHU 0.0–0.4 on the night-8 passes. No fire signature at either.
- **MODIS (Aqua):** no row after 12/05 12:46Z in either pull; the night-8 Aqua pass (about 00:00Z 12/06, which would be dated night 9 anyway) was not yet published at 02:35Z. MODIS is not the rule's sensor.

## Cloud (modeled, not observed) and whether the figures are floors

Open-Meteo forecast model at 25.2N 49.28E (`cloud_model.txt`, pulled 02:35:16Z 12/06): 12/05 21:00Z 16% total (all mid), **22:00Z 12% (mid)**, 23:00Z 12% (mid), 12/06 00:00Z 15%. No low cloud. The night-8 passes sat under about 12–16% modeled mid cloud. **Cloud can only lower a fire-power reading, so 762.4 and 1,926.3 are floors; with light cloud they are close to the true reading. The verdict is not in doubt** (7.6× and 19× over the 100 MW line; 6.3× and 3.4× over the 10× line). FIRMS carries no cloud mask; the model has overstated obstruction before (11/30).

**Night 9 sky (forecast, same pull): 12/06 19:00Z 35%, 20:00Z 54%, 21:00Z 49%, 22:00Z 85%, 23:00Z to 12/07 01:00Z 100% (high cloud 100%, mid 52–58%).** Night 9 is likely to be read through heavy cloud. A non-elevated night-9 reading under that sky would be NOT ELEVATED UNDER CLOUD: no reading, not an end. For scale: night 5 (UTC 12/02) sat under 100% modeled high cloud and still read GHW 689.0 (12.7×, elevated) while UTH read 97.2 (8.4×, not elevated).

## Pulls

Two pulls of the FIRMS NRT area API, 02:34:54Z and 02:34:56Z 12/06, start 2026-12-01, 5 days (covers UTC 12/01 to 12/05); manifests `manifest_pull1.tsv` and `manifest.tsv` (key redacted), outputs `output_pull1.txt` and `output.txt`, identical line for line (`diff` empty). NOAA-20 641 rows, NOAA-21 613, MODIS 85 (unchanged since the night-7 pull), **SNPP header only, zero rows** (as on nights 5 to 7). Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-7 folder. Raw CSVs kept in the session scratchpad only (not committed, as before).

**Night-9 method (carried):** a start-12/01, 5-day call ends at UTC 12/05. Night 9 (UTC 12/06) needs a second call (start 12/06, 1 day, or start 12/05, 2 days) written into the SAME raw directory as a start-12/01 call, so the merged set still holds night 4 for the medians. `analyze.load` reads every CSV in the directory; check that overlapping days do not double-count a pass (pass grouping is by time, so a duplicate row would sum fire power: use non-overlapping windows, start 12/01 5 days plus start 12/06 1 day).

## Standing questions (checked 02:35–02:37Z 12/06)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement of a volume loss, gas force majeure, or production or export cut | **NOT FOUND; newsroom NOT REACHED** | `aramco.com/en/news-media/news`: no response (curl exit 92, HTTP/2 stream error, 02:35:43Z), one try, as on 12/05 morning (connection reset twice). Not a refusal or block page, so not a site stop; not retried |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 02:36Z, one try, as on 12/02 to 12/05 |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 162,038 B; no Ghawar, Uthmaniyah, flaring or force-majeure text in the served HTML (a script page) |
| Reuters or Bloomberg citing Aramco or the ministry | **SEARCH-NOT-FOUND** | Three extended web searches, 02:3xZ: no Reuters or Bloomberg report of an Aramco or ministry statement on Ghawar in December. Results were commentary (Substack, Unz) and Yemeni outlets (Al-Khabar Al-Yemeni 12/3 and 12/4, Daily Yemen 12/4). The only Reuters output-cut item returned is OLD (Reuters exclusive, 2026-03-09, cuts at two unnamed fields in the Hormuz crisis), not this episode. Search summaries only; no Reuters or Bloomberg page opened |
| Secondary check | **No mention** | Wikipedia "Saudi Arabia in the 2026 Iran war", wikitext via the API, HTTP 200, 02:36:31Z: no Ghawar, Uthmaniyah or force-majeure text |

Client string: tonight's three direct requests went out with curl's own client handling (no browser-style name); none was refused, so the one-try rule did not engage. No new site stop.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels.** Eight nights of near-record flaring say a gas-side upset is continuing at full strength; nothing measured says Saudi crude output or exports fell. A plausible reading: associated gas from crude still being produced is being flared because a processing plant cannot take it, which is consistent with crude still flowing. The meaningful alternative: emergency depressurisation of damaged plant with crude cut underneath, which the heat alone cannot distinguish. Aramco's full January price list (12/05, cuts of $1 to Asia and Europe, relayed by Reuters and Bloomberg) is weak evidence for the first reading.
- **BG-02 not met.** No named major with a confirmed capacity loss, no measured fall in Gulf exports.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 9 (UTC 12/06) | ELEVATED in GHW | ELEVATED ~80%; NOT ELEVATED UNDER CLOUD ~13%; NOT ELEVATED under a readable sky ~7% | Night 8 rose to 34×; a fall below 10× (560 MW) in one night has not happened in this episode even under full cloud (night 5 GHW 689.0). The forecast sky is the main risk to a reading, not to the fire | A daytime 12/06 pass far below 12/05's 1,294.0 MW; an Aramco statement of restoration |
| Episode end | Earliest end now needs nights 9 AND 10 (UTC 12/06, 12/07) both non-elevated, so the earliest settle is the night-10 count, check-by Tue 12/08 07:00 ET | Episode over by that count ~7% (was ~20% for "baseline by 12/08" on 12/05); still elevated after 12/08 ~90% | No decay: the eighth night is the second-highest on record | Two clean-sky nights under 10× |
| A stated crude cut by 12/18 | Unlikely on present evidence | TERRY's locked CAL-0016 (0.15) is the registered figure; BRENT does not re-grade it | No operator word in eight days; a full price list | An Aramco or ministry statement with a volume; a gas or ethane force majeure; Brent−WTI February past $10; M1−M3 past the +4.61 episode base |

Horizon: nights 9 and 10 (to 12/08); the CAL-0016 window ends 12/18. These odds are a view, not a registered prediction.

## TERRY's NOT-FIRED card (IDEA-USO-GHAWAR-DEC05): which case holds

**Case ELEVATED holds** (night 7 and night 8 both ELEVATED on BRENT's count). The tape half: Brent February BZG27 last **$91.63** (vendor last for Fri 12/04, `fetch.py` 21:36 EST 12/05, flagged stale, not a settlement; no session since), under the card's $95.33. Grading the card and its entry conditions is TERRY's and Will's; BRENT grades nothing on it.
