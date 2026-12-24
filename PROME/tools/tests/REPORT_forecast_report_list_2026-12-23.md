# Report: the forecast report lists the source rows behind its own counts

**Written:** 2026-12-23 20:25 ET (`date`). **Contract:** `ACCEPTANCE_forecast_report_list_2026-12-23.md`. **State: IMPLEMENTED and TESTED by its builder, not independently checked.**
Changed: `PROME/tools/forecast_report.py`. New: `test_forecast_report_list.py` (11 tests), this report.

## Names

`open` · `partial` · `no-verdict` · `annulled` · `resolved-untyped` · `unmapped` · `decided` · `scored` · `no-probability` · `under-30` · `30-49` · `50-69` · `70-89` · `90-plus`

HIT and MISS are also printed in the report's first line. F1's list leaves them out, so they have no name; their rows are in `decided`, with the class in a column.

## How the tests are shared

The status test, the decided and scored populations, the "has a probability" test and the band bounds are now single functions and one table (`in_class`, `decided_calls`, `scored_calls`, `has_prob`, `in_band`, `BANDS`). `render()` and `--list` both call them on the row list `read_all()` returns.

## Conditions

| # | State | Shown by |
|---|---|---|
| F1 | TESTED | `test_f1_names` |
| F2 | TESTED | `test_f2_listed_equals_printed_for_every_name`, `test_f2_members_order_and_edges`, `test_bands_empty`; live check below |
| F3 | TESTED | `test_f3_one_copy_of_each_test`: changing a shared test moves the report's number and the listing together |
| F4 | TESTED by a live run, not a unit test | `cmp` and `sha256sum` below; `--selftest` PASS 73, no check edited; `test_f4_row_records_and_reader_unchanged` covers the row records |
| F5 | TESTED | `test_f5_each_row_can_be_traced`; live: the line number of all 714 rows points at a line that opens with that row's ID |
| F6 | TESTED | `test_f6_no_desk_filter_and_no_per_desk_figure`, order in `test_f2_members_order_and_edges` |
| F7 | TESTED | `test_f7_writes_nothing_reads_no_git_refuses_combinations`; also refuses `--sample-out` |
| F8 | TESTED | `test_f8_shape_and_breaks_inside_a_cell` |
| Neighbours | TESTED | band edges, live-and-archive ID: `test_f2_members_order_and_edges`; zero count, empty cells, missing ledger: `test_missing_information` |

## F4, before and after on the live ledgers

| Output | `cmp` | sha256 before | sha256 after |
|---|---|---|---|
| `--no-history` | identical | `005f1e779938c61a47e376fc00a795433272a2172262425b2969b4b469027916` | `005f1e779938c61a47e376fc00a795433272a2172262425b2969b4b469027916` |
| full run | identical | `a9023b468b3cd445d7a414d6d1dfd4f175c73186ebed0e76973c4d24f6d0fc45` | `a9023b468b3cd445d7a414d6d1dfd4f175c73186ebed0e76973c4d24f6d0fc45` |

## F2, `--live-check` on the live ledgers

```
name	listed	printed	result
open	150	150	OK
partial	13	13	OK
no-verdict	28	28	OK
annulled	34	34	OK
resolved-untyped	14	14	OK
unmapped	27	27	OK
decided	448	448	OK
scored	366	366	OK
no-probability	82	82	OK
under-30	39	39	OK
30-49	71	71	OK
50-69	154	154	OK
70-89	91	91	OK
90-plus	11	11	OK
```

## Limits

| Limit | Effect |
|---|---|
| The line number comes from the same read of the file as the rows; how rows are read is unchanged | It is the number an editor shows. A lone carriage return would count as a line; no prediction ledger has one today |
| The resolved date is the one the report holds | For a ledger registered without a date column it is the first date in the outcome cell, which can be an event date |
| Class can differ from the status cell | The report takes some directions from the outcome cell or an owner's convention line; the listing does not say which |
| Loading the status map runs `git rev-parse` once to find the repository | No commit or history is read. The git test uses a stand-in status map, so it covers this tool's own calls only |
| `--sample` stopped with a TypeError when run (a date is not JSON serialisable) | Same with the code before this edit; not repaired here |
