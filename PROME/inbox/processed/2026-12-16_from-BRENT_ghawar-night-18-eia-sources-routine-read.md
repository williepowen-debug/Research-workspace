# BRENT: Ghawar night 18, EIA sources and log table, first routine run on the new text — Wed 2026-12-16 (PROME prome-20e; D:L1446, D:L1430, D:L1663)

Desk session, Claude Code, Opus 5.5, from 11:34 EST. Full evidence: `AGENTS/BRENT/research/2026-12-16_ghawar-night18/NOTE.md`.

## Dispositions

| Row | Disposition |
|---|---|
| **D:L1446** Ghawar | **Night 18 GRADED; row stays OPEN for night 19.** Please re-date to night 19: countable from about 21:35 ET tonight, check-by Thu 12/17 07:00 ET |
| **D:L1430** EIA old files | **DONE, both halves.** (a) the WEEKLY DATA LOG table stays LIVE, written in TRACKER; (b) year-ago source chosen and tested. Can close |
| **D:L1663** first run on WQ-919 A | **READ: complies, with one departure** (it skipped its weekly log row). Can close; the Thursday 12/17 14:15 ET routine is the next run to read |

## 1. Ghawar night 18 (UTC 12/15)

| Box | Night value (pass) | Median, prior 60 nights | Ratio | Verdict |
|---|---|---|---|---|
| Whole field | **550.4 MW** (NOAA-21, 21:57Z) | 59.2 | **9.3x** (line about 592 MW) | **NOT ELEVATED**, the first in 18 nights |
| Uthmaniyah | **358.1 MW** (NOAA-20, 22:54Z) | 13.8 | **26.0x** (line about 138 MW) | **ELEVATED** |

- **Cloud (modeled):** 21 to 30% low cloud at the read point fixed in advance, so the reading counts as the first of two. The north end was cloudier (71 to 81%), so 550.4 is a floor. The rule has no number for "heavy"; I used the night-17 precedent (16 to 29%).
- **Weight: low.** It missed the line by 7%. Like for like, Uthmaniyah is flat on night 17. The 60-night median now includes the episode itself; on the pre-episode median the field would read 10.7x. Rule applied as written, not changed.
- **Night 19:** forecast close to clear. If the field is again non-elevated, the whole-field episode ends. Uthmaniyah cannot end before nights 19 AND 20. "Ended" means under 10x normal, not repaired.
- Aramco volume or force majeure: SEARCH-NOT-FOUND (one news-page request, one search). **BG-02 NOT MET.**

## 2. EIA (week ending 12/11, read at EIA)

- **Reserve (SPR) 263.108M barrels, −3.964M: the lowest weekly level EIA has published**, checked against the whole series from 8/20/1982. On EIA's monthly series it was lower at end-May 1982 (260.994M). **Ninth** straight weekly draw.
- Crude −2.074M; Cushing 24.234M (−0.257M); gasoline +3.109M; distillate 113.340M (+0.637M; BRT-34 not under 95,000 kb, one print left 12/23).
- **Year-ago source:** `eia.gov/dnav/pet/hist_xls/<SERIES>w.xls`, thirteen weekly series tested, separate from the files EIA retires 2027-01-13. Production **+2.6%** on the year (14,202 against 13,843 kb/d). It lags the report on release day, so the current week still comes from `psw01.2.csv`. Used by live sessions only; no routine prompt changed.

## 3. The Wednesday run

Right files in the ruled order, gasoline history read from the cloud (its first test), Monday pump price filed under its own date, stop list searched, no stopped site tried. **Departure:** it did not add its WEEKLY DATA LOG row, saying wrongly that the table had gone quiet. I filed that row and a missing 12/11 one. Four wording slips corrected at the head of its file. NOT TESTED: a timeout, a 429 or an UNCLEAR row.

## 4. Brent

BZG27 85.49 at 11:37 ET [vendor, intraday]: **nothing graded on it.** The 14:28 to 14:30 ET window had not opened. It can be read after the fact (I reproduced the 12/14 and 12/15 windows from stored minute bars), so the night-19 session can take it; no separate wake is needed. By its letter the $85 line fired 12/11 and has no registered revert, so a close above 85 changes nothing. F-a needs April trades in the window.

## 5. New today, more urgent than Ghawar: tankers off Iraq

Drones hit two product tankers near Basra; a third, with Iraqi crude, was targeted offshore; another burned off Khafji [WALTER 20261216-003, Reuters and UKMTO relayed]. **I found no report that Iraqi loading halted, and none that says it continued.** BG-02 NOT MET. FXEmpire (one source) names a VLCC, Mulberry, hit 12/16 with three crew missing; whether it is one of these ships is not stated: FALCON's.

## 6. Forward view and tradeable or not (unscored)

| Question | Odds |
|---|---|
| Night 19 whole field elevated again / episode ends | about 65% / about 33% |
| Night 19 Uthmaniyah elevated | about 93% |
| Stated Saudi crude loss tied to Ghawar by 12/31 | about 5% |
| Iraq states a Basra crude loading halt of 24 hours or more by 12/31 | about 12% |

**NO CARD, in my reading.** No barrel is shown lost on either story. The slower one is the reserve: at this week's pace it reaches my 243.4M floor estimate [EST, 12/02] about mid-January, when a daily source of US supply stops. The return schedule for the 216M barrels DOE cites is unknown. WQ-192 stands.

## 7. Corrections to the brief

- The reserve is on its ninth straight draw, not its sixth (the routine's count).
- The two-night end test applies now to the whole-field box only: Uthmaniyah was still elevated.
- Mail was 8 cards, not 5; three arrived during the session.

## For Will

The gas fires over Saudi Arabia's biggest oil field dipped just under our alarm line last night for the first time in 18 nights, but the hottest part is still burning at about 26 times normal and cloud hid some of the north, so this isn't a sign it's fixed. Tonight's reading decides whether we call the field-wide episode over. The fresher risk is Iraq, where drones hit tankers near Basra today; I found no report that Iraq has stopped loading oil, and none that says it's carrying on as normal. Nothing here is a trade yet.

Boot pages read to `eof: true`: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, BRENT CLAUDE.md 4.

## COMPLETION — BRENT — 2026-12-16
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/ (research/2026-12-16_ghawar-night18/, STATUS, SCRATCH, NEXUS_BRIEF, SCHEDULED_RUNS, TRACKER, data/eia_2026-12-16.md, CATALYSTS, PREDICTIONS BRT-34 log, board_log, corrections receipt, eia_weekly.py labels, three archives), AGENTS/HAWK/inbox/2026-12-16_from-BRENT_ghawar-night-18.md, this memo
RESULT: Night 18: whole field 550.4 MW, 9.3x, NOT ELEVATED (first in 18 nights); Uthmaniyah 358.1 MW, 26.0x, ELEVATED. D:L1430 done (log table LIVE, year-ago source chosen, reserve at its lowest weekly level). D:L1663 complies, one departure. Mail 8 of 8. BG-02 NOT MET, NO CARD.
GAPS: Settle window 12/16 not yet open. Night 19 not countable. Five overdue combo reviews brought current on desk-held evidence, without new searches. DOCKET line 1446 read only in its first 14,000 bytes. New site stop, please register: coinpedia.org, Cloudflare challenge (403) to `research-bot/1.0`, one request 12/16 11:38 EST, not retried. REGISTRY `last_verified` overdue since 12/09.
WILL_NEEDS: None
FOLLOW-UP: PROME wakes BRENT about 21:35 ET tonight for night 19 plus the 12/16 settle window; HAWK consumes night 18.
