# Independent read: OTTO repairs A (3fb8a2e858), B (41fa36de49), C (5dd03faffc)

Reviewer: independent subagent, read-only against /home/willi/Research-workspace. Run 2026-12-01 about 20:40 to 20:50 ET (system clock; `date` printed 20:45:48 EST mid-run).
Sandbox: /tmp/claude-1000/-home-willi-Research-workspace-PROME/f4ef38d3-682c-43c6-abaf-8100e6a55fb3/scratchpad/otto_code/

## Verdicts

| Repair | Verdict | One line |
|---|---|---|
| A. panel_10d.py refuses unknown flags | **VERIFIED WITH RESIDUE** | 19 argument forms checked: every unknown, abbreviated, `=value`, positional, empty, `--` and junk-combined form is refused with rc 2, with zero network calls and zero writes. The no-argument path is byte-identical to the pre-fix version. Residue: `--history 0` passes the new validator and writes 9 false INVALID rows into the LIVE ledger (B1). |
| B. shelf_halt_monitor.py dry-run default, refuses FROZEN target | **VERIFIED WITH RESIDUE** | Default and `--dry-run` write nothing. `--write` on today's SHELF_ACTIVITY.tsv is refused rc 2 before any query. The real-write path (`--write <path.tsv>`) exists and its help text names it. Residue: the frozen check reads line 1 only and **fails open** on 7 of 11 banner variants, including the exact layout the file had until 20:36 tonight (M1). |
| C. HOLMAN_MONTHLY.tsv moved to workbook/ as LIVE | **VERIFIED** | The body is byte-identical to the old blob after the 4 declared header lines. No dead pointers in AGENTS/OTTO/ or PROME/. ledger_staleness.py scans the file and dates it from the content line (2026-11-06), not from git or mtime (2026-12-01). |

Counts: **blocking 1** (B1), **minor 9** (M1 to M9).

## Harness (what I ran)

- Code was extracted only by `git show <sha>:<path>`: new versions into `otto_code/scripts/`, pre-fix versions (`<sha>^`) into `otto_code/before/scripts/`. Ledger copies (`git show HEAD:...`) went into `otto_code/workbook/` and `otto_code/before/workbook/`. Each script's `OTTO_DIR = Path(__file__).parent.parent` therefore resolves to the sandbox, so `LEDGER` points at the sandbox copy.
- `otto_code/harness.py` loads the script and calls `main()`. It replaces `urllib.request.urlopen` with a stub that logs the call and raises OSError, makes `time.sleep` a no-op, wraps `builtins.open`/`io.open` (which covers `Path.open`) and `os.replace` to log every write-mode open, and raises PermissionError on any write outside the sandbox. It prints `HARNESS rc=… network_attempts=… writes=[…] first_event=…`.
- `otto_code/h0_probe.py` reproduces the `--history 0` case. It stubs `deal_filings` to return one filing sliced by `want`, stubs the two controls to True and stubs `fetch` to raise.
- md5 of the sandbox ledger was taken after every run. The live `AGENTS/OTTO/workbook/PANEL_10D.tsv` md5 is 41470377a4f7fa2a7da8f3c0ab20f53c, which matches the before/after md5 in the commit body. The harness never touched the live file.
- Repository-side commands: `git show`, `git grep`, `git log`, and a read-only run of `scripts/ledger_staleness.py OTTO` plus direct calls to its functions (it writes only inside its own `--selftest` temp dirs, which I did not run). `git status --short` was clean before and after.

## Counterexamples

### A. panel_10d.py (new version unless marked)

| # | What | Command (via harness) | Observed | Pass/Fail |
|---|---|---|---|---|
| A1 | help, long | `--help` | usage text, rc 0, net 0, writes 0 | PASS |
| A2 | help, short | `-h` | usage, rc 0, net 0, writes 0 | PASS |
| A3 | misspelled flag | `--dryrun` | REFUSED unknown '--dryrun', rc 2, net 0, writes 0 | PASS |
| A4 | abbreviated long option | `--dry` | REFUSED, rc 2, net 0, writes 0 | PASS |
| A5 | `--flag=value` | `--dry-run=1`, `--only=EART` | both REFUSED, rc 2, net 0, writes 0 | PASS |
| A6 | bare positional | `EART` | REFUSED, rc 2 | PASS |
| A7 | empty string | `""` | REFUSED unknown '', rc 2 | PASS |
| A8 | valid + junk | `--dry-run --junk`; `--history 2 -x` | REFUSED, rc 2, net 0 | PASS |
| A9 | junk before help | `--junk --help` | REFUSED, rc 2 (fails closed) | PASS |
| A10 | help before junk | `--help --junk` | usage, rc 0, nothing run | PASS |
| A11 | `--` separator | `-- --dry-run`; `--dry-run --` | REFUSED unknown '--', rc 2 | PASS |
| A12 | value flag without value | `--only`; `--only --dry-run` | REFUSED needs a value, rc 2 | PASS |
| A13 | negative history | `--history -3` | REFUSED whole number, rc 2 | PASS |
| A14 | unicode digit | `--history ²` | `isdigit()` True, then `int()` raises ValueError traceback; rc 1, net 0, writes 0 | PASS (fails closed, but ugly: M7) |
| A15 | selftest | `--selftest` | `selftest: 12/12 PASS`, rc 0, net 0 | PASS |
| A16 | **zero history** | `h0_probe.py --history 0` (EDGAR simulated as having filings) | passes `check_args`, `deal_filings` returns `out[:0]=[]`, **9 rows "INVALID, deal phrase matched no 10-D, check the name stem" added to the ledger copy**, rc 0, "seasoning check PASS" | **FAIL (B1)** |
| A17 | help token as a value | `--only -h` | accepted as a deal substring; 6 network attempts; ledger rewritten via `os.replace` (byte-identical content here), rc 0 | minor (M6) |
| A18 | non-matching deal | `--only ZZZ` | same as A17: networked run, ledger `os.replace`, rc 0 | minor (M6) |
| A19 | normal no-arg path, new vs pre-fix | `(no args)` in sandbox and in `before/` | stdout identical with timestamps masked; resulting ledgers byte-identical (`cmp`); both 33 network attempts, then `.tsv.tmp` write and `os.replace` | PASS |

Order check: `check_args` is the first statement in `main()` (panel_10d.py:734). Module import has no side effects: `first_event=None` on every refusal, so no open, fetch or write happens before the refusal. **VERIFIED.**

### B. shelf_halt_monitor.py (new version)

| # | What | Command | Observed | Pass/Fail |
|---|---|---|---|---|
| B-1 | help | `--help`, `-h` | Usage block naming `--write <path.tsv>`, rc 0, net 0 | PASS |
| B-2 | abbreviated | `--writ x`; `--dry` | REFUSED unknown, rc 2, net 0 | PASS |
| B-3 | `--flag=value` | `--write=<sandbox SHELF_ACTIVITY.tsv>` | REFUSED unknown, rc 2 | PASS |
| B-4 | frozen target, abs, rel, `..` path | `--write <abs>`; `--write workbook/SHELF_ACTIVITY.tsv`; `--write ./workbook/../workbook/SHELF_ACTIVITY.tsv` | REFUSED FROZEN (line 1 quoted), rc 2, net 0, writes 0, md5 unchanged | PASS |
| B-5 | frozen + dry-run either order | `--dry-run --write F`; `--write F --dry-run` | REFUSED FROZEN, rc 2 | PASS |
| B-6 | valid + junk | `--year 2026 --junk` | REFUSED, rc 2, net 0 | PASS |
| B-7 | `--` / empty | `-- --dry-run`; `""` | REFUSED, rc 2 | PASS |
| B-8 | `--write` no value | `--write` | REFUSED needs a value, rc 2 | PASS |
| B-9 | `--write ""` / a directory | `--write ""`; `--write workbook` | IsADirectoryError traceback, rc 1, net 0, writes 0 | PASS (fails closed, ugly: M3) |
| B-10 | default run | `(no args)` | 24 network attempts (stubbed), "[dry run, the default] row NOT written", writes 0, rc 0 | PASS |
| B-11 | bad year forms | `--year 26`; `--year 0` | accepted despite the "4-digit year" message; networked run; dry, writes 0 | minor (M4) |
| B-12 | **banner on line 2** (the real file as it stood at f151e2b4ad^, before tonight's swap) | `--write variants/v_line2_banner_pre_f151.tsv` | **Appended, rc 0** | **FAIL (M1)** |
| B-13 | a correction line prepended above the banner | `--write variants/v_prepended.tsv` | **Appended, rc 0** | **FAIL (M1)** |
| B-14 | UTF-8 BOM before `# FROZEN` | `variants/v_bom.tsv` | **Appended, rc 0** | **FAIL (M1)** |
| B-15 | `# Status: FROZEN`; tab-led; `⛔ FROZEN`; blank first line | 4 variant files | **all Appended, rc 0** | **FAIL (M1)** |
| B-16 | `# frozen`; `#FROZEN`; `FROZEN` (no hash) | 3 variant files | REFUSED, rc 2 | PASS |
| B-17 | `# FROZENISH` | variant | REFUSED (false positive, which fails closed) | PASS |
| B-18 | wrong LIVE ledger | `--write variants/v_live_panel.tsv` (copy of PANEL_10D.tsv) | Appended a shelf-schema row to a 10-D ledger, rc 0 | minor (M5) |
| B-19 | new dated file | `--write variants/new_dated_file.tsv` | header + row written; with every shelf ERR the row reads `OK-PARTIAL … NO HALT — every validated shelf issued this year … All 0 validated shelves … a REAL observed zero-halts reading` | PASS for the repair; pre-existing defect M2 |
| B-20 | pre-fix version, all ERR | `before/scripts/shelf_halt_monitor.py --dry-run` | same "VERDICT: NO HALT" on zero readings, so M2 predates the repair | context |

Order check: `parse_args` runs first in `main()`, and the frozen read happens inside `parse_args`. The only file opened before the network is the target, in read mode. A refusal therefore never truncates or appends: every refused run showed writes=[] and an unchanged md5. **VERIFIED.**

### Callers (A and B)

`git grep` over the whole repo (command lines extracted):

- `scripts/boot.py` `BOOT_SEQUENCE` runs only `predictions_due.py` and `catalyst_countdown.py` with `[]`. It calls neither repaired script, so **boot is not broken**. `catalyst_countdown.py` runs only `git log`. **VERIFIED.**
- `scripts/severity_divergence.py:296` hint `panel_10d.py --only EART --history 15` is accepted. **VERIFIED** (by `check_args` logic and A12/A13 neighbours).
- `docket/CATALYSTS.tsv` rows 4, 29, 53 use `panel_10d.py --only EART` (accepted). Rows 20, 47, 55 use bare `panel_10d.py` (unchanged path).
- `research/2026-10-25_catchup/READOUT.md:25-26` uses `shelf_halt_monitor.py --dry-run` and `panel_10d.py --only EART --dry-run` (both accepted).
- No crontab entries and no user systemd timers invoke either script (`crontab -l`, `systemctl --user list-timers`).
- Stale docs (not callers): see M8.

## Findings

### Blocking

**B1. `--history 0` is approved by the new validator and writes false rows into the LIVE PANEL_10D.tsv.**
- Claim: the repair intends that a mistaken invocation cannot rewrite the live ledger, and its validator checks `--history` explicitly ("needs a whole number"). Zero passes that check.
- File and line: `AGENTS/OTTO/scripts/panel_10d.py:721` (`not argv[i + 1].isdigit()` accepts "0"), `:739` (`want = int(...)`), `:397` (`return out[:want]` returns `[]`), `:781-787` (an empty filing list appends an INVALID "phrase matched no 10-D, check the name stem" row per deal), then merge and `write_ledger`.
- Command: `python3 -B otto_code/h0_probe.py --history 0`
- Observed: `PANEL_10D.tsv: 9 new row(s) … 174 total … seasoning check PASS`, rc 0. The diff shows 9 appended rows (one per panel deal) with an empty filing_date and collection_period and status INVALID. They key on `(deal, "filed:")`, so a repeat run replaces rather than accumulates them.
- Consequence: the 9 rows falsely say every deal's name stem matched nothing. The one known code reader (`severity_divergence.py:153`) drops non-OK rows, so no number moves. Human readers and other tools see junk in a LIVE ledger. The behaviour predates the repair; it is reachable now by a one-character slip (`--history 0` for `--history 10`).
- Status: VERIFIED by code reading and simulation. INFERRED for a live EDGAR run, because the network was stubbed. The path is deterministic once `deal_filings` returns `out[:0]`.
- Proposed change: in `check_args`, refuse `--history` values below 1 (`int(v) < 1`, after a `try: int(v)` that also closes M7). One line, before any fetch.

### Minor

**M1. The FROZEN check reads line 1 only and fails open.**
- Claim: per the commit body, "a target whose line 1 is a FROZEN banner is refused". That is true as written, but the protection disappears if anyone puts anything above the banner. This already happened: until f151e2b4ad at 20:36 tonight, SHELF_ACTIVITY.tsv carried an OTS-11 correction line above its banner, and the script would have appended to it (B-12).
- File and line: `shelf_halt_monitor.py:206-212` (`first.lstrip("# ").upper().startswith("FROZEN")`).
- Command: `harness.py scripts/shelf_halt_monitor.py --write variants/<v>.tsv` for 11 variants.
- Observed: these were appended with rc 0: line-2 banner, prepended line, BOM, `Status: FROZEN`, tab-led, `⛔ FROZEN`, blank first line. These were refused: `# frozen`, `#FROZEN`, `FROZEN`, `# FROZENISH`.
- Why minor and not blocking: with today's file the refusal holds, and every write needs an explicit `--write`.
- Proposed change: (a) refuse by identity, `target == LEDGER.resolve()` (LEDGER at `:61` is now unused), whatever the banner says; and (b) for other targets, reuse the fleet classifier `scripts/ledger_staleness.py:is_frozen` (6-line banner region, full dead-banner vocabulary), or at least scan every leading comment line, stripping a BOM, for a FROZEN token.

**M2 (pre-existing, outside the repair, bears on the 12/31 OTTO-07 grade). A run where every probe failed reports "NO HALT".**
- File and line: `shelf_halt_monitor.py:~271-277`. With `quiet == []`, the verdict is "NO HALT — every validated shelf issued this year" and the note is "All 0 validated shelves … a REAL observed zero-halts reading", even when all 8 shelves are ERR. Status is OK-PARTIAL and rc is 0.
- Command: B-19 and B-20.
- Proposed change: report a NO READING / INVALID verdict and a non-zero rc when `issuing + quiet == 0` or when errors exceed a bound. Route this to the OTTO owner before the 12/31 grade.

**M3. `--write ""` or `--write <directory>` gives an IsADirectoryError traceback.**
- Location: `:205-208`. Observed rc 1, before any network call and with no write. Fails closed, but there is no REFUSED line.
- INFERRED from the code, not run: `--write` to a file whose parent directory does not exist fails only at `write_row` (`:177`), after the full ~180 s probe.
- Proposed change: refuse a non-file target, or a missing parent directory, in `parse_args`.

**M4. `--year` accepts `26` and `0`** even though the message promises "4-digit year" (`:199-203`). This leads to a networked run with a nonsensical year. It is dry by default, so nothing is written. Proposed change: require `len(v) == 4`.

**M5. `--write` accepts any non-frozen file**, including a LIVE ledger of another schema. B-18 appended a shelf row to a PANEL_10D copy. Proposed change: refuse targets under `workbook/`, or require that an existing target's column header equal `COLUMNS`.

**M6. `--only` values are not checked against PANEL.**
- `--only -h` and `--only ZZZ` run the network controls and then `os.replace` the LIVE ledger with byte-identical content (rc 0). There is no data harm (merge is an upsert), but mtime and a write happen on a typo.
- Proposed change: refuse an `--only` value that matches no PANEL deal before any fetch.

**M7. `--history ²` raises a ValueError traceback (rc 1)**, because `isdigit()` accepts it and `int()` does not. Fails closed. The fix folds into B1's `try: int()`.

**M8. Stale documentation now contradicts the repaired code.**
- `AGENTS/OTTO/MEMORY.md:22` still says "`panel_10d.py` has no argparse: `--help` runs a full refresh."
- `AGENTS/OTTO/CLAUDE.md:530` still says "shelf_halt_monitor.py # OTTO-07 shelf-halt probe → workbook/SHELF_ACTIVITY.tsv". The DAEDALUS changelist item 4 named this charter line. OTTO's punchlist commit 9dd7999128 lists a pending charter batch, so this may be queued (UNKNOWN).
- Proposed change: correct both lines in the owner's next pass.

**M9 (C, observation). When the staleness check fires for HOLMAN.**
- At boot, OTTO runs `ledger_staleness.py OTTO --quiet` (`boot.py:207`), which uses the default `--days 30` measured against STATUS's vintage. The `--abs-floor` option is not passed.
- HOLMAN turns STALE once OTTO's STATUS vintage passes about 2026-12-06. That is a few days before Holman's expected 12/07 to 12/10 application, so it fails toward alarm.
- If OTTO's STATUS does not move, the relative check never fires. The commit claim "a missed monthly application will flag at boot" is approximately true, with that timing. INFERRED from `scan_agent` (`ledger_staleness.py:948-975`) and the default at `:1194`.

## C. Detail

| Check | Command | Observed | Status |
|---|---|---|---|
| Body byte-identical | `git show 5dd03faffc^:…/research/2026-11-06_close-refresh/HOLMAN_MONTHLY.tsv` vs `tail -n +5` of the new blob; `cmp` | "BODY BYTE-IDENTICAL"; old blob 1,121 B (`wc -c`); HEAD blob == commit blob | VERIFIED |
| Added lines are declared | `head -4` | 4 `#` lines: `Status: LIVE ledger. Last real data refresh: 2026-11-06 …`, what it feeds, next row, move note | VERIFIED |
| Old path fully moved | `ls research/2026-11-06_close-refresh/` | READOUT.md only | VERIFIED |
| Pointers in AGENTS/OTTO/ and PROME/ | `git grep -n HOLMAN_MONTHLY`; `git grep close-refresh` | STATUS.md:38 names `workbook/HOLMAN_MONTHLY.tsv`. READOUT.md:13 is updated. CATALYSTS.tsv:31 names the bare filename, which resolves by name. No pointer anywhere in PROME/. Every other `close-refresh` hit points at READOUT.md, which still exists. The two DAEDALUS files that cite the old path are the changelist describing the pre-move state (history, outside the AGENTS/OTTO/ + PROME/ scope). | VERIFIED |
| Inside the scan | read `scan_agent` + `read_ledger_glob` (no OTTO `workbook/LEDGER_GLOB`, so the default is `workbook/*.tsv`); `is_exempt` substrings (schema/archive/_old_/backup/_bak/history/template) do not match the name; `is_frozen` returns False (`Status: LIVE` wins) | `ledger_staleness.py OTTO` lists `ok +26d AGENTS/OTTO/workbook/HOLMAN_MONTHLY.tsv`, 11 ledgers scanned, rc 0 | VERIFIED |
| Vintage is content-derived | `file_time` prefers `content_time` (the regex `Last real data refresh:` over the first 8 lines), then git, then mtime; direct call | `content_time 2026-11-06T00:00`, `git_time 2026-12-01T20:40:07`, `file_time 2026-11-06T00:00`, one clock. The reported +26d equals STATUS (12-01 20:40) minus 11-06, not git time (which would read +0d) | VERIFIED |

## What I did not check

- No networked run of either script, by design. The live EDGAR behaviour of `--history 0` is INFERRED from code plus simulation.
- I did not exercise `--backfill`'s write path or its interaction with the new parser beyond the code reading. It is a bare flag and is accepted.
- I did not run `ledger_staleness.py --selftest` or `--all`, and did not check other desks' ledgers.
- I did not check whether the OTTO-07 12/31 grade procedure names a dated `--write` path (the Cadence note says it will). UNKNOWN.
- The 20f966… md5 in commit B's body describes SHELF_ACTIVITY.tsv as it stood during the runs. The file now hashes 6fbfe33f… because the same commit edited its Cadence note. I did not reconstruct the pre-edit working copy.
- The pre-existing `deal_filings` returns `[]`, not a tuple, when there are no hits (`panel_10d.py:386`), which makes the caller's unpack raise; the caller catches it as "ERROR resolving". This is outside scope and noted only.

## B1 re-check (commit 6f1888648c, run 2026-12-01 about 20:50 ET)

**Verdict: FIXED.** No new blocking finding.

**Scope of the diff.** `git show --stat 6f1888648c` shows one file, `AGENTS/OTTO/scripts/panel_10d.py`, +11/-3, all inside the `--history` branch of `check_args`. `git diff 6f1888648c HEAD -- AGENTS/OTTO/scripts/panel_10d.py` is empty, so HEAD runs this exact code. Nothing else changed: `main()`, the fetch path and the write path are as in 3fb8a2e858, so the A19 result (no-argument path identical to before the fix) carries over. VERIFIED.

**Method.** `git show 6f1888648c:…/panel_10d.py > otto_code/b1/scripts/panel_10d.py`, with the ledger copy in `otto_code/b1/workbook/`. Each case ran as `harness.py scripts/panel_10d.py --history "<v>"` with the network stubbed and writes outside the sandbox blocked. `h0b1_probe.py` is h0_probe pointed at the fixed copy: EDGAR is simulated as having filings and the controls are stubbed to True.

| Value | Expected | Observed | Pass |
|---|---|---|---|
| `0` | refuse | REFUSED "needs a whole number of 1 or more, got '0'", rc 2, net 0, writes 0 | PASS |
| `-1` | refuse | REFUSED, rc 2, net 0, writes 0 | PASS |
| `00` | refuse | REFUSED, rc 2, net 0, writes 0 | PASS |
| `²` | refuse | REFUSED (ValueError mapped to 0), rc 2, net 0 (M7 closed) | PASS |
| `""` | refuse | REFUSED, rc 2, net 0 | PASS |
| `1.0` | refuse | REFUSED, rc 2, net 0 | PASS |
| `" 3"` | legal under int() | accepted, rc 0, 33 network attempts, ledger rewritten as before | PASS (see minor) |
| `+3` | legal under int() | accepted, rc 0, normal run | PASS (see minor) |
| `99999999999999999999` | legal | accepted, rc 0; `out[:huge]` means every filing, a heavy fetch, not junk | PASS |
| `1` (smallest legal) | runs as before | accepted, rc 0, 33 network attempts (same as the pre-fix no-arg run), ledger copy content unchanged | PASS |
| own: `" 0"`, `0x1`, `1e3`, fullwidth `１`, Arabic-Indic `٣` | refuse | all REFUSED, rc 2, net 0 | PASS |
| own: `1_0`, `01`, `"3 "` | int() accepts (10, 1, 3) | accepted, normal run; `main()` parses with the same int(), so the value is consistent | PASS (see minor) |
| own, same class: a 0 hidden behind a legal value, `--history 3 --history 0` | refuse | REFUSED on the second occurrence, rc 2, net 0 (the check walks every occurrence; `main()` reads only the first) | PASS |
| own, same class: 0 combined with other flags (`--history 0 --dry-run`, `--dry-run --history 0`, `--only EART --history 0`, `--backfill --history 0`) | refuse | all REFUSED, rc 2, net 0 | PASS |
| own, same class: legal values against simulated EDGAR, `h0b1_probe.py --history 1` / `" 3"` / `+3` / `01` | no junk INVALID rows | 0 INVALID lines, "0 new row(s)", ledger copy content-identical (`diff -q`) | PASS |
| own, same class: `h0b1_probe.py --history 0` | refuse | "REFUSED … got '0'", rc 2 | PASS |

**Zero filings from an accepted value (INFERRED from code).** With `want >= 1`, `deal_filings` returns `out[:want]`, which is empty only when EDGAR lists no 10-D for the deal. That case is a genuine INVALID row, not junk. No accepted `--history` value can now produce the B1 row set.

**Minor (one line).** `int()` leniency means `" 3"`, `"3 "`, `+3`, `01` and `1_0` pass a check whose message says "whole number". This is harmless, because `main()` parses the value with the same `int()`. The commit body also lists `--history 15 --selftest` as an acceptance run, but `--selftest` returns before `--history` is used, so that run does not exercise a legal `--history` refresh. My `--history 1` run above covers that gap. M6 (`--only` values not checked against the panel) is outside this diff and still open.
