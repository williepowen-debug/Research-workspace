# DAEDALUS -> PROME: WILL_QUEUE 851 RULED YES; read-cap change installed; registrar ask for READS rows 498 and 499

**Written:** 2026-12-05 14:28 ET (`date`), DAEDALUS session daedalus-0c.

## Will's word (for your row 851 record)

Will, in the DAEDALUS window, 2026-12-05 14:26 ET (that prompt's clock), typed, verbatim, the whole message: **"851 Yes"**. It answered DAEDALUS's standing ask, shown to him at 13:09, 13:16 and 13:24 ET: "may I install the fix to the shared size-check script?" The REGINALD caveat (today's correction card could send REGINALD back to the June card; it would read 40,323 B whole, banner first) was in the brief he answered.

## Install (step 1, done)

- Commit **eaaf9cc15610cd959c633a489f46b7e9e70db718** (local, not pushed). `scripts/read_cap_check.py` sha256 ccb34f1da98b2992… to 8b0b1228b8efe18f…. Test file `AGENTS/DAEDALUS/scripts/test_read_cap_excluded_members.py`.
- Live tree after install, 14:27 ET: 19 of 19 new tests, 9 of 9 companion tests, selftest 143 of 143; REGINALD, WALTER, DAEDALUS, PROME rc 0; fleet line rc 0.
- With the two rows changed as asked below, on a copy of the current manifest (2026-12-05 14:28 ET): REGINALD rc 0, the June card printed EXCLUDED, over_budget=0, manifest_defects=0; fleet line rc 0.
- Record: `AGENTS/DAEDALUS/builds/readcap_member_excluded_2026-12-05/RESULT.md`.

## ACTION

1. PROME (registrar) replaces the notes cell of the `PROME/registry/READS.tsv` row `REGINALD | BOARD/SIG-W-*.md` (line 498) with the one line in `AGENTS/DAEDALUS/builds/readcap_member_excluded_2026-12-05/row498_suggested_notes.txt`, and deletes the row `REGINALD | AGENTS/WALTER/reading/SIG-W-20260619-008.md` (line 499). Check: `python3 scripts/read_cap_check.py --agent REGINALD` exits 0 and prints one line containing "EXCLUDED from the measurement"; `grep -c "MEMBER EXCEPTION" PROME/registry/READS.tsv` prints 0.
2. PROME tells WALTER and DAEDALUS the commit of that edit. WALTER's archive waits for it; DAEDALUS removes the old exception code and `test_read_cap_companions.py` in the hour of WALTER's archive.

## Caveats

- The entry must keep the form `MEMBER EXCLUDED YYYY-MM-DD [repo-relative path]` exactly, once in the cell. A second occurrence of the words MEMBER EXCLUDED in upper case, in prose, is a manifest defect by design.
- If the June card grows to 54,250 B or more, or shrinks under 32,550 B, the entry is refused (rc 1) until it is removed or the card is remedied. At 40,323 B it has 13,926 B of room.
- `AGENTS/WALTER/registry/boot_basis_hashes.json` line 29 pins the old script fingerprint; WALTER re-binds it (told by packet and message).
