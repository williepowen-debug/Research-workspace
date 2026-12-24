# AEOLUS · WATER — live dossier

> **Last real data refresh: 2026-12-24**  ·  **Dossier written: 2026-12-24**
> *Two-clock header (PAT-044): `scripts/ledger_staleness.py` reads the first line. The data date, not the edit date: a hygiene edit must NOT bump it.*

**As-of 2026-12-24, 10:38-10:46 ET.** Primary sources unless marked SECONDARY. **Observation only: nothing here scores a channel, fires a trigger or resolves a prediction; AEOLUS adjudicates (STATUS.md).** Superseded 12/10 dossier, verbatim: `archive/WATER_DOSSIER_ARCHIVE_2026-12-24_full-pre-refresh.md` (cksum 3153110333 14671). Older passes: `archive/WATER_DOSSIER_ARCHIVE_2026-12-10_full-pre-rewrite.md`.

## 0. THE STATE IN SIX LINES

| Line | State | Basis |
|---|---|---|
| **Panama (C5)** | **Gatún has turned down:** 86.22 ft [12/22], from 86.62 [12/11-12], falling 0.041 ft a day since 12/13. Still 4.66 ft above the same date in 2023. DRAFT cut 50.0 → 49.0 ft takes effect 12/27 (A-44). SLOTS 34 a day; no advisory cutting them | ACP CSV; ACP advisory archive |
| **Rhine (C5)** | Crested 12/14-16 and has fallen since: Kaub 148.98 cm, Duisburg-Ruhrort 326.68 cm [12/23 means], 109 and 147 cm above the 40/180 lines. WSV forecasts a low near 134 cm at Kaub on 12/25, then a rise. No 40/180 window in the gap | PEGELONLINE |
| **Mississippi (C5)** | **All four gauges have turned from rising to falling.** Memphis peaked at 15.97 ft [12/15 mean], 11.46 [12/23]. St. Louis 2.40 ft [12/23], from 10.75 [12/11]. Memphis forecast: near 8.6-9.5 ft to 1/3, then -2.1 by 1/21 | NWPS, USGS; levels only, no grade |
| **Colorado (C6)** | **Mead 1,042.10 ft [12/23], up 0.21 ft in three days because Hoover released less, not because more water arrived.** Powell 3,541.92 [12/22], flat | USBR, USGS |
| **Snowpack (C6)** | **Upper Colorado 83.0% of median [12/23], down from 94.4% [12/10], same 107 stations.** Snow is still accumulating, but slower than normal | NRCS SNOTEL, computed |
| **Paraná / drought** | Rosario 4.95 m [12/24], 0.05 m under Argentina's 5.00 m alert: high water. US drought D1-D4 32.44% [12/22], little changed | INA; USDM |

## 1. COLORADO SYSTEM (C6)

| Item | Value | As-of | Line / margin or change | Source |
|---|---|---|---|---|
| Mead elevation | 1,042.10 ft | 12/23 | +7.10 ft vs 1,035 (binding line); 1,041.58 on 12/10, 1,041.89 on 12/20. Lowest 12/23 of 2018-2026 (2022: 1,044.13) | USBR 921/49 |
| Powell elevation | 3,541.92 ft | 12/22 | +31.92 ft vs 3,510 (ROD line); between 3,541.82 and 3,541.95 since 12/10. REALISED only | USBR 919/49 |
| Hoover total release | 4,642 cfs | 12/23 | 12/21-23 mean 4,647, against 6,945 for 12/10-20 (-33%) | USBR 921/42 |
| Lees Ferry flow | 6,800 cfs | 12/23 | flat, 6,800-6,870 since 12/08; many days are USGS estimates | USGS 09380000 |
| Powell inflow | 5,877 cfs | 12/22 | 12/10-22 mean 7,299 (12/01-09 mean 8,197) | USBR 919/29 |
| Powell storage | 6,570,649 af | 12/22 | first row since 11/04 | USBR 919/17 |
| **Upper Colorado snowpack** | **83.0% of median** | 12/23 | 107 stations reporting every day: 94.4 [12/10], 87.5 [12/19], 83.0 [12/23]. `SERIES.tsv` holds the all-reporting version, 95.3 → 82.7 (110-114 stations) | NRCS SNOTEL |

**Why Mead rose:** Mead storage gained 14,596 af from 12/20 to 12/23. The Hoover cut alone (about 2,300 cfs for three days) is about 13,700 af. Lees Ferry did not change. The reason for the cut was not found; holiday-period dips also appear in some other Decembers. When releases return to normal, this source of the rise ends. Do not extrapolate it.
**Snowpack basis:** computed from NRCS station data over HUC 14, sum of snow water / sum of 1991-2020 daily medians at the same stations. NRCS's own regional series gives a higher ratio, 87.1% [12/23] (4.74 in against a 5.45 in median), because its two averages use different station sets. Both show the same decline. The allocation instrument is April 1; a December value is early. Last year on 12/23 the NRCS series stood at 3.47 in.
**24-Month Study (December, KB-AEO-421/422):** Mead at or below 1,035 from April 2027, minimum 1,017.06 in July 2027 (Most Probable, 6 maf). Next study about 1/15: check `24Month_01_6.pdf` first. Projected tables never grade a REALISED line.
**Policy clock:** see KB-AEO-432 (AEOLUS, 12/24). Not re-read here.

## 2. RIVER NAVIGATION (C5)

### 2a. Rhine

| Daily mean | 12/09 | 12/14 | 12/15 | 12/16 | 12/19 | 12/20 | 12/21 | 12/22 | 12/23 |
|---|---|---|---|---|---|---|---|---|---|
| Kaub stage (cm) | 76.29 | **228.89** | 208.94 | 198.00 | 167.20 | 159.16 | 149.66 | 149.64 | **148.98** |
| Duisburg-Ruhrort stage (cm) | 235.34 | 373.28 | **428.77** | 421.09 | 372.63 | 356.79 | 345.32 | 337.46 | **326.68** |
| Kaub discharge (m³/s) | 770 | **1,668** | 1,538 | 1,466 | 1,274 | 1,224 | 1,167 | 1,169 | 1,163 |
| Duisburg-Ruhrort discharge | 1,054 | 1,855 | **2,222** | 2,169 | 1,848 | 1,748 | 1,676 | 1,629 | 1,564 |

*Europe/Berlin days, n=96, unrounded in `SERIES.tsv`; Emmerich, Maxau, Worms and Mainz discharge are there too.*
**Slope:** Kaub fell about 11.5 cm a day from 12/14 to 12/21, then held flat for two days, and is 143.48 on a partial 12/24 (n=67). Duisburg is still falling about 10 cm a day.
**Lines:** 12/06-12/23 has 0 three-day windows at or below 40/180, and 0 at the 25/153 record-low marker. The low in the gap was 76.29 / 235.34 on 12/09.
**Driver:** the rise came from rain and thaw in the Black Forest, Alps and low ranges (wetter.net 12/12, SECONDARY). No source found states a cause for the fall. HYPOTHESIS: ordinary recession after that pulse; upstream Maxau discharge had already peaked on 12/12.
**WSV forecast** (issued 12/24 07:00 CET, instantaneous points): Kaub 144 → 134 (12/25 07:00) → 153 (12/26 07:00); Duisburg 323 → 345 → 379. Beyond the forecast horizon, WSV's "estimate" to 12/28 07:00 is Kaub 197, Duisburg 385.
**Contargo (page dated 12/24):** Kaub 145 cm carries tier label (1) because it is under the page's 150 cm minimum level, but the printed euro schedule starts at 80 cm, so **no euro surcharge row applies**. Ruhrort 323: none. Keyed to the gauge, so not independent evidence.

### 2b. Mississippi / Ohio — LEVELS ONLY, NO GRADE (standing rule 9/18)

| Gauge | Latest | Peak → 12/23 (UTC-day means) | NWPS forecast (issued 15:14Z 12/24) | `lowThreshold` |
|---|---|---|---|---|
| **Memphis MEMT1** | 10.95 ft [14Z 12/24] | 15.973 [12/15] → 11.456 | 8.6 [12/29], 9.5 [1/2], 4.2 [1/8], 0.7 [1/13], **-2.1 [1/21]** | -8 |
| **Cairo CIRI2 (Ohio)** | 24.84 ft [14Z 12/24] | 31.672 [12/13] → 25.606 | 24.0 [12/26], 25.0 [1/1], 12.3 [1/21] | 10.3 |
| **Vicksburg VCKM6** | 23.26 ft [15Z 12/24] | 25.919 [12/19] → 23.667 | 19.8 [12/31], 20.7 [1/6], 13.6 [1/21] | 0.8 |
| **St. Louis 07010000** | 2.97 ft [08:00 12/24] | 08:00 readings: 10.75 [12/11] → 2.40 [12/23] | not pulled | none; no adjective |

The Memphis forecast has moved up: the 12/17 run had 1.4 ft on 12/31, today's has 9.0. The forecast counts only about 48 hours of future rain, so its far end is a no-new-rain path. Cairo has no usable daily mean for 12/19-21 (10, 0 and 6 hourly readings).
**Freight:** St. Louis grain barge 507.8% of tariff = $20.26/t [week 12/22], from 509.7. Same week: 497.5 (2025), 393.5 (2024), 322.2 (2023), 842.9 (2022). Cairo-Memphis 428.75% = $13.46/t. No band registered.

### 2c. Panama — three separate quantities

| Quantity | State | Source |
|---|---|---|
| **DRAFT** (Neopanamax) | 50.0 ft until 12/26; **49.0 ft from 12/27** | A-44-2026 (12/02) |
| **SLOTS** | 34 a day. ACP's administrator said on 12/01 it could fall to 32 in January or February. **No advisory sets 32** | Latin Times 12/14 (SECONDARY); no ACP document |
| **TRANSITS** | 33.19 a day, October. **November not published** | A-41-2026 |

**Gatún, 12/10 → 12/22:** 2026 86.61 → 86.22 (-0.39 ft); 2023 81.54 → 81.56 (+0.02 ft). The lake is higher than in 2023 but falling, when 2023 was flat. The 12-day fall is the 5th steepest of 62 years (1965-2026), and the 12/22 level is the 9th lowest. Normal band 82-87 ft.
**Pace check:** press reports carry a projection of about 84.4 ft by early February (SECONDARY). From 86.22 that needs about 0.04 ft a day, the pace since 12/13. Arithmetic, not a forecast.
**ACP statement (12/02, primary web page):** by observed precipitation, "November 2026 was the driest month in the Panama Canal's hydrological record."
**Advisories:** A-44 is the newest in the complete archive page [12/24]; web search found no A-45. Lake-to-draft mapping: `PANAMA_SERIES.md`, KB-AEO-312.

### 2d. Other watched rivers

| River | State | As-of | Direction and limits |
|---|---|---|---|
| **Danube** (OVF) | Budapest 203 cm, Baja 211, Mohács 222; all 44 stations above their record lows, smallest margin Oberndorf +35 cm | 12/24 | **Up:** the smallest margin was +9 cm at Apatin on 12/10 and Apatin is now +184. Last station rows were 8/21 (41 / -28 / -16). Record-low references were reset in October, so "above record low" is not a recovery test; the stage rise is |
| **Paraná** (INA, Rosario) | 4.95 m | 12/24 | **Up** 0.10 m from 4.85 [12/16], 0.06 of it in the last day. 0.05 m under alert (5.00), 0.30 under evacuation (5.25). HIGH water |
| **Yangtze** | **Not refreshed:** three timeouts today. Last read 12/16: Yichang 41.08 m, Hankou 16.74, Datong 6.90 | 12/16 | Gap; no reference plane, no adjective |
| **St. Johns (FL)** | CORAL owns the figures; see KB-AEO-435 | 12/24 | Not re-pulled here |

## 3. DROUGHT (C2 · C4 · C5 · C6)

| Map valid | D0-D4 | D1-D4 | D2-D4 | D3-D4 | D4 | None |
|---|---|---|---|---|---|---|
| 12/08 | 54.58 | 34.06 | 15.88 | 6.81 | 1.72 | 45.42 |
| 12/15 | 53.03 | 32.67 | 14.75 | 6.36 | 1.59 | 46.97 |
| **12/22** | **52.50** | **32.44** | **14.17** | **6.39** | **1.61** | **47.50** |

CONUS rows, % of area (not `Total`). Improvement has slowed: D1-D4 fell 0.23 points this week after 1.39 the week before, and D3 and D4 edged up. State split not pulled.

## 4. LOWER-PRIORITY INSTRUMENTS — freshness

| Instrument | Latest row | Note |
|---|---|---|
| CBS 85817NED (inland-shipping price index) | 2026-Q2 | 2026-Q3 not printed at the last check (11/05); not re-pulled |
| Heating oil, Bundesländer | 11/05 | Confounded; not re-pulled |
| Maxau, Worms, Mainz, Emmerich stage | 11/04 | Discharge is current to 12/23 at all four |
| Paraná at Santa Fe, Corrientes | 8/21 | INA series IDs not registered |

## STANDING RULES (hot pointer; text unchanged, source in archive)

⛔ **NO MISSISSIPPI THRESHOLD MAY BE GRADED** (AEOLUS, 2026-09-18) until the measurement basis is a structural column rather than a `notes` string. Three surfaces report on three silently different bases (Memphis instantaneous latest, Memphis `stageflow/observed` daily mean, St. Louis 08:00 spot). Carry the band as an **OBSERVED LEVEL ONLY.** Full text, verbatim: `../archive/WATER_DOSSIER_ARCHIVE_2026-10-10_9-28-pass-to-sec5.md` lines 121–132 plus the 9/18 addendum.
**Standing facts a worker needs without opening any archive:** Powell↔Mead are ONE coupled system. El Niño gives no reliable Upper-Colorado snowpack lift. The Rhine is graded on unrounded daily means only. Danube LKVs reset in 2026 (OVF), so "above LKV" is not recovery. Paraná reference = INA's own Rosario lines (low water 1.64, alert 5.00, evacuation 5.25 m). St. Louis has no reference plane (no adjective). Contargo surcharge is keyed to the gauge: not independent evidence.

## OPEN QUESTIONS / GAPS (re-cut 2026-12-24)

1. **Yangtze** — the registered site answered on 12/15 but timed out three times today (also 11/05 and 12/10). An intermittent route; AEOLUS decides whether to register a second one.
2. **Panama November operations summary** (transits and slots) — not in the archive page or web search.
3. **Hoover release cut from 12/21** — reason not found. Watch whether releases return to about 6,900 cfs.
4. **Vicksburg and Cairo `lowThreshold`** (0.8 and 10.3 ft) — AEOLUS owns whether they change the 9/18 no-grade rule. Cairo's hourly low was 9.66 ft [11/25].
5. **Snowpack method** — matched-station 83.0% or NRCS regional series 87.1%: AEOLUS to pick the one to quote.
6. **Instrument names are split in `SERIES.tsv`** — `kaub_stage` / `kaub_daily_mean`, `duisburg_ruhrort_stage` / `duisburg_daily_mean`, `mead_elev` / `mead_elevation`, `powell_elev` / `powell_elevation`, and Memphis spot readings beside `memphis_utc_day_mean`. A query on one name misses rows.
