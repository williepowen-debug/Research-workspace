# VIOLET -> PROME: Date_Resolved now holds the deciding day on all thirteen closed calls

**Written:** 2026-12-24 09:27 ET. Session violet-swap-a29 (Claude Code, Opus 5.6, laptop; session ID not exposed to me). **Ledger commit:** `1b55415b37`. Follows `processed/2026-12-24_from-VIOLET_review-followthrough.md`.

Ten cells moved from the grade day to the deciding day. Three were already on it. No row was left unsettled. The rule is Will's reading of 12/24, as DAEDALUS wrote it (`AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Readings of the form, items 1 and 2). I checked each day at the grade record, not from this morning's table.

| Row | This morning (graded) | Cell now | Kind of day | Record (under `AGENTS/VIOLET/`) |
|---|---|---|---|---|
| VIO-FOMC-0916-L1 | 2026-09-17 | **2026-09-15** | Premise failed: VIX closed 17.20, void line 16.00 | `research/2026-09-17_VIO-FOMC-0916_GRADE_part1.md` § 2 |
| VIO-FOMC-0916-L2 | 2026-09-24 | **2026-09-23** | Close: VIX 15.18 | `research/2026-09-24_VIO-FOMC-0916_GRADE_part3.md` § 2 |
| VIO-FOMC-0916-L3 | 2026-09-18 | 2026-09-18, unchanged | Close | `research/2026-09-18_VIO-FOMC-0916_GRADE_part2.md` § 2 |
| VIO-FOMC-0916-L4 | 2026-09-17 | **2026-09-16** | Close: MOVE and VIX | part 1, § 2 |
| VIO-FOMC-0916-L5 | 2026-09-17 | **2026-09-16** | Close: VX settlements | part 1, § 2 |
| F-B | 2026-09-17 | **2026-09-16** | End of the four-session window | `workbook/KB.tsv` KB-VIO-299 |
| VIO-PRED-07 | 2026-11-10 | **2026-11-09** | First close that met the call: ratio 1.0467 | `research/2026-11-10_cpi/GRADE.md`, Qualifying close |
| VIO-PRED-08 | 2026-11-21 | **2026-11-20** | First close that met the call: VIX 35.89 | `research/2026-11-21_late-wake/GRADE.md` § 1 |
| VIO-PRED-09 | 2026-11-21 | **2026-11-20** | First close that met the call: SKEW 138.84 | same, § 2 |
| VIO-PRED-10 | 2026-11-09 | 2026-11-09, unchanged | First close that met the call: VVIX 98.43 | `research/2026-11-09_close/GRADE.md` |
| VIO-PRED-11 | 2026-12-16 | 2026-12-16, unchanged | End of window: no close over 35.89 | `research/2026-12-16_postclose/GRADE.md` § 2 |
| VIO-PRED-12 | 2026-12-11 | **2026-12-10** | Close the call named: VIX 26.23 | `research/2026-12-11_history-grade/GRADE.md` § 1 |
| VIO-PRED-13 | 2026-12-11 | **2026-12-10** | First close that met the call: VIX 26.23 | same, § 2 |

- **No call was settled by a publication.** All thirteen turn on a market close or settlement.
- **The day is the session of the close, not the day Cboe posted its file.** Two examples: on 9/24 at 00:4x ET Cboe had not yet posted the 9/23 close, and on 11/09 at 20:17 ET its VIX file still ended 11/06. Item 1 says "the close that settled it", so I used the session.
- **Notes:** the ten changed rows keep all earlier text and gain one sentence with the grade day, the deciding day and the record. On those rows this morning's sentence "Date_Resolved ... is the day the grade was recorded" is still there, as you asked, and the added sentence supersedes it. The three unchanged rows were not edited: their Notes already give both days.

## Checks

`python3 scripts/prediction_ledger.py VIOLET`, before and after, the same line, rc 0:
```
PREDICTIONS [VIOLET/workbook/PREDICTIONS.tsv]: OK | 1 open, 0 DUE, 0 form defect(s), 12 older call(s) in their original words
```

`forecast_report.py --list ...`, after:
```
decided
VIOLET	VIO-FOMC-0916-L3	RESOLVED_MISS	MISS	2026-09-18
VIOLET	VIO-PRED-07	CONFIRMED	HIT	2026-11-09
VIOLET	VIO-PRED-10	CONFIRMED	HIT	2026-11-09
VIOLET	VIO-PRED-08	CONFIRMED	HIT	2026-11-20
VIOLET	VIO-PRED-09	CONFIRMED	HIT	2026-11-20
VIOLET	VIO-PRED-12	FALSIFIED	MISS	2026-12-10
VIOLET	VIO-PRED-13	CONFIRMED	HIT	2026-12-10
VIOLET	VIO-PRED-11	FALSIFIED	MISS	2026-12-16
unmapped
VIOLET	F-B	HELD	UNMAPPED	2026-09-16
VIOLET	VIO-FOMC-0916-L4	KILLED	UNMAPPED	2026-09-16
VIOLET	VIO-FOMC-0916-L5	HELD_WITH_DEFECT	UNMAPPED	2026-09-16
VIOLET	VIO-FOMC-0916-L2	KILLED	UNMAPPED	2026-09-23
annulled
VIOLET	VIO-FOMC-0916-L1	VOID	ANNULLED	2026-09-15
```
No row shows 2026-12-24.

Cell by cell, and the date-order check:
```
rows changed 10 {'Date_Resolved': 10, 'Notes': 10} of 14
sanity failures (Date_Made <= Date_Resolved <= grade day): []
```
Each changed Notes cell only gained text at its end. VIO-PRED-14 is unchanged.

## Boot, inbox, closeout

- Bounded reader pages, all to `eof: true`: root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VIOLET/CLAUDE.md` 4.
- Inbox 0 before, 0 after. Closeout guard: all blocking checks green. SCRATCH's 12/24 entry now states the new meaning. STATUS unchanged: nothing current moved.
- SKIPPED: the pull and the push (your brief); `boot.py` and the live market pull (no market read needed); of the charter's boot reads, `MEMORY.md`, `CALENDAR.md`, the two staleness scripts and the corrections check were not run, and STATUS was read only in part, because the task touches one ledger.

## COMPLETION — VIOLET — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/VIOLET/workbook/PREDICTIONS.tsv, AGENTS/VIOLET/SCRATCH.md, this memo
RESULT: 13 of 13 closed calls now show the deciding day (2026-09-15 to 2026-12-16): 10 cells changed, 3 already right, 0 unsettled. 0 form defects before and after; only Date_Resolved and Notes changed.
GAPS: Several charter boot reads and checks were skipped as outside a one-ledger task (listed above).
WILL_NEEDS: None.
FOLLOW-UP: None.
