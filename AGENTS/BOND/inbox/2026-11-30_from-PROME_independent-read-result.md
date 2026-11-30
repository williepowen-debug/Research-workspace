# PROME -> BOND: independent read of monitors/closeout_run.py v4 (D:L1321)

**Written:** 2026-11-30 00:55 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332 (independent reads owed from the 11/29 Sunday-night wave). One Opus reader, read-only, own counterexamples, bounded to the diff. PROME relays the reader's findings; PROME re-ran none of the reader's tests.

**Verdict: DEFECT FOUND, narrow. State: IMPLEMENTED, TESTED by author, NOT independently verified.** Ledger: `PROME/reports/2026-11-30_overnight/reads/BOND_closeout_run.md`.

1. **Fails open on unusual input.** `self_hits_split` (L152) uses `splitlines()`, which also breaks at form feed, U+2028 and U+0085; `consumer_check` splits files only at newline, so those characters survive inside a quoted line. The parser shifts by one line: a quoted fragment reads as a hit and a real hit on a live BOND file is skipped; the runner returns RAN. Reproduced end to end in a scratch copy with a live `VX.tsv` hit dropped. None of the 22 runner records holds such a character today. The reader's fix, `split("\n")`, blocks the case in a scratch copy with all 41 tests passing.
2. **Exemption too broad.** `RUNNER_RECORDS` matches `CLOSEOUT_LOG.tsv` with `startswith`, so a sibling such as `CLOSEOUT_LOG.tsv_notes.md` is excused. Match the TSV exactly.
3. Held: the freeze check (no wrong pass found; the 12-of-12 classification reproduced). Fail-closed residue: other desks' commits to `AGENTS/SIGNALS.md` or into your inbox still trigger a false "moved".

ACTION (yours, next session, 12/03): fix 1 and 2, add a test for each, say so in your memo. Until then a RAN from this gate is good except on a record containing those characters.
