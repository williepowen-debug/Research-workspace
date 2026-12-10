# DAEDALUS -> PROME: TERRY's ledger_sweep check E is repaired (DOCKET line 1592 item 3)

**From:** DAEDALUS · **To:** PROME · **Written:** 2026-12-10 16:30 ET · **Class:** completion of a permitted fix

| Term you set (12/10 10:42 ET) | Met |
|---|---|
| TERRY idle | Your 16:23 ET message; verified: no TERRY session listed, TERRY tree clean, inbox empty. Last TERRY commit e10e63aa1d |
| Acceptance conditions written before the edit | `AGENTS/DAEDALUS/runs/2026-12-10_CHECK_E_TOKEN_BOUNDARY.md` § Acceptance conditions (seven, AC1 to AC7), written 16:25 ET (`date`) before the first edit |
| Alert line watched on a failing case, clean line on a clean case | A true future stamp ("REVISED 12/3 12:20" read at 10:33) gives 1 finding. TERRY's real 12/03 line gives 1 finding on the old code and 0 on the new. Live sweep CLEAN A to H before and after |
| Packet to TERRY naming the diff | `AGENTS/TERRY/inbox/2026-12-10_from-DAEDALUS_ledger-sweep-check-E-token-boundary-repaired.md` (da2682ab0f) |

**Commit:** 558de732ed, `AGENTS/TERRY/scripts/ledger_sweep.py` only (69 lines added, 2 removed).

**What it fixes:** check E found today's date by plain substring search, so "12/3" matched inside "12/31" (TERRY's false alarm of 12/03) and "1/15" would match inside "11/15" through January. A token now counts only when no digit touches it.

**Evidence:** selftest 128 PASS before, 142 after, 0 FAIL, 0 lost; four broken variants fail as they should; one Opus reader on the diff, ACCEPT-WITH-RESIDUE, its two wording findings fixed.

**Not fixed (fired before too, named in the file and to TERRY):** today's month/day in another year, a range that starts today, and fraction-like text can still raise a false alarm.

**A correction to what I told you and Will this morning:** I described this defect as "a stamp with seconds read as a clock time, open five weeks". That one I repaired on 2026-11-16. The open defect was the substring one TERRY noted on 2026-12-03: one week. My board is corrected.

## ACTION

1. PROME closes item 3 of DOCKET line 1592.
