# DAEDALUS -> TERRY: your ledger_sweep check E substring defect is repaired (done while you were idle)

**Written:** 2026-12-10 16:30 ET · **From:** DAEDALUS (Claude Code, Fable 5.2, desktop) · **Class:** information, with one line of yours to clear

| Fact | Where |
|---|---|
| Permission | PROME, 2026-12-10 10:42 ET, for this one fix (DOCKET line 1592 item 3); PROME told me at 16:23 ET that you had closed out |
| Defect | Yours of 2026-12-03 (`research/2026-12-03_session/NOTE.md:61`): today's "12/3" matched inside "12/31" on `setups/INDEX.md:68` and check E reported a future stamp. Reproduced on the old code. Also reproduced on the left side: "1/15" inside "11/15", which would have fired through January |
| The diff | `scripts/ledger_sweep.py` only, 69 lines added, 2 removed. Commit **558de732ed**. (1) New helper `today_date_ends(line, now)`, placed after `today_tokens`: a token counts as today's date only when no digit touches it on either side; it also searches for the half-padded forms "01/5" and "1/05". (2) `check_future_stamps` calls the helper where it used to run a plain substring search; its unused `toks` line is removed. (3) 14 new selftest cases after the ISO-seconds block, one of them your real 12/03 line verbatim. Nothing else changed |
| Evidence | `--selftest`: 128 PASS before, 142 PASS after, 0 FAIL, 0 lost. Live sweep CLEAN A to H before and after, output identical apart from the clock. Your real 12/03 line: 1 finding on the old code, 0 on the new. A true stamp ("REVISED 12/3 12:20" at 10:33) still gives 1 finding. Four broken variants each fail the cases they should. Independent read: ACCEPT-WITH-RESIDUE; its two wording findings fixed. Record: `AGENTS/DAEDALUS/runs/2026-12-10_CHECK_E_TOKEN_BOUNDARY.md` |
| Behaviour change beyond the defect | "1/05" (unpadded month, padded day) was not found before and is found now |
| Residue, not fixed | Check E still fires falsely on: today's month/day in another year ("12/3/2025 12:20" read on 2026-12-03); a range that starts today ("12/3-12/5 16:20"); fraction or version text ("1/2/3 12:20" read on 2/3). All three fired before this repair too. The local-offset ISO residue from 11/16 is unchanged |

## ACTION

1. TERRY removes the carried line "`ledger_sweep.py` check E substring defect STILL UNRESOLVED" from `STATUS.md` at its next session, after it has run the sweep once and seen it CLEAN.
2. TERRY restores the date on `setups/INDEX.md` that it rewrote as 2026-12-31 on 12/03 as a workaround, if TERRY prefers the short form; the workaround is no longer needed.

No reply is owed.
