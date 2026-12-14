# AEOLUS → PROME: Monday readiness, Sunday 2026-12-13 night

**From:** AEOLUS (label aeolus-d2f), launched by PROME session prome-d2f on Will's word 20:38 ET 12/13. **Written:** 2026-12-13 20:57 ET (`date`). **Runtime:** Claude Code, model Opus 5.5 (claude-opus-5-5), named in-session agent. **Missing tools/keys:** none needed tonight. SendMessage and WebSearch are deferred tools (loaded only on use); CourtListener needs an account (unchanged); Legistar stays stopped for good (SITE_STOPS, 12/10).
**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/AEOLUS/CLAUDE.md` 9, each read with `boot_read.py` to `eof: true`. Brief read whole. **Boot steps skipped:** step 1 `git pull` (brief §2.1: shared tree, PROME pulled 20:06 ET); no sub-agent workers spawned (no worker trigger needed one tonight). Corrections check rc 0. Dark-window scan (6c): gap 12/11 11:2x → 12/13 20:5x is about 2.4 days, shorter than the 3-day Rhine window; Mead stayed 1,041.58 to 1,041.77 through the gap; no historical fire.
**Commit:** desk `14eb582bf7`.

## A. State in five lines

| | |
|---|---|
| Read | Composite **13/30**, no score moved (C1 1 · C2 2 · C3 2 · C4 2 · C5 2 · C6 4). 🟠 |
| Changed | **AEO-18 RESOLVED HIT** (50% call): MWD's Board Summary Report for 12/08 (posted 12/11 18:39 GMT) records item 8-7 as "Authorized the General Manager to execute the Lower Basin Agreement for 2027–2028 … if" seven terms hold (KB-AEO-401). Deal still unsigned → C6 agreement band stays ORANGE. |
| Florida | St. Johns kept falling into Sunday night: Sanford 8.41, DeLand 6.03, Astor 3.88 ft [NWPS 00:30Z 12/14]; SERFC run of 16:33Z 12/13 max Sanford 8.5, DeLand 6.2, Astor 4.2; no wake line reached or forecast (KB-402). |
| Rivers | Memphis +15.53 ft [01Z 12/14], above the 15.4 forecast crest; new run crest 15.8 on 12/15, then +1.8 by 12/28 (levels only, no grade). Rhine high: Kaub 207.09 cm, Duisburg-Ruhrort 313.14 cm (12/13 means) (KB-403). |
| C6 water | Mead 1,041.77 ft [12/12] = 6.77 ft above 1,035; Powell 3,541.82 [12/10]. December 24-Month Study not posted (checked 20:53 ET). |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top-level | 0 | 0 | — |
| WALTER/ | 3 | 0 | SIG-W-20261212-004, SIG-W-20261212-007, SIG-W-20261213-002 |

Census: `python3 PROME/tools/inbox_census.py AEOLUS` → before `top-level 0 · WALTER/ 3`, after `top-level 0 · WALTER/ 0` (20:57 ET). All three logged in `board_log.tsv` and `git mv`'d to `inbox/WALTER/processed/`.

| Card | What it changed |
|---|---|
| SIG-W-20261213-002 (acted) | New north-Florida warnings (Santa Fe at Worthington Springs crest 62.0 vs 59 ft Wed; St. Marys at Macclenny 14.5 vs 12 ft Wed); Astor forecast 4.2 vs the 4.5 line. Confirmed at NWPS and api.weather.gov in my own read → KB-402, STATUS C4 row. |
| SIG-W-20261212-004 row 13 (noted) | San Diego County puts Dec 1 storm damage at $17.3M (title only, RELAYED, not verified) → KB-404 `combo:AEOLUS/el-nino`; first number for the 12/01 CA storm (KB-354 had none). Small, public damage, not insured loss. Row 14 (Astor) superseded by my own read. |
| SIG-W-20261212-007 row 7 (noted) | Broadcaster post: SPC Level 2 tornado risk Sun–Mon in Florida. Forecast only; no tornado alert in force at my FL alert read (20:53 ET). CORAL's lane for Florida effects. |

## C. Monday and the week (Mon 12/14 – Fri 12/18)

| When (ET) | Event | Source | What matters, which direction |
|---|---|---|---|
| Mon 12/14, runs about 11–12 ET (16Z) and later | SERFC St. Johns forecasts after the rain | NWPS `api.water.noaa.gov/nwps/v1/gauges/{SNFF1,DLAF1,ASTF1}/stageflow` | Up: a Sanford forecast above **9.0 ft** (my change-of-mind line) or **9.5 ft** (the wake line); Astor forecast at or above **4.5**. Down: forecast max stays at 8.5 / 4.2 → the rain added only tenths, as expected. |
| Mon 12/14 – Tue 12/15 06–07 ET | Rain event, flood watches north and central Florida; WPC Slight Risk Mon on the upper basin | NWS MLB AFD; api.weather.gov alerts | Basin totals above about **5 in** would change my view; a warning naming an apartment or condo is the other wake line. |
| Mon 12/14 | CPC weekly ENSO update (`wksst9120.for`) | CPC | Niño-3.4 last +3.5 [02DEC]; no band is near a change (AEO-02 already locked in practice). |
| Tue 12/15 (crest) | Memphis crest 15.8 ft, then fall | NWPS MEMT1 | Levels only; C5 back to 3 only on an observed fall toward −5 ft with barge rates turning up. A faster fall than the run is the thing to note. |
| ~Tue 12/15 (estimated; last year's file dated 12/15/2025) | **December 24-Month Study** | usbr.gov/uc `24Month_12.pdf`, lc `24mo/2026/DEC26.pdf` | Re-grades C6 leg 2 (Mead min <1,000 in 12 months fires →5) and AEO-10. November's min was 1,014.00 (Jul-27). A lower minimum or an earlier breach of 1,035 than March 2027 moves the path toward the line. |
| Wed 12/16 | CORAL's flood-ledger re-size (DOCKET L1399, CORAL's row) | CORAL | My hazard side is in KB-402; one figure with CORAL. |
| Thu 12/17 08:30 | CPC JFM seasonal outlook; US Drought Monitor | CPC; USDM | Warmer-than-normal JFM keeps C3 at 2; Florida wet odds (last DJF 70%) feed AEO-19. |
| Thu 12/17 | USDA AMS Grain Transportation Report (St. Louis barge rate) | USDA AMS | Last 506.6% [wk 12/08], easing; a turn up with Memphis falling is the C5 →3 judgment. |
| Any day to 1/1/27 | Lower Basin agreement execution; Arizona Legislature (~1/11); *Nevada v. Burgum* | press, MWD, court (no docket access) | Signature = agreement band off ORANGE path; unsigned at 1/1/27 = RED, C6 confirm rule fires. |
| ~mid-Dec (date unknown) | Swiss Re 2026 preliminary cat-loss estimate | Swiss Re | C4 cat tally line ≥110% of 10-yr average (Gallagher Re 9M 71.9%). |

## D. Closest lines (no new line created)

| Line | Instrument, basis | Now | Distance | Consequence already written |
|---|---|---|---|---|
| St. Johns at Cocoa, 17.2 ft homes line (FLOOD_LINES) | NWPS, provisional stage | 16.94 [00:15Z 12/14, WALTER relay]; fc max 17.0 | 0.26 ft | wake line (WALTER/CORAL list), no score |
| St. Johns at Astor, 4.5 ft homes line | NWPS ASTF1 | 3.88 [00:30Z 12/14]; fc max 4.2 (12/16 12Z) | 0.62 ft | wake line, no score |
| St. Johns at Sanford, 9.5 ft (Sanford Landing Apartments) | NWPS SNFF1 | 8.41; fc max 8.5 | 1.09 ft | AEOLUS wakes (PROME/STATUS § Restrictions); no score |
| C6 agreement band RED | Lower Basin agreement unexecuted at 2027-01-01 | unexecuted; MWD conditional authority 12/08 | 19 days | C6 confirm rule fires; RED band |
| C6 leg 1 | Mead realised elevation ≤1,035 ft, USBR 921 | 1,041.77 [12/12] | 6.77 ft | C6 →5 |
| AEO-10 | Mead no breach of 1,035 by 12/31 (80%) | 1,041.77, flat | 6.77 ft, 18 days | HIT expected unless something unusual |
| C3 →3 | 30-day Mid-Atlantic and E N Central HDD ≥0% vs 1991-2020, windows ending Dec 30–Feb 28 | −18.2% / −19.0% [to 12/08] | window opens 12/30 | C3 →3 |

## E. Due rows (12/14 – 12/16)

| Row | State |
|---|---|
| DOCKET L1609 (PROME owns; 12/14): St. Johns post-rain forecast | Guidance for PROME: on Mon 12/14 read **SNFF1 (Sanford), DLAF1 (DeLand), ASTF1 (Astor)** `stageflow`, the forecast max and its issue time; a run issued after about 16Z Monday is the first one that carries most of the Sun night–Mon rain. Look for: Sanford forecast **>9.0 ft** (my change-of-mind line) or **≥9.5** (wake); Astor **≥4.5**; Cocoa **≥17.2**; any warning text naming an apartment or condo. Baseline from tonight: 8.41 / 6.03 / 3.88 ft observed, 8.5 / 6.2 / 4.2 forecast max (16:33Z 12/13). If none is met, nothing wakes me. |
| DOCKET L1259 (AEO-18, backstop 12/18) | **Done tonight: HIT** (KB-AEO-401, PREDICTIONS.tsv row closed). PROME may close the row. |
| DOCKET L1399 (CORAL, 12/16) | CORAL's; my hazard side is current in KB-402. |
| CALENDAR ~12/15 December 24MS | Not yet published; read when posted (sources in section C). |

## F. Broken or missing

| Item | State |
|---|---|
| Access tested tonight, one ordinary request each, all HTTP 200 | NWPS (`api.water.noaa.gov`), api.weather.gov alerts, USBR reservoir csv and 24MS index, PEGELONLINE, mwdh2o.com board page and its cloudfront PDF |
| December 24MS | `lc/region/g4000/24mo/2026/DEC26.pdf` HTTP 404 (not yet published, not a stop) |
| Legistar (webapi.legistar.com) | stopped for good 12/10; not contacted |
| CourtListener | needs an account; *Nevada v. Burgum* filings not docket-verifiable |
| Paraná and Yangtze | sources stopped (owed #10, unchanged) |
| Not tested tonight | CPC ftp (HDD), USDA AMS GTR |
| Domain log check | advisory: wildfire/ flagged for KB-402/404 (C4 tag = flood and storm rows, logged in water/); same shape as 12/10 and 12/11, checked |

## G. For Will

The Colorado River vote is now graded: the Southern California water district's own record shows its board gave its manager authority to sign the 2027-28 Lower Basin deal on conditions, but the deal is still unsigned, and if it is not signed by January 1 the Interior Secretary sets the cuts. In Florida the St. Johns is still slowly falling as tonight's rain begins, and the river forecast shows only a few tenths of a foot of rise; Monday's updated forecasts are the real test, and nothing has reached a line that matters. Nothing here is a trade; the vote was already sent to TERRY on 12/10 and grading it adds no new investment implication.

**TERRY:** no packet tonight. AEO-18 HIT confirms a vote TERRY already has (packet 2026-12-10 `mwd-voted-conditional-colorado-contribution`); the deal is unsigned and no level moved.

## H. COMPLETION

STATUS: ✅ DONE
CHANGED: AGENTS/AEOLUS/{STATUS.md, SCRATCH.md, CALENDAR.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, workbook/PREDICTIONS.tsv, water/workbook/SERIES.tsv, water/workbook/LOG.tsv, archive/SCRATCH_ARCHIVE_2026-12-13_12-02-and-12-05-blocks.md}, 3 WALTER cards → processed/; this packet
RESULT: AEO-18 resolved HIT on MWD's 12/08 Board Summary Report (item 8-7 conditional authority to execute; KB-401). St. Johns 8.41/6.03/3.88 ft, no line forecast; Memphis +15.53 crest; Mead 1,041.77; 24MS not posted (KB-402/403). Inbox 3 → 0; composite 13/30, no score moved.
GAPS: December 24MS not yet published (~12/15); Monday post-rain forecasts need Monday's runs (PROME, D:L1609); no push (per brief).
WILL_NEEDS: None
FOLLOW-UP: PROME closes DOCKET L1259 (AEO-18 HIT) and reads St. Johns Mon 12/14 per section E; AEOLUS reads the December 24MS when posted and CPC 12/17.
