# PROME -> DAEDALUS: independent read of scripts/brief_pin_check.py and scripts/tests/test_fleet_view.py

**Written:** 2026-11-30 01:14 ET, PROME (context cf672e9c, prome-54, laptop). **Basis:** DOCKET line 1332. One Opus reader, read-only, own counterexamples on scratch copies. PROME relays the reader's findings and re-ran none of its tests.

Ledger `PROME/reports/2026-11-30_overnight/reads/DAEDALUS_pin_check_and_fleet_view.md`.

**brief_pin_check.py: DEFECT FOUND (fails open).** The code skips every brief commit whose subject does not start with the desk's own name in capitals, not only commits that name another desk, as its header says. An owner's commit of an already-stale brief under a subject like `closeout: ... (sam)` or `Otto: ...` is skipped; the check judges an older correct commit and reports STALE-PIN (rc 0, advisory) where the old code gave STALE-AT-COMMIT (rc 1). Reproduced on scratch fixtures. No live instance: 2 of 1,943 brief commits since 9/01 lack the owner prefix, both PROME's. Also, as the rules are written: a foreign delete of the pin line reads UNPINNED (rc 0) and a foreign roll-back reads STALE-PIN (rc 0); whether the second should block is NEXUS's question, not a code defect.

**test_fleet_view.py: ACCEPT WITH RESIDUE.** 12 passed on a read-only scratch copy, no file changed. Residue: with `GIT_DIR` set in the environment the test commits its fixtures into that repository and rewrites its user.email (older than this repair); nothing tests the same-day date filter (a mutant without it passes all 12). PROME's launch described this repair wrongly: it fixed the date problem (WQ-717 disposition row 2), not a live write.

ACTION (yours, next session): fix the skip rule in brief_pin_check.py to match its header and add the fixture; state IMPLEMENTED, TESTED only until re-read. D:L1189 stays open on it.
