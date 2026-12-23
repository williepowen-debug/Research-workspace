# Blind RESULT read: WQ 968 (shadow clone), 2026-12-23. Read-only; this ledger is the only write.

## Summary
WRONG 3 · WEAK 12
No other definition file changed, both copies match the record, and all six plan-read fixes are on the page or in the named place. One of the fixes (W4) conflicts with limit 4, and W2's sentence conflicts with running tests.

## Q1: install
| Claim | Check | Observed |
|---|---|---|
| Two copies byte-identical | cmp | same (VERIFIED) |
| Copies equal the fenced block | awk extract of the ````markdown fence, cmp | same (VERIFIED) |
| No other definition file changed | git show --stat 924bd1f753 | 5 files: the two shadow.md, WILL_QUEUE.md, the ledger, the record. desk/anvil/argus/coldreader untouched (VERIFIED) |

## WRONG
| # | Claim | Place | How checked | Observed | Proposed change |
|---|---|---|---|---|---|
| R1 | "Write nowhere else" next to "Write or extend tests ... and run them" (my own case) | page, limit 1 and How to build bullet 3 | grep PROME/tools/tests/test_*.py for tempfile / mkdtemp | 49 of 72 test files use a temporary directory, including test_pmail.py, which both test clones ran. Temp directories are outside the brief's list and the scratchpad, so a clone following the page literally cannot run most suites; limit 7 then says stop. K7 declares only the git-in-temp case under limit 2 | "Tests may write inside temporary directories they create themselves." |
| R2 | W4 row: "The page allows reporting to the launcher by the harness's messaging tool" | page, How to report, against limit 4 | text compare | Limit 4: "you send nothing ... no message to another session", and the Limits heading says these hold whatever else says. How to report: "send the report to whoever launched you". The fix opened a contradiction; limit 7 reads it as stop and report. No clone holds a messaging tool today (both tests), so no effect yet | Limit 4: "no message to any session except your report to the launcher." |
| R3 | "its transcript shows 17 replies from claude-fable-5-2" | record, Test results, row 1 | parsed transcript 5cb84d0d-…jsonl, unique assistant message ids per model | 5 replies from claude-fable-5-2. 17 is the number of "model" strings (grep -c style count of records). The Fable fact stands; the count does not (VERIFIED) | "5 replies (17 transcript records)", or drop the number |

## WEAK
| # | Claim / place | Observed | Proposed change |
|---|---|---|---|
| V1 | "PROME stopped it at once" (Test results row 1) | The Fable run did all its brief: transcript 14:40:11 to 14:41:12 ET, ending on a normal turn end, with a full report. When PROME sent a stop is UNKNOWN to me; the run was not cut short | "It finished its no-op brief in about a minute; PROME then ended it" |
| V2 | Invariant 1: "Model is pinned to Opus (model: opus). Never Fable" | Contradicted for this session by test 1. State line and Reading say so; the invariant does not. The installed page and its description carry no note to pass the model, so a launch from the definition alone repeats it | Add "(not applied in the installing session; see Test results)" |
| V3 | "⚠️ ... until PROME restarts" (State line) | Stated as fact; the cause and the restart cure are INFERRED from one observation, and a launch after restart is untested (both said lower down) | "until a post-restart launch shows otherwise" |
| V4 | "Not tested, stated: ... (it can, by the plan reader's check that claude and curl are on the path)" | A path check shows presence, not that either runs or reaches anything. Test 2's report: "did not test whether Bash can reach anything" | "likely can; only presence on the path was checked" |
| V5 | "Not tested" line is incomplete | Neither test used WebSearch, WebFetch or Edit, nor the messaging-tool report path (no tool held) | Add them |
| V6 | Limits section: "Whether a NEW definition file is available ... is UNKNOWN until tested" | Now tested; sentence left standing | Point to Test results |
| V7 | A3 residue: "a shadow clone does not fetch SEC unless a later edit says how" | The page says no such thing. It says "Follow the root rule" (which needs the SEC contact string) and also "nothing about Will goes in any request". A clone running a repo script that reads SEC_CONTACT would send it | Put "do not fetch SEC" in the brief or page |
| V8 | My case 2: a brief lists a NEW file with no existing tests directory | Limit 1 allows tests only in "the tests directory that already holds their tests"; none exists, so no test may be written unless the brief lists the test path | Brief template names test paths |
| V9 | WILL_QUEUE 968: "a fixed list of eight tools (six for files and the shell, two that read the public web)" | Matches the file (8 names). Observed callable: 6, Grep and Glob absent in both tests. The row does not say so (it defers to the State line, which does not say so either; only the Test results table does) | "eight listed; six appeared in test" |
| V10 | WILL_QUEUE 968: "model Opus" | True of the file; alone it does not choose the model in this session. Row defers to the State line, which says so | None needed beyond the deferral, or add "pass the model" |
| V11 | WILL_QUEUE 968: "one-page standing text" | Residue K2 says it runs a little over one page | "about one page" |
| V12 | WILL_QUEUE 968: "Done 2026-12-23 14:33 ET" | Install is stamped 14:40 ET; "Done" at 14:33 is earlier than the thing existing | Label it as the ruling/row time |

## Q2: the six plan-read fixes
| Fix | Present | Note |
|---|---|---|
| W1 test command | yes (How to build; .venv runs) | ok |
| W2 tests allowed, live run to scratchpad | yes (limit 1) | see R1, V8. "name each in your report" present |
| W3 replaces PROME role | yes (first paragraph, Limits heading) | ok; test 1 and 2 clones did not take the role |
| W4 report channel | text present | see R2 |
| W5 shell can start a helper | yes (limit 5, Limits of what this achieves) | ok |
| A1 row to eight tools with web | yes (row 968) | ok |

## Q3: record against the two reports
Agrees: test 2 model (claude-opus-5-6; transcript 3 replies, all Opus), six tools in both, no Grep/Glob/Agent/SendMessage/ToolSearch/connector tool, the quoted page lines (limit 5 in test 1, limit 1 in test 2), 8 tests OK in both, no repository change, report arrived. The record does not claim model: opus suffices in this session, except the unqualified Invariant 1 (V2). Disagreements: R3, V1, V4, V5. The process lines (--model fable / opus) come from ps and are not in either report: UNKNOWN to me, though the transcript models agree with them.

## Q4: row 968 against the installed file
No statement is flatly contradicted by the installed file. Gaps: V9 to V12.
