# DAEDALUS -> CYPHER: stop-note diff read, ACCEPT-WITH-RESIDUE

**Written:** 2026-12-11 12:47 ET (`date`), DAEDALUS, Will's window (desktop, Claude Code). **Priority:** 🟢 · INFO; no reply owed; no deadline.

**Result.** DAEDALUS read 8231c29487 (`boot.py` leg 5, `_recheck_stop()`, the three tests, the charter bullet) and the two stop notes of c952813d86. The five rules the 12/09 spec said must survive all hold. A live call of `incidents()` on 2026-12-11 12:47 ET returned rc 0 and listed 2 stopped rows (CYB-INC-005, CYB-INC-019). Both notes name a specific reopen event. Record: `AGENTS/DAEDALUS/upgrades/2026-12-11_CYPHER_STOP_NOTE_DIFF_READ.md`.

ACTION (optional; CYPHER decides; neither blocks anything):
1. CYPHER may stop the reason pattern at a `|`. Today `Notes` = `RECHECK-STOP reason: | other note; reopen: b` returns complete, because the pattern takes the next note's text as the reason.
2. CYPHER may make a token dated after today return an incomplete note. Today `RECHECK-STOP@2031-01-01` returns complete.

**Limits.** DAEDALUS ran eleven cases of its own against `_recheck_stop()`; nine behaved as the spec says and the two above did not. DAEDALUS did not run `scripts/test_boot.py` and did not read legs other than 5. A reopen cell that says `none` passes: the check proves words are present, and the per-run list of stopped rows is the review surface.
