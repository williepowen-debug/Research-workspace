# Report: the levels page and a trading day missing from its price pull

**Written:** 2026-12-23 20:40 ET (`date`). **Contract:** `ACCEPTANCE_levels_page_missing_day_2026-12-23.md`; plan `PROME/proposals/2026-12-23_wq976-RULED.md`. **State: IMPLEMENTED and TESTED by its builder, not independently checked.**
Changed: `PROME/tools/levels_page.py`, `PROME/state/levels_page/index.html` (one optional note per fund, one script line). New: `test_levels_page_missing_day.py` (21 tests), this report. The rig was not edited. No data file under `PROME/state/levels_page/` was rebuilt.

## Conditions

| # | State | Shown by |
|---|---|---|
| D1 | TESTED | `test_d1_complete_inputs_match_the_code_before_the_repair` (against commit 53a8f6fa0a, fixture ledgers); a one-off run on the real ledgers gave the same result |
| D2 | TESTED | `test_d2_one_two_three_missing_dates_are_filled`, `test_d2_each_fund_has_its_own_cap` |
| D3 | TESTED | `test_d3_d8_four_missing_dates_refuse` |
| D4 | TESTED | `test_d4_d8_conflict_refuses_and_names_the_owning_desk`, `test_d4_one_cent_and_less_pass`, `test_d4_the_windows_first_date_is_compared`, `test_d4_d7_nothing_outside_the_window_is_compared_filled_or_counted` |
| D5 | TESTED | `test_d5_d8_an_unusable_pull_refuses`, `test_d5_a_blank_pulled_close_is_a_missing_date`, `test_d5_d8_an_unusable_desk_file_refuses` |
| D6 | TESTED | `test_d6_no_adjusted_value_on_a_filled_date` |
| D7 | TESTED | `test_d7_a_pull_short_at_its_front`, `test_d7_a_short_desk_file`, and the fourth D4 test |
| D8 | TESTED | the tests with `d8` in their names, each run for either fund; every refusal also leaves an absent output folder absent |
| D9 | TESTED | asserted on every run in the suite: same bytes, same write time, and the fixture files are read-only |
| D10 | TESTED | `test_d10_offline_reads_the_running_files_and_says_so`, `test_d10_offline_refuses_a_date_it_cannot_price` |
| D11 | TESTED | `test_d11_the_page_shows_the_note_and_nothing_when_empty`, drawn in headless Chrome in the rig's stand-in host, not the real host; it skips where Chrome or the rig's d3 copy is absent |
| D12 | CHECKED by command | `--selftest` exit 0, no check edited; rig 906 of 906 on the committed folder |
| Neighbours | TESTED | class `Neighbours`, four tests |

Thirteen deliberate faults put into the tool in memory (cap, tolerance both ways, window length both ways, window dropped, an adjusted price made up, blank close kept, the settled cut dropped, and others) were each caught by at least one test.

## D1's comparison

Both versions import `yfinance` themselves or through one function, so a stand-in module serves both the same frames; both run on the same fixed clock and ledgers. The old code reads its source from git and runs under the tool's own path. It proves equal output for equal frames, not that a vendor's next pull is complete.

## The real trial (one pull per ticker, 2026-12-23 20:37 ET, scratch folder)

| Fund | Filled | Last close | Day change | Rig on the trial folder |
|---|---|---|---|---|
| KRE | 2026-12-23, 61.01 | 61.01 | +0.66% | 906 of 906 for both funds |
| QQQ | 2026-12-23, 677.26 | 677.26 | +1.21% | |

**The date is not the one expected.** The brief expected 2026-12-22 to be missing. By 20:37 ET the pull held 12/22, within a cent of the desks' closes, and had no usable close for 12/23. The trial did not keep the raw pull, so whether the 12/23 row was absent or blank is UNKNOWN.

## What the chart does with a blank relative value

| Where the blank is | Drawn |
|---|---|
| In the middle | The line joins the sessions either side in one unbroken stroke; the pointer shows no relative value on that date |
| On the final date (tonight's trial) | The line, its dot and its end number stop one session early. The chart's screen-reader text still calls that number "at the last close", which is then wrong by one session. Not changed: the chart is outside this repair |

## Choices where the plan left room

| Case | Chosen |
|---|---|
| A date twice with different closes in the desk file, OUTSIDE the window | Refuses: P2 states no window for it. The two real files hold no such date |
| A date twice in the pull after the settled cut | Refuses, as P1 is written |
| A desk row whose Date is not YYYY-MM-DD | Refuses: it cannot be placed in or out of the window |
| Offline, a blank close inside the last 495 desk dates | Refuses, from V1's second sentence; an older blank row is dropped as before |
| A failed pull and a bad desk file for one fund | Only the pull is reported; the other fund is still checked and reported |

## Limits

A pulled row with a blank close on a date the desk file also lacks is dropped without a message: neither source prices it, which is outside this repair. A write that fails part way (a full disk) can still leave some files new and some old.

## The patch (E1 to E4), 2026-12-23 20:59 ET

**State: IMPLEMENTED and TESTED by its builder, not independently checked.** Changed: `levels_page.py`, the relative line's end label and accessible label in `index.html`, 13 new tests. None of the 21 earlier tests was edited. No vendor pull was made.
This replaces two statements above: a date blank in the pull that the desk file also lacks now REFUSES (Limits), and the chart no longer says "at the last close" when its relative line stops earlier.

| # | State | Shown by |
|---|---|---|
| E1 (a) | TESTED | `test_e1a_e2a_a_pulled_date_without_a_valid_close_is_filled_and_named` |
| E1 (b) | TESTED | `test_e1b_e2a_e2b_a_known_date_the_desk_file_cannot_price_refuses` |
| E1 (c) | TESTED | `test_e1c_second_to_last_date_blank_in_the_pull_and_absent_from_the_desk_file_refuses`, which also shows the code before the patch writing the two-session change |
| E1 (d) | TESTED | `test_e1d_blank_dates_count_toward_the_cap_with_every_other_missing_date` |
| E1 (e) | TESTED | `test_e1e_a_blank_date_older_than_the_window` |
| E1, neighbours | TESTED | `test_e1_a_blank_row_after_the_settled_cut_is_left_out`, `test_e1_a_blank_date_and_a_conflict_are_both_reported` |
| E2 (a) | TESTED | the E1 (a), (b) and (e) tests, each run with NaN, 0 and a negative close |
| E2 (b) | TESTED | `test_e2b_a_desk_close_of_zero_or_below_is_never_a_fill` |
| E2 (c) | TESTED | `test_e2c_a_desk_close_of_zero_or_below_beside_a_valid_pulled_close_is_counted_not_compared` |
| E2 (d) | TESTED | `test_e2d_offline_refuses_a_close_of_zero_or_below` |
| E3, earlier date | TESTED | `test_e3_earlier_date_is_shown_beside_the_number_and_in_the_label`, `test_e3_the_dated_number_stays_inside_the_chart_at_every_width`, in headless Chrome in the rig's stand-in host |
| E3, same date | TESTED | `test_e3_same_date_the_lower_chart_is_what_it_was`: the lower chart's whole markup equals that of the page before the patch (58ff7def6a), at two widths |
| E4 | TESTED and CHECKED by command | 34 of 34 tests; `--selftest` exit 0, unedited; rig 906 of 906 on the committed folder; the D1 test passes unedited |

In the earlier-date case the line's end reads, for example, `98.8 · Dec 21, 2026`; where the label column is too narrow for that, `98.8 · 12/21`. The accessible label always ends with the full date: `98.8 on Dec 21, 2026`.

| Case the conditions left open | Chosen |
|---|---|
| A vendor row with a blank close on a day the market was shut | Refuses unless the desk file prices it: every pulled date is a known date |
| The desk file holds one date twice, once at 0 or below and once blank | One date with no valid close, as two blanks are today; 0 beside a valid close still refuses as two different closes |
| The page note on a fill that came from a blank bar | Its words are unchanged ("had no bar"), which is loose: the vendor had a bar without a valid close |
| The printed count of desk rows with a zero close | The existing words, "no readable close" |
