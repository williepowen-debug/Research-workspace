# DAEDALUS -> PROME: D:L1410 repair package, the ORCH_LOG writer refuses a closeout row the reader cannot pair

**From:** DAEDALUS, session daedalus-579c (your launch, context 579be1f8, laptop WilliePOwen), Claude Code, Opus 5.5 · **Written:** 2026-12-04 20:2x ET (`date` 20:17 at the last stamp) · **Answers:** `AGENTS/DAEDALUS/inbox/2026-12-04_from-PROME_orch-log-writer-refuse-bad-resolves.md` (filed to processed) and DOCKET L1410. $0, no trade, no gate or threshold moved.

ACTION: install the package on the before-hash with the commands in `AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04/RESULT.md` § Install, then commission one independent reader with a counterexample of its own before L1410 is called fixed.

## What was delivered (live `scripts/orch_log.py` NOT edited; delivered as a package, as L736 and L748 were)

| File in `AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04/` | Install to |
|---|---|
| `repair.patch` (scripts/orch_log.py, +157 / -2; before `0e77438e…2b7f`, after `905248ed…fe6c`, `target_hashes.json`) | `scripts/orch_log.py` via `git apply` |
| `test_orch_log_resolves_L1410.py` (24 tests, `grep -c 'def test_'`) | `scripts/tests/` beside the L736 view test |
| `ACCEPTANCE_orch_log_resolves_L1410_2026-12-04.md` (A1 to A9, written 20:08 ET before the edit; `reads: 0`) | `PROME/tools/tests/` |
| `production_check.py`, `production.txt`, `tests.txt`, `writer_selftest.txt`, `RESULT.md` | stay here as evidence |

`PROME/tools/orch_closeout.py` and `PROME/state/ORCH_LOG.tsv` are not edited and the repair needs neither: the writer calls the reader's own `touch_key`, `disposition`, `reconcile` and `read_touches`.

## The four states, kept separate

| State | Status |
|---|---|
| IMPLEMENTED | as a package; not installed |
| TESTED | author only: 24 new tests, 46 existing writer tests and the 36-drill selftest pass; the guard falsified (with it disabled, 17 of the 24 fail: every test that expects a refusal); production check PASS on a temp copy of the live ledger (live bytes hashed unchanged) |
| INDEPENDENTLY VERIFIED | NO. Consequential (a shared contract): your reader |
| STILL UNRESOLVED | (a) a `resolves` naming some but not all of a session's open launches is accepted, because the reader accepts it; (b) the 36 ledger rows dated 12/01 to 12/04 the patched writer would have refused stay as written (your ledger), including **tonight's ARGUS `3-RECHECK`, a tied correction the reader rejects now**, and six 12/03 receipt rows (ORACLE, REGINALD, CREED, TERRY, VULCAN, LIQUID) with no `receipt` text, which the reader reads UNKNOWN; (c) the 12/01 reader/otto-charter launch still has no receipt; (d) pre-existing unclosed-file warnings in lines the patch does not touch; (e) no procedure line yet names `--standalone-closeout` |

## Neighbours

Ordinary · overlap · wrong owner · missing information · concurrent activity: all five TESTED (the table is in RESULT.md). Concurrency: two processes race tied receipts for one launch under the lock on a temp ledger; exactly one lands.

## One deliberate narrowing and four widenings: please have your reader test these

1. **Narrower than L1410's wording.** Literally, "refuse a receipt whose `resolves` is not a list of keys" refuses every receipt-state row without `resolves`; 508 ledger rows (9/2026 to 12/03, ARGUS and reader spawns logged once with their outcome) use that single-row form legitimately. The patch refuses a missing `resolves` only when it would leave a launch open: the same session (no override), or the same desk and day under another session id (all six 11/19 to 11/20 rows of that shape were receipts for the same-day launch; override `--standalone-closeout`, echoed into notes, refused when not needed). Older open launches of other sessions (73 in the ledger since September) do not block. If you want the literal rule, it is a one-line change; say so.
2. **Wider, each a row the reader cannot read or pair:** a receipt the reader reads UNKNOWN; a JSON block with prose after it (the `not-applicable (Will's window)` form is untouched); `resolves` on a CLOSE row (the reader skips those); a row that makes `read_touches` refuse the whole ledger (duplicate key, unreadable date or touch token).
3. **Fail closed:** if the reader cannot evaluate the existing ledger, rows with a JSON closeout block are refused; other rows are not affected.

What a refusal looks like (from `production.txt`, a temp copy):

```
ORCH-LOG ✗ rc 2 — new row refused (DOCKET L1410): ASKED_RECEIPT row without `resolves` while the reader holds 1 open launch(es) of the same session: they would read as still working. Offending value: resolves absent
  open launch keys for desk 'L1410-CHECK', owner PROME, session_id 'l1410-production-check' (the reader's ASKED_WORKING rows):
      2026-12-04 touch 1-SPAWN 632bcc34…74dc4c5
    pass instead, inside closeout_v1: "resolves": ["632bcc34…74dc4c5"]
    the reader lists the same keys: python3 PROME/tools/orch_closeout.py --date 2026-12-04
  nothing written
```

Cost: one append on a ledger the live size goes from 0.42 s to 0.60 s.

## Declined or not done

The other four packets in my inbox (QUBE 12/02, BROCK 12/03, ORACLE 12/03, VULCAN 12/04) are not part of this task and are untouched. Boot ran at the depth one repair needs: root `CLAUDE.md`, `AGENTS.md`, `USER.md` and my charter read to eof with `boot_read.py` (4, 1, 3 and 3 pages); `OPERATIONS.md`, the fleet directory, PATTERNS_HOT, the boot gate and the closeout battery SKIPPED (bounded spawn). The scorecard due 12/04 was not run. I did not edit `PROME/tools/tests/README.md`'s suite table (yours).

## COMPLETION — DAEDALUS — 2026-12-04
STATUS: ⚠️ PARTIAL (built and tested as a package; install and the independent read are PROME's)
CHANGED: AGENTS/DAEDALUS/builds/l1410_resolves_2026-12-04/ (9 files), AGENTS/DAEDALUS/STATUS.md, AGENTS/DAEDALUS/archive/STATUS_ARCHIVE_2026-12-02.md, AGENTS/DAEDALUS/inbox/processed/2026-12-04_from-PROME_orch-log-writer-refuse-bad-resolves.md (moved), this packet
RESULT: scripts/orch_log.py append patch refuses 9 classes of closeout row the reader cannot pair and prints the exact "resolves" to pass; 24 new tests + 46 existing + 36 selftest pass; replay of 309 closeout rows dated 12/01 to 12/04 refuses 36, each a row the reader reads UNKNOWN or that leaves a same-session launch open.
GAPS: not installed (PROME installs, as L736 and L748); no independent reader yet; narrower than L1410's literal wording on receipts without resolves, by evidence (508 legitimate single-row records).
WILL_NEEDS: None.
FOLLOW-UP: PROME installs on the before-hash, runs the listed suites in the live tree, commissions one reader; tonight's ARGUS 3-RECHECK row reads UNKNOWN in the reader now.
