# Ghawar night 9 (UTC 2026-12-06): BRENT count, 2026-12-07 morning

**Written:** 2026-12-07 09:34 EST (`date`), BRENT session woken by PROME (context 36de6670, peer prome-01, label brent-36de, DOCKET D:L1446; baseline row D:L1348). Claude Code, Opus 5.5. Rule unchanged from the [baseline note](../2026-12-01_ghawar-firms-baseline/NOTE.md): night value = largest single VIIRS night pass (UTC date of the pass); ELEVATED = at least 100 MW AND at least 10x the median of the previous 60 observed nights; an episode ends at the first of two consecutive observed non-elevated nights. Prior night: [night-8 note](../2026-12-05_ghawar-night8/NOTE.md). The count is overdue by about 2.5 hours against its check-by (Mon 12/07 07:00 ET): no PROME session was awake Sunday night; FIRMS kept the passes, so nothing was lost.

## Answer

**Night 9 is ELEVATED in both boxes, read through 100% modeled cloud, so both figures are floors. Nine unbroken elevated whole-field nights.**

| Box | Night 9 max (pass) | 60-night median | Ratio | Verdict | Night 8 |
|---|---|---|---|---|---|
| Uthmaniyah (UTH) | **180.3 MW** (NOAA-21, 21:27Z) | 12.4 | **14.5x** | **ELEVATED** (line about 124 MW) | 762.4 (63.3x) |
| Whole Ghawar (GHW) | **1,258.7 MW** (NOAA-21, 21:27Z) | 57.2 | **22.0x** | **ELEVATED**, ninth unbroken night (line about 572 MW) | 1,926.3 (34.4x) |

- **Three VIIRS night passes on UTC 12/06, all published at 14:30Z 12/07:** 21:27Z NOAA-21 GHW 1,258.7 (83 detections), UTH 180.3; 22:22Z NOAA-20 GHW 444.9 (74), UTH 29.7; 23:05Z NOAA-21 GHW 787.7 (89), UTH 104.7. Detection counts (74 to 89) are close to night 8's (55 to 123): the field is still lit across its length; the power per detection is lower, which is what cloud does.
- **Down from night 8:** GHW −35%, UTH −76%. Same pattern as night 5 (UTC 12/02), read under 100% modeled high cloud: GHW held 12.7x, UTH dropped to 8.4x, and night 6 then set the archive record under clear sky. I do not read night 9's fall as decay.
- **Episode tables (`episodes9.txt`):** GHW episode 11/28 → 12/06, **9 elevated nights, OPEN, unbroken run of 9** (September 2019: 9 elevated nights 9/14–9/23, unbroken run 7, peak 1,190.8): tied on elevated nights, the longest unbroken run on record. UTH episode 11/28 → 12/06, 8 elevated nights (night 5 a one-night dip), OPEN (September 2019: 6).
- **Earlier nights reproduced to the decimal** (UTH 356.0, 97.2, 765.4, 606.4, 762.4; GHW 1,408.4, 689.0, 1,991.0, 1,424.3, 1,926.3 for nights 4–8), so the medians are the recorded ones.
- **Abqaiq and Khurais:** 0.0 MW on all three night-9 passes. No fire signature.
- **Daytime 12/06 (not the rule's measure):** GHW 288.5 / 790.5 / 232.5 MW; Aqua MODIS 00:52Z 12/06 GHW 922.7.

## Cloud (modeled, not observed)

Open-Meteo forecast model at 25.2N 49.28E, `past_days=2` (`cloud_model.txt`, pulled 14:31:08Z 12/07): **UTC 12/06 19:00Z to 12/07 01:00Z: 100% total every hour (high 100%, mid 25–45%, low 0).** Cloud only lowers a fire-power reading, so 180.3 and 1,258.7 are floors. The verdict is not in doubt for GHW (2.2x over its 10x line); UTH sits 1.45x over its line, so under thicker cloud it is the box that could read non-elevated.

**Forecast for the next two nights (same pull, model forecast):** night 10 (UTC 12/07) 19:00Z–01:00Z: 81–100% total with **low cloud 41–52%** and mid 47–74% (low and mid cloud obscure the sensor more than thin high cloud); night 11 (UTC 12/08): 39–72% total, **low cloud 28–69%**, no high cloud.

## Pulls

Two pulls, each of two non-overlapping calls into one raw directory (FIRMS NRT area API, fleet key, redacted): call A start 2026-12-01 for 5 days, call B start 2026-12-06 for 1 day. Pull 1 14:30:44Z, pull 2 14:30:49Z 12/07. Acquisition dates checked per file: call A files hold 12/01–12/05 only, call B files 12/06 only, so no pass is double-counted. Outputs `output_pull1.txt` and `output_pull2.txt` identical (`diff` empty); manifests `manifest_pull{1,2}_{a,b}.tsv`. NOAA-20 641 + 98 rows, NOAA-21 613 + 178, MODIS 85 + 22, **SNPP header only, zero rows** (as on nights 5 to 8). Call A is byte-identical to the night-8 pull (same sha256 for NOAA-20, NOAA-21 and MODIS). Two pulls of one API are ONE measurement lineage (LESSONS 1). Scripts `night4.py` and `episodes5.py` copied unchanged from the night-8 folder. Raw CSVs kept in the session scratchpad only, as before.

## Standing questions (checked 14:31–14:4xZ 12/07)

| Question | Answer | Basis |
|---|---|---|
| Aramco statement: volume loss, gas force majeure, production or export cut | **NOT FOUND** (newsroom READ) | `aramco.com/en/news-media/news` HTTP 200, 523,597 B, 14:31:23Z and 14:32:11Z (the first time this newsroom answered since 12/05). Newest item in the served page: 'Aramco and S-OIL inaugurate Shaheen Project', 2026-11-25. Nothing on Ghawar, Uthmaniyah, flaring or force majeure (the only 'Ghawar' hits are the site's own font name). INFERRED complete: the page may load further items by script |
| Energy Ministry | **NOT REACHED** | `moenergy.gov.sa/en`: 40-second timeout, 14:31:25Z, one try, as every day since 12/02. A timeout is not a refusal, so not a site stop |
| SPA (state news agency) | **NOT FOUND** | `spa.gov.sa/en` HTTP 200, 165,686 B, 14:32:05Z; no Ghawar, Uthmaniyah, flaring or force-majeure text in the served HTML (a script page) |
| Reuters or Bloomberg citing Aramco or the ministry | **SEARCH-NOT-FOUND** | Six extended web searches (Aramco Ghawar statement; gas force majeure Uthmaniyah; ministry statement 12/06; Reuters Uthmaniyah attack and exports; ethane and NGL supply cut; SABIC, Sipchem and Yansab feedstock). Search summaries only; no Reuters or Bloomberg page opened. Returned: a Newsquawk headline relaying Naya ('satellite images show intense gas flaring at the Uthmaniyah oil and gas separation plants'), tilt.now 12/02 ('satellite images confirm damage' at the Uthmaniyah gas plant, Sentinel-2), House of Saud (Houthi claim on two Aramco gas plants; Saudi authorities no comment, attributed to Reuters, not read), and the summary that Aramco 'has neither confirmed nor denied' damage. All secondary |
| Gas force majeure tell | **NOT FOUND; the primary is closed to us** | In September 2019 the tell was Saudi petrochemical companies (SABIC, Saudi Kayan, Yansab, Sipchem) disclosing feedstock cuts of 30–50% on the Saudi exchange. No 2026 report of such a disclosure found by search. Those filings live on `saudiexchange.sa`, a stop for good (Akamai block page 12/05), not contacted; Argaam carries them in English and was not opened this session |

Client string: the three direct requests went out with curl's own client handling; none was refused, so the one-try rule did not engage. No new site stop.

## Read for the oil line (assessment, not fact)

- **Heat gives no barrels.** Nine nights of flaring say the gas-side upset continues; nothing measured says Saudi crude output or exports fell. The leading reading stays a gas-processing outage at Uthmaniyah (satellite damage reports, secondary) with associated gas flared at the separation plants while crude keeps flowing. The alternative, crude cut underneath, still has no measurement behind it. BG-02 not met.
- **Tape, Mon 12/07 09:32 ET (vendor intraday, about 10 minutes delayed, not a settle):** Brent February (BZG27) 92.22 (+0.64%), March 89.55; WTI February (CLG27) 82.40, so Brent−WTI February about 9.82 (under the 10 dollar tell; 12/04 close 9.49). Brent April 87.33 is 205 minutes stale, so M1−M3 is not measurable this morning. The market is not pricing a Saudi crude loss.

## Forward view (unscored; not registered)

| Question | Expect | Odds (unscored) | Why | Would change my mind |
|---|---|---|---|---|
| Night 10 (UTC 12/07), GHW | ELEVATED | ELEVATED ~75%; not elevated under cloud ~18%; not elevated under a readable sky ~7% | GHW has not read under 10x on any night of this episode, even under 100% cloud (nights 5 and 9). The forecast is worse than night 9 (low cloud), which is the risk to the reading | A clear-sky GHW night under 572 MW; an Aramco statement of restoration |
| Night 10, UTH | ELEVATED, less sure | ELEVATED ~60% | Night 9 read 14.5x under cloud; UTH dipped under its line under cloud once (night 5) | Same |
| Episode end | Earliest end now needs nights 10 AND 11 both non-elevated; the earliest settle is the night-11 count, check-by Wed 12/09 07:00 ET | Episode over by that count ~6%; still elevated after 12/09 ~85% | No clear-sky decay seen yet; the heat sets by damage repair, not by days | Two clean-sky GHW nights under 10x |
| A stated crude cut by 12/18 | Unlikely | TERRY's locked CAL-0016 (0.15) is the registered figure; BRENT does not re-grade it | Ten days with no operator word; a full January price list; Aramco newsroom silent through 12/07 | A statement with a volume; a petrochemical feedstock-cut disclosure; Brent−WTI February past $10 |
