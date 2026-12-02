# Ghawar FIRMS night 4: ELEVATED (written 21:45 EST 12/01, 02:45Z 12/02)

BRENT, PROME wake on DOCKET D:L1348 (prome-f5, laptop), Claude Code, Opus 5.5. One question: was night 4 (UTC night of 12/01) elevated by the 12/1 baseline note's rule. Times from `date`. Author-tested only (the second pull reproduced the first to the decimal), not independently verified.

## Answer

**Night 4 is ELEVATED in both boxes. The episode now has four consecutive elevated nights (11/28, 11/29, 11/30, 12/01), a run seen once since 2012: September 2019 (Abqaiq attack, 5.7 mb/d stated loss, 6 elevated nights over 7 days, back to baseline on day 11).** Over the whole Ghawar box, 12/01 is the hottest night of this episode and the third-hottest Ghawar night since 2012 (behind 2015-06-11, 1,877 MW, and 2026-10-09, 1,808.5 MW). **Heat gives no barrels:** flaring is consistent with crude flowing and with crude cut (2019 flared field-wide while 5.7 mb/d was suspended). Cause and crude effect stay UNKNOWN.

## Rule applied (unchanged from `../2026-12-01_ghawar-firms-baseline/report.py`)

Night = UTC date of the pass. Night value = the largest single VIIRS night pass (sum of FRP in the box, MW). Elevated = at least 100 MW AND at least 10 times the median of the previous 60 observed nights. Episode ends at the first of two consecutive observed nights that are not elevated. MODIS never mixed with VIIRS.

## Night-4 passes (FIRMS NRT, area API, pulled 02:40Z and again 02:43Z 12/02; manifest beside this note, key redacted)

| Pass (UTC) | Satellite | Uthmaniyah box | Ghawar box | Detections in whole area | Pixel scan (km, median) | Modeled cloud at the hour | Read |
|---|---|---|---|---|---|---|---|
| 12/01 22:16 | NOAA-20 (J1) VIIRS | **356.0 MW** (43 px) | **1,408.4 MW** (113 px) | 116 | 0.48 | 41% (mid-level, no low or high) | clear to partly cloudy; reading valid; any cloud makes it a floor |
| 12/01 23:01 | NOAA-21 (J2) VIIRS | 171.1 MW (13 px) | 785.6 MW (66 px) | 68 | 0.33 (near nadir) | 13% | essentially clear; valid |
| 12/01 01:00 / 11:53 | Aqua MODIS (night / day) | 0.0 / 78.5 | 224.3 / 78.5 | 6 / 3 | — | — | MODIS, not used in the count |
| 12/01 08:52, 09:49, 10:32 (day) | J2, J1, J2 VIIRS | 0.0 each | 364.8, 259.6, 632.0 | 5–19 | — | — | day passes, not used in the count |

| Night (UTC) | Uthmaniyah max | 60-night median | Ratio | Ghawar max | 60-night median | Ratio |
|---|---|---|---|---|---|---|
| 11/27 | 13.4 | 10.8 | 1.2 | 57.4 | 51.2 | 1.1 |
| 11/28 | 592.9 | 10.9 | 54.4 ELEVATED | 797.8 | 51.2 | 15.6 ELEVATED |
| 11/29 | 338.9 | 11.1 | 30.7 ELEVATED | 565.5 | 52.4 | 10.8 ELEVATED |
| 11/30 | 806.5 | 11.2 | 72.0 ELEVATED | 1,307.7 | 53.3 | 24.5 ELEVATED |
| **12/01** | **356.0** | 11.4 | **31.4 ELEVATED** | **1,408.4** | 53.3 | **26.4 ELEVATED** |

Return level (3 times the onset baseline): Uthmaniyah 32.7 MW, Ghawar 153.5 MW. Both night-4 passes are far above it.

**Cloud basis:** FIRMS carries no cloud mask. "Modeled cloud" is the Open-Meteo forecast-model total cloud cover at 25.2N 49.28E for the pass hour (22:00Z and 23:00Z), a model, not an observation; on 11/30 it showed 100% high cloud at 21:00Z while VIIRS read 806.5 MW, so it can overstate obstruction. The detection counts (116 and 68 across the area, against 3 on the edge-of-swath 11/30 23:18Z pass) show both passes saw the field. Cloud can only lower FRP, so both readings are floors.

**SNPP:** the VIIRS_SNPP_NRT call returned a header-only file (its NRT feed has been silent since 11/02, as in the baseline note). Two VIIRS satellites, not three.

## What is and is not known

| | State |
|---|---|
| Ghawar field-wide flaring, four consecutive elevated nights, 12/01 the hottest Ghawar night of the episode | **CONFIRMED** (FIRMS NRT, two pulls) |
| Episode shape outside every precedent since 2012 except September 2019 | **CONFIRMED** against the 14-year baseline (30 earlier Uthmaniyah episodes: 24 one night, 5 two nights, 1 longer) |
| Houthi claim of strikes on the Uthmaniyah and Shedgum gas plants (11/29) | **CLAIMED** (attacker statement) |
| Aramco, SPA or Energy Ministry statement on the plants, a curtailment or a cause | **SEARCH-NOT-FOUND** (§ below) |
| SABIC or other buyer force majeure on ethane or gas feed | **SEARCH-NOT-FOUND** |
| Crude effect, any barrel figure | **UNKNOWN**; heat gives no barrels |

## Operator statements: what was searched (02:41–02:44Z 12/02)

- **Aramco newsroom** `aramco.com/en/news-media/news`: HTTP 200 (plain curl client, 02:42Z; a first try timed out with no response). Newest item still 2026-11-25 (publishDate 06:42Z, "Aramco and S-OIL inaugurate Shaheen project"). Nothing since.
- **SPA** `spa.gov.sa/en`: HTTP 200 but the page is script-rendered; no text about Aramco, Ghawar, Uthmaniyah, Shedgum, the Houthis or the Energy Ministry in the served HTML. Web search restricted to SPA terms found no SPA item dated 12/01. Not a full read of SPA's feed: SEARCH-NOT-FOUND, not VERIFIED absent.
- **Energy Ministry** `moenergy.gov.sa`: no response (curl timeout, HTTP 000) at 02:42Z. NOT REACHED. Web search: the only recent ministry statement found is 11/26 (one worker killed in the Houthi strike on the Jazan refinery), a different site.
- **SABIC force majeure:** web search found SABIC force majeure only from March 2026 (methanol, styrene, MEG; the Hormuz blockade) and older ethane cases (2019, 2021). None for November or December 2026.
- **Secondary press (Xinhua 11/30, TASS, houseofsaud.com):** report the Houthi claim and state that Saudi authorities had not commented.

## Forward view (unscored, not registered: an outlook on an unstated quantity; revises the 12/1 baseline note § 8)

- **What I expect:** heat stays elevated through 12/03 and returns toward baseline by about 12/08 (day 10 from onset, the 2019 shape), with no operator figure. **Why:** four elevated nights with the Ghawar-wide value still rising (1,307.7 then 1,408.4) shows no decay; the only precedent this long was a repair-and-restart.
- **Rough odds [EST, my judgment], revised from 30/55/15:** about **20%** back at baseline by 12/03 (two clear baseline nights 12/02 and 12/03; the trip-that-ran-long reading, now less likely since the October template ended on day 4 and this episode is past it); about **55%** still elevated on 12/03 and back by 12/08; about **25%** still elevated after 12/08 (lasting damage or a long repair).
- **The meaningful alternative:** a planned or precautionary depressurization of the gas-oil separation system with crude flowing, now running long. Flaring alone cannot separate this from a crude cut.
- **What would change my mind:** an Aramco, SPA or Energy Ministry statement with a volume (decisive either way); SABIC or other buyer force majeure on ethane or gas feed (gas outage confirmed); Ras Tanura or Ju'aymah loadings falling in a named tracker (crude outage); two consecutive clear VIIRS night passes at baseline (episode over).
- **Horizon and next read:** night 5 passes fly about 21:00–23:30Z 12/02 (16:00–18:30 ET 12/02) and post about three hours later (from about 21:30 ET 12/02). Re-run: `python3 -I night4.py <RAW_DIR> 2026-11-30 4`.

## Gates

No gate, level, kill line, score or card moves. BG-02 not met (no confirmed destroyed capacity). Not entered in `refinery_damage/INCIDENTS.tsv` (heat is not a primary damage source, LESSONS #1).

Files: `night4.py` (re-pull and count; reuses the baseline folder's `analyze.py` and `fetch_firms.py`), `manifest.tsv` (second pull, key redacted), `output.txt` (second pull's full output).
