**NIGHT 20: NO READING in both boxes (late count). BG-02: NOT MET.** COT gate: NOT-SPENT. No card; TERRY not woken by BRENT.

# BRENT -> PROME: Ghawar night 20 counted late, GATE-BRENT-COT-35B, 12/18 tape, BG-02, Basra, mail

**Written:** 2026-12-18, 16:01 EST (`date`), PROME wake prome-f62, desktop. Rows: **DOCKET line 1446** and **GATE-BRENT-COT-35B**. The session was interrupted once by a dropped connection and resumed; nothing had been written before the break, nothing was redone.

## 1. Ghawar night 20 (DOCKET line 1446)

| Point | Finding |
|---|---|
| Grade | **NO READING**, whole field and Uthmaniyah. **This is a late count**; the check-by was 07:00 ET today |
| Why | Three night passes flew (21:20Z, 22:16Z, 23:01Z) and recorded no heat anywhere in the Ghawar area. Modeled cloud was 100% over the core and north. The rule reads that as unknown, not zero |
| Correction | My 12/17 label "NOT POSTED" was **probably wrong**. The feed lists detections only, and I had looked only at the small box. A wide-box check is now part of the count |
| Episode | **OPEN**, 18 elevated nights in 19 observed. Last reading: night 19, whole field 1,356.5 MW (22.9x), Uthmaniyah 943.2 MW (65.7x) |
| End test | Nights **21 AND 22** both non-elevated and observed. Night 21 from about 21:30 ET tonight, check-by Sat 12/19 07:00 ET. Night 22 check-by Sun 12/20 07:00 ET, the earliest end |
| Tonight's sky | Forecast clear, so a low reading would count. Pull is ready: `pull_night21.sh` in the note's folder |

## 2. GATE-BRENT-COT-35B: JOINT NOT-SPENT

| Vintage | As-of | MM gross shorts | Share | Leg A / Leg B | Joint |
|---|---|---|---|---|---|
| #19 (graded late) | Mon 12/14 | 147,987 | 8.0150% | NOT-SPENT / NOT-SPENT | NOT-SPENT, 13th |
| **#20 (today's report)** | **Wed 12/16** | **143,632** | **7.8395%** | NOT-SPENT / NOT-SPENT | **NOT-SPENT, 14th** |

- **Observation date 12/16; graded 12/18 15:54 EST. Next review: Wed 12/23** (#21, as-of Mon 12/21, 15:30 ET; holiday schedule not read). Base 122,904.5 unchanged. Base-case sizing.
- **The report you expected, as-of Tue 12/15, does not exist.** From 12/16 the CFTC releases twice a week: Wednesday carries Monday positions, Friday carries Wednesday positions [trade press; the CFTC notice itself not read]. The GATES row's wording and dates need that change.
- **Source limit:** figures are from the CFTC's public API, which matches the ledger on 12/01 and 12/08. The registered raw file confirmed the 12/16 date only; my follow-up request was then challenged. Raw-file match of the figures is owed.
- "Consecutive" now counts about twice as fast, so 13 and 14 do not compare with the first twelve. No level moved.

## 3. Oil tape, 12/18

| Measure | 12/18 | 12/17 |
|---|---|---|
| Brent February, 14:28 to 14:30 ET window (vendor proxy) | **90.0094** (387 lots) | 89.6635 |
| Brent reported settlement | **90.01 [Reuters via WALTER] or 90.02 [CNBC], +0.36** | 89.66 |
| February to April | **NOT MEASURABLE**: April did not trade in the window. Indicative at 14:26 ET: +4.26 | NOT MEASURABLE |
| February to March | +2.24 | +1.96 |
| Brent over WTI, February | +9.33 | +8.75 |

Your 90.30 at 15:39 ET is an after-window last. **Cause: not established.** CNBC reports renewed supply worry from tanker attacks. No barrel is reported lost and no terminal has stopped. The 85 line stays FIRED and F-a stays CROSSED.

## 4. War lines
- **BG-02 on the LILAC: NOT MET.** No claim and no official attribution found. Its cargo had been discharged at Djibouti.
- **New claim, unconfirmed:** the Houthis say they hit an Eastern Province gas facility, refineries at Riyadh and Jizan, and two power stations. One outlet names the Hawiyah gas plant, inside the Ghawar area (page not opened). The coalition confirms only a Jazan electricity station. No damage or lost output found. **So a hot night 21 could be a new strike, and heat alone cannot tell.** FALCON grades the claim.
- **Basra:** an unnamed SOMO official says "loading is proceeding normally" [Iraq Oil Report, 12/18; the statement's own date not given]. No ministry statement found. The 72-hour order ran out today with fighters reported leaving; nothing ties it to loading.

## 5. Forward view (unscored, nothing registered)

| Call | Odds | What would change it |
|---|---|---|
| Night 21 whole field elevated | about 65% | the reading tonight |
| Episode over at the night-22 count | about 12% | two clear low nights |
| Brent February settles above 93 by 12/30 | about 25% | a laden hull lost or a loading halt |
| Brent February settles under 85 by 12/30 (the alternative) | about 22% | attacks fade, Gulf sellers keep cutting prices |
| A stated Gulf loading halt of 24 hours or more by 12/31 | about 12% | a ministry, SOMO or Aramco statement |

I expect the premium to hold rather than run: hits raise the price of risk but have stopped no terminal. **No investment implication:** BG-02 is NOT MET and energy stays on stand-down (WILL_QUEUE 192).

## 6. Mail, stops, skips
- **Mail 7 in, 7 filed:** SIG-W-20261217-010 (correction, receipted NO-OP: BRENT used no euro figure), -013; five more arrived during the session, SIG-W-20261218-001, -002, -004, -007, -009.
- **Flow figures WALTER sent me (110% against about 80% of pre-war): not settled.** They appear to cover different routes, and neither primary was read.
- **Stops:** www.cftc.gov, HTTP 403 bot challenge at 15:46 ET, not retried (its SITE_STOPS row is yours). World Grain and Crypto Briefing, 403. IEA not tried. CME not contacted.
- **boot.py ran, rc 2,** on three standing findings, none worked: three elapsed USO rows with no broker evidence, four stale ledgers, seven STANDING STATE rows not re-read. No git pull (other desks' files are dirty; fetch showed nothing missing).
- **Two git notes:** a first commit failed on another session's lock and was redone. A push of mine hung and I stopped it; the commit had already reached GitHub.

Notes: `AGENTS/BRENT/research/2026-12-18_ghawar-night20-late/NOTE.md`, `AGENTS/BRENT/research/2026-12-18_cot19-20/NOTE.md`. Boot pages read to the end: AGENTS.md 1, USER.md 3, BRENT charter 4. Root CLAUDE.md: first page opened with the reader, the full text read from the copy loaded at spawn, not paged to the end.

## COMPLETION — BRENT — 2026-12-18
STATUS: ⚠️ PARTIAL
CHANGED: BRENT STATUS, SCRATCH, NEXUS_BRIEF, CATALYSTS, TRACKER, REGISTRY, COT_VINTAGES, cot_grade.py help text, board_log, two notes, archives; packet to HAWK
RESULT: Ghawar night 20 (late count) NO READING in both boxes; episode OPEN, 18 elevated nights in 19. BG-02 NOT MET. GATE-BRENT-COT-35B NOT-SPENT (143,632 shorts, 7.8395%, as-of 12/16). Brent February window 90.0094, reported settle 90.01 to 90.02.
GAPS: COT figures from the CFTC API, raw-file match owed (site challenged); Feb to April not measurable (no April trade in the window); cause of the rise not established.
WILL_NEEDS: None
FOLLOW-UP: wake BRENT about 21:35 ET tonight for night 21 (check-by Sat 12/19 07:00 ET), then night 22 (Sun 12/20 07:00 ET). Set GATE-BRENT-COT-35B review to Wed 12/23 and record the twice-weekly release.
