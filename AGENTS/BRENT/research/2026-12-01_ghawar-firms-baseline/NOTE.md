# How much weight can satellite heat over Ghawar carry? A 14-year FIRMS baseline (written from 22:42 EST 11/30, 03:42Z 12/1)

Session brent-ghawar-2026-11-30-70978bf5 (laptop, Claude Code, Opus 5.5), launched by PROME at about 22:30 ET on Will's word (22:28 ET, "go on 2 and 3"). One question, one session. No trade, no spend, no outside send. Times from `date`. Every figure below is copied from `report.txt` (this folder), produced by the three scripts here; the analysis is **author-tested only** (one reproduction check, § 1), not independently verified.

## 0. Answer first

| Question | Answer |
|---|---|
| (a) Has the Uthmaniyah box been this hot before? | **Yes, 5 nights in 14 years** (of 5,310 observed nights 2012-01-20 to 2026-11-27): 2013-01-27, 2015-02-18, 2015-06-11, 2020-12-04, 2023-03-22. "Never in 3 years" is literally true (last 2023-03-22, 3 years 8 months earlier) but misleading. Over the whole Ghawar field the 11/28 night is **not** a record: 19 earlier nights were at or above it, including **2026-10-09 (1,808.5 MW), seven weeks ago**. |
| (b) How long do these episodes last? | **Almost always one or two nights.** Of 30 earlier elevated episodes in the Uthmaniyah box, 24 lasted one night and 5 lasted two. **One lasted longer: September 2019 (the Abqaiq attack), 7 days, back to baseline on day 11.** The current episode is on its **third elevated night and its newest good pass is its hottest** (806.5 MW, 21:37Z 11/30, the box's third-highest night since 2012). |
| (c) Does heat size track a stated outage? | **Not in any usable way.** Only one case has a stated loss (2019: 5.7 mb/d). In it the struck plant (Abqaiq) showed almost no heat; the heat appeared across Ghawar instead, for as long as the outage lasted. Equal or bigger heat has appeared with no stated loss at all (2015-06-11, 2023-03-22, 2026-10-09). One case cannot calibrate MW to barrels. |
| Weight verdict | **A good alarm and a good clock; not a scale and not a witness.** It shows when the gas-oil system is upset, where, and for how long. It cannot show cause, damage or barrels. **Its duration is the useful part**: one or two nights is the ordinary operational trip; a week or more has happened once, with a 5.7 mb/d crude loss. |

**Correction to my 11/29 note.** That note's reading that field-wide flaring "usually means crude is still flowing" is **withdrawn**. In September 2019 Ghawar flared field-wide for 10 days **while** Aramco stated 5.7 mb/d of crude was suspended (§ 4). Flaring is consistent with crude flowing and with crude cut. Crude effect stays UNKNOWN.

## 1. Data: what was pulled, how, and the check

| Item | Detail |
|---|---|
| Product | NASA FIRMS active-fire points: VIIRS 375 m (Collection 2) on Suomi-NPP (SNPP), NOAA-20 (J1), NOAA-21 (J2); MODIS 1 km (Collection 6.1) on Terra and Aqua. Standard (SP) archive to 2026-08-31, near-real-time (NRT) from 2026-09-01 |
| Route 1, keyless | FIRMS yearly country files (Saudi Arabia): MODIS 2012–2025, VIIRS SNPP 2012–2025, VIIRS NOAA-20 2018–2025. 36 files |
| Route 2, fleet key | FIRMS area API (box 47.8–49.95E, 23.4–26.2N, 5-day calls) with the fleet's existing `FIRMS_MAP_KEY` (installed 2026-09-11, WQ-223, in `FORGE/tools/market-data/.env` on this laptop): all sensors 2026-01-01 to 2026-12-01, NOAA-21 from 2023-03-01. 473 calls. **The key appears in no saved file** (URLs redacted; scan run) |
| Pull time | 03:33:12Z to 03:40:58Z 12/1 (22:33–22:41 ET 11/30). 509 files, all HTTP 200; two MODIS SP 5-day files held a header and no detections. Raw files (71 MB) kept out of git; each file's URL, bytes and sha256 are in `manifest.tsv` |
| Coverage | VIIRS night passes: SNPP 2012-01-20 to 2026-11-01 (**its NRT feed ends 11/02**), J1 2018-04-01 to 2026-11-30 22:35Z, J2 2023-03-01 to 2026-11-30 23:18Z. MODIS Terra and Aqua 2012 to 2026-12-01 01:00Z |
| Boxes | **UTH** Uthmaniyah box from the 11/29 note, 24.95–25.45N 49.05–49.50E · **GHW** Ghawar field Haradh to Fazran, 23.50–26.10N 48.90–49.55E (contains UTH) · **ABQ** Abqaiq plant area 25.80–26.05N 49.55–49.85E · **KHU** Khurais 24.90–25.40N 47.95–48.45E. GHW, ABQ and KHU drawn from published coordinates and the field outline [INFERRED, no facility register] |
| Method | Detections from one satellite less than 20 minutes apart = one pass; box value = sum of FRP (fire radiative power, MW) in the box on that pass. Night value = the largest single VIIRS night pass that night (so 1, 2 or 3 satellites in orbit compare fairly). Elevated = at least 100 MW and at least 10 times the median of the previous 60 nights. MODIS is never mixed with VIIRS |
| Reproduction check | The API route reproduces the 11/29 note's 7-day-file values exactly: J1 11/28 21:31Z 1.5 MW, 23:13Z 592.9 MW, 11/29 10:28Z 165.1 MW, 22:54Z 214.4 MW (two independent download routes, same numbers) |
| Files here | `fetch_firms.py`, `analyze.py`, `report.py`, `manifest.tsv`, `report.txt`, `passes.tsv.gz` (25,463 passes, 2012–2026) |

## 2. The episode against the baseline, updated to the latest passes (MW per pass)

| Pass (UTC) | Sat | UTH | GHW | Baseline for comparison |
|---|---|---|---|---|
| 11/22–11/28 night passes | J1, J2 | 1.5–24.2 | 34.9–64.1 | UTH 2025 median night 8.6, p99 42.6; GHW 2025 median 51.3, p99 110.8 |
| **11/28 23:13** | J1 | **592.9** | 797.8 | onset (02:13 Saudi time 11/29) |
| 11/29 01:21 | Aqua (MODIS) | 820.2 | 1,518.5 | MODIS GHW median night 18.2 |
| 11/29 09:30 / 10:28 (day) | J2 / J1 | 332.4 / 165.1 | 684.3 / 495.8 | VIIRS day UTH median 0.0; 8 earlier days ≥300 in 14 years |
| 11/29 17:34 | Terra (MODIS) | 636.9 | 1,809.8 | — |
| 11/29 21:59 / 22:54 | J2 / J1 | 338.9 / 214.4 | 565.5 / 558.6 | — |
| 11/30 00:22 | Aqua | 268.6 | 1,075.0 | — |
| 11/30 09:13 / 10:08 (day) | J2 / J1 | 184.4 / 346.1 | 889.9 / 628.1 | — |
| 11/30 16:34 | Terra | 126.6 | 126.6 | (the "easing" reading of the 11/30 afternoon session) |
| **11/30 21:37** | J2 | **806.5** | **1,307.7** | **episode high on VIIRS**, 00:37 Saudi time 12/1 |
| 11/30 22:35 | J1 | 175.4 | 459.7 | — |
| 11/30 23:18 | J2 | 0.0 | 1.0 | **edge of swath: 3 detections in the whole area; not a reading** |
| 12/01 01:00 | Aqua | 0.0 | 224.3 | heat south of the UTH box only |

**Read:** not easing. The 11/30 afternoon MODIS read of 126.6 MW was one low pass; the next VIIRS night pass was the highest of the episode. Pass-to-pass swings of more than 4× within an hour (806.5 then 175.4) are normal for this instrument (view angle, flare cycling, thin cloud), which is why single passes must not be over-read in either direction. Abqaiq and Khurais boxes read 0 on every pass since 11/29 01:21Z; that is **not** informative: since 2023 there have been 34 runs of five or more VIIRS night passes with both boxes at 0 (report § 7).

## 3. (a) Has the box shown heat of this size before?

**Uthmaniyah box, nightly VIIRS maximum, nights before 11/28/2026 (5,310 observed):**

| Threshold | Nights | Dates (MW) |
|---|---|---|
| ≥ 592.9 (the 11/28 onset) | **5** | 2013-01-27 (628), 2015-02-18 (735), 2015-06-11 (1,583), 2020-12-04 (673), 2023-03-22 (1,079) |
| ≥ 400 | 7 | adds 2015-06-12 (418), 2016-06-26 (430) |
| ≥ 300 | 12 | adds 2016-02-21, 2019-09-15 (350), 2020-12-03, 2023-03-21, 2023-05-01 |
| ≥ 200 | 20 | adds 2016-02-22, 2019-09-14/17/18, 2020-09-29, 2023-02-08, 2026-02-17 (275), 2026-04-12 (212) |
| ≥ 100 | 43 | about 3 a year |

**Whole Ghawar box (GHW):** 19 nights at or above 592.9 MW and 31 at or above 400 since 2012; the 11/28 value (797.8) is exceeded by 2015-06-11 (1,877), 2017-05-04 (1,233), 2019-09-15 (1,191), 2020-12-04 (1,184), 2023-03-22 (1,104) and **2026-10-09 (1,808.5) and 2026-10-10 (900.6)**. The 11/30 21:37Z pass (1,307.7) is the third-highest Ghawar night since 2012.

So: the **size** is rare in the Uthmaniyah box (about once every three years) and not rare across the field. Size alone does not mark an attack: none of the five earlier Uthmaniyah-box nights at this size has a public attack or outage attached in any record I hold (SEARCH-NOT-FOUND for 2013, 2015, 2020, 2023; not searched exhaustively).

## 4. (b) How long did past episodes last?

**Uthmaniyah box episodes (elevated = ≥100 MW and ≥10× the 60-night median):**

| Length | Count before 11/28/2026 | Examples |
|---|---|---|
| 1 night | 24 | 2015-02-18 (735), 2023-05-01 (374), 2026-02-17 (275) |
| 2 nights | 5 | 2015-06-11/12 (1,583), 2020-12-03/04 (673), 2023-03-21/22 (1,079) |
| 3+ nights | **1** | **2019-09-14 to 09-20: 6 elevated nights over 7 days, peak 350.3, back to baseline 9/25 (day 11)** |
| Now | — | 2026-11-28 to 11-30: 3 elevated nights so far, peak 806.5 (11/30), not yet back |

**Whole Ghawar box:** the same shape. 20 earlier episodes (15 one night, 2 two nights); only three ran three nights or more: 2017-05-02 to 05-04 (3 nights, back day 3, no public event found), **2019-09-14 to 09-23 (9 elevated nights, back day 11)**, and **2026-10-09 to 10-11 (3 nights, back day 4)**, the Shedgum/Hawiyah episode WALTER carded on 10/10 (`SIG-W-20261010-002`: FIRMS fires at the gas plants, Houthi "Ghawar" claim UNSUPPORTED, no Saudi statement). That October episode is the closest recent comparison: same field, field-wide heat, an attack claim, and back to baseline in four days with no stated outage.

## 5. (c) Calibration: does heat size track a stated loss?

**The one documented case, Abqaiq and Khurais, 2019-09-14 (attack about 00:30Z).**

| Stated fact | Source |
|---|---|
| "These attacks resulted in production suspension of 5.7 million barrels of crude oil per day." | Aramco, "Incidents at Abqaiq and Khurais", 2019-09-14 (aramco.com, read this session) |
| Khurais production "resumed 24 hours after the attack"; Abqaiq "currently 2 million barrels per day"; capacity "fully restored by the end of September" | Aramco, "Saudi Aramco swiftly restores production capacity", 2019-09-17 (aramco.com, read this session) |
| Interruption also covered about 2 bcf/d of associated gas and about 0.5 mb/d of gas liquids | Energy Minister via SPA, 2019-09-14, as reported by Argaam and others [search summary; SPA page not opened] |

**What FIRMS saw (nightly VIIRS maximum, MW):**

| Box | Pre-attack median (7/15–9/13) | 9/14–9/18 | 9/19–9/22 | Back to baseline |
|---|---|---|---|---|
| ABQ, the struck plant | 2.4 | 1.6–41.4 (one MODIS pass 44.5) | 1.1–3.9 | essentially never elevated |
| KHU, the other struck site | 0.0 | 0.0–9.6 | **3.5–376.8** (peak 9/21, after Aramco said it had resumed; one MODIS pass 416.8) | 0.0–16.1 from 9/23 |
| GHW, the field that feeds Abqaiq | 40.4 | **379.4–1,190.8** | 513.1–1,055.5 | 48.8–442.7 on 9/23–9/26; baseline 9/25 (day 11) |
| UTH (inside GHW) | 5.7 (60-night median at onset) | 46.8–350.3 | 79.9–160.7 | 3.0–66.6 on 9/23–9/26; baseline 9/25 |

**Read:** (1) the struck processing plant did not show up as heat at night: fires were out within hours and a plant that is down does not flare. (2) The heat appeared upstream, across Ghawar, while the outage lasted, and was back at baseline on 9/25, a few days before Aramco's end-of-September restoration target (the actual restoration date was not checked this session). (3) The Khurais heat came during the restart, not the attack. So in this one case heat tracked **timing** (the outage window) and **not size or location** of the loss. With n = 1 and several equal-or-bigger heat episodes carrying no stated loss, there is no MW-to-barrels relation to fit, and none is offered.

## 6. Weight: what this instrument can and cannot carry next time a claim lands

| It CAN show | It CANNOT show |
|---|---|
| That the gas-oil system at named coordinates is upset, within about 3 hours of an overpass (NRT latency) | Cause: an attack, a trip, a planned shutdown and a restart all flare |
| Whether the upset is one site or field-wide, and its onset to within one overpass gap | Damage: a struck plant that is down may show nothing (Abqaiq 2019) |
| **How long it lasts: the one measure with history behind it** (1–2 nights ordinary; 7–10 days once, with a 5.7 mb/d loss) | Barrels: FRP is radiant heat on one pass, not a gas or oil volume; flaring fits both crude flowing and crude cut |
| A falsifier for a claimed hit on a flaring-type site that shows no heat change (weak: see left) | Anything under cloud or between passes; day passes see far less than night passes (UTH day median 0.0) |

**Measurement limits that travel with any FIRMS number:** (i) one pass can swing more than 4× within an hour (11/30 21:37 vs 22:35); never quote a single pass as a trend; (ii) passes near the swath edge cover part of a box and read near zero (11/30 23:18); (iii) VIIRS 375 m and MODIS 1 km FRP are not comparable and are never mixed here; (iv) the sensor mix changed: one VIIRS satellite before 2018-04, two to 2023-02, three after, and SNPP's feed stopped 11/02/2026 (the nightly-maximum method limits but does not remove this); (v) small fires below the detection threshold are invisible, so zero is "nothing detected", not "nothing burning"; (vi) the boxes are drawn from coordinates, not from a facility list.

**How to use it next time (a reading rule for this desk, not a new grader):** treat field-wide heat as CONFIRMED disruption at the location, cause UNKNOWN; count the elevated nights; give it weight toward a real crude outage only if it persists well past two nights AND an operator, ministry or named-wire source supplies the barrels. Heat never supplies the barrels.

## 7. CONFIRMED / CLAIMED / UNKNOWN, 11/28 to 12/1

| | State |
|---|---|
| Field-wide flaring across Ghawar from 23:13Z 11/28, still elevated on the 21:37Z 11/30 pass | **CONFIRMED** (FIRMS, two download routes) |
| Episode longer than 2 nights, a shape seen once since 2012 (2019) | **CONFIRMED** as of 22:35Z 11/30 |
| Houthi strikes on the Uthmaniyah and Shedgum gas plants | **CLAIMED** (attacker statement) |
| Aramco or Saudi statement on the plants or on output | **None found**: Aramco newsroom newest item 2026-11-25 (curl, 03:38Z 12/1, HTTP 200); web search 03:3xZ 12/1 found none |
| Cause; crude effect; any barrel figure | **UNKNOWN**. No lost-barrel figure is stated from heat |

## 8. Forward view (unscored; not registered: my rules register falsifiable price or data calls, and this is an outlook on an unstated quantity)

- **What I expect over the next week:** the heat stays elevated for several more nights and returns toward baseline within about 7 to 10 days of onset (by about 12/5 to 12/8), with no operator statement giving a figure. **Why:** three elevated nights with the newest pass the hottest puts this outside the ordinary one-to-two-night trip; the only longer precedent (2019) ran 10 days, a repair-and-restart shape. Rough odds [EST, my judgment]: about 55% still elevated on 12/3 and back at baseline by 12/8; about 30% back at baseline by 12/3 (an operational trip that ran long, like the 4-day October episode); about 15% still elevated after 12/8 (lasting damage).
- **The meaningful alternative:** a precautionary depressurization or a trip with no crude loss, ending within days. The 10/9–10/11 Shedgum episode is that template (field-wide heat, a claim, back in 4 days, no outage stated).
- **What would change my mind:** an Aramco, Energy Ministry or SPA statement with a volume (decisive either way); SABIC or other buyers declaring force majeure on ethane or gas feed (gas outage confirmed); Ras Tanura or Ju'aymah loadings falling in a named tracker (crude outage); or heat back at baseline on two consecutive clear VIIRS night passes (episode over).

## 9. Gates, rows and routing

- No gate, level, kill line, score or card moves. Nothing armed. BG-02 not met (no confirmed destroyed capacity). Not entered in `refinery_damage/INCIDENTS.tsv` (heat is not a primary damage source, LESSONS #1).
- STATUS Live item and the throughput line corrected (the withdrawn "crude still flowing" lean; the episode not easing).
- **FALCON** consumes this (delivery packet to PROME says what to take). **TERRY:** packet `AGENTS/TERRY/inbox/2026-12-01_from-BRENT_ghawar-heat-baseline-no-card.md`, no card from BRENT.
- Also this session: DAEDALUS's kill-#4 roll-guard ASK answered PARTIAL (`AGENTS/FALCON/inbox/2026-11-30_from-BRENT_kill4-roll-guard-answer-PARTIAL.md`, copy to DAEDALUS).
