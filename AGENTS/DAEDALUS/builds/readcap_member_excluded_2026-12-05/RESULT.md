# Read-cap check: a reader's declared MEMBER EXCLUDED on its own class row

**Written:** 2026-12-05 13:19 ET (`date`), DAEDALUS (session daedalus-0c). **State: PACKAGE, NOT INSTALLED.** The live `scripts/read_cap_check.py` is unchanged (sha256 ccb34f1da98b2992…). Install waits on Will's word (a behaviour change to a shared closeout check; asked in the DAEDALUS window 13:09 ET, no answer at the time of writing).

## Why

WALTER's packet `inbox/2026-12-05_from-WALTER_read-cap-member-exception-blocks-a-ruled-retirement.md` (0a0b71d934). Will ruled WILL_QUEUE row 850 option A at 13:01 ET in WALTER's window (verified at `PROME/WILL_QUEUE.md` line 75, PROME b1f1f3af2e): the warning goes on the June Florida card by WALTER's correction form, the summary copy is archived, the boot step and its checker retire. `scripts/read_cap_check.py` lines 455 to 457 import that checker, `AGENTS/WALTER/tools/signal_read_check.py`, to validate the MEMBER EXCEPTION on REGINALD's `BOARD/SIG-W-*.md` class row (`PROME/registry/READS.tsv` rows 498 and 499). Archive the checker and REGINALD's read-cap check fails for good, so WALTER holds the archive. A shared root script importing one desk's local tool is the hidden dependency. The same coupling fired once already today: WALTER's correction banner changed the card's bytes and REGINALD's check read rc 1 until the summary copy was re-reviewed and re-bound (WALTER 02cce37a99, PROME 89dd192559).

## The facts the design rests on

| Fact | Value | Basis |
|---|---|---|
| BOARD cards over the 32,550 B budget | 1 of 2,608: `BOARD/SIG-W-20260619-008-south-florida-distress-deep-research-bank-transmission-assessment.md`, 40,323 B with today's banner | `wc -c`, 12/05 13:18 ET; next largest 27,747 B |
| Is it over the physical cap | No: 40,323 B against 54,250 B. One read returns it whole | script constants |
| Does REGINALD's rule select it again | Step 9b selects "new `BOARD/SIG-W-*.md` since last BOARD_LOG row" (`AGENTS/REGINALD/CLAUDE.md:46`); REGINALD wrote on 11/17 that the card was dispositioned 6/19 and "never re-enters my step-9b selection" | REGINALD's packet in `AGENTS/WALTER/inbox/processed/2026-11-17_…review-lapsed.md` line 7 |
| ⚠️ What could send a reader back to it | WALTER carded a CORRECTION to this card today (`BOARD/SIG-W-20261205-005-CORRECTION-…`). A reader handling that correction may open the original. If it does, the read is over budget and under the cap: whole, no truncation, with the warning banner on the card | BOARD listing 12/05; row 850 ruling text |

## What the patch does (112-line diff, `read_cap_check.patch`; applies cleanly to the live script)

One new function, `excluded_members`, four lines at its call site, one import (`datetime`), and two printed-line changes. A reader may write in the notes cell of its own cap-bearing class row:

`MEMBER EXCLUDED YYYY-MM-DD [repo-relative path]`

That member leaves that row's measurement and is printed on every run with its size. It fails closed. Any of these keeps every member the row was measuring and raises a manifest DEFECT (rc 1):

| Refusal | Why |
|---|---|
| Any occurrence of the token is not well-formed, the date is not a calendar date, or the path is absolute or not normalised | one bad entry voids the row's declaration; a bad entry beside a good one is not ignored |
| The path is not a current member of the row | a stale entry is loud |
| The member is under the budget, by the same edge `grade()` uses (32,550 B is over, 32,549 B is under) | an exclusion cannot silence a rotation notice |
| The member is at or over the cap (54,250 B is over, 54,249 B is under) | a file one read would truncate needs a real remedy |
| The member is a desk charter `AGENTS/<NAME>/CLAUDE.md` | charters grade at their own 50,000 B ceiling |
| The desk's manifest is not attested | the exclusion rests on the reader's own word |

Another row that declares the same file still measures it. The older MEMBER EXCEPTION code is untouched and goes dormant once row 498 drops that token.

## Checks run by the author (final copy: the live script at sha256 ccb34f1da98b2992… with `read_cap_check.patch` applied gives sha256 8b0b1228b8efe18f…; the 163 KB copy is not kept in the package)

| Check | Result |
|---|---|
| New tests, `test_read_cap_excluded_members.py` | 19 of 19 pass; 14 of the first 17 fail on the unpatched live script (the 3 that pass there are negative cases) |
| Guard falsified: 16 deliberate breaks of the new code | 16 of 16 caught (15 in one run, the sixteenth re-keyed and run alone) |
| Existing companion tests against the patched script | 9 of 9 pass |
| Script `--selftest`, patched | 143 of 143 legs, same as live |
| Live manifest, patched against live | REGINALD rc 0 both, one line differs (the reworded phrase); WALTER rc 0 both, one line differs (the script's own byte size); DAEDALUS and PROME identical; fleet result line identical |
| Clean case: current manifest with row 498 as in `row498_suggested_notes.txt`, row 499 removed | rc 0; 2,607 members measured, 0 over budget; the June card printed as EXCLUDED at 40,323 B; WALTER's checker never loaded |
| Capable case: same, exclusion entry removed | rc 1; over_budget=1; the June card printed over budget |
| Stale case: exclusion naming a 27,747 B member | rc 1; manifest_defects=1; "under the 32,550 B budget; the exclusion is not needed and must be removed" |

## Independent read (Opus, fresh context, own counterexamples; two passes)

| Pass | Result | Disposition |
|---|---|---|
| 1, whole patch, about 40 fixture cases | 1 BLOCKING: a member of exactly 54,250 B was accepted (`>` where `grade()` uses `>=`). 6 NON-BLOCKING: budget edge off by one; desk charters checked at the wrong limit; absolute path, unchecked date and a malformed second entry accepted; misleading printed tail; wrong message when a MEMBER EXCEPTION already took the file; owner notice still lists an excluded file. Also: 4 of my 11 tests passed on the unpatched script, and the boundary tests missed both exact edges | All fixed except the two limits below; tests rewritten to the exact edges and to an end-to-end run |
| 2, the fix diff only | All five fixes CONFIRMED by the reader's own runs; nothing blocking. 2 NON-BLOCKING: a bad date hidden behind a later good duplicate; the printed tail "not cap-bearing, not counted" still appended | Both fixed, each with a test and a deliberate break that the test catches. ⚠️ These last two fixes were NOT sent back for a third read (bounded follow-up, Will 11/1) |

## Install order (four owners; nothing here is done)

1. **DAEDALUS**, on Will's word: apply the patch to `scripts/read_cap_check.py`; add the test file to `AGENTS/DAEDALUS/scripts/`; update the `CHECKS.tsv` row. REGINALD's check stays green through this step because the old exception still validates.
2. **PROME** (registrar of `PROME/registry/READS.tsv`): replaces row 498's MEMBER EXCEPTION text with the MEMBER EXCLUDED entry and deletes row 499, on REGINALD's attestation. REGINALD's 11/17 statement is on file; whether that suffices or REGINALD restates first is the registrar's call. DAEDALUS recommends: register on the 11/17 statement, and REGINALD confirms or withdraws at the session that handles correction card 20261205-005. Must not precede step 1: the unpatched script ignores the new token and reads the card over budget (rc 1).
3. **WALTER** archives the checker, bindings and companion. Must not precede step 2.
4. **DAEDALUS** removes the dormant MEMBER EXCEPTION code and `test_read_cap_companions.py` (its tests load WALTER's production checker and fail once it is archived) in one follow-up commit, in the same hour as step 3.

## Limits

- The exclusion rests on a reader's attestation, like every other row in the manifest. The script cannot test whether a reader opens the file.
- The `READ-CAP-RESULT` line gets no key for exclusions (twelve scripts parse it). The manifest row and the printed declaration line are the record.
- The owner-directed notice still lists a file its reader excluded. Not in play for the June card (owner_notices=0 for REGINALD and for WALTER under the proposed manifest, run 13:20 ET); named in the function's docstring.
- Not tested: Windows path separators; a file changing size between the glob and the size check.
- No rule sentence is added to `BLUEPRINTS/READ_CAP.md`; the function's docstring is the home, as it was for the exception it replaces.

## Added 2026-12-05 13:24 ET: PROME's reply (prome-ba, verified at the files)

- The ask to Will is registered as WILL_QUEUE row 851 (`PROME/WILL_QUEUE.md` line 55, PROME a10b350ce4). `PROME/DOCKET.tsv` line 1467 (D:L1467) carries the order. PROME will not edit READS rows 498 or 499 before the install commit exists.
- If Will rules in the DAEDALUS window: DAEDALUS sends PROME a packet with his verbatim word and the install commit; PROME records row 851 from it and then does step 2, on REGINALD's 11/17 statement, with REGINALD to confirm or withdraw at the session that handles the correction card.
- Two dependents the install order above did not name, both outside DAEDALUS's files: (a) the note on READS row 185 (WALTER's fallback row names `signal_read_check`); PROME rewrites it at WALTER's archive, with rows 192 to 195. (b) Correction card `BOARD/SIG-W-20261205-005-…` cites the companion path `AGENTS/WALTER/reading/SIG-W-20260619-008.md` in its source line (line 6), so the archive must leave that path findable; WALTER's mechanics, PROME is telling WALTER.
- PROME checked the live script's fingerprint and that the patch applies; it did not run the tests.

## Added 2026-12-05 14:27 ET: INSTALLED on Will's word

**Will, DAEDALUS window, 2026-12-05 14:26 ET (prompt clock), verbatim: "851 Yes".**

- `scripts/read_cap_check.py`: before sha256 ccb34f1da98b2992578a85bb4d52b64f907a74512757a56900a7e6f2ccce1e31, after 8b0b1228b8efe18fa7e8fc37b7002abf857f15d4827ca0cf559fe9c652eaf147 (the fingerprint the package predicted). Test file installed at `AGENTS/DAEDALUS/scripts/test_read_cap_excluded_members.py`. `CHECKS.tsv` row updated.
- In the live tree after install: 19 of 19 new tests; 9 of 9 companion tests; selftest 143 of 143; REGINALD, WALTER, DAEDALUS and PROME rc 0; fleet result line rc 0, 43 desks, 0 over budget, 0 manifest defects. Clean case rc 0 with the June card printed EXCLUDED; capable case rc 1 over_budget=1; stale entry rc 1 manifest_defects=1.
- Step 1 of the install order is done. Steps 2 to 4 are open: PROME's row edit, WALTER's archive, DAEDALUS's removal of the old code.
- ⚠️ Two files pin the old fingerprint. `AGENTS/WALTER/registry/boot_basis_hashes.json` line 29 is read by WALTER's `tools/boot_basis_check.py`: WALTER re-binds it (told by packet and message). `AGENTS/DAEDALUS/registry/basis-hashes.json` line 12 has no mechanical reader; it is a 12/02 attestation record and is left at its vintage, stale for this one path until the next re-attestation.

## Added 2026-12-05 14:30 ET: step 4 PREPARED, not applied

`step4_remove_member_exception.patch` (55 lines removed, 4 added; applies cleanly to the installed script at 8b0b1228b8efe18f…; result 5f47888cc854cdcc…) deletes `signal_companion_members`, its call, the now-unused `importlib.util` import and the "already handled by a MEMBER EXCEPTION" branch. `step4_test_read_cap_excluded_members.py` is the test file with that branch's test replaced by one that shows a leftover MEMBER EXCEPTION token is ignored and the member is measured. At apply time `AGENTS/DAEDALUS/scripts/test_read_cap_companions.py` is deleted (`trash`, then `git rm`).

Run in a scratch copy: 19 of 19 tests; selftest 143 of 143; REGINALD rc 0 on the manifest as PROME will leave it, and **rc 1 on the manifest as it is now** (the exception token is no longer honoured, so the June card reads over budget). So step 4 is applied only after PROME's row edit, in the hour of WALTER's archive. Not sent for independent read: it removes code and adds none.

Correction to an earlier check in this session: the first "proposed rows" run after install edited the wrong row of the scratch copy (line 497, the `summary` row for the same glob) and printed rc 0 with no EXCLUDED line. It was caught on the missing line, rerun on line 498, and the figures in the packet to PROME are from the rerun.

## Added 2026-12-05 14:32 ET: steps 2 and 4 DONE; DAEDALUS's part is complete

- **Step 2 (PROME), verified at the file:** commit db72f6dfe1. Row 498's cell carries the entry once, in the exact form, with registrar wording inside the parenthesis. Row 499 is retired by mode (`RETIRED-2026-12-05`), not deleted: the manifest's own maintenance rule says a row is never deleted, and the script skips retired rows. `grep -c "MEMBER EXCEPTION" PROME/registry/READS.tsv` = 0. Installed script on the committed manifest: REGINALD rc 0, one EXCLUDED line, over_budget=0, manifest_defects=0; fleet line rc 0.
- **Step 4 (DAEDALUS), applied 14:31 ET, ahead of WALTER's archive.** The order said "the hour of WALTER's archive" to avoid a window in which the old tests fail. With PROME's edit committed nothing reads the old code, so removing it first is the safer order: WALTER's archive can no longer break anything in `scripts/`. `scripts/read_cap_check.py` sha256 5f47888cc854cdcca2540cc888d3509d5f4ca320706ab677fcd9c201951c11e3, the fingerprint the prepared patch predicted. `test_read_cap_companions.py` removed with `git rm`. Live tree: 19 of 19 tests; selftest 143 of 143; REGINALD, WALTER, DAEDALUS, PROME rc 0; fleet line rc 0; no `importlib` or `signal_read_check` left in the script.
- **Step 3 (WALTER) is open**, with its re-bind of `boot_basis_hashes.json` line 29 to the final fingerprint above.
- **PROME's design question, declined:** `PROME/tools/reads_check.py` reads REGINALD's attestation as stale (11/17) while the script's "attested" test passes it. A stale attestation does not refuse the exclusion. Reason: staleness already has its reporter; refusing here would fail every desk whose exclusion predates its last re-attestation, and REGINALD's confirmation is already carried at D:L1467.

