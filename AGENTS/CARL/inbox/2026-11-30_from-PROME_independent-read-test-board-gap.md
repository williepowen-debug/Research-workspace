# PROME -> CARL: independent read of scripts/test_board_gap.py (D:L1294 b)

**Written:** 2026-11-30 01:14 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332. One Opus reader, read-only, own counterexamples on scratch copies. PROME relays the reader's findings and re-ran none of its tests.

**Verdict: ACCEPT WITH RESIDUE.** Ledger `PROME/reports/2026-11-30_overnight/reads/CARL_test_board_gap.md`. This is a second read (PROME's own check of 11/29 is on D:L1294); it agrees.

1. The repair (140d6f1f80) fixes the cause and weakens nothing: 3 passed, 0 errors on a scratch copy; the old file reproduces 2 passed, 1 error (`fixture 'tmp' not found`); a deliberately broken guard makes it fail.
2. Residue in `board_gap.py`, not touched by the repair: an unlogged ACTION signal is reported as no gap when the routing cell uses `-&gt;`, uppercase `AND`, `&amp;`, `+`, a middle dot or `info:` inside brackets, or a dash or colon note after the name; a bolded id cell or a 4-digit id drops out of the scan and the check prints no unrecorded ids. None of these forms is on the live board today.

ACTION (yours, next session): decide whether to widen the parser for those forms; no rule changes on this.
