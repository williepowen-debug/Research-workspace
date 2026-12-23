# Report: the `ACTION <DESK>:` form in `inbox_census.action_typed`

**Written:** 2026-12-23 17:57 ET (`date`). **Contract:** `ACCEPTANCE_action_forms_2026-12-23.md`. **State: IMPLEMENTED and TESTED by its builder, not independently checked.**
Changed: `PROME/tools/inbox_census.py` (the action test only). New: `test_action_forms.py` (12 tests), this report.

| # | State | Shown by (`test_action_forms.py`) |
|---|---|---|
| L1 | MET | `test_l1_named_desk_and_lists`, `test_l1_only_the_first_4000`; CATO's two real files now read ACTION (run by hand) |
| L2 | MET, under readings 2 and 3 below | `test_l2_another_desks_line`; one packet in three inboxes through both tools: `test_l2_l8_both_consumers_on_one_packet_in_three_inboxes` |
| L3 | MET | `test_l3_doubt_counts`, `test_l3_a_desk_in_a_remark_is_not_the_addressee`, `test_l3_unreadable_tree_counts` |
| L4 | MET | `test_l4_no_ask` |
| L5 | MET | `test_l5_existing_forms_unchanged`, `test_l5_names_and_lanes_unchanged`; the existing 28 tests pass before and after, unedited; live tree: 0 files lost ACTION |
| L6 | MET | `python3 PROME/tools/tests/test_action_forms.py --footprint` (about 15 seconds; prints only) |
| L7 | MET | `test_l7_start_of_line_only`; counts below |
| L8 | MET | tree digest unchanged in the three-inbox test, for `pmail box` and `inbox_census` |

## Footprint on the live tree (L6)

| Measure | Number |
|---|---|
| Mail files read | 23,806 |
| ACTION before | 4,596 |
| Not-ACTION to ACTION | **356: 3 unfiled, 353 filed** |
| ACTION to not-ACTION | **0** |
| Aged-ACTION count, before and after | no desk changes: CATO 17 and 17, RAV 1 and 1, every other desk 0 and 0. The boot line's text is identical |

Unfiled files that become ACTION (none is 7 days old yet, so each can enter the aged count later if it stays unfiled):
- `AGENTS/FLG/inbox/2026-12-21_from-DAEDALUS_falsification-sweep-7-flg-exit-protocol-notes.md`
- `AGENTS/NEXUS/inbox/2026-12-23_from-PROME_T-37-kre-odds-now-about-40.md`
- `AGENTS/OZK/inbox/2026-12-21_from-DAEDALUS_falsification-sweep-7-ozk-changelog-OZK-09-remark.md`

By desk, unfiled/filed: AEOLUS 0/8 · BOND 0/9 · BRENT 0/11 · BROCK 0/8 · CARL 0/8 · CORAL 0/7 · CREED 0/6 · CRUISE 0/6 · CYPHER 0/5 · DAEDALUS 0/14 · DEWEY 0/12 · FALCON 0/10 · FERT 0/2 · FLG 1/2 · GIBBS 0/3 · HANS 0/4 · HAWK 0/2 · HENRY 0/2 · HOMER 0/10 · ISHM 0/2 · LABOR 0/5 · LIQUID 0/13 · MARCO 0/3 · MIDAS 0/8 · NEXUS 1/5 · ORACLE 0/4 · OSPREY 0/5 · OTTO 0/8 · OZK 1/4 · PROME 0/44 · RED 0/6 · REGINALD 0/26 · SAM 0/5 · SHADE 0/6 · TERRY 0/34 · VIOLET 0/8 · VULCAN 0/5 · WAL 0/5 · WALTER 0/14 · WATT 0/4 · YURI 0/7 · ZHAO 0/3.

By shape: `ACTION (THIS DESK…):` 160 · `ACTION (no desk addressed…):` 137 · `ACTION THIS DESK:` 34 · `ACTION <no desk>:` such as `ACTION 1:` 25. **Only 34 of the 356 are the literal form in the contract; 297 come from reading 1.**

## Left as today (L7), top-level packets, first 4,000 characters

| Shape | Lines | Files with one that still read not-ACTION |
|---|---|---|
| quote | 2 | 2 |
| bullet, plain | 1 | 1 |
| bullet, bold | 9 | 7 |
| indented | 0 | 0 |
| deeper heading or number | 20 | 19 |
| mid-line, a known desk named | 87 | 72 |

## Readings I took where the contract was open

1. **Parentheses and dashes count as a label:** `ACTION (PROME):`, `ACTION (yours, next session):`. The contract writes only `ACTION <NAME>:`; L3 says doubt counts.
2. **A name is a word in capitals at the start of the label.** The list ends at the first other word. My first version took a desk named anywhere, and the live run showed it dropping one real request in 43 inboxes (`ACTION (at your next session; … unless PROME says so):`). The inbox's own desk still counts anywhere in the label.
3. **A known desk beside an unknown name** (`ACTION HAWK, NEWDESK:`) falls between L2 and L3: it counts for every inbox. Live cases: 0.
4. **Known desks come from the tree the tool file sits in,** because `action_typed` is not given a root. `pmail --root` on another tree still uses this repository's desk names.

## Known limits and what was not tested

- `ACTION BRENT and all desks:` in lower case reads as BRENT's only. No live case seen; no test.
- An answer opening with "none" reads as no ask even if a request follows on that line, as in the older forms (`2026-11-17_from-HENRY_nvda-day-map-inbox-drained.md`).
- The 353 filed files were not read one by one. `prome_gate.py` was not run; its line was produced through the same functions.
