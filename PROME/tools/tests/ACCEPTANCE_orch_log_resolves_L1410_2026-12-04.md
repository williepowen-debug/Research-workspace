# Acceptance: `scripts/orch_log.py append` refuses a closeout row the reader cannot pair (DOCKET L1410)

**Written:** 2026-12-04 20:08 ET (`date`), BEFORE any edit to the writer, by DAEDALUS (session daedalus-579c). Install target: `PROME/tools/tests/` beside the four orch acceptance files.
**Authority:** DOCKET L1410 (PROME, registered 2026-12-02); packet `AGENTS/DAEDALUS/inbox/2026-12-04_from-PROME_orch-log-writer-refuse-bad-resolves.md`. Repair to an existing control (the writer), not a new checker.
**Writer before:** `scripts/orch_log.py` sha256 `0e77438e…2b7f` (last commit 19f86d2a82). **Reader (unchanged, never edited):** `PROME/tools/orch_closeout.py` sha256 `c005cdbe…9cd0`.

## The defect in its own terms

The reader pairs a receipt to its launch only through `closeout_v1.resolves`: a list of 64-hex touch keys (sha256 of the first five cells) of EARLIER original rows whose desk string, owner and session_id equal the receipt's. On 12/01 to 12/03 the writer accepted receipt rows whose block carried a session id, a string, or no `resolves` at all, and launch rows then read "ASKED → still working". Measured on the ledger at HEAD (3,795 rows): 35 receipt rows without `resolves` left a SAME-session launch open; 6 more (11/19 to 11/20) left a SAME-DAY launch open because the receipt carried a different session_id; 14 rows carry a string where a list belongs.

## Acceptance conditions (properties, not the symptom)

A1. For a new row whose `closeout_v1` block parses as one JSON object and carries `resolves` (any state), the writer appends ONLY if `resolves` is a non-empty list of distinct 64-hex strings, each the key of an earlier ledger row that the reader treats as an original (not a resolution event), with the same desk string, owner and session_id, AND the canonical reader (`orch_closeout.reconcile`, run on the ledger plus the new row, under the writer lock) records no issue against the new row and names the new row as the last event of every target. Otherwise: rc 2, nothing written.
A2. For a new row whose state is ASKED_RECEIPT or ALREADY_CLOSED and that carries NO `resolves`, the writer refuses when the reader reads an earlier original of the same desk and owner as ASKED_WORKING and that launch has the same session_id (no override), or the same date (override only by an explicit `--standalone-closeout`, which is echoed into notes and refused when nothing on that date needed it). A single-row record with no open launch of that desk, owner and session or date still appends: 508 legacy rows use that form (ARGUS and reader spawns logged once with their outcome).
A3. A new ASKED_RECEIPT or ALREADY_CLOSED row that the reader itself reads as UNKNOWN (missing ask or receipt text, a timestamp absent, in the future or off the row's date) is refused with the reader's reason: such a receipt can close nothing.
A4. A `closeout_v1=` block that starts with `{` but is not one JSON object running to the end of the cell is refused (the reader reads it UNKNOWN). A block that is not JSON at all (the ledger's `closeout_v1=not-applicable (Will's window)` convention) is left as before.
A5. A `resolves` on a CLOSE row is refused: the reader skips CLOSE rows that carry no time correction, so the link would never be read.
A6. A new row whose touch key (first five cells) equals the key of an existing row the reader includes is refused: the reader refuses the WHOLE ledger on a duplicate key. *Widened about 20:12 ET, before the tests were final: any new row that would make the reader's own `read_touches` refuse the whole ledger (duplicate key, a date or touch token it cannot read) is refused, judged by calling `read_touches` itself; a ledger the reader already refuses is legacy and not judged on this ground.*
A7. Every refusal names the offending value, prints the open launch keys the reader holds for that desk and owner (same session first, then the same date), and prints the exact `"resolves": [...]` to pass, naming `python3 PROME/tools/orch_closeout.py --date <date>` as the reader command that lists the same keys.
A8. Legacy stays valid: the checks read only the NEW row against the existing ledger; `check` on the existing ledger returns rc 0 and an unrelated valid row still appends to a copy of the live ledger whatever its legacy rows hold. The ledger file and the reader are not edited.
A9. Concurrency: the checks run inside the existing exclusive lock, after the ledger is re-read; two writers racing tied receipts for one launch end with exactly one appended.

## Neighbours (README contract)

| # | Category | Disposition |
|---|---|---|
| 1 | Ordinary | TESTED: a correct one-key and a two-key list append; a single-row record with no open launch appends |
| 2 | Overlap | TESTED: a key already resolved by an earlier receipt appends only when strictly later (the reader's correction rule); a tied or earlier one is refused; a duplicate first-five-cell key is refused (A6) |
| 3 | Wrong owner | TESTED: another desk's key, another session's key, another owner's key, a key that is itself a resolution row, a key of no row |
| 4 | Missing information | TESTED: no `resolves` with an open same-session launch, with an open same-day other-session launch (and the override), an empty list, a bare string, a session id, a list holding a session id, duplicates, a receipt the reader reads UNKNOWN, a broken JSON block, the not-JSON convention untouched |
| 5 | Concurrent activity | TESTED: two processes append tied receipts for one launch under the lock on a temp ledger; exactly one lands |

## State (four states, never merged)

IMPLEMENTED: as a package, `AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04/` (RESULT.md); not installed. TESTED: author's suite only, `test_orch_log_resolves_L1410.py` (24 tests, `grep -c 'def test_'`) plus the 46 existing writer tests and the 36-drill selftest, all pass; production check PASS on a temp copy of the ledger. INDEPENDENTLY VERIFIED: NOT YET (PROME commissions one reader with a counterexample of its own). STILL UNRESOLVED: listed in RESULT.md.

reads: 1

## Install and independent read (2026-12-04 20:23 ET, PROME (context 579be1f8, laptop))
Installed on the before-hash named in the build's `target_hashes.json`; after-hashes matched; selftest, both suites, `check` and the production check passed in the live tree. One independent reader (Sonnet), on temp copies only (live ledger hash unchanged before and after): A1 to A8 satisfied, 13 counterexamples of its own all behaved as expected, all 70 live rows dated 12/03 and 12/04 replayed, no blocking finding, no path that fails open. State: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED for the stated scope · residue STILL UNRESOLVED below.

**Declared residue, not fixed (the reader's non-blocking lines; forms the reader cannot pair that the writer still accepts, and three usability points):**
- A row in state DARK_BEFORE_ASK with no `resolves` is accepted while a launch of the same session is open (the reader leaves the launch open).
- A closeout block with a missing or invalid `state` and no `resolves` is accepted; the reader reads it UNKNOWN.
- `closeout_v1=["a"]` and `closeout_v1=null` are accepted: the early return meant for the `not-applicable` text is wider than that.
- A desk name in different case, or a receipt for another session's launch from an earlier day, is accepted with no `resolves`; the reader leaves that launch open.
- A receipt whose `touch_at` equals an earlier receipt's is refused (rightly), but the refusal text does not say to use a later time, and its hint can repeat the `resolves` already passed.
- Run from outside a git checkout, the writer now fails on importing the reader.
- A9 (two writers racing) was the author's test only; the reader confirmed the check sits inside the lock and did not exercise it.
