# Report: the four PMAIL follow-ups

**Written:** 2026-12-24 13:55 ET; updated 2026-12-24 13:59 ET for Amendment 1, 2026-12-24 14:02 ET for Amendment 2, 2026-12-24 14:12 ET for Amendment 3 (all `date`). **Contract:** `ACCEPTANCE_pmail_followups_2026-12-24.md` with its Amendments 1 to 3. **State: all conditions IMPLEMENTED and TESTED by their builder. An independent reader checked the build up to Amendment 2 (`PROME/reports/2026-12-24_reader-ledger_pmail/RESULT_LEDGER.md`: 4 WRONG, 11 WEAK, 21 AGREE); the fixes for its four WRONG rows (F1 to F5, last section) are not independently checked.**
Changed: `PROME/tools/pmail.py`, `PROME/tools/inbox_census.py` (the action test, and one optional parameter on `load_delivery`), `test_pmail.py` (12 tests added), `test_action_forms.py` (17 tests and one footprint function added). New: this report.

## Found by the first build, RESOLVED by Amendment 1

Kept as the record of what was found. Items 1 and 2 describe the first build, not the tool as it stands: R4.3 is now built, and R2.2 merges by sender and file name again and marks `subjects differ`. Item 3 stands as declared.

| # | What | Why it matters |
|---|---|---|
| 1 | **R4.3 conflicts with R4.4 and was not built.** R4.3 wants `ACTION BOND: none required; … ACTION TERRY: tradeability read` to be ACTION for TERRY. The existing test `test_l7_start_of_line_only` asserts that `ACTION HAWK: none. ACTION SAM: do` is NOT action for SAM. It is the same shape, and R4.4 forbids editing that test | The HANS file of 11/18 still reads no action for TERRY |
| 2 | **R2.2 splits 520 of the 637 packet groups that have more than one copy.** Senders write the recipient into the subject line (`DAEDALUS → CARL — sweep findings`), so one packet sent to 29 inboxes now shows as 29 rows | Built as written. It undoes most packet merging: 44 of the 53 multi-copy groups dated 12/17 or later split |
| 3 | **R3 marks no card today: 0 of 113 unfiled lane cards are in the recipient's own board log.** | The defect R3 describes has no live case at this hour. The matcher does work: 10,440 of 11,089 FILED cards are found in their desk's log |

**Smallest change that unblocks 1:** let R4.4 except the last case of `test_l7_start_of_line_only` (expected value False becomes True). A scratch version of R4.3 (a later `ACTION <label>:` on a line that starts with an ACTION form, its label opening with a known desk, tested by the same `_asks_desk`) fails that one case and no other of the 17 in the file. On the live tree it adds exactly 1 ACTION file, the filed HANS file, and removes none.

**On 2, measured and not built:** comparing subjects with desk names left out would split 221 groups instead of 520.

## Conditions

| # | State | Shown by |
|---|---|---|
| R1.1 | MET | `test_r1_1_role_from_the_delivery_log` |
| R1.2 | MET | `test_r1_2_the_log_is_read_once` |
| R1.3 | MET | `test_r1_3_unreadable_log_is_said` (absent, empty, wrong columns; TSV on stderr) |
| R1.4 | MET | `test_r1_1_role_from_the_delivery_log` (a top-level packet and a direct message with log rows keep their own role) |
| R1.5 | MET | table below |
| R2.1 | MET | `test_r2_1_between_merges_and_copies_flag` |
| R2.2 (Amendment 1) | MET | `test_r2_2_r2_3_r2_4_same_name_two_subjects`, `test_r2_2_desk_names_do_not_make_subjects_differ` |
| R2.3 | MET | the first of these: `<path>  +2 more: --copies` |
| R2.4 | MET | same test |
| R2.5 (Amendment 1) | MET | table below |
| R3.1 | MET | `test_r3_1_r3_2_logged_state` |
| R3.2 | MET | same test (an archived log and one two directories down do not count) |
| R3.3 | MET | `test_r3_3_unfiled_and_unlogged`; the stats form in the R3.1 test |
| R3.4 | MET | `test_r3_4_legend_and_tsv_column`. A listing with no rows prints no state, so no legend |
| R3.5 | MET | `test_r3_5_one_board_read_per_desk_and_nothing_written`; timings below |
| R3.6 | MET | table below |
| R4.1 | MET | `test_r4_1_a_colon_in_a_bracketed_remark`, `test_r4_1_unclosed_bracket_reads_as_before`, `test_r4_1_many_brackets_stay_quick` |
| R4.2 | MET | `test_r4_2_other_words_after_a_known_desk_leave_doubt` |
| R4.3 | MET | `test_r4_3_each_label_on_the_line`, `test_r4_3_a_later_label_obeys_the_same_rule`, `test_r4_3_prose_stays_prose`, `test_r4_3_the_live_hans_packet` |
| R4.4 (Amendment 1) | MET | the 40 existing tests pass; in `test_action_forms.py` only the one excepted case changed; `test_owner_unconsumed.py` unedited; `test_r4_4_an_ask_seen_before_is_still_seen`; 0 files lost |
| R4.5 | MET | table below |
| R4.6 | MET | table below |

Run: `.venv/bin/python -m pytest -q PROME/tools/tests/test_pmail.py PROME/tools/tests/test_action_forms.py PROME/tools/tests/test_owner_unconsumed.py`: 69 passed (40 before the first edit; 59 after Amendment 1; 65 after Amendment 2).

## Measured on the live tree

All but the timings: `python3 PROME/tools/tests/test_action_forms.py --footprint-followups` (reads only, about 17 seconds). It compares with both tools as they stood at commit fb67e41e6e, taken from git.

| Condition | Measure | Number |
|---|---|---|
| all | Mail files | 23,975 (23,972 at the first build; three packets arrived since) |
| R1.5 | Lane files; taking their role from the log | 11,438; **11,207** (corrected: 10,796 before F1, which left out 411 files whose log row has an unreadable stamp) |
| R1.5 | **Role changed** | **3,434, all filed**: no role to INFO 2,586; no role to ACTION 848; to none 0; ACTION to INFO or back 0 (corrected: 3,051, 2,323 and 728 before F1) |
| R1.5 | Lane files with no log row | 231, all filed: 6 signal cards, 81 others in WALTER lanes, 144 in DEWEY lanes. The first builds counted 414 signal cards here; 408 of those have a row, which the loader dropped |
| R1.5 | Unfiled lane files that change | none |
| R2.5 | Multi-copy packet groups; **rows marked `subjects differ`** | 637; **221** |
| R2.5 | Messages on the whole tree, before and after | 13,521 and 13,521 |
| R3.6 | Unfiled lane cards; logged | 113; **0** |
| R3.2 | Desks with lane mail and no board log | 6: BARON, CATO, KREW, QUBE, WALTER, YEYOU (they hold 8 of the 113) |
| R4.5 | **Not-ACTION to ACTION; ACTION to not-ACTION** | **1; 0** |
| R4.5 | The file that gains ACTION | TERRY, filed: `AGENTS/TERRY/inbox/processed/2026-11-18_from-HANS_T16-ea-core-watch-fired.md`. No unfiled file |
| R4.5 | Aged-ACTION count, before and after | CATO 17 and 17, RAV 1 and 1, every other desk 0 and 0; the boot line's text is identical |
| R4.6 | Lines that open with "none" (or kin) | 358 in 358 files, 7 of them unfiled. 329 go on after a stop or comma: an upper bound, most only explain; 328 of those files read not-ACTION (the other is the HANS file). One line fewer than at the first build: a HAWK packet was edited in between |
| R4.6 | Second addressee with no second ACTION word | 16 lines in 16 files, all filed; 3 of the files read not-ACTION |

The one file is R4.3's. R4.1 and R4.2 change no live file today: neither shape is in the mail.

Unfiled lane cards by desk (none logged): HANS 11 · WAL 9 · NEXUS 7 · REGINALD 7 · BRENT 6 · HOMER 6 · LIQUID 6 · MARCO 6 · CREED 5 · CYPHER 5 · SAM 5 · ORACLE 4 · OZK 4 · BARON 3 · ISHM 3 · MIDAS 3 · YEYOU 3 · CORAL 2 · FLG 2 · HENRY 2 · LABOR 2 · YURI 2 · BOND, BROCK, CARL, CATO, FALCON, FERT, GIBBS, KREW, SHADE, WATT 1 each.

**R3.5, seconds, `search vanke --since 2026-12-20`:**

| | Run 1 | Run 2 | Run 3 |
|---|---|---|---|
| Before the first edit | 13.8 | 5.1 | 4.2 |
| After | 13.1 | 4.6 | 4.3 |
| Old code, run in turn with the new | 4.1 | 4.0 | 3.3 |
| New code, run in turn with the old | 4.4 | 4.9 | 4.0 |
| After Amendment 1: old code, in turn | 3.5 | 3.9 | 3.9 |
| After Amendment 1: new code, in turn | 5.5 | 4.8 | 5.1 |

Run 1 of the first two rows is far slower with old and new code alike. In turn, the first build was about 17 percent slower than the old code on average, and the build after Amendment 1 about 37 percent slower. Both are under double; three runs each is a rough measure.

R2.5, ten of the marked rows (the footprint run prints one path per variant):

| File name | One copy is in |
|---|---|
| `2026-08-27_from-DEWEY_carl-dr1-fha-partial-claims-leg.md` | `PROME/inbox/processed/` |
| `2026-09-16_from-FALCON_cross-war-oil-review.md` | `AGENTS/HAWK/inbox/processed/` |
| `2026-09-29_from-HOMER_cadence-and-watch-terms.md` | `AGENTS/WALTER/inbox/processed/` |
| `2026-10-12_from-MIDAS_approved-maintenance.md` | `AGENTS/BOND/inbox/processed/` |
| `2026-10-12_from-MIDAS_news-sweep.md` | `AGENTS/BOND/inbox/processed/` |
| `2026-10-13_from-DEWEY_diesel-commission-final.md` | `AGENTS/BRENT/inbox/processed/` |
| `2026-10-13_from-DEWEY_diesel-delivery-primary-checkpoint.md` | `AGENTS/BRENT/inbox/processed/` |
| `2026-10-14_from-DEWEY_nano-pa-document-boundary.md` | `PROME/inbox/processed/` |
| `2026-10-19_from-LIQUID_conditional-financing-findings.md` | `AGENTS/HENRY/inbox/processed/` |
| `2026-10-19_from-LIQUID_repeat-loser-workflow-ack.md` | `AGENTS/HENRY/inbox/processed/` |

## Existing assertions changed (three)

| Test | Before | After | Required by |
|---|---|---|---|
| `test_pmail.py`: `test_a6_read_only_and_tsv` | header ends `subject\tpath` | header ends `subject\tpath\tlogged` | R3.4 |
| `test_pmail.py`: `test_b4_between_both_directions_oldest_first` | `oldest first · 3 match(es)` | `oldest first · 3 message(s) in 3 file(s)` | R2.1, R2.4 |
| `test_action_forms.py`: `test_l7_start_of_line_only`, last case | `ACTION HAWK: none. ACTION SAM: do` in SAM's inbox: False | True | R4.3, by Amendment 1 |

## Readings taken where the contract was open

1. **A colon inside a remark is read both ways** and either reading counts, so no ask seen before is lost. The cost: `ACTION SAM (note: urgent): none` still reads ACTION for SAM, as it did.
2. **Words inside brackets never make R4.2's doubt.** An existing test needs this (`ACTION (SAM, next session):` is not BRENT's). Square brackets count as brackets. Numbers outside brackets do count as other words.
3. **R4.2 is broad by its letter:** `ACTION SAM by Friday: do` now counts in every inbox it is copied to. No live case.
4. **"Appears in the board log" means anywhere in the file**, a note on another card's row included.
5. A log role other than ACTION or INFO falls back to the file's text. No live case.
6. R2.2 applies to every kind except signal cards, direct messages included. "Desk names" are `inbox_census.known_desks` for the tree being read, in any letter case. Signs, digits and punctuation count since F4.
7. A later label on a line (R4.3) is tested only when it opens with a known desk: a later `ACTION REQUIRED:` is not. Since F2 it counts only for a desk it names; doubt does not count there.
8. The `stats` line "unfiled by desk" was cut at 400 characters; it is now cut at 1,200, so the added "(9 logged)" text cannot push desks off the end.

## Not done, and noticed outside the task

- The two R4.6 shapes stay declared.
- `box` and `new` never merged copies and still do not; `--copies` changes nothing there.
- The 848 filed cards that now show ACTION were not read one by one; their role is the delivery log's.

## R5, the `ASK` form (Amendment 2)

`pmail.py` was not changed for this. Tests are in `test_action_forms.py`, class `AskForm` unless named.

| # | State | Shown by |
|---|---|---|
| R5.1 | MET | `test_r5_1_forms` (the long HAWK label and `**ASK:**` alone on its line included), `test_r5_1_not_forms`, `Trees.test_r5_1_the_live_hawk_packet` |
| R5.2 | MET | `test_r5_2_no_ask` |
| R5.3 | MET | `test_r5_3_whose` |
| R5.4 | MET | `test_r5_4_overlap_starts_and_other_files`; no further existing assertion changed; 0 files lost |
| R5.5 | MET | below: `--footprint-followups`, and a separate comparison of labels saved before the edit, which gives the same 387, 0 and boot line |

### Footprint, against the code after the second step (23,975 mail files)

| Measure | Number |
|---|---|
| **Not-ACTION to ACTION** | **387: 3 unfiled, 384 filed** |
| **ACTION to not-ACTION** | **0** |
| Aged-ACTION count, before and after | CATO 17 and **18** · RAV 1 and **2** · every other desk 0 and 0 |
| Boot line text | identical: neither desk is named on it. It opens `none — searched 46 desks · 198 items` before and after |

Unfiled files that gain ACTION:
- `AGENTS/CATO/inbox/2026-10-31_from-PROME_WQ570-recheck-HOLD.md`
- `AGENTS/HAWK/inbox/2026-12-24_from-PROME_n6-is-will-queue-981-two-questions.md`
- `AGENTS/RAV/inbox/2026-10-02_from-PROME_WQ-237-README-YEYOU-escalation-line.md`

By desk (unfiled/filed): AEOLUS 0/5 · BOND 0/7 · BRENT 0/19 · BROCK 0/10 · CARL 0/12 · CATO 1/0 · CORAL 0/4 · CREED 0/3 · CRUISE 0/3 · CYPHER 0/2 · DAEDALUS 0/14 · DEWEY 0/5 · FALCON 0/9 · FERT 0/2 · FLG 0/4 · GIBBS 0/1 · HANS 0/1 · HAWK 1/12 · HENRY 0/7 · HOMER 0/2 · ISHM 0/1 · LABOR 0/4 · LIQUID 0/19 · MARCO 0/1 · NEXUS 0/5 · ORACLE 0/2 · OSPREY 0/3 · OTTO 0/1 · PROME 0/141 · RAV 1/0 · RED 0/6 · REGINALD 0/7 · SAM 0/4 · SHADE 0/1 · TERRY 0/24 · VIOLET 0/5 · VULCAN 0/8 · WAL 0/1 · WALTER 0/25 · WATT 0/2 · YURI 0/1 · ZHAO 0/1.

| Label of the first asking line | Files |
|---|---|
| none (`**ASK:**`) | 211 |
| a number, or no desk name first | 110 |
| names this desk | 65 |
| another desk and other words (doubt, R4.2's rule) | 1 |

### Still missed, for PROME to decide

**183 lines in 164 files start with ASK and carry no colon, and those files read no action.** Nearly all are headings: 90 a bare `## ASK` with the asks below, 92 a heading with words (`## ASK 2 — …`), 1 bold. `## ACTION` counts without a colon, but R5.1 requires one for ASK, so I left them out. All 164 files are filed. Some of the headings with words may ask nothing; they were not read one by one.

### Readings taken where the text was open

1. **The label rule is the same code as for ACTION,** except, since F3, for a colon inside a remark: the ASK label ends outside brackets only, so `ASK SAM (note: urgent): none` is no request.
2. **A label that opens with a number, or with a word that is not in capitals, counts in every inbox** even when a desk follows: `ASK 1 (TERRY):`, `ASK of HAWK:`. The plain ACTION rule does the same.
3. **A "none" inside the label is not a no-ask:** one filed packet to PROME, `**ASK — nothing to decide, one thing to track:**`, now reads ACTION.
4. **One line, one ASK label.** A later `ASK <DESK>:` or `ACTION <DESK>:` on a line that starts with ASK is not tested, nor a later `ASK` on an ACTION line. R4.3 covers ACTION lines only.
5. The 12/23 footprint helper (`--footprint`) assumed every gained file had an ACTION line; it now counts ASK files as their own shape. No assertion changed.

Search time after this step, old code and new code in turn: 3.5, 3.6, 3.9 and 5.1, 4.4, 5.2 seconds, about 35 percent slower than before the first build.

## F1 to F5, the reader's four WRONG rows (Amendment 3)

| # | State | What changed | Shown by |
|---|---|---|---|
| F1 | MET | `load_delivery(repo, undated=None)`: a caller that passes a list gets the rows with an unreadable stamp too, as (no date, role), and their paths in the list. Without it the result is as before: compared with HEAD's own loader on the live log, identical, order included. `pmail.py` passes the list and uses only the roles; `stats` gives the count | `test_f1_a_row_with_a_bad_stamp_keeps_its_role`; `test_owner_unconsumed.py` unedited |
| F2 | MET | a later label counts only for a desk it names, and only when its rest asks | `test_f2_doubt_never_counts_for_a_later_label`, `Trees.test_r4_3_the_live_hans_packet`; my step-two case of a later `ACTION SAM and all desks` now expects not-ACTION for HAWK, ACTION for SAM |
| F3 | MET | the ASK label ends at the first colon outside brackets; unclosed bracket: the first colon | `test_f3_the_label_ends_outside_brackets` |
| F4 | MET | subjects are compared with desk names removed, spaces collapsed, all else kept | `test_f4_signs_count_as_a_difference` |
| F5 | MET | tests, suites, footprint | 69 passed; below |

| Measure (23,977 mail files) | Number |
|---|---|
| Files gaining ACTION against HEAD | **388: 3 unfiled, 385 filed** (387 by ASK, 1 by R4.3; the three unfiled are those listed under R5) |
| Files losing ACTION against HEAD | **0** |
| **Files whose action label differs between the step-three build and this one** | **none**: F2 and F3 have no live case. Aged-ACTION counts and boot line unchanged too |
| Log rows with an unreadable stamp | 414; 411 lane files take their role from one |
| **Lane files that gained a role in this step (F1)** | **383, all filed: 120 ACTION, 263 INFO.** The other 28 showed the same role already |
| Rows marked `subjects differ` | 221 of 637, as before F4 |
| Messages on the whole tree, before and after | 13,523 and 13,523 |
| Search time, old and new code in turn, seconds | 3.6, 3.7, 3.7 and 5.6, 5.5, 5.5: about 50 percent slower, under double |

Readings taken where the text was open:
1. **A stamp that parses but carries no time zone counts as unreadable** too: the loader has always left those rows out.
2. **A row with an unreadable stamp keeps its place in "later rows win":** it can replace an earlier dated row's role for `pmail.py`.
3. **A later ACTION label ends outside brackets only,** like the ASK form, so `ACTION BOND: none; ACTION SAM (ref: L12): none` is no request. F3 says the ACTION forms keep both readings; I kept both for the label a line STARTS with, the only place an ask counted before.

The reader's WEAK rows 5 to 15 were not touched.
