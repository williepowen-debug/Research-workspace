# Report: an old COVERED annotation in a row's history no longer hides a due row

**Written:** 2026-12-23 20:16 ET (`date`), after the second pass. **Contract:** `ACCEPTANCE_spawn_list_covered_history_2026-12-23.md` with its amendment (H4, H6). **State: IMPLEMENTED and TESTED by its builder, not independently checked.**
Changed: `PROME/tools/spawn_list.py` (the coverage predicate only); `test_spawn_list_covered_L368.py` (one declared edit: fixture rows 432 and 522 move from suppressed to visible, reason HISTORY). New: `test_spawn_list_covered_history.py` (18 tests: 17 by the builder, 1 added by PROME after the second pass), this report.

## The rule

`\b(?:was|prior|earlier|history|superseded)(?:\s+(?:state|cell|status))?\s*:` in any case. When it occurs anywhere in the state cell before the annotation, an annotation that would have suppressed the row no longer does, and the reason is `HISTORY`. The notes cell is read as before. (The builder's second pass ended on four markers; PROME added `earlier` and the optional state, cell, status word afterwards, on the builder's own finding below.)

Removed from the first pass: the broad marker word list, the "second PENDING lead" pattern, and the special case for lines 140 and 198. Those two stay suppressed because "PRIOR STATE, verbatim:" is not `prior:`. The first-pass and final code give the same flag and reason on every row of the 10/30 fixture (29), the 11/17 vintage (240 PENDING-class) and today's ledger (274).

## Conditions

| # | State | Shown by |
|---|---|---|
| H1 | TESTED | `test_h1_nov17_miss_and_line_143_are_shown` (line 554 shortened at "[...]"); the whole cells are in the footprints |
| H2 | TESTED | `test_h2_four_outcomes_with_history_behind`, `test_h2_lines_140_and_198_stay_suppressed` |
| H3 | TESTED | `test_h3_current_decides` |
| H4, amended | TESTED | all 100 existing tests pass with the one declared edit; `--selftest` 11 of 11 |
| H5 | TESTED | `test_h5_never_hides_what_was_shown`, `test_h5_footprint_lists_the_change_and_its_direction`; footprints below |
| H6, amended | TESTED | `test_h6_each_marker_any_case_optional_space`, `test_h6_marker_inside_prose_is_shown`, `test_h6_declared_limit_unfamiliar_marker_still_suppresses`, `test_h6_prior_state_verbatim_is_not_a_marker`, `test_h6_marker_word_without_colon_or_inside_a_word_is_not_a_marker` |
| H7 | TESTED | `test_h7_signature_and_shapes`, `test_h7_consumers_show_the_row`; printed-line code not edited |
| H8 | TESTED | `test_h8_notes_annotation_reads_as_before`, `test_h8_history_annotation_does_not_fall_through_to_notes` |
| Neighbours | TESTED | `test_ordinary_and_marker_word_after_the_annotation`, `test_missing_information` |

## Footprints

```
footprint DOCKET.tsv as of 2026-12-23: 274 PENDING-class rows; suppressed old 3, new 2; changed 1; suppressed through a notes-cell annotation 0
  L143 | 2027-02-03 | PROME | UN-HIDDEN | HISTORY | COVERED: next PROME process session; not run 2026-11-03 under Will's boot/report

footprint DOCKET_1117.tsv as of 2026-11-17: 240 PENDING-class rows; suppressed old 8, new 2; changed 6; suppressed through a notes-cell annotation 0
  L143 | 2027-02-03 | PROME | UN-HIDDEN | HISTORY | COVERED: next PROME process session; not run 2026-11-03 under Will's boot/report
  L185 | 2026-11-05..2026-11-18 | SHADE | UN-HIDDEN | HISTORY | COVERED: the PROME desktop boot today 2026-11-05 (Will switching machines; prome
  L490 | 2026-11-20 | HENRY | UN-HIDDEN | HISTORY | COVERED: PROME's rebooted session today 2026-11-06 under WQ-626 A or its owner's
  L554 | 2026-11-17 | NEXUS | UN-HIDDEN | HISTORY | COVERED: NEXUS holds its weekly wake at its next authorized session; no spawn un
  L784 | 2026-11-20 | CORAL | UN-HIDDEN | HISTORY | COVERED: CORAL holds the remaining FR/IA/ballot reads at its next authorized ses
  L811 | 2026-12-22 | PROME | UN-HIDDEN | HISTORY | COVERED: the desktop PROME full boot on Mon 11/9 after the 09:3x ET laptop machi
```

## Limits

| Limit | On today's ledger |
|---|---|
| A history marker outside the recognised forms is not read, and an old annotation behind it alone still hides the row | CORRECTED by PROME after the second pass: `Earlier:`, `prior state:`, `prior cell:`, `earlier state:` and `PRIOR STATUS:` ARE now recognised (the builder found them in the ledger and PROME added them; row 76's old annotation behind `Earlier:` now reads as history). Still not read: `it stood:`, `dated state:` (`Prior dated state:` included), `before that:`, and forms the independent reader found (`prior registration:`, `was (12/1):`). **No row is wrongly hidden by any of these today** (footprints above; reader's run) |
| A current annotation written after a marker no longer hides its row | None today. Write a current annotation at the front of the cell |
