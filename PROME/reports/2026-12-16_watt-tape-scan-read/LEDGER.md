# Independent read: AGENTS/WATT/tape_scan.py (449 lines, e49022e6eb, 2026-11-16)

Reader: independent, read-only against the repo. Harness files in this directory: `guard.py` (patches `urllib.request.urlopen`, `socket.socket.connect` and `socket.create_connection` to raise and record), `cx.py`, `cx1.py`..`cx4.py` (counterexamples). All runs used `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python3`.
Network: zero requests sent. The guard's attempt log read `[]` on every offline run. It recorded exactly one blocked attempt in each of the two deliberate live-path runs (rows R-FLAGS below), and the guard raised before any socket opened.
Credentials: the script reads `PJM_API_KEY` from `os.environ` (tape_scan.py:~398). `fetch.py` fills `os.environ` from a gitignored `FORGE/tools/market-data/.env` at import (fetch.py:71-84, via power_watch.py:94). I never printed or read a value.
Repo changes: none. `git status --short AGENTS/WATT` was clean before and after (the only dirt in the tree is the pre-existing WALTER/SHADE files). No `__pycache__` was written.

## Headline

| Mark | Count |
|---|---|
| ❌ | 3 |
| ⚠️ | 6 (tests/replay blind spot; T-TAIL incl. A8 tail and A9 text; T-FEEDS; T-FLAGS; T-TOTAL incl. A6 skip; A5 edge cases unrun) |
| ✅ | 12 (22/22 tests; A1; A2; A3; A4; A4 look-back; A7; A10; T-DEM; T-CUT; 11/17 reproduced; raw-feed confirmation) |

Counts are per distinct finding, not per table row; rows inside the counterexample table carry their own marks.

The 11/17 fire IS found from the saved feeds, and the result agrees with the desk's record. The 22 of 22 tests pass. The three ❌ are all false-rc-0 paths, each built and reproduced. Two sit in `parse_payload` and one in `find_runs`; they are about data shape, not about the acceptance conditions as written.

## Step 1: author's tests

| Claim | Artifact | Command | Observed | Mark |
|---|---|---|---|---|
| 22 of 22 pass offline | tests/test_tape_scan.py | `PYTHONDONTWRITEBYTECODE=1 .venv/bin/python3 guard.py AGENTS/WATT/tests/test_tape_scan.py` | "22 of 22 checks passed", EXIT 0, NETWORK ATTEMPTS [] (VERIFIED) | ✅ |
| The tests never exercise DST, duplicate stamps, NaN, string `totalRows` or the tail tolerance, and all replay goes through `replay_fetchers`, which rebuilds items in ascending order | test file (whole); tape_scan.py:~410-440 | read | The 22 checks do not touch the three ❌ below. They cannot, because `replay_fetchers` re-sorts via `parse_payload` and re-serialises ascending, which erases the live listing order (VERIFIED by reading) | ⚠️ |

## Step 2: acceptance A1 to A10 checked against the code

| # | Claim (acceptance file) | Lines | How checked | Observed | Mark |
|---|---|---|---|---|---|
| A1 | One call when the gap sits in the unverified retention | scan(): call 1, then `holes=material(...)`; call 2 only `if holes` | cx1 C1: full-day tape, cutoff 12:00 | `calls=1`, "call 2: not needed" (VERIFIED) | ✅ |
| A2 | Finds 2+ consecutive prints at or above LMP_RED; demand limb as power_watch | find_runs; demand_pct vs power_watch.py:167-190 | C5a: 1000.0 x2 gives rc 1, 999.99 x2 gives rc 0. demand_pct matches power_watch (24 preceding hours, 20-row minimum, round 1 dp). The 11/17 replay with the demand file gives 100.3% and 103.0%, MET | VERIFIED. Caveat: runs are found on the stamp-keyed tape, and the tape can be wrong before find_runs sees it (see ❌ rows) | ✅ (with ❌ rows below) |
| A3 | Levels imported, nothing moved, nothing written | tape_scan.py:~63 import; `grep -n "1000.0\|500.0"` | The only `1,000` text is docstring/message text. Writes: none (no open-for-write). `git show --stat e49022e6eb`: files are scripts, tests, docs, boot.py, KB rows | VERIFIED | ✅ |
| A4 | Verified feed fills holes. Anything neither call covers is an UNKNOWN span with dates, rc 2, at most 2 calls | scan(), call-2 block, `unknown` list | C13a (retained data starts 11:30, no verified): "UNKNOWN span 11:00 to 11:30", rc 2, 2 calls. C3a/b/c: rc 2. The 11/14 replay with only `--replay-unverified` gives rc 2 and "UNKNOWN span 11-14 10:00 to 11-30 19:00" | VERIFIED | ✅ |
| A4 detail | The 60-minute look-back falling outside retained data cannot return 0 | missing_groups(tape, start, latest) starts at `start`, so head holes count | C13a rc 2. C13b (only the single stamp at `start` missing, next print under $1,000) rc 0, correct by the letter (a run needs 2 prints). C13c (single $1,500 at first stamp, `start` missing) rc 2 | VERIFIED | ✅ |
| A5 | Cutoff unreadable gives no API call and rc 2, never a one-day fallback | read_cutoff; main() | Read the code. The regex is `^\*\*Tape cutoff...` with re.M, so an indented or bulleted duplicate would NOT count as a second line. The future guard has a 10-minute tolerance (FUTURE_TOLERANCE). Tests cover missing, duplicated at line start, garbage, future | INFERRED beyond the tests (code read, not run on indented duplicates) | ⚠️ minor |
| A6 | Refusal, rate limit, timeout, empty payload, truncation all give rc 2 | scan() `except Exception`; parse_payload | C9b (null price), C9c ('abc'), C11a-d (empty, `{}`, `[]`, `items: None`) all rc 2. totalRows int > rows rc 2 (C10f). But a non-int `totalRows` skips the check (`isinstance(total,int)`, line ~118): C10d string "9999" and C10e float 9999.0 both returned rc 0 when the page ended inside the tail tolerance | VERIFIED. The skip is only reachable together with the tail tolerance (row T-TAIL) | ⚠️ |
| A7 | Run under way at the cutoff or at the latest print is labelled | find_runs flags in scan() | C1 and C1b: "STRADDLES THE CUTOFF", rc 1. C6a: "RUNNING AT LATEST PRINT", rc 1. C6b single at the last stamp rc 1 | VERIFIED | ✅ |
| A8 | Missing stamps cannot hide a run | missing_groups, material | C3a/b/c rc 2. C3d (single hole between two prints under $1,000) rc 0, correct. C2a hole filled from verified rc 1. Tail rule: `now - latest > TAIL_LIMIT (60 min)` | VERIFIED for holes. The tail is 60 minutes unread by design (row T-TAIL) | ✅ for holes / ⚠️ tail |
| A9 | The meaning of a null result is printed | verdict() | The rc 0 line reads "0 price-limb runs in the whole span on the feeds read. This says nothing about postings or EEA declarations (not read)". It does not state the unread tail (up to 60 min) | VERIFIED text | ⚠️ minor |
| A10 | boot.py wires the scan with rc and marker handling | boot.py:36, 245-251 | `rcs.append(("tape_scan", run_rc_and_marker([str(TAPE_SCAN)])))` at boot.py:251. I did NOT run boot.py (it calls other live legs) | VERIFIED by reading, NOT executed | ✅ |

## Step 3: replay of the gap, and the raw feed

Command (offline): `guard.py AGENTS/WATT/tape_scan.py --cutoff 2026-11-14T11:00 --now 2026-12-15T16:05 --replay-unverified sources/2026-12-15/dm2-fivemin-unverified-1130-1215.json --replay-verified sources/2026-12-15/dm2-fivemin-verified-1113-1215.json --replay-demand sources/2026-11-19/eia930-pjm-demand-1021-1119-2026.json`

| Claim | Observed | Mark |
|---|---|---|
| The script finds the 11/17 fire | `RUN 2026-11-17 07:00 to 07:30 EPT, 7 prints (verified): $1,824.33 / $2,113.87 / $2,120.64 / $2,074.14 / $2,030.89 / $2,121.83 ...; max $2,121.83`. The 7th print is $1,335.64 (the script prints the first 6). Demand: hour-beginning 11-17T12Z 100.3% MET; hour-ending 13Z 103.0% MET. Pre-grade "FIRED-ON-LETTER". rc 1. Call 1 returned 4268 unverified rows; call 2 (verified, 11-14 10:00 to 11-30 18:55) filled 4716 stamps. No other run in 11/14 to 12/15 | VERIFIED |
| Agrees with the desk (KB-WATT-255, workbook/KB.tsv:256) | The desk's prints 1,824.33 / 2,113.87 / 2,120.64 / 2,074.14 / 2,030.89 / 2,121.83 / 1,335.64, 06:55 $574.20 and 07:55 $57.93, and demand 100.3% and 103.0%, all match to the cent. KB-WATT-256 says the verified max after 11/17 was $704.97 on 11/18 16:30; the scan's per-day line shows `2026-11-18 max $704.97 @16:30` | VERIFIED |
| Independent of the script | I read the raw saved verified feed directly (`json.load`, own filter): 07:00 1824.328128, 07:05 2113.871865, 07:10 2120.640535, 07:15 2074.139907, 07:20 2030.894438, 07:25 2121.826379, 07:30 1335.635651; 06:55 574.199963, 07:35 621.085216. Seven consecutive >= 1000. The raw verified feed holds exactly these 7 stamps at >= 1000 in the whole file, and the saved unverified feed (starts 11/30 19:00) holds none | VERIFIED |
| Caveat on the saved material | The 11/17 print exists only on the verified feed here. The unverified feed that the live scan reads first no longer reaches back to 11/17 (15-day retention), so on 12/15 the script found it only through call 2. That is the designed path (A4) | VERIFIED |

## Step 4: counterexamples (all offline; synthetic payloads, `scan()` driven directly, so the raw listing order reaches `parse_payload` as it would live)

Base tape: 2026-12-10 00:00 to 23:55 at $40, cutoff 12:00, now 23:58, one payload standing in for call 1. "Contract" = the script's own docstring: rc 0 only if the whole span was read and no run.

| ID | What I built | Correct answer by the contract | Returned | Mark |
|---|---|---|---|---|
| C1 | Run 11:55-12:05 straddling the cutoff | rc 1 | rc 1, STRADDLES THE CUTOFF | ✅ |
| C2a | Run split across feeds: unverified has 14:00=1500 and a hole at 14:05, verified has 14:05=1500 | rc 1 | rc 1, "(unverified/verified)" | ✅ |
| C2b | Unverified has 14:00=1500 and 14:05=900 (present), verified says 14:05=1500 | Letter is graded on the verified feed, so a run exists on the verified feed. The scan reads verified only to fill holes | rc 0. See row T-FEEDS | ⚠️ |
| C3a-c | Two missing stamps; single missing between two $1,500; single missing beside a lone $1,500 (verified unavailable) | rc 2 | rc 2 each | ✅ |
| C3d | Single missing stamp between two prints under $1,000 | rc 0 (cannot complete a run) | rc 0 | ✅ |
| C4a | Run 14:00=1500, 14:05=1500, plus a duplicate 14:05 row at $900 listed after | Conflicting duplicates must not read as a clean tape: REVIEW or UNKNOWN | **rc 0**, 14:00 shown only as a "logged transient" single | ❌ R1 |
| C4b | Same, with the $900 duplicate listed before | rc 1 | rc 1 (which duplicate wins depends on listing order) | (shows R1 mechanism) |
| C4c, C4d | Shuffled rows; exact duplicate of a run row | rc 1 | rc 1 each | ✅ |
| C5a-c | Exactly 1000.0 x2; 999.99 x2; 1000.0 then 999.99 | 1, 0, 0 | 1, 0, 0 | ✅ |
| C6a, b | 2-print run at the last two stamps; single at the last stamp | rc 1 | rc 1 each, "RUNNING AT LATEST PRINT" | ✅ |
| C7a | A row for another pricing node at 14:05, price 55, listed after the run print | Rows for a different node must not overwrite the node asked for | **rc 0** (same mechanism as C4a: last row at a stamp wins) | ❌ R1 |
| C7c | Same with a `pnode_id: 99` field on the extra row | Should be rejected on the field | **rc 0**: `pnode_id` is never read; the request asks only for `datetime_beginning_ept,total_lmp_rt` | ❌ R1 |
| C7b | Other-node rows of $1,800 at 13:00 and 13:05 on a quiet tape | False REVIEW is cheap | rc 1, a false run (cheap direction) | ⚠️ minor |
| C9a | `total_lmp_rt` NaN (JSON `NaN` or "NaN") at 14:05 between $1,500 at 14:00 and 14:10 | REVIEW or UNKNOWN: an unreadable middle print must not read as quiet | **rc 0**: two singles listed as "logged transient" | ❌ R2 |
| C9b-f | null price; 'abc'; negative -500 beside a real run; numeric strings "1500.5"; Infinity | rc 2, rc 2, rc 1, rc 1, rc 1 | rc 2, rc 2, rc 1, rc 1, rc 1 | ✅ |
| C10a | Page ends 13:00, `totalRows` absent, now 23:58 | rc 2 | rc 2 (tail unknown) | ✅ |
| C10b, C10d, C10e, C10g | Page ends 23:00 (58 min before now) with a fire at 23:05 or 23:30 not in the payload, `totalRows` absent, string or float, or consistent | rc 2 by the docstring ("whole span read") | **rc 0** in each | ⚠️ T-TAIL |
| C10c | Page ends 22:55 (63 min before now) | rc 2 | rc 2 | ✅ |
| C10f | `totalRows` int 9999 > rows | rc 2 | rc 2 | ✅ |
| C11a-d | `totalRows 0` empty; `items: None`; `{}`; a bare list | rc 2 | rc 2 each | ✅ |
| C13a-c | Look-back start outside retained data (see A4 detail) | 2, 0, 2 | 2, 0, 2 | ✅ |
| D0-D4 | **Daylight-saving fall-back, built on the real saved 2026-11-01 payloads** (`sources/2026-11-05/dm2-fivemin-1029-1105.json`, unverified, listing DESCENDING in time; and `dm2-fivemin-verified-1028-1105.json`, ascending). I neutralised the real 00:25-00:35 spike and injected two UTC-adjacent $1,500 prints each time | rc 1 each | **Unverified feed as delivered: D2 (EDT 01:55 then EST 01:00), D3 (EDT 00:55 then EDT 01:00), D4 (EST 01:55 then 02:00) all return rc 0.** Both prints appear only in the "single prints, logged transient" line. D1 (both prints inside the repeated hour) rc 1. The same injections on the ascending verified file all rc 1 | ❌ R3 |

## Findings, ranked

| ID | Claim | Exact artifact and lines | Verification command | Observed | Proposed change | Mark |
|---|---|---|---|---|---|---|
| R3 | In the fall-back hour the first listed copy of a stamp is taken as EDT (fold 0) and the second as EST. The live unverified feed lists newest first, so the copies are swapped. A run whose two prints sit on opposite sides of an edge of the repeated hour is split in two and graded as two transient singles: false rc 0. The acceptance file's stated limit ("a run inside that hour is still found, clock time may be off by one hour") is true only for runs wholly inside the hour | tape_scan.py `parse_payload` (the `seen`/`fold=min(k,1)` loop, lines ~112-130); acceptance file "Limits stated up front" | `cx4.py`: real 11/1 payload, cases D0-D4. Listing order: `items[0]` is 12-15T16:00 and `items[-1]` is 11-30T19:00 in the saved unverified file of 12/15 and descending around 11/1 in the 11/5 file (VERIFIED from the files). The verified file lists ascending | D2-D4 rc 0 on the unverified file, rc 1 on the verified file. Replay cannot show it because `replay_fetchers` re-serialises ascending | Do not assign folds from listing order. Request and parse a UTC field (`datetime_beginning_utc`; it exists in other DM2 feeds in `sources/`, VERIFIED, but I did not check that these two feeds offer it, UNKNOWN), or on any duplicated stamp inside a 01:00-02:00 EPT hour on a fall-back date return UNKNOWN for that span. Add a test built from `sources/2026-11-05/dm2-fivemin-1029-1105.json` served in its original order | ❌ |
| R1 | Duplicate stamps are collapsed last-row-wins, with no check that the two rows agree, outside the fall-back hour too. A row for another node or a revised print at a stamp that overwrites a run print makes the run vanish: false rc 0. `pnode_id` is neither requested nor checked. Whether the live API can return such rows is UNKNOWN (the query filters `pnode_id=1`); the script's job is to refuse what it cannot rule out | tape_scan.py `parse_payload`, the `out[...] = float(...)` assignment inside the sorted loop | `cx1.py` C4a/C4b, `cx2.py` C7a/C7c | C4a, C7a, C7c rc 0. Reversing the listing order flips the answer (C4b rc 1), so the result depends on listing order | In `parse_payload`, if a stamp occurs more than once outside a genuine 2-copy fall-back hour, or the copies' prices differ, raise (so the call is UNKNOWN, rc 2). If a `pnode_id` field is present, require all rows equal PJM_RTO_PNODE_ID | ❌ |
| R2 | A NaN price (JSON `NaN`/`Infinity`/"NaN" all parse through `float()`) is stored as a present, valid print. `NaN >= LMP_RED` is False, so it ends a run and, being "in the tape", suppresses the missing-neighbour flag: two $1,500 prints around a NaN are two quiet singles | tape_scan.py `parse_payload` (`float(r["total_lmp_rt"])`), `find_runs`, `material` | `cx2.py` C9a/C9a2 | rc 0 in both; null and 'abc' correctly give rc 2 | After `float()`, `if not math.isfinite(v): raise ValueError`. Infinity can stay (it reads as a run, rc 1) but a NaN must fail the call | ❌ |
| T-TAIL | rc 0 is documented as "whole span read", but the last up to 60 minutes may be unread. A fire in the last 55 minutes before now can yield rc 0, and the rc 0 line does not state the unread tail. The 60-minute tolerance is the author's A8 rule, so this is the stated contract, not a violation of it; but it conflicts with the docstring's "whole span read" and with the stated priority of this review | TAIL_LIMIT line ~65; scan(): `elif now_utc - latest > TAIL_LIMIT` | `cx2.py` C10b, C10g | rc 0 with a two-print fire 23:30-23:35 absent from a tape ending 23:00 (now 23:58) | Shrink TAIL_LIMIT to what the unverified feed's real publication lag needs (I could not measure it offline; the saved 12/15 unverified feed ends at the cutoff stamp 16:00 against a 16:05 cutoff line, VERIFIED), and print "tape ends HH:MM, N min before now, unread" on the rc 0 line | ⚠️ |
| T-FEEDS | Verified is consulted only to fill holes. Where the unverified print exists, it wins even if the verified print differs. The letter is graded on the verified feed. On the saved overlap (4,075 stamps, 11/30 19:00 to 12/14) the feeds differ by up to $473.93 (12/09 07:40: unverified $93.78, verified $567.71), one stamp crosses the $500 line, none crosses $1,000. The docstring and KB-192 acknowledge feed disagreement; the rc 0 line says "on the feeds read" | tape_scan.py scan(): `if t not in tape` in the call-2 fill | Saved-file comparison (own script, `cx` inline) and C2b | C2b rc 0 although the verified feed holds a run | Where the verified feed reaches (lag 1-4 days, KB-194), re-check stamps >= LMP_ORANGE on it, or print "unverified only for the last N days: not graded on verified" on every rc 0 | ⚠️ |
| T-FLAGS | The offline switch is `--replay-unverified` alone. Passing `--replay-verified` or `--replay-demand` without it is silently ignored and the script goes LIVE (the `if a.replay_unverified:` branch). Observed in my run B: a live call was attempted (blocked by the guard) | tape_scan.py main(), lines ~395-410 | `guard.py ... --cutoff ... --now ... --replay-verified F --replay-demand F` | `call 1 ... FAILED (NETWORK ATTEMPT BLOCKED)`, guard log shows one urlopen; and `--cutoff` alone does the same. A key was present in the process environment | Make the replay flags mutually dependent: if any `--replay-*` is given without `--replay-unverified`, exit 2 with a message | ⚠️ |
| T-TOTAL | `totalRows` check applies only to ints (`isinstance(total,int)`); a string or float skips it, and a payload with no `totalRows` is never flagged. The request has no `Order` parameter, and ROW_COUNT is 50000, so truncation shows up only as a hole (caught) or inside the tail (T-TAIL) | parse_payload ~line 118; dm2_live_fetcher qs | `cx2.py` C10d/e | rc 0 only when the cut falls inside the 60-minute tail | Coerce `totalRows` with `int()`, treat a missing value as UNKNOWN for call 1 | ⚠️ |
| T-DEM | Demand absent: handled correctly. A run with no demand replay stays rc 1 and prints "demand limb UNKNOWN (EIA-930: no replay demand file)" and "PRICE LIMB ONLY (demand UNKNOWN)". Demand never lowers the rc | scan(): `dmap, dfail`; demand_line | Run C (only `--replay-unverified`) and the author's test "demand fetch failing" | rc 1, pre-grade says the letter is not established | none. The live EIA path (`demand_live` via `fetch.eia_pjm_demand`) was NOT exercised | ✅ (live path UNKNOWN) |
| T-CUT | "Whole span read" is established by `missing_groups(tape, start, latest)` over every 5-minute UTC stamp from `start` to `latest`, plus the tail rule. A hole is not escalated only when it is a single stamp whose two neighbours are both under $1,000 (cannot complete a run: sound). Retention and look-back are covered by C13. The look-back cannot silently fall outside retained data | scan() | `cx2.py` C13a-c; `cx1.py` C3 | as in the table | none | ✅ |

## What I did NOT check

1. The live network path: no request to PJM or EIA was sent, by instruction. Whether the live unverified call lists newest first, whether it returns `totalRows` and whether it accepts `datetime_beginning_utc` are INFERRED from the saved files only.
2. `demand_live`/`fetch.eia_pjm_demand` and the live EIA-930 shape. Demand correctness was checked only against saved EIA payloads (2026-11-19 file) and power_watch's code.
3. `boot.py` itself was not executed (it runs power_watch's live legs); wiring was read only.
4. A5 edge cases (indented duplicate cutoff line, a cutoff 9 minutes in the future) were read in code but not run.
5. Spring-forward (March) stamps; two-copy listings in non-fall-back hours from the real API.
6. The posting limb and EEA2: the script does not read them (documented); I did not audit that.
7. Whether the live API ever returns another node's rows or revised duplicates (R1 is a refuse-what-you-cannot-rule-out finding, not an observed live failure).

## Plain summary

The core run logic is sound: thresholds, `>=` at exactly $1,000, runs at the cutoff and at the end of the tape, holes, empty and failed calls, and the look-back all behave as the acceptance file says, and the 11/17 fire reproduces to the cent from the raw verified feed. The three ❌ are data-shape holes where the script certifies a tape it has misread: duplicate or foreign rows, NaN prices, and the fall-back hour where the live unverified listing order swaps the copies. All three are cheap to close in `parse_payload`.

## Follow-up: exposure of the existing gap grade

Window 2026-11-14 11:00 to 2026-12-15 16:05 EPT. Raw scan of the two saved files with my own script (`json.load`, no tape_scan code), compared with the script's printed output from the Step 3 replay. No network, nothing changed in the repo. All VERIFIED.

| Check | Unverified (1130-1215) | Verified (1113-1215) |
|---|---|---|
| Rows; stamp range | 4,268; 11-30 19:00 to 12-15 16:00 | 9,216; 11-13 00:00 to 12-14 23:55 |
| (1) Stamps appearing more than once | 0 (no differing pairs, none at or above $1,000) | 0 (same) |
| (2) NaN, infinite, null, non-numeric prices | 0 | 0 |
| (3) pnode_id values | no `pnode_id` field in any row (only `datetime_beginning_ept`, `total_lmp_rt`); the rows are single-node by the query filter, not by field | same: no field, 9,216 rows |
| (4) Prints at or above $1,000 | none | 7: 11-17 07:00 to 07:30, 1824.33 / 2113.87 / 2120.64 / 2074.14 / 2030.89 / 2121.83 / 1335.64. The script printed exactly this one run and no single-print or "logged transient" line, so nothing at or above red went unreported |
| (5) Contains the 11-01 repeated hour | no (starts 11-30) | no (starts 11-13; zero rows dated 2026-11-01) |

The gap result (one run, 11/17 07:00 to 07:30; no other run) is NOT affected by ❌1, ❌2 or ❌3 on these files: there are no duplicate stamps, no non-finite or null prices, no foreign-node field, and no fall-back hour in either file. Limits: this shows the two saved files are clean, not that the live API would return them in this shape; the feed-disagreement caveat (T-FEEDS) still applies to the unverified-only days (up to $474 on 12/09, none crossing $1,000), and the 11/17 print rests on the verified feed alone.
