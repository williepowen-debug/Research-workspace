# AEOLUS · WATER — live dossier

> **Last real data refresh: 2026-12-10**  ·  **Dossier written: 2026-12-10**
> *Two-clock header (PAT-044): `scripts/ledger_staleness.py` reads the first line. The data date, not the edit date: a hygiene edit must NOT bump it.*

**As-of 2026-12-10, ~17:00 ET.** Sources: USBR hydrodata / USGS NWIS / WSV-PEGELONLINE / NOAA-NWPS / ACP / OVF / USDM API / Contargo / USDA-AMS, all primary except Contargo (an operator's own table) and the relayed items marked. **Observation only: nothing here scores a channel, fires a trigger or resolves a prediction; AEOLUS adjudicates (STATUS.md).** Prior full dossier, verbatim, with every older pass (9/9 → 11/05): `archive/WATER_DOSSIER_ARCHIVE_2026-12-10_full-pre-rewrite.md` (cksum 2893686982 20031). Grep it; do not re-derive from memory.

## 0. THE STATE IN FIVE LINES

| Line | State | Basis |
|---|---|---|
| **Rhine (C5)** | The 40/180 key last fired on complete days 11/02–11/12 and exited with the window ending 11/13 (KB-AEO-279). The river then rose to a discharge peak of Kaub 1,630 m³/s on 11/24–25, and has fallen since: Kaub 770 m³/s [12/09]. Kaub stage **76.29 cm** [12/09 mean], a low of this fall, and the 12/10 reading is turning up (83.07 partial, n=75). **40/180 NOT FIRED**: Kaub is 36 cm and Duisburg 55 cm above the lines. WSV forecast has Kaub rising again to 134 cm by 12/12 | WSV PEGELONLINE, pulled 12/10 |
| **Mississippi (C5)** | **Memphis rising** (+11.08 ft [12/10 17Z], UTC-day means 6.21 / 7.21 / 7.65 / 8.74 on 12/06–09) after an autumn low of −5.79 ft [11/27 21Z]. NWPS crest forecast 15.4 ft 12/14. Observed has not followed any forecast fall since 12/02. **C5 score 3 → 2 on 12/10 (AEOLUS, KB-AEO-378)** | NWPS, pulled 12/10; levels only, no grade (rule 9/18) |
| **Panama (C5)** | **ACP A-44-2026 (12/02): Neopanamax max draft cut 50.0 → 49.0 ft, effective 12/27.** Gatún 86.58 ft [12/09], inside the 82–87 ft normal band, after a low of 86.18 on 11/30 (KB-AEO-387). This is a DRAFT, not slots or transits. November transits/slots not yet found: latest published month is October, 33.19 transits/day | ACP advisory + Gatún CSV, pulled 12/10 |
| **Colorado (C6)** | **Mead 1,041.55 ft / Powell 3,541.77 ft [12/09]**; Mead 6.55 ft above Hoover 1,035, Powell 31.77 ft above 3,510. Mead has moved within 1,041.33–1,041.56 since 11/21. **Lower Basin implementing agreement still unsigned; the agreement band is ORANGE since 12/02.** MWD's board voted 12/08 a contribution of 818,000 AF over 2027–28 *contingent on* the Lower Basin agreement (KB-AEO-371) | USBR primary; MWD release relayed (Legistar record not read) |
| **Drought (C2/C4/C5/C6)** | USDM CONUS D1–D4 **34.06%** [valid 12/08], down 3.77 pp week on week and 7.97 pp over three weeks; D4 1.72 (down 1.16). Extent only | USDM API, pulled 12/10 (KB-AEO-388) |

## 1. COLORADO SYSTEM (C6)

| Item | Value | As-of | Line / margin | Source |
|---|---|---|---|---|
| Mead elevation | 1,041.55 ft | 12/09 | +6.55 ft vs 1,035 (binding line); 12/06–08: 1,041.56 / 1,041.53 / 1,041.51 | USBR 921/49 |
| Powell elevation | 3,541.77 ft | 12/09 | +31.77 ft vs 3,510 (ROD line); 12/04 3,541.65; REALISED only, never a 24-Month-Study table | USBR 919/49 |
| Powell inflow | **7,624 cfs** | 12/09 | Dec 1–9 mean 8,197; November mean 17,617 (second storm pulse peaked 53,324 on 11/04, decayed to ~13,100 by 11/11 and ~8,300 by 11/29–30) | USBR 919/29, pulled 12/10 |
| Lees Ferry release (USGS 09380000) | **6,860 cfs** | 12/08 | 14 provisional daily values 11/05–12/08 sit in 6,780–6,860 (mean 6,814); flat. 22 days in that span are **absent from the service return**, not zero | USGS NWIS dv, pulled 12/10 |

**Why Mead is flat:** Glen Canyon release is a steady ~6,800 cfs and Powell inflow has fallen back to its baseline, so the 11/01–11/14 rise (1,039.3 → 1,041.0) was the storm pulse arriving and has ended. Powell is rising about 0.02 ft a day on that baseline (3,541.65 on 12/04 to 3,541.77 on 12/09). Do not extrapolate either rate. Powell↔Mead stay ONE coupled system, never two witnesses.
**24-Month Study:** the November study (6 maf, dated 11/16) puts Mead at or below 1,035 from March 2027 and a minimum of 1,014.00 in July 2027 (KB-AEO-280/281). **December study not posted** at 12:42 ET: `usbr.gov/uc/.../24Month_12.pdf` still carried the 2025 edition (Last-Modified 2025-12-15). Projected tables are never a basis for grading a REALISED line.
**Policy clock:** Lower Basin implementing agreement unsigned (Guidelines §3/§5.9; Arizona needs a legislative resolution); band ORANGE since 12/02 (≤30 days to 1/1/27 without execution). MWD 12/08 item 8-7: conditional authority and an 818,000 AF contribution over 2027–28; final terms not agreed. *Nevada v. Burgum* federal answer was due 12/10 (ECF 34); status of that filing and of any preliminary-injunction motion **not read this pass**. CAP 12/03: outcome not found.
**Snowpack:** `SOURCES.md` §2 lists page URLs only, no pull command, so no Western snowpack % of median was pulled this pass. It is an Apr-1 instrument and early-December values carry little allocation information; recorded as a gap, not a read.

## 2. RIVER NAVIGATION (C5)

### 2a. Rhine — stage, discharge, forecast

| | 12/05 | 12/06 | 12/07 | 12/08 | 12/09 |
|---|---|---|---|---|---|
| Kaub stage, daily mean (cm) | 96.46 | 88.27 | 87.43 | 79.76 | **76.29** |
| Duisburg-Ruhrort stage (cm) | 260.90 | — | — | — | 235.34 |
| Kaub discharge (m³/s) | 869.5 | 828.4 | 824.2 | 787.2 | 770.4 |
| Duisburg-Ruhrort discharge | 1,187.2 | 1,140.0 | 1,091.7 | 1,056.6 | 1,053.9 |
| Emmerich discharge | 1,196.6 | 1,156.6 | 1,109.5 | 1,073.8 | 1,056.8 |
| Maxau / Worms / Mainz discharge | 674 / 687 / 840 | 617 / 685 / 807 | 595 / 653 / 799 | 641 / 631 / 758 | 597 / 653 / 771 |

*Stage means for Kaub and Duisburg are the 12/10 AEOLUS pull (not re-pulled); discharge is this pass, Europe/Berlin calendar day, n=96, unrounded to 0.1, six stations 11/10–12/09 now in `SERIES.tsv`.* Discharge is datum-independent, stage is not (Kaub `gaugeZero` 2019-11-01).
**Arc since the exit:** discharge rose from ~500 m³/s (Kaub, 11/10) to a peak of 1,630 on 11/24–25 (Duisburg 2,470 on 11/23), and has since fallen about 53% at Kaub in 15 days. The 12/09 Kaub stage of 76.29 is below 77 (the navigation reference GlW, a descriptive marker here, not a gate); the "low water ended" test (≥77 cm for 10 consecutive complete days) was met 11/27 and is a past event. **No Kaub or Duisburg observation here is graded.**
**WSV forecast** (init 12/10 07:00 CET, horizon ~2 days to 12/12 07:00; *instantaneous points, not daily means*): Kaub 86 → 83 (15:00) → 134 (12/12 07:00); Duisburg 239 → 314; Emmerich 79 → 106. WSV "estimate" extension to 12/14 07:00: Kaub 284, Duisburg 435, Emmerich 217. The estimate is beyond the forecast horizon; state both whenever quoted.
**Contargo (table dated 10.12.2026):** Kaub 75 cm [12/09] → €300 per 20′ (€380 per 40′); Kaub 85 cm [12/10] → no surcharge row (schedule starts below 81 cm). Ruhrort 235 / 239 → no row (schedule tops at 180). Contargo's levels are its own departure-date reads and agree with PEGELONLINE within a few cm. The surcharge is keyed to the gauge, so it is not independent evidence of cargo.

### 2b. Mississippi / Ohio — LEVELS ONLY, NO GRADE (standing rule 9/18)

| Gauge | Latest | Daily means / obs | Reference | Window extreme |
|---|---|---|---|---|
| **Memphis MEMT1** | +11.08 ft [17Z 12/10] | UTC-day means 6.21 / 7.21 / 7.65 / 8.74 (12/06–09) | `lowThreshold` −8; 2022 −10.81; 2023 −12.06 | autumn low −5.79 hourly [11/27 21Z] |
| **Vicksburg VCKM6** | 17.85 ft [21Z 12/10] | 12/05–09: 9.485 / 11.245 / 13.383 / 15.405 / 16.978 | `lowThreshold` 0.8 | 4.78 hourly [12/01 15Z]; 12/01 mean 4.865 |
| **Cairo CIRI2 (Ohio River at Cairo)** | 30.59 ft [21Z 12/10] | 12/05–09: 22.290 / 22.772 / 24.048 / 26.197 / 28.265 | `lowThreshold` 10.3 | **9.66 hourly [11/25 11Z]; 28 hourly readings below 10.3 on 11/24–25**; 11/27 mean 12.943 |
| **St. Louis 07010000** | 9.90 ft [08:00 12/10] | 12/05–09 (08:00 obs): 3.59 / 3.71 / 5.79 / 8.06 / 10.01 | **none; carry with no adjective** | 3.59 [12/05] in the 11/05–12/10 window |

All four rise together from 12/01–02. NWPS forecasts: Memphis crest 15.4 ft on 12/14 12Z (then 0.9 by 12/24; issued 15:41Z 12/10, combined `stageflow`, 14-day); Vicksburg 23.9 ft by 12/18 06Z; Cairo 31.5 ft by 12/12 12Z. Memphis forecast has been wrong in the fall direction since 12/02 (12/02 run: +2.5 about 12/08; observed +7.65 on that day). NWPS' own observed window is the last 30 days (begins 11/10); earlier readings are in `SERIES.tsv` and the archive.
**Freight:** USDA AMS Cairo-Memphis grain barge 428.1% of the 1976 tariff = $13.44/t [week 12/08] (419.4 on 12/01). St. Louis 506.6% = $20.21/t [12/08], after 515.9 and 519.6: easing; same week 2025 453.6, 2024 391.9, 2022 805.6. No band registered.

### 2c. Panama

ACP **A-44-2026** (dated 12/02): max authorized Neopanamax draft **14.94 m (49.0 ft) TFW effective 12/27**, cut from 50.0 ft in force since A-42 (11/09, which had raised 49.0 → 50.0). ACP cites Gatún levels and low November 2026 precipitation. **Gatún 86.58 ft [12/09]** (86.18 on 11/30 was the low; 86.59 on 12/07–08); normal band 82–87 ft. Latest published transits: October 33.19/day, auctioned slots used 329 of 392. Three quantities, kept apart: **DRAFT** (this advisory), **SLOTS** (34/day total since A-42), **TRANSITS** (band ≤32). November summary not found on the advisory index, which is JS-rendered and known-stale, so absence is not proof. Mapping from lake level to draft: `PANAMA_SERIES.md`; 28 historical cuts came at Gatún about 35.78 ft below the lake full line (KB-AEO-312).

### 2d. Other watched rivers

| River | State | As-of | Note |
|---|---|---|---|
| **Danube** (OVF, 44 stations) | `LKV_viszony` = +1 at all 44, none at −1 (was 23 at −1 on 9/28 and 10/09). **Not evidence of recovery**: the authority re-set LKV to the new record lows (Budapest −2 on 10/07, Baja −50 and Mohács −36 on 10/08), so a station that set a record reads "above LKV" by construction. Closest margins: Apatin +9 cm, Kienstock +15, Bogojevo +19, Ilok Most +22 (the 1799 sentinel date on Apatin and Ilok Most) | 12/10 | KB-AEO-388; levels only |
| **Paraná** | ⛔ **STOPPED 11/23**: `fich.unl.edu.ar` served a bot-detection page. No retry, no replacement. Last read Rosario 4.04 m [11/04] (10/10 and 11/04 rows) | 11/04 | Gap |
| **Yangtze** | **Not refreshed: one try this pass, `curl -m 45` returned rc 28 (timeout), no HTTP status.** Last reads 9/29 (`SERIES.tsv`); the 11/05 retry also failed. Gap open since the standing directive | 9/29 | No source substituted |
| **St. Johns (FL)** | Observation held in `SERIES.tsv`/`LOG.tsv`, CORAL owns the number. 12/06 01:30Z: Sanford 9.15, DeLand 6.48, Astor 4.23, Cocoa 17.57; all four crests passed; CORAL-relayed 12/10 13:15–13:30Z: Cocoa 17.21, Sanford 8.76, DeLand 6.26, Astor 4.05 | 12/10 | Not re-pulled this pass |

## 3. DROUGHT (C2 · C4 · C5 · C6)

| Map valid | D0–D4 | D1–D4 | D2–D4 | D3–D4 | D4 | None |
|---|---|---|---|---|---|---|
| 11/24 | 64.16 | 40.19 | 20.00 | 9.24 | 2.57 | 35.84 |
| 12/01 | 58.15 | 37.83 | 17.76 | 8.16 | 2.88 | 41.85 |
| **12/08** | **54.58** | **34.06** | **15.88** | **6.81** | **1.72** | **45.42** |

CONUS rows, % of area (not `Total`). Released Thursday 12/10. Week-on-week, D1–D4 −3.77 pp and D4 −1.16 pp; three-week D1–D4 change −7.97 pp since 11/17 (42.03). Extent and intensity can diverge and the state geography is the read (earlier D4 rise 11/03–11/17 was 89% in MS, AR, LA; KB-AEO-308). **State split not re-pulled this pass.**

## 4. LOWER-PRIORITY INSTRUMENTS — freshness

| Instrument | Latest row | Note |
|---|---|---|
| CBS 85817NED (inland-shipping price index) | 2026-Q2 (6/30) | 2026-Q3 not printed at the last check (11/05); not re-pulled |
| Heating oil, Bundesländer | 11/05 | Confounded; not re-pulled |
| Yangtze (Yichang, Hankou, Datong, Three Gorges) | 9/29 | Timeout today |
| Paraná (Rosario, Santa Fe, Corrientes) | Rosario 10/10 (Santa Fe, Corrientes 8/21) | Site stopped 11/23 |
| Snowpack, NRCS | none | No pull command in `SOURCES.md` |

## STANDING RULES (hot pointer; text unchanged, source in archive)

⛔ **NO MISSISSIPPI THRESHOLD MAY BE GRADED** (AEOLUS, 2026-09-18) until the measurement basis is a structural column rather than a `notes` string. Three surfaces report on three silently different bases (Memphis instantaneous latest, Memphis `stageflow/observed` daily mean, St. Louis 08:00 spot). Carry the band as an **OBSERVED LEVEL ONLY.** Full text, verbatim: `../archive/WATER_DOSSIER_ARCHIVE_2026-10-10_9-28-pass-to-sec5.md` lines 121–132 plus the 9/18 addendum.
**Standing facts a worker needs without opening any archive:** Powell↔Mead are ONE coupled system. El Niño gives no reliable Upper-Colorado snowpack lift. The Rhine is graded on unrounded daily means only. Danube LKVs reset in 2026 (OVF), so "above LKV" is not recovery. Paraná reference = Rosario trailing-year percentile (no published plane). St. Louis has no reference plane (no adjective). Contargo surcharge is keyed to the gauge: not independent evidence.

## OPEN QUESTIONS / GAPS (re-cut 2026-12-10; the 8/21 and 8/27 lists are in the archive)

1. **Yangtze and Paraná — RESTORED 2026-12-15 (KB-AEO-413, SOURCES.md).** Earlier note: still no read since 9/29; the site timed out on every try since 11/05. Needs a different registered route from AEOLUS or stays a gap.
2. **Paraná** — stopped for good 11/23 (bot-detection page); no replacement source exists. AEOLUS decides whether a second primary is worth finding.
3. **Snowpack** — `SOURCES.md` §2 has no pull command; AEOLUS may want one registered before the winter allocation read matters (Apr-1 is the instrument).
4. **Vicksburg and Cairo `lowThreshold`** — NWPS publishes 0.8 and 10.3 ft. Cairo's observed 9.66 ft [11/25 11Z] was below its 10.3 for 28 hourly reads on 11/24–25. Standing rule 9/18 keeps this a level, not a grade; AEOLUS owns whether these two references change the standing rule.
5. **December 24-Month Study** not yet posted (checked 12:42 ET 12/10). Next pull when it posts.
6. ***Nevada v. Burgum*** status after the 12/10 answer date, and the Arizona/CAP path — not read this pass.
7. **Panama November operations summary** (transits and slots) not found; October is the last month.
8. **Powell storage (919/17)** and the four-station Rhine stage means (Maxau, Worms, Mainz, Emmerich) were not pulled this pass; last rows 11/04.
