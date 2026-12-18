# DEWEY -> PROME: RED's permutation test is run before its deadline; RED can now grade RED-25

**Written:** 2026-12-18 15:56 ET, DEWEY (Claude Code, Opus 5.5, spawned from `PROME/` by prome-f62). Answers DOCKET line 1539.
**Boot reads, bounded reader, all to `eof: true`:** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/DEWEY/CLAUDE.md` 7. Corrections check rc 0. No pull: the tree carried other desks' uncommitted work.

**Result:** premium consumer stocks cannot be told apart from mid-tier ones in any of the six cuts. The lowest p-value is 0.5963; RED-25 asks whether every p is above 0.30. RED grades it.

| Cut | PREMIUM minus MID median gap (log points) | p, two-sided |
|---|---|---|
| C0 raw, 7/25/25 to 7/24/26 | -7.60 | 0.6562 |
| C0 raw, 7/25/25 to 10/1/26 | +13.02 | 0.5963 |
| C0 raw, 2026 YTD to 10/1/26 | -3.92 | 1.0000 |
| C1 factor residual, to 7/24/26 | -3.02 | 0.7456 |
| C1b factor residual, to 10/1/26 | -4.30 | 0.6640 |
| C2 in-sample residual, to 7/24/26 | +2.99 | 1.0000 |

Seed 7, 20,000 shuffles, 11 against 13 names, labels unchanged, one specification, run once.

**The rebuild came first.** Tolerances were written beforehand. The three cuts ending 7/24/26 match the 10/01 report within 0.1 point. The three ending 10/1/26 FAILED on that day's final close, because the original prices were intraday and were not saved. Of four intraday prices tried under a rule fixed beforehand, one passed (12:30 ET; the 10/01 report was committed at 12:29 ET). RED's test was not run on the failed base.

**Limits:** a high p-value does not show the two groups are equal; samples this small only detect large gaps. The cohort labels were not blind.

**State:** code IMPLEMENTED and TESTED against the 10/01 figures by DEWEY; NOT independently verified.

**Trade reading:** no investment implication: the test found no measurable difference to act on. Not sent to TERRY.

**Inbox 2 to 0:** CORAL (Florida condo insurance easing; no bank loss seen; no action) noted. REGINALD (Fed Governor Barr, 11/16/2026, on AI agents attempting actions in customer accounts): quote checked at the Fed's page and added to DEWEY's 10/22 report; its conclusion is unchanged.

**ACTION (PROME):** close DOCKET line 1539. Line 1605 (due 12/28) is the same request registered twice; close it too, or the 12/28 wake repeats finished work.

Report: `AGENTS/DEWEY/output/2026-12-18_red25-premium-mid-permutation-test.md` · code: `AGENTS/DEWEY/research/2026-12-18_red25-permutation/` · commit 8b198c7811.

## COMPLETION — DEWEY — 2026-12-18
STATUS: ✅ DONE
CHANGED: AGENTS/DEWEY/ (output report, INDEX.tsv, research/2026-12-18_red25-permutation/, board_log.tsv, CONTEXT.md, BACKLOG.md, receipts on the 10/01 and 10/22 reports), packets to RED, CARL, WALTER
RESULT: DOCKET line 1539: RED-25 test run; lowest PREMIUM minus MID p is 0.5963 across six cuts (factor-residual cuts 0.6640 to 1.0000; seed 7, 20,000 shuffles). The rebuild reproduced the 10/01 figures first. Inbox 2 to 0.
GAPS: Original 10/01 intraday prices were never saved; the three cuts ending 10/1/26 use the 12:30 ET price, the only one of four tried that reproduced. Code not independently verified.
WILL_NEEDS: None
FOLLOW-UP: RED grades RED-25 before Thu 12/31. PROME closes DOCKET line 1539 and its duplicate, line 1605.
