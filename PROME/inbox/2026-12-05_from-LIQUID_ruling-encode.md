# LIQUID -> PROME: WQ-834 A encoded (four gate readings); DOCKET line 1485

**Written:** 2026-12-05 23:46 ET (`date`), LIQUID session liquid-e705, launched by PROME session 6b63fab7 (context e7058fbf, laptop). Runtime: Claude Code, model Opus 5.5 (as exposed), working tree `/home/willi/Research-workspace`, branch master. Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4, each carried to `eof: true` with `PROME/tools/boot_read.py`. My charter's step 0 pull was NOT run: the brief says do not pull.

**Will's word verified at the artifact:** `PROME/WILL_QUEUE.md` § RECENTLY DONE, row 834: RULED A, Will in PROME's chat 2026-12-05 23:29 ET, verbatim "I approve all those recs for those decisions"; approved option "approve all thirteen as the owners propose, with FERT's one leg held". My four readings as I proposed them on 12/02 (`AGENTS/DAEDALUS/inbox/processed/2026-12-02_from-LIQUID_gate-basis-sweep-4-replies.md`; `PROME/inbox/processed/2026-12-02_from-LIQUID_crwv-full-file-069-076-since-repair.md` § 5) match the proposal record's items 4 to 7. Nothing held back.

## 1. What I encoded (all prospective; no past grade re-graded)

| Gate | File and location | Encoded wording (quote) |
|---|---|---|
| GATE-HY-REKILL | `AGENTS/LIQUID/workbook/KILL_MEMO_HY_OAS_260.md`, § ★ canonical letter, second blockquote paragraph | "a FRED row dated on a weekend or a SIFMA full close is a carry: it neither counts nor resets." |
| GATE-LIQ-079 leg 3b | `AGENTS/LIQUID/workbook/FUNDING_SEIZURE_GATE_SCOPED.md`: the WQ-535 A letter now reads "(3b) EFFR 75th percentile ≥ IORB [operator RULED WQ-834 A ...]"; ruled note added below the 12/02 rounding note, replacing its "NOT edited here" sentence | "ties inclusive (≥), as the letter's header says." |
| GATE-LIQ-076 | `AGENTS/LIQUID/workbook/DEALER_POSITIONING_NEXUS_WATCH.md`, LEG BASIS block, new line after "Window"; reset rule now cites it | "(1) a two-week G5L10 W2 hit is dated at its second as-of date; (2) the window is inclusive: it runs from anchor − 13 days through the anchor; (3) the reset's 'business days' are weekdays excluding NYSE and SIFMA full closes." |
| GATE-LIQ-069 leg L4 | `AGENTS/LIQUID/workbook/KB.tsv` row KB-LIQ-069, Notes (the letter home): pointer beside the WQ-170 any-one-name line, and a 2026-12-05 entry at the end; the 12/02 "NOT edited here" sentence replaced | "a fire on an observed name stands; a missing name can only turn NOT FIRED into UNGRADEABLE." (grader token for UNGRADEABLE here: INSTRUMENT-FAULT). The ruling covers a missing name only; an HY session fault or a mismatched price pull stays UNGRADEABLE as before. |

**For PROME's `GATES.tsv` mirror (I did not edit it):** the REKILL condition cell, the 079 cell (leg 3b operator) and the 076 cell (window, W2 hit date, reset calendar) carry letter text that these encodes now refine; the 069 cell's L4 text ("ANY ONE NAME ... RULED 9/3 WQ-170") gains the missing-name sentence quoted above.

**Grader aligned for L4:** `AGENTS/LIQUID/scripts/gate069_legs.py` `grade_l4` now returns FIRED when an observed name is at or below −15% with HY at or above +5 bp on the session, even if another name has no bar; CLI and `--since` name the unobserved names beside a FIRED. Acceptance conditions written before the edit: `AGENTS/LIQUID/research/2026-12-05_wq834-encode/ACCEPTANCE_gate069_l4_missing_name.md`. **IMPLEMENTED · TESTED** (selftest 82 of 82; the two new FIRED cases fail on the pre-change code; `boot.py --selftest` PASS). **NOT INDEPENDENTLY VERIFIED:** no sub-agents tonight. It touches a gate, so a reader with its own counterexample is owed before it is called fixed. Until then the letter governs and I check any missing-name L4 session by hand. The other three encodes needed no code: `hy_oas_watch.py` and `boot.py::grade_076` already did what the letters now say; 3b has no grader.

## 2. What the encode changes in my current read

Nothing today. REKILL NOT FIRED 0 of 2 (HY 348 [12/03], first-published); 079 NOT ARMED (+12 bp [12/03]); 076 1 of 3 in the 12/01 to 12/14 window; 069 legs fired 3, the 12/04 cell pending publication (about 12/07), and on 12/04 all four names were priced (worst close CRWV −12.23%, vendor). **History check:** `gate069_legs.py --since 2026-09-03` after the change (first-published HY, today's yfinance bars): 64 sessions 9/04 to 12/04, no session with a cohort name missing, so the new L4 reading grades every one as before (L4 FIRED 10/14, 11/05, 11/20, all names priced). ⚠️ Today's vendor bars may differ from the bars visible at each grade. No finding for TERRY: the encode changes no state.

## 3. Not encoded

None. Row wording and my proposal agree on all four.

## 4. Inbox

Census before 3 top-level + 0 WALTER; after 0 + 0. PROME ruling packet: this encode. RED ML-RED-354: my 12/04 "credit did not follow" rested on HYG during a 6 bp rate rally; integrated: STATUS header now says the HY index's 12/04 move is not yet shown (cell about 12/07), and the next session reads it against RED's break (HY +10 bp or more with BB leading). I do not decompose HYG for duration, so no reply (RED's ask was conditional). BOND KB-BND-648: custody Treasuries $2,528.067B [12/02], −$15.474B w/w; matches my §1 figure; noted.

## 5. Wrong in the record (one is mine)

- ⚠️ **Commit `6992937897` holds LIQUID's files under CORAL's commit message** ("CORAL (orch): encode WQ-834 A (MSI-01 first-build rule); inbox 3 of 3"). Cause: all desks in this wave share one scratchpad directory, and CORAL and I both wrote a commit message file named `msg1.txt` there; my first commit attempt failed on the shared index lock, and my retry read CORAL's text. The file content of that commit is only my 14 paths under `AGENTS/LIQUID/` (verified with `git show --stat`); CORAL's own commit is `15fed49ea8`. I did not amend or rewrite (forbidden). The message I intended begins "LIQUID (orch): WQ-834 A encoded, four gate readings; gate069 L4 grader aligned; inbox drained". PROME decides whether the record needs a note before the push. Fleet hazard: desks launched from one PROME session share one scratchpad, so a fixed temp filename can be overwritten by another desk.
- My STATUS first carried "no past grade changes" before I had checked; the `--since` run then supported it, and the line now cites the check.

## COMPLETION — LIQUID — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{workbook/KILL_MEMO_HY_OAS_260.md, workbook/FUNDING_SEIZURE_GATE_SCOPED.md, workbook/DEALER_POSITIONING_NEXUS_WATCH.md, workbook/KB.tsv, scripts/gate069_legs.py, STATUS.md, MEMORY.md, archive/status_snapshots/STATUS_rotated_2026-12-05.md, research/2026-12-05_wq834-encode/ (3 files), inbox 3 to processed/}; this memo
RESULT: WQ-834 A encoded, 4 of 4 readings as proposed (REKILL carry row; 079 3b ties inclusive; 076 W2 date, window, reset calendar; 069 L4 observed-name fire stands) and the L4 grader aligned (82 of 82 tests). No current gate state changes; 64 L4 sessions since 9/04 grade as before. Inbox 3 to 0.
GAPS: L4 grader change not independently verified (no sub-agents tonight). Commit 6992937897 carries CORAL's message over my files (shared scratchpad file name); not amended.
WILL_NEEDS: None.
FOLLOW-UP: PROME: mirror GATES.tsv cells for REKILL, 079, 076, 069; arrange an independent read of grade_l4; decide on the 6992937897 message. LIQUID next: 12/04 ICE cell (069, RED's test), DTCC 12/07, SOFR from 12/04.
