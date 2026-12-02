# Independent read: OTTO's boot.py and shelf_halt_monitor.py repairs (135ea27ad0)

Saved by PROME 2026-12-01 22:45 ET (`date`), context af3c4aae. A fresh Opus reader, read-only against the repository, executing on copies with the network stubbed. Read 1 of this episode. **States:** shelf_halt_monitor.py wording repair INDEPENDENTLY VERIFIED (2 minor). boot.py repair IMPLEMENTED and TESTED for a missing ledger, STILL UNRESOLVED for three blocking cases (a crash after the banner; a malformed or empty predictions ledger; the same hole in catalyst_countdown.py). Until OTTO repairs them, a boot line "ran cleanly" or OK from OTTO's boot does not establish that the predictions or catalysts ledger was readable. The reader's ledger, verbatim:

# Independent read: commit 135ea27ad0 (OTTO B2 boot.py, A5 shelf_halt_monitor.py)

Reviewer: independent, read-only. Date 2026-12-01 (box clock, ET). Repository not edited, staged or committed; no script run in place; no network (the shelf harness replaces `urllib.request.urlopen` with a raising stub and `phrase_exists` with a scripted stub).
Workspace: `/tmp/claude-1000/-home-willi-Research-workspace-PROME/af3c4aae-10e2-4da3-8e6a-0bf221706773/scratchpad/b2_read/`. It holds `ws_new` (scripts at 135ea27ad0), `ws_old` (scripts at 135ea27ad0^), the ledgers from the commit, a synthetic WINTERKORN_MEMORY/STATUS, one `c_<case>_<ver>` copy per case, `run_case.sh` and `harness/shelf_harness.py`. Every boot run used `--no-price`. `ledger_staleness.py` is absent from the fake tree, so those steps do not run.

## Ledger

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| 1 | Owner test reproduces: a missing predictions ledger is now FAIL, its ERROR line is shown, and boot exits 1. Before the commit it read "✓ ran cleanly, no alerts", FINDINGS, rc 0. | boot.py@135ea27ad0:142-145, 188-190; predictions_due.py@135ea27ad0:57-59 | `run_case.sh c_c0_{old,new}` (PREDICTIONS.tsv removed) | old: "✓ ran cleanly, no alerts", FINDINGS, BOOT_RC=0. new: "ERROR: …PREDICTIONS.tsv not found.", FAIL, BOOT_RC=1 | none | (pass) | VERIFIED |
| 2 | A healthy boot is unchanged. | boot.py@135ea27ad0 | full boot output on old and new copies, timings stripped, then `diff` | Byte-identical. Predictions OK, Catalyst OK, BOOT_RC=0 | none | (pass) | VERIFIED |
| 3 | An ordinary overdue forecast is still FINDINGS, not FAIL. | boot.py@135ea27ad0:191-194 | C1: an OPEN row with Resolve_Date 2026-11-01 appended | 🔴 OVERDUE row shown, FINDINGS, BOOT_RC=0 (same as old) | none | (pass) | VERIFIED |
| 4 | **A producer that crashes AFTER printing its banner is still reported as "✓ ran cleanly, no alerts" / FINDINGS / boot rc 0.** This is the defect's exact symptom. The banner marker is printed before any work (predictions_due.py:52-54), so the marker check is passed. An uncaught exception exits 1 and is read as "findings". The traceback goes to stderr, and `producer_error` only tests lines that start with "ERROR". The key filter also never displays the `  STDERR:` line. | boot.py@135ea27ad0:59-78, 171-182, 188-194; predictions_due.py@135ea27ad0:32 | C2: ledger path is a directory (IsADirectoryError). C3: undecodable bytes appended (UnicodeDecodeError). C5c: ledger chmod 000 (PermissionError) | All three on the new code: "✓ ran cleanly, no alerts", ⚠️ FINDINGS, BOOT_RC=0. Run directly, the producer prints its banner and a traceback, rc 1. Old code identical. | Key the completion marker on an END-of-run line (for example the "N OPEN \|" summary, or an explicit `END OTTO …` line), not the opening banner. Alternatively FAIL whenever stderr contains "Traceback". Either way, show the stderr line when status is FAIL. | **BLOCKING** | VERIFIED |
| 5 | **A malformed (not missing) predictions ledger is certified OK.** The defect names "missing or malformed". `load_predictions` accepts any file. A wrong delimiter, a renamed `Status` column or a 0-byte file parse to zero OPEN rows, so the scan reads "0 OPEN \| 🔴 0 overdue", rc 0, and boot reports ✅ OK, rc 0. | predictions_due.py@135ea27ad0:28-39, 61, 132-138 | C4: 0-byte file. C5: tabs replaced by commas. C5b: header `Status` renamed to `State` | All three: "0 OPEN \| 🔴 0 overdue \| 🟠 0 due soon \| ⚠️ 0 unresolved non-OPEN", ✅ Predictions Due OK, BOOT_RC=0 | predictions_due should check for an empty file and for the required columns (ID, Status, Resolve_Date). On failure it prints `ERROR: …` and returns 2 (boot.py already maps rc≥2 to FAIL). A header-only ledger may stay a legitimate quiet scan. | **BLOCKING** | VERIFIED |
| 6 | The same malformed-ledger hole exists in the other ledger sub-step, catalyst_countdown. | catalyst_countdown.py@135ea27ad0:133-145, 179-181, 189-193 | C14: CATALYSTS.tsv 0 bytes. C15: header `date` renamed to `Date` | Both: "✓ ran cleanly, no alerts", ✅ OK, BOOT_RC=0 | Same as #5: require the `date` column and a non-empty header. | **BLOCKING** (same class as #5) | VERIFIED |
| 7 | A missing CATALYSTS.tsv is now FAIL. Before the commit it was FINDINGS, rc 0. This is a side-effect of the repair and correct. | boot.py@135ea27ad0:188; catalyst_countdown.py:176-178 | C6 on old and new | old: "✓ ran cleanly", FINDINGS, rc 0. new: ERROR shown, FAIL, rc 1 | none | (pass) | VERIFIED |
| 8 | A timeout and a crash BEFORE the banner give FAIL and rc 1 (correct), but the step block still prints "✓ ran cleanly, no alerts". The reason (the `TIMEOUT after Ns` line, or the STDERR traceback) is not shown without --verbose. The acceptance condition "FAIL with a visible reason" is unmet for these. | boot.py@135ea27ad0:75-76, 142-145, 181-182 | C7: syntax error appended to the producer. C10: a copy whose only change is `run()` timeout 60→2, with the producer sleeping 5 s | C7: "✓ ran cleanly, no alerts" + ❌ FAIL, BOOT_RC=1. C10: same, the TIMEOUT line hidden | When status is FAIL, print the first non-blank lines of `out` (or add "TIMEOUT", "STDERR" and "SKIP" to `key`). Never print "ran cleanly" for a step whose status is FAIL. | MINOR (the failure is not hidden: the summary row and the rc are right) | VERIFIED |
| 9 | A producer that prints ERROR only to stderr and returns 1 grades FINDINGS, rc 0. The first stderr line carries the prefix `  STDERR: `, so `startswith("ERROR")` misses it. No current producer does this: both write ERROR to stdout. | boot.py@135ea27ad0:72-73, 188 | C12: a fake producer with the banner, `ERROR:` on stderr, rc 1 | "STDERR: ERROR: ledger unreadable" is shown (the key matches the substring), ⚠️ FINDINGS, BOOT_RC=0 | Strip the `STDERR:` prefix before the test, or test the stderr lines separately. | MINOR | VERIFIED |
| 10 | A producer that prints ERROR but returns 0 is now FAIL. The direction is fail-closed. | boot.py@135ea27ad0:188-190 | C8: a fake producer with the banner, `ERROR:` on stdout, rc 0 | ERROR shown, ❌ FAIL, BOOT_RC=1 | none | (pass) | VERIFIED |
| 11 | A false FAIL is possible when a genuine finding row's first printed field begins with "ERROR". For predictions that field is the ID; for catalysts it is the priority. The real ledgers use `OTTO-NN` IDs and glyph priorities, so this is contrived. Event text that contains "ERROR" mid-line only adds a displayed line and cannot flip the status. | boot.py@135ea27ad0:188; predictions_due.py:93 | C9: an overdue row with ID `ERROR-1` | The overdue row is shown, but the step is ❌ FAIL, BOOT_RC=1 | Optional: match `^ERROR:` (with the colon), which is the form both producers emit. | MINOR | VERIFIED |
| 12 | A sub-step missing from disk is FAIL with a visible "SKIP: … not found" line. Unchanged. | boot.py@135ea27ad0:133-136 | C11 | "SKIP: predictions_due.py not found", ❌ FAIL, BOOT_RC=1 | none (the word SKIP beside a FAIL is a cosmetic mismatch) | (pass) | VERIFIED |
| 13 | stderr is cut to 400 characters. With long absolute paths the exception type and message fall past the cut, so even `--verbose` does not show *why* the step crashed. This predates the commit. | boot.py@135ea27ad0:73 | C2 with --verbose | Only the traceback header and the first frame are shown; "IsADirectoryError" is cut off | Keep the tail of stderr rather than the head (for example `stderr[-400:]`). | MINOR | VERIFIED |
| 14 | Shelf monitor, all shelves hit: the emitted VERDICT, note and TSV row no longer assert an observed absence of halts. They report annual-vintage coverage and say "current halt status NOT determined". | shelf_halt_monitor.py@135ea27ad0:302-309 | `shelf_harness.py <new> all_hit`; the same on old for comparison | new: "ANNUAL VINTAGE PRESENT on all 8 validated shelves; current halt status NOT determined" and "annual coverage only: it cannot exclude …", rc 0. A string check for NO HALT / ZERO-HALTS / REAL OBSERVED gives False for all three. old: "NO HALT …" / "REAL observed zero-halts reading" | none | (pass) | VERIFIED |
| 15 | Shelf monitor, partial coverage is explicit in both the verdict and the row. | shelf_halt_monitor.py@135ea27ad0:304-305, 310-314 | scenarios hit_plus_err (5 hit, 3 errors), hit_plus_inv (7 hit, 1 INVALID), one_hit_rest_err | Verdict "…on the N shelves read, M not read; current halt status NOT determined". Status OK-PARTIAL when there are errors. PARTIAL / INVALID suffixes present, rc 0 | none | (pass) | VERIFIED |
| 16 | Shelf monitor, the quiet-shelf path is unchanged (OTTO-07 CANDIDATE). | shelf_halt_monitor.py@135ea27ad0:293-298 | scenario some_quiet | "OTTO-07 CANDIDATE — quiet: ACA,Bridgecrest", rc 0 | none | (pass) | VERIFIED |
| 17 | Shelf monitor error paths still return nonzero with no verdict. | shelf_halt_monitor.py@135ea27ad0:284-292 | scenarios all_err (stubbed TimeoutError), all_invalid, all_neterr (real `phrase_exists` against the blocked urlopen, retry sleeps stubbed) | "NO VERDICT — no shelf probe succeeded", status ERROR, RC=1 in all three | none | (pass) | VERIFIED |
| 18 | In a partial run the note still opens "All N validated shelves show …", e.g. "All 1 validated shelves" with 7 of 8 not read. The verdict line and the PARTIAL suffix state the gap, but the opening phrase reads as full coverage. Separately, status stays `OK` rather than `OK-PARTIAL` when the only missing shelves are INVALID. That predates the commit. | shelf_halt_monitor.py@135ea27ad0:279, 306 | one_hit_rest_err, hit_plus_inv | As described | Open the note with "The N shelves read show …" when errors or invalid shelves are present. | MINOR | VERIFIED |
| 19 | The module docstring is now stale. It says "the emitted verdict/schema … are preserved" and refers to the "historical NO HALT verdict" as the current one; the emitted verdict has changed. | shelf_halt_monitor.py@135ea27ad0:36-41 | reading | Text contradicts lines 302-305 | Reword lines 36-41 to name the s054 verdict change. | MINOR | VERIFIED |
| 20 | No code consumer parses the old "NO HALT" verdict string, so the wording change breaks no reader. | repo HEAD, `*.py` / `*.sh` | `grep -rn "NO HALT"`; `grep -rln shelf_halt_monitor` | Only the monitor itself, a doc comment in panel_10d.py:32, and a CATO probe script. No string parser found. Non-script consumers (markdown, TSV readers by hand) were not searched. | none | (pass) | SEARCH-NOT-FOUND |
| 21 | Other behaviour changes in the boot.py diff beyond the repair: (a) any line containing "ERROR" anywhere is now displayed, and such a dated row no longer counts toward the "N dated row(s) filtered out" tally; (b) catalyst_countdown's own ERROR path now grades FAIL (#7). Neither is harmful. | boot.py@135ea27ad0:145, 171-176 | reading, plus C6 and C12 | As described | none | (info) | VERIFIED |

## Per-defect verdict

- **Defect (1), boot.py: PARTLY CLOSED.** The reproduced case (missing ledger, ERROR on stdout, rc 1) and its catalyst twin now FAIL with a visible reason and boot exits 1. The ordinary overdue → FINDINGS and quiet → OK paths are intact, and a healthy boot is byte-identical to before. Not closed:
  - **#4 (BLOCKING):** a crash after the banner is still "✓ ran cleanly, no alerts" / FINDINGS / rc 0.
  - **#5 and #6 (BLOCKING):** a malformed or empty ledger (wrong delimiter, renamed column, 0 bytes) is certified ✅ OK, "0 OPEN", rc 0, in both predictions_due and catalyst_countdown.
  - **#8 (MINOR):** timeout and pre-banner crash are FAIL but still print "ran cleanly" with no reason shown.

  The root cause is that the CHECK_STANDARD §8 rule 5 marker is an opening banner, not a completion line, and the producers do not validate ledger shape.
- **Defect (2), shelf_halt_monitor.py: CLOSED.** The emitted output (VERDICT line, note, TSV row) no longer asserts an observed absence of halts in any scenario: all hit, some hit plus quiet, some hit plus errors, some hit plus INVALID, one hit, none, or a source failure. Coverage and "current halt status NOT determined" are stated, partial coverage is explicit, and error paths return 1 with "NO VERDICT". Residue is MINOR wording (#18, #19).

**Counts:** BLOCKING 3 (#4, #5, #6). MINOR 6 (#8, #9, #11, #13, #18, #19; #12's cosmetic SKIP/FAIL wording is not counted). Passes 10. Tokens: 20 VERIFIED, 1 SEARCH-NOT-FOUND, 0 INFERRED, 0 UNKNOWN.

## Not checked / could not execute

- The price snapshot step: it needs the network and fetch.py. Run with `--no-price` throughout.
- The two `ledger_staleness.py` steps: the script is not in the scratch tree, and this diff does not change them.
- The shelf monitor's `--write` path and the FROZEN-banner refusal: not exercised, and this diff does not change them.
- Real EDGAR full-text-search behaviour: all shelf probes were stubbed.
- The other two files in the commit (WINTERKORN_MEMORY.md, SHELF_ACTIVITY.tsv): out of scope.
- Non-code consumers of the old verdict text (markdown docs, human readers).
- Windows / CRLF ledgers, and a header-only ledger (inferred to be a legitimate quiet OK).
- The timeout case (C10) ran on a copy of boot.py whose only change is the `run()` default timeout 60→2. Every other case ran the commit's code unmodified, with synthetic or mutated ledgers or fake producers.

---

**Read 2 of this episode, saved by PROME 2026-12-01 22:53 ET (`date`).** The same reader, resumed, bounded to diff 135ea27ad0..a670f64d33. **States after it:** earlier blocking #4 and #6 CLOSED; #5 PARTLY; six minors CLOSED. STILL UNRESOLVED, two blocking: F1 (introduced by the fix: a calendar with nothing inside 150 days returns before the END line, so a healthy quiet boot reads FAIL rc 1) and F8 (pre-existing: an overdue OPEN forecast with a missing field is counted nowhere and boot reads OK). One read remains in this episode (3 of 3). The follow-up, verbatim:

## Follow-up: re-check of a670f64d33

Scope: `git diff 135ea27ad0..a670f64d33` for boot.py, predictions_due.py, catalyst_countdown.py and shelf_halt_monitor.py. Between the two commits the scripts changed only in a670f64d33; the other commit, c69f7674f9, changed data rows only.
Fresh copies: `b2_read/ws_fix/` holds the four scripts plus PREDICTIONS.tsv and CATALYSTS.tsv at a670f64d33. Each case runs on its own copy `b2_read/f_<case>/`, driven by `fx.sh` and `sh.sh`. All boot runs used `--no-price`; no network; repository untouched. I did not rely on the owner's test matrix; every result below is my own run.

### A. Earlier findings, re-run on the new code

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| R4 | #4 (crash after the banner reads "ran cleanly" / FINDINGS / rc 0) is closed for the real producers. The marker is now the END line, which predictions_due and catalyst_countdown print only after a complete scan. | boot.py@a670f64d33:57-58, 141-160; predictions_due.py@a670f64d33:146; catalyst_countdown.py@a670f64d33:287 | f_c2 (ledger is a directory), f_c3 (undecodable bytes) | Both ❌ FAIL, BOOT_RC=1. The step shows "❌ did not complete a scan … Last output:" with the exception line (IsADirectoryError / UnicodeDecodeError). | none | CLOSED | VERIFIED |
| R5 | #5 (malformed predictions ledger certified OK) is closed at the header level. | predictions_due.py@a670f64d33:60-67 | f_c4 (0 bytes), f_c5 (commas), f_c5b (Status renamed) | All three: "ERROR: … malformed or empty: header lacks …", ❌ FAIL, BOOT_RC=1. Not closed at row level: see F8. | see F8 | PARTLY | VERIFIED |
| R6 | #6 (malformed calendar certified OK) is closed at the header level, and a missing calendar still FAILs. | catalyst_countdown.py@a670f64d33:179-186 | f_c14 (0 bytes), f_c15 (`date` renamed), f_c6 (missing) | All ❌ FAIL, BOOT_RC=1, ERROR shown. | none | CLOSED | VERIFIED |
| R8 | #8 (FAIL printed beside "ran cleanly") is closed. | boot.py@a670f64d33:204-210 | f_c7 (syntax error before the banner), f_c10 (timeout; see B) | C7: the FAIL block shows "SyntaxError: invalid syntax". No "ran cleanly" on any FAIL in this round. | none | CLOSED | VERIFIED |
| R9 | #9 (an ERROR: written to stderr was missed) is closed. | boot.py@a670f64d33:148-153 | f_c12: fake producer prints END, then `ERROR:` on stderr, rc 1 | ❌ FAIL, BOOT_RC=1 (previously FINDINGS, rc 0) | none | CLOSED | VERIFIED |
| R11 | #11 (a row ID beginning "ERROR" caused a false FAIL) is closed for `ERROR-1`. The colon form `ERROR:1` as an ID still FAILs; that is contrived, since real IDs are `OTTO-NN`. | boot.py@a670f64d33:152 | f_c9 (`ERROR-1` overdue), f_c9c (`ERROR:1` overdue) | ERROR-1: ⚠️ FINDINGS, rc 0. ERROR:1: ❌ FAIL, rc 1. | none | CLOSED (contrived residue) | VERIFIED |
| R13 | #13 (stderr cut before the exception name) is closed: the tail of stderr is kept, so the exception line is visible. It interacts badly with the Traceback test; see F3. | boot.py@a670f64d33:76 | f_c3, f_c5c | "UnicodeDecodeError: …" and "PermissionError: …" are visible in the FAIL block. | see F3 | CLOSED | VERIFIED |
| R18 / R19 | #18 and #19 (shelf wording) are closed. A partial run's note opens "The N shelves read show"; a full run keeps "All N validated shelves". The docstring now names the s054 verdict change. Every scenario still avoids NO HALT / zero-halts / REAL observed, and error paths still return rc 1 with "NO VERDICT". | shelf_halt_monitor.py@a670f64d33:36-44, 309-311 | `shelf_harness.py <ws_fix copy>` for all_hit, hit_plus_err, hit_plus_inv, one_hit_rest_err, some_quiet, all_err, all_neterr; `sed -n 36,45p` | As stated. One cosmetic residue: "The 1 shelves read". | none | CLOSED | VERIFIED |
| R0 | The ordinary paths are unchanged: a healthy boot is OK with rc 0, an overdue forecast is FINDINGS with rc 0, and the fix makes no healthy run on the live ledgers FAIL. | boot.py@a670f64d33 | Healthy boot on ws_fix, diffed against the 135ea27ad0 scripts on the SAME a670f64d33 ledgers (timings stripped); f_c1 (overdue row) | Healthy output IDENTICAL, all OK, BOOT_RC=0. Overdue: ⚠️ FINDINGS, BOOT_RC=0. A missing script is still FAIL with "SKIP: … not found". | none | (pass) | VERIFIED |

### B. The two cases the owner did not run

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| B-T | A sub-step timeout gives FAIL with a visible reason and boot rc 1. | boot.py@a670f64d33:78-79, 204-210 | f_c10: a copy whose only change to boot.py is `run()` timeout 60→2; the producer sleeps 5 s | "TIMEOUT after 2s" shown twice (key filter and FAIL tail), ❌ FAIL, BOOT_RC=1 | none | (pass) | VERIFIED |
| B-P | An unreadable ledger (chmod 000) gives FAIL with a visible reason and boot rc 1. | predictions_due.py@a670f64d33:32 via boot.py | f_c5c | "PermissionError: [Errno 13] Permission denied: …" in the FAIL tail, ❌ FAIL, BOOT_RC=1 | none | (pass) | VERIFIED |

### C. Fresh counterexamples aimed at the fix

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| F1 | **New false FAIL on a legitimately quiet calendar.** catalyst_countdown has an early `return 0` that prints "No catalysts within 150 days." but no END line. A complete, healthy scan of a calendar with no rows in the horizon therefore grades FAIL and boot exits 1. Under 135ea27ad0 the same input was ✅ OK, rc 0, so this is a regression introduced by the END-marker change. Today's live calendar has upcoming rows, so it does not fire now. | catalyst_countdown.py@a670f64d33:232-234 | f_f1 (only a 2027-09-01 row), f_f1b (only a 2026-01-05 row, outside the fired window); f_f1b against the 135ea27ad0 copy for comparison | Fix: "❌ did not complete a scan … No catalysts within 150 days.", ❌ FAIL, BOOT_RC=1 for both. 135ea27ad0: ✅ OK, BOOT_RC=0. | Print the END line before `return 0` at line 234. Better still, print END once from a single exit point; this is the missed-return-path failure the marker design invites. | **BLOCKING** (fails a healthy run; low present likelihood) | VERIFIED |
| F8 | **A malformed ROW still disappears silently.** An OPEN, overdue row missing one field is shifted one column, so its Status cell is empty and it is counted nowhere. Boot reports "6 OPEN \| 🔴 0 overdue", OK, rc 0. That is the "OPEN-but-stale" miss the producer exists to prevent. The header check cannot see row-level damage. This predates the fix (same result on 135ea27ad0's logic) and is a residual of #5, not a regression. | predictions_due.py@a670f64d33:35-38, 69-77 | f_f8: `OTTO-98\tShifted overdue call\t2026-01-01\t2026-11-01\tOPEN\t\t\t` appended | ✅ Predictions Due OK, BOOT_RC=0; OTTO-98 appears nowhere | In load_predictions, count rows whose field count differs from the header (or whose Resolve_Date does not parse while Status is blank). Print `ERROR:` with the row IDs and return 2, or at minimum a ⚠️ line plus rc 1. | **BLOCKING** (certifies 0 overdue it did not establish; pre-existing) | VERIFIED |
| F3 | **The Traceback test is defeated by the #13 tail cut.** The 400-character stderr tail drops the "Traceback (most recent call last)" header whenever a traceback is longer than 400 characters, which multi-frame tracebacks at real repo path lengths will be. A producer that prints END and then crashes therefore grades FINDINGS, rc 0, with only a STDERR fragment shown. For the two real producers END is the last statement before `return`, so this is latent. A one-frame (short) traceback is caught (f_f3b: FAIL). | boot.py@a670f64d33:76, 153 | f_f3: fake producer prints END, then raises through 3 frames (stderr 1,063 B); f_f3b: one frame | f_f3: ⚠️ FINDINGS, BOOT_RC=0. f_f3b: ❌ FAIL, BOOT_RC=1. | Test for "Traceback" (and `ERROR:`) on the full `result.stderr` before truncating, or carry a flag out of `run()`. | MINOR (latent for the current producers) | VERIFIED |
| F6 | A content-valid ledger saved with a UTF-8 BOM FAILs with the misleading message "header lacks ID". The check opens with `encoding="utf-8"`, not `utf-8-sig`. This is the fail-closed direction. | predictions_due.py@a670f64d33:62-64 (catalyst_countdown.py:181-183 is the same) | f_f6: BOM prepended to the live ledger | ❌ FAIL, BOOT_RC=1 | Open with `utf-8-sig` in both the check and `load_*`. | MINOR | VERIFIED |
| F8b | A row whose Status is blank is excluded from every count, by the `not in ("", "OPEN")` clause. Whether a blank-Status row is ever legitimate (a comment row?) is the owner's call. | predictions_due.py@a670f64d33:76-78 | f_f8b: overdue row with an empty Status | OK, rc 0; the row is not shown | Owner to decide whether blank Status should be surfaced. | MINOR | VERIFIED (behaviour) / INFERRED (that this is unintended) |
| F2 | The END marker text inside a row's content can satisfy the marker check. Here it coincided with a scan that had in fact completed (the F1 early-return path), so the OK was correct by accident. | boot.py@a670f64d33:154 | f_f2: fired row whose event is "END OTTO Catalyst Countdown test", early-return path | ✅ OK, rc 0 | Optional: match the whole line `END OTTO … : scan complete` as the last non-blank stdout line. | MINOR (contrived) | VERIFIED |
| F-ok | The following do not break the fix: a header-only ledger (OK, "0 OPEN"; a legitimate quiet scan); reordered columns plus an extra column (overdue row found, FINDINGS); CRLF line endings (Python's universal newlines handle them; same `~` modeled count, 6 = 6); `ERROR:` inside a prediction's text or a catalyst's event or check text (no false FAIL). | predictions_due.py / catalyst_countdown.py / boot.py @a670f64d33 | f_f4, f_f5, f_f7, f_f7b, f_f9 | f_f4: OK rc 0. f_f5: FINDINGS rc 0. f_f7: FINDINGS rc 0. f_f7b: OK. f_f9: FINDINGS / OK, rc 0. | none | (pass) | VERIFIED |

### D. Changes in the diff beyond the stated repairs

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| D1 | The comment above BOOT_SEQUENCE still says "Pick a banner line, not a conditional alert line", which now contradicts the END-line marker. | boot.py@a670f64d33:52 | `grep -n "banner line"` | Line 52 | Reword to "the producer's END line". | MINOR | VERIFIED |
| D2 | A malformed ledger now makes the producer itself exit 2 (it used to exit 0). The only code caller found is boot.py, which maps 2 to FAIL. | predictions_due.py:67, catalyst_countdown.py:186 | `git grep` for the producer names at a670f64d33 | Callers: boot.py, plus a CATO probe that only lists file names | none | (info) | SEARCH-NOT-FOUND (other rc consumers) |
| D3 | In non-verbose mode, a FAIL prints its ERROR line twice (once through the key filter, once in the "Last output" tail). | boot.py@a670f64d33:194-210 | f_c0, f_c10 | Duplicate line | cosmetic | MINOR | VERIFIED |

### Verdict on a670f64d33

- **Earlier BLOCKING findings:** #4 CLOSED. #6 CLOSED. #5 PARTLY: the header-level case is closed, but row-level malformation (F8) is still certified OK, and that is pre-existing.
- **Minors the owner fixed:** #8, #9, #11, #13, #18 and #19 are all CLOSED by execution.
- **The two cases the owner did not run:** a timeout and a chmod 000 ledger both give FAIL, rc 1, with a visible reason.
- **New findings:** 2 BLOCKING:
  - F1, a false FAIL on a quiet calendar. This is a regression introduced by the fix.
  - F8, a shifted row disappears from the overdue scan. This is pre-existing.

  4 MINOR: F3, F6, F8b and F2. 3 diff-level notes: D1 and D3 MINOR, D2 info.
- **Ordinary paths:** unchanged on the live ledgers. Healthy is OK rc 0 with output identical to before; overdue is FINDINGS rc 0.

### Not checked in this follow-up

- The price snapshot and ledger_staleness steps (no network; staleness script not in the copy).
- `--verbose` rendering of FAIL steps beyond C2-era output.
- The shelf monitor's `--write` path.
- Signal-killed producers (negative rc), which fall to FAIL by the `else` branch (INFERRED from boot.py@a670f64d33:158-160, not run).
- Behaviour on Windows locales, where `open()` without an encoding is not UTF-8.
- The timeout case ran on a boot.py copy whose only edit is the timeout constant; every other case ran the commit's code unmodified, with mutated ledgers or fake producers.

---

**Read 3 of 3 (the ceiling), saved by PROME 2026-12-01 23:31 ET (`date`).** The same reader, resumed, bounded to diff a670f64d33..f0ae91135d. **Final states:** the repair of the defects named in reads 1 and 2 is INDEPENDENTLY VERIFIED (F1, F8, F8b, F3, F6, F2 CLOSED; earlier #4, #5, #6 hold; no regression; the live ledgers at f0ae91135d pass). **DECLARED RESIDUE, no further read without Will's named word; any fix to these is unreviewed:** G5, blocking and latent, pre-existing: an OPEN prediction whose Resolve_Date does not parse reads "0 overdue" OK rc 0, and a calendar row whose date does not parse disappears; every date in both live ledgers parses at f0ae91135d. Minors L2, G2, G1, G3, G8, X2. What OTTO's boot OK now establishes: both ledgers were readable, well-shaped and scanned to the end. What it does not: that every date in them parsed. The final read, verbatim:

## Final read: f0ae91135d

Scope: `git diff a670f64d33..f0ae91135d` for boot.py, catalyst_countdown.py and predictions_due.py; f0ae91135d is the only commit touching them in that range.
Fresh copies: `b2_read/ws_final/` holds the three scripts plus the LIVE ledgers at f0ae91135d (`thesis/PREDICTIONS.tsv`, `docket/CATALYSTS.tsv`; these are the paths the scripts read). Each case runs on its own copy `b2_read/g_<case>/`, created by `gx.sh` and run with `sh.sh`, always `--no-price`. No network; repository untouched. I did not use the owner's 26-case matrix; every result below is my own run.

### 1. The six follow-up findings, re-run

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| F1 | CLOSED: a quiet calendar is OK again. END is now printed from one exit point under `__main__` for rc 0 or 1. | catalyst_countdown.py@f0ae91135d:299-305 | g_f1 (only a 2027-09-01 row), g_f1b (only a 2026-01-05 row), g_f1c (header only) | All: "✓ ran cleanly, no alerts", ✅ OK, BOOT_RC=0 | none | CLOSED | VERIFIED |
| F8 | CLOSED: a shifted row (wrong field count) is refused, with the line named. | predictions_due.py@f0ae91135d:35-49, 77-82; catalyst_countdown.py@f0ae91135d:140-154, 193-195 | g_f8 (predictions row with 8 fields), g_f8c (calendar row with 3 fields), g_g8b message | "ERROR: … has rows that cannot be scanned: line 24 (short: 2 fields, header 9)." ❌ FAIL, BOOT_RC=1 | none | CLOSED | VERIFIED |
| F8b | CLOSED: an empty Status is refused. | predictions_due.py@f0ae91135d:77-82 | g_f8b | ERROR, ❌ FAIL, BOOT_RC=1 | none | CLOSED | VERIFIED |
| F3 | CLOSED: a crash after END is caught even with a long traceback. The Traceback test now reads the full stderr, and the last-line rule fails it independently. | boot.py@f0ae91135d:77-88, 163-168 | g_f3: END, then a 3-frame raise (stderr 1,063 B) | ❌ FAIL, BOOT_RC=1; the RuntimeError line shown | none | CLOSED | VERIFIED |
| F6 | CLOSED: a BOM no longer causes a false FAIL. Both loaders read utf-8-sig. | predictions_due.py@f0ae91135d:39; catalyst_countdown.py@f0ae91135d:144 | g_f6: BOM on both live ledgers | Both ✅ OK, BOOT_RC=0, "6 OPEN" as live | none | CLOSED | VERIFIED |
| F2 | CLOSED: END text inside a row can no longer satisfy the marker, because END must be the LAST non-blank stdout line. A completed scan whose fired row contains the END text is still correctly OK. | boot.py@f0ae91135d:165-168 | g_f2b: fake producer, END text inside a line followed by another line; g_f2: real producer, fired row whose event is the END text | g_f2b: ❌ FAIL, BOOT_RC=1. g_f2: ✅ OK, BOOT_RC=0 | none | CLOSED | VERIFIED |

### 2. Regression checks

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| RG | Nothing regressed on the earlier blocking cases #4, #5 and #6, on the timeout, or on the unreadable (chmod 000) ledger. Each still FAILs with a visible reason and boot exit 1. | boot.py / predictions_due.py / catalyst_countdown.py @f0ae91135d | g_c2 (directory), g_c3 (undecodable), g_c4 (0 B), g_c5 (commas), g_c5b (Status renamed), g_c0 (missing), g_c14 / g_c15 / g_c6 (calendar 0 B / renamed / missing), g_c5c (chmod 000), g_c10 (boot.py copy with only the timeout changed 60→2; producer sleeps 5 s), g_c12 (END then `ERROR:` on stderr) | All ❌ FAIL, BOOT_RC=1. The reason shown: IsADirectoryError / UnicodeDecodeError / "ERROR: … malformed / not found" / PermissionError / "TIMEOUT after 2s" / "STDERR: ERROR: …" | none | (pass) | VERIFIED |
| RO | The ordinary paths are unchanged. | same | ws_final healthy boot, diffed against the a670f64d33 scripts on the same live ledgers (timings stripped); g_c1 (overdue OPEN row); g_c9 (overdue row with ID `ERROR-1`); g_g4 (overdue rows with Status `open ` and `Open`) | Healthy: IDENTICAL, ✅ OK, BOOT_RC=0. Overdue: ⚠️ FINDINGS, BOOT_RC=0. ERROR-1: FINDINGS, rc 0. Stray case or space: both counted overdue, FINDINGS, rc 0 | none | (pass) | VERIFIED |

### 3. Real current ledgers

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| L1 | Both live ledgers pass the new strict checks, and a live boot is OK with rc 0. No false FAIL. | PREDICTIONS.tsv@f0ae91135d (82,271 B), CATALYSTS.tsv@f0ae91135d (100,404 B) | `git show f0ae91135d:<path>`; boot on ws_final; byte and row profiler (`python3 -I`) | PREDICTIONS: 9-field header, 22 rows, all 9 fields; Status ∈ {FALSIFIED 9, OPEN 6, CONFIRMED 5, NEEDS_VERIFY 1, STUCK 1}; every Resolve_Date parses. CATALYSTS: 8-field header, 59 rows, all 8 fields; every date parses. Neither file has a BOM, CRLF, blank line, comment line, trailing tab or trailing empty field, and both end with a newline. Double quotes appear in 4 + 2 rows; none hides a tab, since the field counts are exact. Live boot: ✅ OK / ✅ OK, BOOT_RC=0. | none | (pass) | VERIFIED |
| L2 | One-edit-away exposure, measured on history: 2 of the last 63 committed versions of CATALYSTS.tsv (07ac943447, 2026-08-14: a 9-field row; 1ce1d8f700, 2026-06-09: a 14-field row, CRLF) would FAIL the new check. Both are GENUINE defects: in the 8/14 case a tab inside `notes` pushed the notes text into `date_class`, so the old parser read the wrong `date_class`. 0 of the last 40 PREDICTIONS.tsv versions would trip it. A future stray tab will therefore FAIL the whole step. That is the intended, loud direction, but it suppresses that boot's entire countdown display until the row is fixed. | git history of both ledgers | loop over `git log -n 120 f0ae91135d -- <ledger>`, field count per version | As stated | Optional: still scan and print the good rows, then FAIL with the bad-row list, so one stray tab does not hide every imminent catalyst. | MINOR | VERIFIED |

### 4. Fresh counterexamples aimed at this fix

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| G5 | **An OPEN row whose Resolve_Date does not parse is certified "0 overdue", OK, rc 0.** The new row checks refuse a wrong field count and a blank Status, but not an unreadable due date on an OPEN row. Boot's filter hides the "(bad date)" line (no key, no date pattern), so only `--verbose` shows it. The calendar has the same hole: a row whose `date` does not parse is silently dropped, even in `--verbose`. Both predate the fix and neither fires on today's ledgers (L1), but they are the same class as F8: a row the scan did not grade. | predictions_due.py@f0ae91135d:96-102; catalyst_countdown.py@f0ae91135d:~207-211 (`except (ValueError, KeyError): continue`) | g_g5 (`OTTO-93 … 2026-11-?? … OPEN`); g_g5b (a 🔴 calendar row dated `2026-12-0?`) | g_g5: "7 OPEN \| 🔴 0 overdue", ✅ OK, BOOT_RC=0; the row is visible only with --verbose. g_g5b: ✅ OK, BOOT_RC=0; the row appears 0 times even with --verbose | Treat an unparseable date on an OPEN prediction row, and on any calendar row, like BAD_ROWS: print `ERROR:` naming the row and return 2. At minimum, give a ⚠️ line plus rc 1. | **BLOCKING** by the stated test (certifies a status it did not establish). Latent: pre-existing, not a regression, not on the live ledgers. | VERIFIED |
| G2 | A trailing tab (an empty extra field) on an otherwise good row FAILs the whole step. Trailing spaces without a tab do not. This is one edit away (a spreadsheet re-save, a stray Tab key), but it fails loudly and names the line. | predictions_due.py@f0ae91135d:45; catalyst_countdown.py@f0ae91135d:150 | g_g2 (trailing tab, predictions row 3), g_g2b (trailing tab and space, calendar row 5), g_g2c (trailing spaces) | g_g2 and g_g2b: ❌ FAIL, BOOT_RC=1. g_g2c: ✅ OK | Optional: drop trailing empty fields beyond the header width before counting. | MINOR (fail-closed) | VERIFIED |
| G1 | A comment or banner line above the header FAILs as "header lacks …", because the header is taken from line 1. Neither live file has one. | predictions_due.py@f0ae91135d:40 | g_g1 | ❌ FAIL, BOOT_RC=1 | none needed; document "line 1 is the header" | MINOR (fail-closed) | VERIFIED |
| G3 | A header-only predictions ledger reads OK, "0 OPEN", rc 0; a header-only calendar also reads OK. For the calendar that is the right answer, since an empty forward calendar is possible. For PREDICTIONS it is probably not: the ledger keeps its final rows (14 CONFIRMED or FALSIFIED today), so a header-only file almost certainly means truncation. | predictions_due.py@f0ae91135d:66-82 | g_g3, g_f1c | Both ✅ OK, BOOT_RC=0 | Make zero data rows an `ERROR:` (rc 2) for PREDICTIONS only. | MINOR | VERIFIED (behaviour) / INFERRED (that it is damage) |
| G6/G7 | A producer that returns 2 (with or without END) FAILs. A producer killed by SIGKILL before END FAILs, and so does one killed after a flushed END, because rc −9 falls to the `else` branch. | boot.py@f0ae91135d:169-176 | g_g6, g_g7, g_g7b | All ❌ FAIL, BOOT_RC=1 | none | (pass) | VERIFIED |
| G8 | Imported rather than run, `main()` prints no END line (END lives under `__main__`). The module-level `BAD_ROWS` is never cleared, so a second `main()` in the same process reports the first call's bad rows even after the file is fixed. No importer of OTTO's producers exists; `git grep` finds only LABOR's own `predictions_due`. | predictions_due.py@f0ae91135d:31-33, 158-165 | g_g8 (import, call `main()`); g_g8b (bad row, `main()`, fix the file, `main()` again) | g_g8: RC 0, no END. g_g8b: "first 2", then "second 2" with the stale "line 24" error | Clear `BAD_ROWS` at the start of each load (`BAD_ROWS[:] = []`). | MINOR (no current caller) | VERIFIED |

### 5. Changes in the diff beyond the stated repairs

| # | Claim | Artifact | Command | Observed | Proposed change | Grade | Token |
|---|---|---|---|---|---|---|---|
| X1 | The return code for a missing ledger changed from 1 to 2 in both producers. Boot grades FAIL either way; anyone running the producers standalone sees 2. There is no other code caller. | predictions_due.py@f0ae91135d:69; catalyst_countdown.py@f0ae91135d:187 | g_c0, g_c6; `git grep` | FAIL in boot | none | (info) | VERIFIED |
| X2 | After the D3 de-duplication, a FAIL whose only reason was already shown prints "Last output:" followed by nothing. | boot.py@f0ae91135d:224-229 | g_f8, g_c4 | An empty "Last output:" block | Print "(reason shown above)" when every tail line was already printed. | MINOR (cosmetic) | VERIFIED |
| X3 | The D1 comment is fixed: line 52 now names the END-line design. | boot.py@f0ae91135d:52-54 | reading | As stated | none | (pass) | VERIFIED |

### Final verdict on this repair

- **Follow-up findings:** F1, F8, F8b, F3, F6 and F2 are all CLOSED by execution.
- **Regressions:** none on #4, #5, #6, the timeout, chmod 000, a healthy boot (OK rc 0, output identical) or an overdue boot (FINDINGS rc 0).
- **Live ledgers:** both pass. No false FAIL; live boot OK rc 0.
- **Still standing, BLOCKING by the stated test:** G5. An OPEN prediction with an unparseable Resolve_Date is certified "0 overdue" (OK rc 0), and a calendar row with an unparseable date vanishes entirely.
  - Pre-existing, not a regression of this repair, and not present in today's ledgers.
  - Fix size: one condition beside the new blank-Status check in predictions_due, and one beside BAD_ROWS in catalyst_countdown.
- **Known residue, MINOR:**
  - L2: one stray tab hides the whole countdown (loud, fail-closed). It has happened twice in 63 calendar versions, both genuine misparses.
  - G2: a trailing tab FAILs the step.
  - G1: a comment line above the header FAILs.
  - G3: a header-only PREDICTIONS ledger reads OK.
  - G8: no END line when imported, and `BAD_ROWS` is never reset.
  - X2: an empty "Last output:" block.

Counts this round: 1 BLOCKING (latent, pre-existing). 6 MINOR. 6 of 6 re-checked findings CLOSED. 0 regressions.

### Not checked in this final read

- `boot.py --verbose` rendering of FAIL steps.
- The price snapshot and both ledger_staleness steps (network; script not in the copy).
- shelf_halt_monitor.py, which is not in this diff.
- Real EDGAR.
- Non-UTF-8 locales.
- A ledger with a quoted field that embeds a newline. Inferred: it splits the row, changes the field count, and FAILs.
- Concurrent writes to a ledger during a boot.
- The timeout case ran on a boot.py copy whose only edit is the timeout constant. All other cases ran f0ae91135d code unmodified, with mutated ledgers or fake producers.
