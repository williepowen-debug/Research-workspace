# L1410 repair result: the ORCH_LOG writer refuses a closeout row the reader cannot pair

**DAEDALUS, session daedalus-579c, 2026-12-04 20:15 ET (`date`).** Delivered as a package for PROME to install, as L736 and L748 were (`git show --stat cf074c5fc9 2b1aa69a84`). The live `scripts/orch_log.py` is NOT edited by this package: PROME is appending to the ledger tonight, and the install changes what its appends accept.

## What changes (one file: `scripts/orch_log.py`, +157 / -2 lines, `repair.patch`)

| Refusal (rc 2, nothing written) | Acceptance condition |
|---|---|
| `resolves` not a non-empty list of distinct 64-hex keys (a session id, a string, an empty list, duplicates) | A1 |
| a key of no row, of a resolution row, or of another desk, owner or session | A1 |
| the reader's own `reconcile` rejects the resolution (tied or out-of-order correction, resolution before the launch) | A1 |
| ASKED_RECEIPT or ALREADY_CLOSED with no `resolves` while a launch of the same session is open | A2 |
| the same, while a same-day launch of that desk is open under another session id, unless `--standalone-closeout` (echoed into notes as `STANDALONE-CLOSEOUT`; refused when not needed) | A2 |
| a receipt the reader reads UNKNOWN (missing ask or receipt text, a bad, future or off-date timestamp) | A3 |
| a `{`-JSON block that does not parse to the end of the cell (prose pasted after the object) | A4 |
| `resolves` on a CLOSE row (the reader never reads it) | A5 |
| a row that would make the reader's `read_touches` refuse the whole ledger: duplicate first-five-cell key, a date or touch token it cannot read | A6 |

Every refusal prints the offending value, the open launch keys of that desk and owner (same session first, then same date) and the exact `"resolves": [...]` to pass, and names `python3 PROME/tools/orch_closeout.py --date <date>` (A7). The checks run inside the existing lock, after the older refusals (their order is unchanged), and judge only the new row (A8, A9). The reader `PROME/tools/orch_closeout.py` and the ledger are not edited.

## Evidence

| Check | Result | File |
|---|---|---|
| New suite `test_orch_log_resolves_L1410.py` | 24 tests (`grep -c 'def test_'`), all pass; 8 subtests in the malformed-forms test | `tests.txt` |
| Existing `scripts/tests/test_orch_log_*.py` (closed rows, grouped in-flight, L736 view) | 46 pass with the patch (70 in the run) | `tests.txt` |
| Writer `--selftest` | 36/36 | `writer_selftest.txt` |
| Falsification: guard line replaced by `link = None` | 17 of the 24 tests FAIL (every test that expects a refusal); the 7 that expect only appends pass, as they should | this session, not kept |
| Production check on a TEMP COPY of the live ledger (3,796 rows) | `check` rc 0; replay of 309 closeout rows dated 12/01 to 12/04: 273 accepted, 36 refused, every refused row one the reader reads as UNKNOWN or that leaves a same-session launch open; launch, refused receipt, then the receipt built from the refusal's own key: rc 0 / 2 / 0, launch read ASKED_RECEIPT; live bytes unchanged | `production.txt` |
| Cost | one append on a live-size copy 0.42 s before, 0.60 s after | this session |
| Reader suites `PROME/tools/tests/test_orch_*.py` | 28 of 30 pass in the scratch copy; the 2 errors read live docs absent there (`PROME/CLOSEOUT.md`, the closeout SKILL) and are unrelated to the writer: run them in the live tree after install | this session |

## Neighbours (README contract)

| # | Category | Disposition |
|---|---|---|
| 1 | Ordinary | TESTED: one key, two keys (launch and ping), a single-row record with no open launch, a row with no block |
| 2 | Overlap | TESTED: a later correction of a resolved launch appends; a tied one is refused; a duplicate key is refused; a duplicate CLOSE summary (which the reader skips) still appends |
| 3 | Wrong owner | TESTED: other desk, other session, owner WILL, a resolution row's key, a key of no row |
| 4 | Missing information | TESTED: no `resolves` (same session; same day, other session, with and without the override), empty list, string, session id, list of a session id, duplicates, upper-case key, a number, null; receipt text missing; future and off-date stamps; JSON with trailing prose; the non-JSON `not-applicable (Will's window)` form untouched; a date and a touch token the reader cannot read |
| 5 | Concurrent activity | TESTED: two processes race tied receipts for one launch under the lock on a temp ledger; exactly one lands |

## Choices PROME and its reader should check

1. **Narrower than the DOCKET wording on one point, on the record's evidence.** L1410 reads "rejects … whose `resolves` is not a list of keys". Taken literally that refuses every receipt-state row without `resolves`, and 508 rows (9/2026 to 12/03, ARGUS and reader spawns logged once with their outcome) use that single-row form legitimately. The patch refuses a missing `resolves` only when a launch would be left open: same session (no override), or same desk and day under another session id (the six 11/19 to 11/20 rows of that shape were all receipts for the same-day launch). An older open launch of another session does not block (73 open launches sit in the ledger since September; blocking on them would make the override routine).
2. **Wider on four neighbours** (A3 to A6), each a row the reader cannot read or pair. A6 was widened at about 20:12 ET from a hand-written duplicate-key test to the reader's own `read_touches`, before the tests were final (recorded in the acceptance file).
3. **Fail closed:** if the reader cannot evaluate the existing ledger, every row with a JSON closeout block is refused; rows without one are unaffected.

## Four states

| State | Status |
|---|---|
| IMPLEMENTED | yes, as a package; not installed in `scripts/` |
| TESTED | author's suite: 24 new + 46 existing + 36 selftest pass; production check PASS on a temp copy |
| INDEPENDENTLY VERIFIED | NO. PROME commissions one reader who devises a counterexample of its own (consequential: a shared contract) |
| STILL UNRESOLVED | see below |

**Still unresolved, not in this repair:** (a) a list that names some but not all of a session's open launches is accepted, because the reader accepts it; the unnamed launch still reads open; (b) the 36 rows dated 12/01 to 12/04 that the patched writer would have refused stay as written (the ledger is PROME's; the refusal text gives the key for a link row), among them tonight's ARGUS `3-RECHECK` (a tied correction the reader rejects) and six 12/03 receipt rows with no `receipt` text that the reader reads UNKNOWN; (c) the 12/01 reader/otto-charter launch the packet names still has no receipt; (d) the pre-existing unclosed-file ResourceWarnings in `check` and `append` (lines the patch does not touch) print under `-W error::ResourceWarning` without failing a test; (e) no line in PROME's procedures yet names `--standalone-closeout`.

## Install (PROME, from the repository root)

```
P=AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04
sha256sum scripts/orch_log.py                      # must read 0e77438e…2b7f (target_hashes.json "before")
git apply --check "$P/repair.patch" && git apply "$P/repair.patch"
cp "$P/test_orch_log_resolves_L1410.py" scripts/tests/
cp "$P/ACCEPTANCE_orch_log_resolves_L1410_2026-12-04.md" PROME/tools/tests/
sha256sum scripts/orch_log.py scripts/tests/test_orch_log_resolves_L1410.py   # must match target_hashes.json "after"
python3 scripts/orch_log.py --selftest
PYTHONPATH="$PWD/scripts" python3 -m unittest discover -s scripts/tests -p 'test_orch_log_*.py'
python3 -m unittest discover -s PROME/tools/tests -p 'test_orch_*.py'
python3 scripts/orch_log.py check
python3 "$P/production_check.py" "$PWD"
```

Commit with PROME's own commit tool on the three exact paths: `scripts/orch_log.py`, `scripts/tests/test_orch_log_resolves_L1410.py`, `PROME/tools/tests/ACCEPTANCE_orch_log_resolves_L1410_2026-12-04.md`. If `sha256sum scripts/orch_log.py` does not read the "before" hash, do not apply: the writer moved and the patch needs a rebase.

## Added 2026-12-05 13:26 ET: the seven residue lines (PROME packet 12/04 20:23 ET)

All seven DECLINED, no second patch. Counts and reasons per line: `PROME/inbox/2026-12-05_from-DAEDALUS_l1410-residue-seven-lines-declined.md` (after PROME files it, under `PROME/inbox/processed/`). Re-open trigger: one row written after 2026-12-04 20:23 ET that the reader shows UNKNOWN or leaves open because of residue form 1, 2 or 4. Since the install: 5 launches dated 12/05, all paired, 0 UNKNOWN (one day; small).

