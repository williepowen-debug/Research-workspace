# Acceptance conditions: the forecast report lists the source rows behind its own counts

**Written before any edit**, Wed 2026-12-23 evening, by PROME prome-ffc (context ffc895d1, laptop). Tool: `PROME/tools/forecast_report.py`. Authority: Will's build set, item 2 (`PROME/proposals/2026-12-23_build-set-RULED.md`); DOCKET line 1858. Builder: one shadow clone, after the due-row repair is committed. Reader: one independent read with its own counterexamples (Will: "a reporting surface I rely on").

## The gap, seen at the first scorekeeper run (12/23)

The report prints counts and the scorekeeper could not show the rows behind them: 82 decided calls with no usable probability; 11 calls stated at 90% or more. `render()` computes each count from the row list and prints only the number.

## What is built: one listing mode, nothing else

`--list <name>` prints the rows behind ONE existing count and exits. It adds no count, no category and no judgment. Out of scope by Will's word: any "stopped logging" judgment; any call-type category; any per-desk accuracy or ranking.

## Conditions

| # | Condition |
|---|---|
| F1 | **Names are existing counts only.** A name exists for: each status count in the report's first line (open, partial, no-verdict, annulled, resolved-untyped, unmapped); decided; scored; decided with no usable probability; and each of the five stated-probability bands of the report's table. `--list help` prints the names. An unknown name exits non-zero and prints the names |
| F2 | **Conservation.** For every name, the number of rows listed equals the number the report prints for that count on the same inputs. A test proves it for every name on a fixture tree, and a read-only check proves it on the live ledgers |
| F3 | **Same population, same arithmetic.** The listing uses the SAME row list and the SAME tests `render()` uses (decided = HIT or MISS; scored = decided with a probability; the bands' bounds), by sharing them, never by a second copy of the rule |
| F4 | **The report itself does not change.** With no `--list`, the tool's output is byte-identical before and after this edit on the same inputs the same day, in both modes: `--no-history` and the full run. `--selftest` passes with no existing check edited |
| F5 | **Each row can be traced.** Each listed row carries: desk; row ID; the ledger file's path; the file line number where the reader can supply it without changing how rows are read (otherwise path plus ID, and the report says so); the status cell as written; the class the report put it in; the probability cell as written and the number read from it; the resolved date where the row has one; the first 120 characters of the prediction text |
| F6 | **No per-desk accuracy by any route.** The listing takes no desk filter, prints no per-desk count, total, rate or grouping heading, and is ordered by resolved date, then desk, then row ID (rows with no date last). It prints no rate of any kind |
| F7 | **Read-only and quick.** `--list` writes no file, ignores `--write` and `--sample` (says so and exits non-zero if combined), and does not read the git record |
| F8 | **Shape.** Tab-separated, one header line, preceded by one `#` line giving the name, the row count and the date. Tabs and newlines inside a cell are replaced by a space |

## Neighbours considered

| Category | Case to test, or why not |
|---|---|
| Ordinary | A band with rows; a status count with rows |
| Overlap | A probability exactly on a band edge (0.30, 0.50, 0.70, 0.90) lands in the same band the table counts it in; a row whose ID is in a live file and an archive is listed once, as it is counted once |
| Wrong owner | N/A: the tool reads registered ledgers and writes nothing; no ownership is decided (operation checked: `--list` opens no file for writing) |
| Missing information | A count of zero prints the header and no rows, exit 0; a row with an empty probability cell, an empty date, an empty prediction text; a registered ledger that is missing on disk (the report notes it; the listing still runs) |
| Concurrent activity | N/A: one read of each ledger per run; a ledger changed between two runs gives two honest answers. The before-and-after comparison of F4 is run with no desk session writing ledgers, or it is repeated |

## Files the builder may change

`PROME/tools/forecast_report.py` · a new `PROME/tools/tests/test_forecast_report_list.py` · a new `PROME/tools/tests/REPORT_forecast_report_list_2026-12-23.md`. Nothing else. PROME, not the builder, adds one line to the scorekeeper's page naming the option; the same reader reads that line.

## Completion note

**2026-12-23 20:30 ET (`date`), PROME prome-ffc.** reads: 1 (one Opus independent reader on the finished code and the scorekeeper sentence; ledger `READ_LEDGER_forecast_report_list_2026-12-23.md`). Nothing was edited after the read.

| State | What it covers |
|---|---|
| IMPLEMENTED | `--list <name>` for 14 names (open, partial, no-verdict, annulled, resolved-untyped, unmapped, decided, scored, no-probability, under-30, 30-49, 50-69, 70-89, 90-plus). `render()` and the listing call the same functions and one band table. One sentence added to both copies of the scorekeeper's page |
| TESTED | 11 new tests; `--selftest` 73, no check edited. The report without `--list` is byte-identical before and after in both modes (builder's run, PROME's own run). On the live ledgers every listing's row count equals the printed count, all 14 |
| INDEPENDENTLY VERIFIED | The reader's verdict: may be called done to F1 to F8 with scoring unchanged. 0 wrong · 5 weak · 13 hold. Its own old-against-new runs are byte-identical in both modes and on 120 synthetic rows covering every band edge, 0 and 1; the five bands sum to scored (366), scored plus no-probability is decided (448), the six statuses plus decided are rows read (714), no overlaps; all 714 rows trace to the right file and line across 47 files, 10 of them archives |
| STILL UNRESOLVED | The residue below |

**Declared residue (five weak findings, not fixed):** (1) the scorekeeper sentence is stricter than the page's own limit, which allows the desk table's counts by desk; it bars more than it needs to. (2) A listing shows each call's desk and its class side by side, so anyone outside the tool could count one desk's hits by eye or by `grep`; the tool itself offers no such route. Will asked for the rows in the bands; this is what showing them means. (3) Piping a listing to `head` prints the right rows, then a broken-pipe traceback, exit 1. (4) No column says when a row's class came from the outcome cell or an owner's convention line. (5) The builder's report says `git rev-parse` runs once; the reader saw three calls; no history is read either way.

**Not in the listing, by F1 as written:** HIT and MISS have no name of their own; their rows are in `decided` with the class in a column.

**Found by the builder outside the task, not fixed:** `--sample` crashes on a date that is not JSON-serialisable and leaves a partial file, before this edit as after; `owner_events()` leaves a file open.

**How the build went (Will asked):** brief of about 30 lines plus this file; one run of about four and a half minutes; no stop, no intervention, no rework. PROME added the scorekeeper sentence itself.
