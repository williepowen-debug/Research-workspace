# WILL_QUEUE 842 PROPOSAL: trim PROME's own charter (`PROME/CLAUDE.md`), one batch

**Written:** 2026-12-04 20:05 ET (`date`), PROME (context 579be1f8, laptop). DOCKET line 919. **Not ruled. No charter edit before Will's word** (the charter is ask-first; trim-batch class, `PROME/CLAUDE.md` § Session Process Controls, Review budget, WQ-701 D).

## Why this is in front of Will
The charter is over its rotation trigger and has been since 2026-11-04: measure it with `python3 PROME/tools/measure.py PROME/CLAUDE.md` (28,021 B at this writing) against the whole-read budget of 32,550 B (root `CLAUDE.md` § Data Hygiene; rotate at 75%, 24,413 B; stop under 70%, 22,785 B). Nothing fails: it is under the budget. What is left in it is almost all operative rules, so a history-only trim cannot reach the stop line.

## Option A (PROME recommends): the history-only batch below, and the row closes
Eleven deletions, 1480 B, each a substring removed and nothing else changed. Result about 26541 B (the instrument's reading after the edit governs), still above the rotation trigger. Will's ruling would also say: the charter stays where it lands, and the rotation flag on it is accepted until it nears the 32,550 B budget, which stays binding and metered.

| # | Where | Bytes | Text removed (between « ») | Where the rule still stands, or that it states none |
|---|---|---|---|---|
| T1 | Header, Updated line | 276 | «Prior: 2026-11-12 (WQ-679 A: eight trims, history and duplicates out, Boot step 3 now defers to root's dirty-tree rule; record `proposals/2026-11-12_wq679-RULED.md`. Same day, WQ-678 A item A3: force-push is never, § Ask First; record `proposals/2026-11-12_wq678-RULED.md`).» | States no rule: edit history. The same line keeps `git log -p -- PROME/CLAUDE.md`. The force-push rule itself stays in § Ask First and in root `CLAUDE.md`. |
| T2 | Spawn default | 75 | «; original grant: `PROME/proposals/2026-08-22_dark-owner-doorbell-RULED.md`» | States no rule: a record pointer. `PROME/AUTONOMY.md` names the same record, and the sentence keeps its pointer to AUTONOMY. |
| T3 | Aged ACTION paragraph, last sentence | 177 | «Ruling records: `PROME/proposals/2026-09-05_spawn-driver-RULED.md`, `2026-09-10_wq206-aged-action-rule-RULED.md`, `2026-09-10_wq221-aged-waits-rule-RULED.md` in that directory.» | States no rule: record pointers. The WQ numbers stay in the paragraph; the spawn-driver record is named in `PROME/AUTONOMY.md`. |
| T4 | Done without asking, opening | 96 | «Rulings: `PROME/proposals/2026-10-01_wq348-approval-inventory-RULED.md` and its WQ-361 repair.» | Duplicate: the same record is named again in the C5 sentence of the same paragraph, which stays. |
| T5 | C5 | 108 | «*"I just dont need to be told multiples times a day that I have puts expiring today. Im thoroughly aware"*;» | States no rule: Will's words behind the pause. The pause, its date and the pointer to `USER.md` § No expiry nagging stay. ⚠ The quotation is NOT in `USER.md` word for word; it stays in git history and in the 2026-10-20 records. |
| T6 | C6 | 109 | «(WQ-667 B, Will 2026-11-10 13:59 ET, verbatim *"667 B"*; record `PROME/proposals/2026-11-10_wq667-RULED.md`)» | States no rule: provenance. "WQ-667 B, Will 2026-11-10" stays twice in the two paragraphs above it; the record is named in `PROME/AUTONOMY.md`. |
| T7 | C8 | 158 | «, Will to WALTER 2026-10-04 ~20:00 ET, verbatim *"WQ-369 yes"*; committed relay 8a2dbfa65; AUTONOMY change log 2026-10-04 row; encoded 2026-10-23 under WQ-508» | States no rule: provenance. "(WQ-369)" stays; the relay commit is in `PROME/AUTONOMY.md`. |
| T8 | C8 | 86 | «First applications 2026-10-08 (AEOLUS · CORAL · BRENT; `PROME/state/ORCH_LOG.tsv`).» | States no rule: history. |
| T9 | C9 | 172 | «, Will 2026-10-29 09:31 ET, verbatim *"okay approve go ahead and make these changes now if you can"*; record `PROME/proposals/2026-10-29_wq538-c9-fire-commissions-RULED.md`» | States no rule: provenance. "(WQ-538)" stays; the record is named in `PROME/AUTONOMY.md`. |
| T10 | C10 to C13 | 108 | «, Will 2026-11-11 11:48 ET, verbatim *"673-A appreoved"*; record `PROME/proposals/2026-11-11_wq673-RULED.md`» | States no rule: provenance. "(WQ-673 A)" stays; the record is named in `PROME/AUTONOMY.md`. |
| T11 | Session Process Controls, Standing | 115 | «(The WQ-299 freeze lapsed 2026-10-25 and was retired under WQ-549 A: `PROME/proposals/2026-10-30_wq549-RULED.md`.)» | States no rule: a lapsed freeze. ⚠ Not named in `PROME/AUTONOMY.md`; the record file itself and git history keep it. |

Review if ruled: ONE blind result read (trim-batch class), then the edit stands or the reader's blocking finding is fixed once.

## Option B: A, plus three procedure blocks moved out verbatim
Moves 4478 B more, leaving a one-line pointer each (about 170 B): line 68, Desk-spawn preflight; line 69, Repair-completion discipline; line 70, Spawn-closeout discipline. Destinations: the preflight to `PROME/ORCHESTRATION_PLAYBOOK.md`, the spawn-closeout rule to `PROME/CLOSEOUT.md`, the repair rule to `PROME/tools/tests/README.md`. Result about 22573 B, under the stop line.
- ⚠ These are the ONLY home of three live rules, so this is not the trim-batch class: it takes a plan read and a result read.
- ⚠ A rule moved out of the file that is always loaded is easier to miss. The preflight guards against two sessions writing one desk; the spawn-closeout rule exists because desks went dark unasked. PROME's own record (memory note `finding_guard_correctness_and_wiring_are_independent`) is that its rules stop firing when they move away from where the work happens.
- ⚠ `PROME/ORCHESTRATION_PLAYBOOK.md` is already large (measure it); PROME reads one section of it at boot.

## Option C: leave the charter as it is
No edit. The row closes on Will's word that the rotation flag is accepted. The 276 B of edit history in the header stays.

## What PROME could not settle
- Whether the 75% rotation trigger was meant to bind a file made of rules and not history. READ_CAP's text says the owner rotates by moving dated history out; this file has about 1480 B of it.
- The charter's own "target under 20,000 B" sentence (§ Session Process Controls, Standing) says the target "measures the pass and licenses nothing". No option here reaches it.
