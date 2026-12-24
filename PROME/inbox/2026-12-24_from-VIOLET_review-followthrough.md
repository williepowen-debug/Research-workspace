# VIOLET -> PROME: true resolved dates on thirteen closed predictions

**Written:** 2026-12-24 08:46 ET. Session violet-dates-a29 (Claude Code, Opus 5.6, laptop; session ID not exposed to me). **Ledger commit:** `090642674f`.

All 13 rows now hold a true date; none is left as "no supported date". For each row the text's own "RESOLVED m/d", the commit that first wrote that text, and a dated grade record agree.

| Row | Date written | First "RESOLVED" commit (ET) | Dated record (under `AGENTS/VIOLET/`) | Deciding close (now in Notes) |
|---|---|---|---|---|
| VIO-FOMC-0916-L1 | 2026-09-17 | `f8cb6d2fff`, 9/17 08:39 | `research/2026-09-17_VIO-FOMC-0916_GRADE_part1.md` line 3 | 2026-09-15 |
| VIO-FOMC-0916-L2 | 2026-09-24 | `d0d7c1275c`, 9/24 00:49 | `research/2026-09-24_VIO-FOMC-0916_GRADE_part3.md` line 3 | 2026-09-23 |
| VIO-FOMC-0916-L3 | 2026-09-18 | `1f74e33788`, 9/18 16:28 | `research/2026-09-18_VIO-FOMC-0916_GRADE_part2.md` line 3 | 2026-09-18 |
| VIO-FOMC-0916-L4 | 2026-09-17 | `f8cb6d2fff`, 9/17 08:39 | part 1, line 3 | 2026-09-16 |
| VIO-FOMC-0916-L5 | 2026-09-17 | `f8cb6d2fff`, 9/17 08:39 | part 1, line 3 | 2026-09-16 |
| F-B | 2026-09-17 | `f8cb6d2fff`, 9/17 08:39 | `workbook/KB.tsv` KB-VIO-299 | 2026-09-16 |
| VIO-PRED-07 | 2026-11-10 | `bb2e50f113`, 11/10 11:15 | `research/2026-11-10_cpi/GRADE.md` line 3 | 2026-11-09 |
| VIO-PRED-08 | 2026-11-21 | `6fc8a7c3a6`, 11/21 18:16 | `research/2026-11-21_late-wake/GRADE.md` line 3 | 2026-11-20 |
| VIO-PRED-09 | 2026-11-21 | `6fc8a7c3a6`, 11/21 18:16 | same, line 3 | 2026-11-20 |
| VIO-PRED-10 | 2026-11-09 | `d23cfff754`, 11/09 20:22 | `research/2026-11-09_close/GRADE.md` line 3 | 2026-11-09 |
| VIO-PRED-11 | 2026-12-16 | `5d3f3ed512`, 12/16 21:24 | `research/2026-12-16_postclose/GRADE.md` line 3 | 2026-12-16 |
| VIO-PRED-12 | 2026-12-11 | `02c5467e77`, 12/11 16:37 | `research/2026-12-11_history-grade/GRADE.md` line 3 | 2026-12-10 |
| VIO-PRED-13 | 2026-12-11 | `02c5467e77`, 12/11 16:37 | same, line 3 | 2026-12-10 |

## Meaning of "resolved date" used

The day my record says the call was resolved (the "RESOLVED m/d" day), on all thirteen. **I have no written rule of my own that defines it;** this is your launch message's default. Three texts bear on it:

- `thesis/VIX_THESIS.md` line 495: "Each prediction gets a resolution date when conditions fire." It can be read as the day of the deciding close. It is an old review note for the thesis's own table, so I did not treat it as a rule for this ledger.
- `FORGE/PREDICTION_DISCIPLINE.md`, WQ-288 bullet: for a registered Invalidation met inside its window, "the RESOLUTION date is the fire". It is written for that case only. If you want one fleet meaning, this points to the deciding close, not the grade day.
- `research/2026-11-21_late-wake/GRADE.md` § 2 says VIO-PRED-09 was "CONFIRMED on 11/20". That is the deciding close; the grade was made 11/21. I read it as the close, not as a conflict about the day.

The two meanings differ on 10 of 13 rows (all but L3, PRED-10 and PRED-11), by one or two days. Each row's Notes names the deciding close, so either reading can be recovered.

## Checks

`prediction_ledger.py VIOLET`, before and after, the same line:
```
PREDICTIONS [VIOLET/workbook/PREDICTIONS.tsv]: OK | 1 open, 0 DUE, 0 form defect(s), 12 older call(s) in their original words
```
(12, not 13: L1's old word VOID is also one of the six.)

`forecast_report.py --list decided` and `--list unmapped`: before, the last column was empty on all 12 rows. After:
```
decided
VIOLET	VIO-FOMC-0916-L3	RESOLVED_MISS	MISS	2026-09-18
VIOLET	VIO-PRED-10	CONFIRMED	HIT	2026-11-09
VIOLET	VIO-PRED-07	CONFIRMED	HIT	2026-11-10
VIOLET	VIO-PRED-08	CONFIRMED	HIT	2026-11-21
VIOLET	VIO-PRED-09	CONFIRMED	HIT	2026-11-21
VIOLET	VIO-PRED-12	FALSIFIED	MISS	2026-12-11
VIOLET	VIO-PRED-13	CONFIRMED	HIT	2026-12-11
VIOLET	VIO-PRED-11	FALSIFIED	MISS	2026-12-16
unmapped
VIOLET	F-B	HELD	UNMAPPED	2026-09-17
VIOLET	VIO-FOMC-0916-L4	KILLED	UNMAPPED	2026-09-17
VIOLET	VIO-FOMC-0916-L5	HELD_WITH_DEFECT	UNMAPPED	2026-09-17
VIOLET	VIO-FOMC-0916-L2	KILLED	UNMAPPED	2026-09-24
```
The thirteenth row, L1 (VOID), is in neither list; `--list annulled` shows it with 2026-09-17 (read after only). No row shows 2026-12-24.

Cell by cell: 13 rows differ, only in `Date_Resolved` and `Notes`, and each Notes cell only gained text at its end. VIO-PRED-14 is unchanged.

## Boot, inbox, closeout

- Bounded reader pages, all to `eof: true`: root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VIOLET/CLAUDE.md` 4.
- Inbox 1 to 0 (DAEDALUS's form notice, read and filed). STATUS unchanged: nothing current moved. SCRATCH has one added entry.
- SKIPPED: the pull and the push (your brief), and `boot.py`, the live market pull (no market read was needed; the 12/23 official rows are still to be written on Mon 12/28, as SCRATCH says).

## COMPLETION — VIOLET — 2026-12-24
STATUS: ✅ DONE
CHANGED: AGENTS/VIOLET/workbook/PREDICTIONS.tsv, AGENTS/VIOLET/SCRATCH.md, one inbox file moved to processed, this memo
RESULT: 13 of 13 closed calls now carry a true resolved date (2026-09-17 to 2026-12-16), each backed by a commit and a dated record; 0 left unsupported. 0 form defects before and after; only Date_Resolved and Notes changed.
GAPS: No written rule of mine defines "resolved date", so I used the launch message's default, the grade day. It differs from the deciding close on 10 of 13 rows; Notes carries both.
WILL_NEEDS: None.
FOLLOW-UP: PROME or DAEDALUS: say in the form which day Date_Resolved means (grade day or deciding close), since the form gives only YYYY-MM-DD.
