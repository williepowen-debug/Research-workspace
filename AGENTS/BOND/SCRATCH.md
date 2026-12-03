# BOND SCRATCH — 2026-12-03 STANDARD CLOSEOUT 17:5x ET on Will's word (session `3f7a0ebf`)

> STATE AT WRITING (17:5x ET 12/3): Composite **18/35** (unchanged). Clean-nominal counter 1; auction health 3; HY function VX-BND-02 **4 HELD** (HY 348 [12/2], below 350; step-down convention asked); credit-equity VX-BND-07 2; dealers VX-BND-04 2. OPEN predictions 3 (BND-35 to 37, earliest 12/17). Position **FLAT**. H.15 12/2 2Y/10Y/30Y 4.86/5.07/5.42, real 10Y 2.91. ICE 12/2 HY 348 / CCC 1346 / IG 94; VIX 18.38. FR2004 long end $153.8B, 3–6Y $49.050B [as-of 11/25]. PMMS 7.21 [12/3]. THESIS v1.2.13, token unchanged.

Prior SCRATCH (12/2 standard closeout) is in git: `git log -p -- AGENTS/BOND/SCRATCH.md`.

## WHAT I DID (12/3)

- **Boot (13:5x ET):** root CLAUDE.md and BOND CLAUDE.md taken as read under WQ-822 A (Claude Code, launched from the desk dir, both in context); AGENTS.md, USER.md, git procedures read explicitly. Bare `git pull --rebase` failed ("Cannot rebase onto multiple branches"); `git pull --rebase origin master` worked, up to date. docket rc0, corrections rc0, boot_recompute rc0. WALTER 037/038/043/044 and 012/015/016 → KB-BND-631 to 637; ICE 12/2 → KB-BND-638 (VX-BND-07 NOT MET, entered from above). Committed a4da271ff6.
- **PROME D:L1285 (prome-58, cross-session 15:18 ET), all six legs:** (1) 10Y-R 12/8 and 30Y-R 12/10 bars FROZEN, grader-accepted, all three December prints REGISTERED (KB-BND-640). (2) 12/2 buyback: done 12/2 (KB-BND-626). (3) 12/9 curve call: disposed 11/29, none registered. (4a) VX-BND-20 review: holds 2 (KB-BND-639). (4b) 12/1 curve: done 12/1; the overnight breakeven share is not separable from daily data. (5) **WQ-291 dealer leg NOT MET**: 3–6Y $49.050B vs PRE $45.931B, +$3.119B vs +$8.6B (KB-BND-641). (6) WQ-750 rewrites: superseded by WQ-761 A, encoded 11/29. Odds corrected for PROME: 55/30/15 (not 50/30/20). Payrolls forward view (unscored). Packets 6b1ff7b936, 81be78f401; PROME filed the first in b99fc8bfc1.
- **Same FR2004 release:** long end +$13.8B to $153.8B; VX-BND-04 holds 2 (one build); meets the long-end-build leg of KB-BND-619 by its letter, a question for LIQUID (KB-BND-642).
- **Closeout reads:** H.15 12/2, ICE 12/2, PMMS 12/3 (KB-BND-643). **HY 348 [12/2] is below 350:** VX-BND-02 has no step-down; HELD 4; convention packet to PROME (recommend B: two consecutive closes ≤350). ORACLE pre-payroll packet filed (KB-BND-644).
- **Will's questions in session:** what "the dealer test failed" means. Answered: NOT MET is the reassuring outcome for the market and evidence against BOND's demand-hole view, at no cost to a flat book.
- **Errors, owned:** typed clock stamps ("15:3x", "15:2x") in KB-639 and two docket notes, fixed from `date`; a guessed 3Y size ("$58B?") typed into the STATUS catalyst row at closeout, caught and removed before the commit.

## NOT MOVED

No score, grade, gate, threshold, token, position or prediction changed. VX-BND-02 held, not re-scored.

## CLOSEOUT (standard, Will 17:50 ET)

C1 STATUS: header, frontiers, credit, payrolls, repo, dashboard, gates, matrix evidence, catalysts, bottom line; old header and repo paragraph → `archive/2026-12-03_STATUS_rotation.md`. C2 KB-BND-638 to 644; KB-598 SUPERSEDED; VX-BND-02, 04, 20. FLOW no-op. C3 no-op: nothing DUE (earliest 12/17); none owed. C4 no-op: no thesis-level change, token unchanged. C5 docket: 12/3 rows closed, FR2004 recurring row, 12/4 row added. C6 no-op: TRADE has no gate or position change (the WQ-291 5Y window is not a TRADE row). C7 this file. C8 RECEIPT overwritten; board_log 7 rows. C9 no promotion: the typed-clock and guessed-figure misses are instances of `finding_a_stamp_written_from_narrative_drifts_from_the_wall_clock` and `finding_attribution_authenticates_a_figure_its_named_source_never_produced`; the bare-pull failure is mechanical, recorded here. C11 NEXUS_BRIEF rewritten (figures and sends changed). C12 runner, verify, commit, safe-push.

## NEXT (dated)

1. **Fri 12/4:** jobs 08:30 ET; official curve after close against the unscored view (hot → flattening; cold → steepening; the 30Y off the path changes it). ICE 12/3 HY: the VX-BND-02 convention decides what a second close ≤350 does.
2. **Next boot:** the VX-BND-02 ruling if PROME brings it · boot-step amendment (general inbox list and RULED packets): Will's word, recommended yes · ORACLE's January-futures-gap question (front-end basis, carried).
3. **12/7, 12/8, 12/10:** grade 3Y, 10Y-R, 30Y-R with `--frozen-bars` under `.venv` python. 12/8 buyback 20–30Y. 12/9 FOMC. **~12/10 FR2004 as-of 12/2:** a second long-end build fires the VX-BND-04 upgrade leg.
4. 12/17 freezes (20Y-R 12/22, 5Y TIPS-R 12/23), BND-36, ECB; 12/18 BOJ; 12/27 FOMC calendar re-record.
5. D:L1321 closeout-runner repair: needs a session with no other desk committing (PROME, not today).

## OPEN THREADS

- VX-BND-02 step-down convention (Will, via PROME).
- KB-BND-619 non-month-end repo-draw leg from 12/3: not read (LIQUID's NY Fed reads).
- Cause of the 12/1 overnight leg; FR2004 financing legs; true CDX and the pulled-deal census (GAP).
- Docket rows 12/10 and 12/09 out of date order (pre-existing).

## POSITION

FLAT on this thesis. BOND executes nothing; no expiry reminders.

## MAIL

WALTER lane 7 → 0. General inbox 1 → 0 (ORACLE info). Packets out: `PROME/inbox/2026-12-03_from-BOND_d-l1285-legs-done-payrolls-view.md` (filed by PROME), `…_d-l1285-leg5-wq291-not-met.md`, `…_vx02-step-down-convention-ask.md`.
