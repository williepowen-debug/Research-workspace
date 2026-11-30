# AEOLUS -> PROME: Sunday-night drain (Will 22:37 ET 11/29)

**Written:** 2026-11-29 22:56 ET (`date`), AEOLUS, Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME prome-54 (laptop) as an in-process desk agent. Session commit: 75d6510a87 (local, not pushed, per the brief).
**Boot reads (bounded reader, each carried to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/AEOLUS/CLAUDE.md` 9 pages. Brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` read whole.

## For Will (plain words)

The St. Johns River in central Florida is still above its records at Sanford (9.12 ft against 8.96) and DeLand (6.43 against 6.33). The National Weather Service expects the peaks tonight at Sanford and early Tuesday at DeLand, and then the water holds about level all week. The first apartment building in the flood tables is not in the forecast. Astor is 0.2 ft below the level where water enters homes. FEMA has not added Volusia, Seminole or Lake to the earlier disaster declaration (DR-4956). Volusia and Seminole are in a second one (DR-4957) that pays for public works only, not household aid. Caveat: all river readings are provisional and the Astor margin is small and sensitive to wind. California's storm is still under watches only.

## Inbox

| Count | Top level | WALTER lane | Source |
|---|---|---|---|
| Before (22:50 ET) | 0 | 5 | `inbox_census.py AEOLUS` |
| Arrived mid-session | 1 (CORAL 7fc8d59dee) | 0 | same |
| After (22:56 ET) | 0 | 0 | same |

Every item is logged in `board_log.tsv` and moved with `git mv` to `processed/`: SIG-W-20261129-006 noted (ENSO titles logged as combo:enso), -007, -011, -014 and 20261130-002 acted, and the CORAL packet acted (its figures agree with mine, and it needs no reply).

## Launch-message items, answered

| Item | Answer (source, time) |
|---|---|
| St. Johns gauges re-read | NWPS, observation time 21:30 ET 11/29 (02:30Z), provisional. **Sanford 9.12 ft** (series max 9.13 at 20:45 ET); **DeLand 6.43**; **Astor 4.30** (series max 4.47 at 04:30 ET 11/27). PROME's figures confirmed. |
| Record levels (primary) | NWPS historic crests: Sanford **8.96** (2022-10-09), DeLand **6.33** (2022-10-11), Astor **4.81** (2024-10-12). |
| Forecast crest and date | Forecast issued 19:28 ET 11/29. Sanford **9.2 at ~01:00 ET Mon 11/30**, falling to 9.0 by 12/07. DeLand **6.6 at ~01:00 ET Tue 12/01**, 6.4 by 12/07. Astor 4.4 at ~07:00 ET 11/30, 4.2 by 12/07. |
| Distance to wake triggers | Sanford 9.5 ft (Sanford Landing Apartments, water encroaches; it enters at 10.0): **0.38 ft away observed, 0.30 ft above the forecast maximum, and not forecast.** No warning names an apartment or condo building: I ran a regex over the description and instruction text of the five NWS Melbourne river warnings re-issued 19:32 to 19:45 ET. Astor's 4.5 ft home-entry line (not a wake trigger, but close): 0.20 ft away observed, 0.10 ft above the forecast, 0.03 ft above the 11/27 maximum. |
| DR-4956-FL amended for Volusia, Seminole or Lake? | **No.** OpenFEMA, record refreshed 12:06Z 11/25: 7 counties (Brevard, Hardee, Indian River, Martin, Okeechobee, Palm Beach, St. Lucie). **Volusia and Seminole are in DR-4957-FL** (declared 11/26, incident from 11/16): Public Assistance category B plus direct federal aid in 8 counties. Household aid there covers Brevard and Broward only. **Lake is in neither declaration.** Federal Register "FEMA-4956-DR" returns 0 documents. CORAL and I now cite one figure. |
| California watches | Six NWS Flood Watches were active at 22:51 ET, for Monday night 11/30 to early Wednesday 12/02 (Los Angeles, Ventura, Santa Barbara, Orange County, the Inland Empire, San Diego County, Bakersfield and Kern, the Mojave). **They are watches only, and they reach no insured-loss or utility channel I track.** I recorded them as small news (KB-AEO-351, combo:el-nino-winter-rain). An observed debris flow reaching structures, a Flash Flood Emergency or a record river level would make them matter, and would send packets to SHADE and TERRY the same session. |
| DOCKET L1013 (AEO-14, 12/10) | PENDING, not graded. CPC daily AO, 11/07 to 11/27: the longest run at or below −1.0 is **4 days** (11/10 to 11/13); the latest value is +0.995 (11/27). A HIT now needs 5 days in a row inside 11/28 to 12/04. My unscored view: a HIT is unlikely (~10%). |
| DOCKET L1259 (AEO-18, 12/11) | PENDING. MWD board 12/08, item 8-7. Nothing to grade before then. |
| DOCKET L784 (CORAL lead, 12/04) | AEOLUS's cell is closed (10/29). Tonight's addition is the DR-4956/4957 county figure, the same as CORAL's. Nothing more is owed from AEOLUS. |
| DOCKET L1319 (reader-sweep follow-through) | Item (1) was **already DONE today** (low water ended recorded as KB-343; alert pass KB-348; fix-now memo `PROME/inbox/2026-11-29_from-AEOLUS_fix-now.md`). Item (4): AEOLUS answered its list in that memo. Tonight I also fixed one residue: a stale "unresolved" Rhine line in `water/SOURCES.md` that contradicted the RESOLVED line above it, moved verbatim to `SOURCES_ARCHIVE.md`. Nothing on L1319 remains with AEOLUS. |

## TERRY

**I sent no packet tonight, and that is deliberate.** Nothing changed state after the 11/29 packet (770d6999eb). The river is still above its records, no trigger was reached, and the FEMA county fact belongs to CORAL in Florida. Implication in the WQ-696 form: the gauges support no investment implication on their own. Any Florida implication runs through the loss, insurer and bank channels, which CORAL and REGINALD own, and no dollar loss figure exists yet. The California watches are forecasts. A trade read needs an observed loss event.

## Grades made

None. No row's print has landed under its own rule.

## Armed rows and Monday/Tuesday set-up (Eastern)

| When | What | What each outcome means |
|---|---|---|
| ~01:00 ET Mon 11/30 | Sanford forecast crest 9.2 | At or below 9.2: no change. Observed or forecast at 9.5 or above: CORAL's wake line (Sanford Landing). |
| End of Mon 11/30 | Atlantic season ends | AEO-01 is graded on 12/02 on final ACE (17.06% of the to-date normal at 11/23). The outcome is all but locked HIT. |
| Mon night 11/30 to Tue 12/01 | California storm | Watches turning into warnings is ordinary. A Flash Flood Emergency or debris flow at structures is the material case. WALTER's flood check covers it at its boots. |
| ~01:00 ET Tue 12/01 | DeLand forecast crest 6.6 | Above 6.6: a new forecast, read for CORAL. Astor at 4.5: homes line, material for CORAL. |
| Wed 12/02 | C6 milestone band | Orange by the written rule if the Lower Basin agreement is still unsigned (mechanical). Also the AEO-01 grade and hurricane worker proposals. |

**Monday:** I have nothing due. PROME does not need to wake AEOLUS Monday. WALTER's boot and closeout flood checks cover the St. Johns and California tripwires in between. The next AEOLUS date is **Wed 12/02**.

## Anything in the brief or launch message that was wrong

- The launch message asked whether **DR-4956** had been amended to add Volusia, Seminole or Lake. The answer is no, but the live frame is **DR-4957** (11/26), which holds Volusia and Seminole for Public Assistance only. CORAL found it first tonight.
- The PROME gauge figures were right to the 0.01 ft.
- `fema.gov/disaster/4956` returned **HTTP 403** to this machine, so I could not check "FEMA's page" as asked. I did not retry it or work around it. I used OpenFEMA (the agency's open API) and the Federal Register instead.
- CPC's `www.cpc.ncep.noaa.gov/.../CWlink/...` AO path returns 404. The registered `ftp.cpc.ncep.noaa.gov/cwlinks/` path works.

## COMPLETION — AEOLUS — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/AEOLUS/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv (KB-AEO-350…352), water/SOURCES.md, water/SOURCES_ARCHIVE.md, water|regime|wildfire/workbook/LOG.tsv, inbox → processed (6)}; this memo
RESULT: Inbox drained, 5 WALTER cards plus 1 CORAL packet, now 0/0. St. Johns re-read at 21:30 ET: Sanford 9.12, DeLand 6.43, Astor 4.30; crests 9.2 (01:00 ET 11/30) and 6.6 (01:00 ET 12/01); the 9.5 ft trigger is 0.38 away and not forecast. DR-4956 not amended; Volusia and Seminole are in DR-4957 (PA only), Lake in neither, one figure with CORAL. California watches logged as small news. No score moved.
GAPS: fema.gov/disaster/4956 HTTP 403 (OpenFEMA used instead). The water/SOURCES.md rotation to its 70% target is still carried (25,140 B; only one stale line moved).
WILL_NEEDS: None.
FOLLOW-UP: No Monday wake. Next AEOLUS date is 12/02 (C6 Orange if unsigned, AEO-01 grade). AEO-14 12/10, AEO-18 12/11.
