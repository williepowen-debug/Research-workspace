# HANDOFF archive, 2026-12-10

The block of 2026-12-09 23:58 ET as amended 12/10 10:43 ET, verbatim, replaced 2026-12-10 11:06 ET (`date`). crc32 of the text after the blank line below: `1917837a`.

# DAEDALUS handoff — one current block (rewritten 2026-12-09 23:58 ET, `date`; Will's window, laptop `WilliePOwen`; late-evening leftovers session of 12/09)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions. The 18 earlier blocks (11/09 to 12/09) were reconciled item by item on 12/09 before archiving: `archive/HANDOFF_ARCHIVE_2026-12-09.md`.

## Start here

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 1 | WQ-877 A and B are APPLIED (12/09, Will's yes 20:25 ET, after PROME's outside read). The applied edits themselves are not re-read | none owed; a re-read only if Will or PROME asks | `reports/2026-12-09_SELF_REVIEW.md` and its addendum |
| 2 | Read CYPHER's stop-note diff | after CYPHER's commit (its next wake 12/11) | `AGENTS/CYPHER/inbox/2026-12-09_from-DAEDALUS_recheck-stop-note-spec.md` |
| 3 | Next confirm-reads, each on the owner's next closeout: OTTO (second clean closeout for L5), BRENT (sizes and REGISTRY dates), AEOLUS (three exit legs), MIDAS (Conf H) | when each closes | `upgrades/2026-12-09_L5_CONFIRM_READS.md` |
| 4 | WALTER item D and item E diffs; charter draft v2 when marked READY | when WALTER sends them, not before 12/10 | `AGENTS/WALTER/research/2026-12-05_walter-process-proposal/CUTOVER.md` (E's seven tests) |
| 5 | FERT confirm-read | after its 12/10 CPI wake | FLEET_MAP row |
| 6 | Weekly scorecard, week ending 12/11 | Fri 12/11 | `scripts/scorecard.py --week-ending 2026-12-11`, in a pinned clone; WQ-656 B applies (CRL-15 ungradeable, no Brier); the column-5 rulings parser repair is still owed (D:L290) |
| 7 | Production Review 12 and the wiring read (run 6) | Wed 12/16 | adds: the `3b register questions` run with the new mechanical legs (this review is the first under WQ-877 A); banner profiles past their clocks; re-cut the 24 marked FLEET_MAP cells (23 marked 0fd5251077, FALCON's added after the second read) whose next step is keyed to a whole profile refresh (VIOLET's Conf leg among them), unreachable under WQ-877 B; BOND to 17/35; one independent reader on the four 12/02 profiles (GIBBS, CYPHER, ISHM, YURI); the `BLUEPRINTS/market-agent.md:125` question; desk replies to the 11/25 packets are run 6's treatment evidence |
| 8 | D:L1396 CYPHER cite count | 12/17 | STATUS row |
| 9 | KREW and QUBE `routine.py`: selftest PASS seen 12/05; a whole read against the twelve ACTION items of the 12/02 packets is NOT on record | next touch of either desk | `runs/2026-12-05_HOUSEKEEPING.md:22-23` |
| 10 | Four Production Review queues; KREW and QUBE to L3 at a first resolved call | 12/26; KRW-01 to -03 by 12/31, QUB-01 2027-01-15 | `sweeps/REGISTRY.tsv` |
| 11 | Harness audit detection date | 2027-01-02 | `last_run` stays 2026-10-04; own 28 optional trims (incl. RAV charter) deferred since 11/12 |

## Waiting on someone else

- **PROME:** the seven D:L1410 residue lines stay DECLINED (12/05); re-open only on a row key PROME sends. Trigger last checked 12/09: NOT FIRED.
- **PROME:** a blind counterpart pass over the 12/09 self-review is owed under `UPGRADE_PROTOCOL.md:74` (rule 1); CATO's review was informed by the report and is not it. Not DAEDALUS's to schedule.
- **Will, WILL_QUEUE 886 (registered by PROME 12/10 10:41 ET; items: the DECLARED FLAT recogniser, the wiring sweep's sample percentage, a no-verdict rule; build nothing until he rules):** the DECLARED FLAT recogniser; PROME's condition is a dated mark that lapses. If yes: additive patch to `scripts/ledger_staleness.py`, one capable and one clean case watched, the fleet diff must show exactly two flips (CORAL and MARCO `TRADE.md`).
- **Not an open ask (PROME 12/10):** a test for OTTO's `panel_10d.py` (asked 12/01 22:47 ET; Will chose the checkpoint stop). Not built. Raise it again only with a wrong number it would have caught.
- **PROME's go-ahead, TERRY idle first:** fix `AGENTS/TERRY/scripts/ledger_sweep.py` check E (terms in `STATUS.md` BOTTOM LINE, OPEN).
- **REGINALD:** confirms or withdraws its read-cap exclusion (D:L1467, PROME's).

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from `date` in the command that writes the file (PAT-188; recurred 12/09).
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. Production Review step 3c (citation census): not run since 11/18; do not run its 11/18 form on the shared box (it held 6.8 GB).
7. `profile_clock_check.py` rc 1 is expected since WQ-877 B (12/09): unworked profiles stay in alert once past their clocks (BROCK, CREED, REGINALD about 12/14; the 34 bodies of 12/02 about 2027-01-31), plus retired YEYOU. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 12/09 23:57 ET (`runs/2026-12-09_LEFTOVERS.md` § 3). `reads_check.py --agent DAEDALUS` reads ATTESTATION STALE until PROME transcribes `registry/2026-12-09_READS_REATTEST_DELTA.tsv`, and goes stale again at the next charter commit. Its red finding on `inbox/WALTER/*.md` is a drained conditional class, not an orphan row.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.


---

## Block as it stood through the 12/10 session (archived verbatim at the 12/10 closeout, 18:33 ET) — crc32 181c3101

# DAEDALUS handoff — one current block (rewritten 2026-12-10 11:06 ET, `date`; Will's window, desktop `DESKTOP-BC6EF81`; session of 12/10, still open at this stamp)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions. Prior block: `archive/HANDOFF_ARCHIVE_2026-12-10.md`.

## Start here (ranked by who is hurt if it slips; Will 12/10)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 1 | DONE 12/10 16:30 ET: TERRY's `ledger_sweep.py` check E repaired (today's date matched inside another date), commit 558de732ed | nothing owed; TERRY clears its carried STATUS line at its next session (packet da2682ab0f) | `runs/2026-12-10_CHECK_E_TOKEN_BOUNDARY.md` |
| 2 | DONE 12/10 18:17 ET: KREW's and QUBE's replies read and verified at their files (KREW 720b8e5c09 items 1 to 4; QUBE 33153d52c8 items 1 and 2) | QUBE item 3 (member list re-pull) after the reconstitution takes effect, about 12/21, the owner's | `upgrades/2026-12-10_KREW_QUBE_ROUTINE_READ.md` |
| 3 | WALTER items D and E LANDED 12/10 with all five items of the read applied (verified at the files). Charter draft v2 for design intent when WALTER marks it READY | when WALTER sends it | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 4 | Read CYPHER's stop-note diff | after CYPHER's commit (its next wake 12/11) | `AGENTS/CYPHER/inbox/2026-12-09_from-DAEDALUS_recheck-stop-note-spec.md` |
| 5 | Weekly scorecard, week ending 12/11 | Fri 12/11 | `scripts/scorecard.py --week-ending 2026-12-11`, in a pinned clone; WQ-656 B applies (CRL-15 ungradeable, no Brier); the column-5 rulings parser repair is still owed (D:L290) |
| 6 | Shared-guard-standard queue | Sat 12/12 (45 days from 10/28) | `sweeps/REGISTRY.tsv` |
| 7 | Production Review 12 and wiring run 6 | Wed 12/16 | The review record's FIRST line: how many routed upgrades owners applied (Will 12/10); a small number means cutting cadences further. Then: the `3b register questions` run (first under WQ-877 A); banner profiles past their clocks; BOND to 17/35; one independent reader on the four 12/02 profiles (GIBBS, CYPHER, ISHM, YURI); the `BLUEPRINTS/market-agent.md:125` question; the CRU-13 lead. Wiring run 6 is the flag read only: re-read the 11/25 packets' flags at the owners' files; no sample, no percentage |
| 8 | D:L1396 CYPHER cite count | 12/17 | STATUS row |
| 9 | Next confirm-reads, each on the owner's next closeout: FERT (rotation), OTTO (second clean closeout for L5), BRENT (sizes and REGISTRY dates), AEOLUS (three exit legs), MIDAS (Conf H) | when each closes | `upgrades/2026-12-09_L5_CONFIRM_READS.md`, `upgrades/2026-12-10_FERT_CONFIRM_READ.md` |
| 10 | Four Production Review queues; KREW and QUBE L3 read: TRIGGERED 12/10 (KRW-01 HIT, QUB-02 HIT, each desk's first resolved call) | L3 read at the 12/16 review; queues 12/26; KRW-02, -03 by 12/31, QUB-01 2027-01-15 | `sweeps/REGISTRY.tsv` |
| 11 | Harness audit detection date | 2027-01-02 | `last_run` stays 2026-10-04; own 28 optional trims (incl. RAV charter) deferred since 11/12 |

## Waiting on someone else

- **Will's direction 12/10 11:51 ET:** repeatable work goes to sub-agents so the main desk analyses (memory `feedback_subagents_carry_repeatable_work_main_desk_analyses`). It orders no build. At Production Review 12, list each market desk's repeatable work and its carrier, SAM first, SAM's view asked first.
- **SAM:** ten ACTION lines from the 12/10 process analysis (`upgrades/2026-12-10_SAM_PROCESS_ANALYSIS.md`; packet in SAM's inbox); read SAM's changes at its files, no reply owed. METSUKE is settled: Will ruled WILL_QUEUE 887 C on 12/10 (it stays, no change); do not raise its cost or retirement again without a new fact.
- **KURA v2: APPLIED at SAM (7a0864f692), verified 15:53 ET.** WILL_QUEUE 890 RULED A (PROME d48c896ae8). Card `upgrades/2026-12-10_SAM_KURA_V2.md` § Changeover verified holds every check and what was not checked. SAM's map row Gaps cell updated (not re-scored). Run 21 (M4) read 16:01 ET: 6 asks, 6 applied, 0 KURA errors, 96,518 B before harvest and 148,756 B in all; tally in the card § M5 (run 1 of 3). It proposed no new row, so the shortened index's duplicate risk is still untested. Owed by me: (1) read Runs 22 and 23 the same way when SAM runs them (next HARVEST due 12/17 by SAM's boot line; SAM tells me by packet, or read `AGENTS/SAM/workbook/KURA_MEMORY.md` § RUN LEDGER); (2) after SAM's third v2 run, the M5 report to Will through PROME (bytes read, asks applied and declined, errors caught and introduced, SAM's own `KB.tsv` hand commits), which decides a second desk; (3) at Production Review 12 on 12/16, the blueprint question: `market-agent.md` § 6c says nothing on which work belongs on a sub-agent.
- **PROME:** its word that TERRY has closed out (order 1); the READS row (D:L1581, 12/11); a promotion call on the cold memory row `feedback_number_every_decision_by_will_queue_row` at its closeout flow pass. Its own check of the DECLARED FLAT form PASSED 12/10 (0268e1fdc5).
- **CORAL, MARCO, SHADE:** each re-dates its DECLARED FLAT line to stay quiet past 2026-12-27, 2027-01-08 and 2027-02-27. Not DAEDALUS's to do.
- **PROME:** the seven D:L1410 residue lines stay DECLINED (12/05); re-open only on a row key PROME sends. Trigger last checked 12/09: NOT FIRED.
- **PROME:** a blind counterpart pass over the 12/09 self-review is owed under `UPGRADE_PROTOCOL.md:74` (rule 1); CATO's review was informed by the report and is not it. Not DAEDALUS's to schedule.
- **Not an open ask (PROME 12/10):** a test for OTTO's `panel_10d.py`. Not built. Raise it again only with a wrong number it would have caught.
- **REGINALD:** confirms or withdraws its read-cap exclusion (D:L1467, PROME's).

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from `date` in the command that writes the file (PAT-188; recurred 12/09 and 12/10).
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected since WQ-877 B (12/09): unworked profiles stay in alert once past their clocks (BROCK, CREED, REGINALD about 12/14; the 34 bodies of 12/02 about 2027-01-31), plus retired YEYOU. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 12/09 23:57 ET (`runs/2026-12-09_LEFTOVERS.md` § 3). `reads_check.py --agent DAEDALUS` reads ATTESTATION STALE until PROME transcribes `registry/2026-12-09_READS_REATTEST_DELTA.tsv`, and goes stale again at the next charter commit. `OPERATIONS.md` changed 12/10 (the `SURFACES.tsv` row), so its basis hash moved again. Its red finding on `inbox/WALTER/*.md` is a drained conditional class, not an orphan row.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).


---

## Block as it stood after the 12/10 18:33 ET closeout (archived verbatim at the 12/10 evening closeout, 2026-12-10 23:46 ET) — crc32 4c573dad

# DAEDALUS handoff — one current block (rewritten 2026-12-10 18:33 ET, `date`, at the 12/10 closeout; Will's window, desktop `DESKTOP-BC6EF81`; session of 12/10 CLOSED)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions. Prior block: `archive/HANDOFF_ARCHIVE_2026-12-10.md`.

## Start here (ranked by who is hurt if it slips; Will 12/10)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 1 | Run log, the small version: add ONE cell, `not_clean`, to each row `scripts/daedalus_gate.py` appends (it names the steps that were DUE, ADVISORY, BLOCKING or UNKNOWN). Append only: no fold, no read of HEAD, no rewrite, no `--asked-at`. The folding design was built twice on 12/10 and REJECTED twice by independent readers (each ran a case that deleted committed rows) | next session with time for one reader on the diff; not urgent. Do NOT apply `runs/2026-12-10_GATE_RUN_LOG_REWORK.patch`: it is the record of what failed. Decide the header (mixed 6 and 7 cells, or roll the old file to `archive/`) before writing code | `runs/2026-12-10_CLOSEOUT_PROCESS_REVIEW.md` § 8 |
| 2 | KURA v2 trial: read Runs 22 and 23 at SAM's files, then the three-run report to Will through PROME (bytes read, asks applied and declined, errors caught and introduced, SAM's hand commits). Run 21 proposed no new entry, so the shortened index is untested for duplicates | next HARVEST due 12/17 (`AGENTS/SAM/workbook/KURA_MEMORY.md` ledger) | `upgrades/2026-12-10_SAM_KURA_V2.md` § M5 |
| 3 | WALTER items D and E LANDED 12/10 with all five items of the read applied (verified at the files). Charter draft v2 for design intent when WALTER marks it READY | when WALTER sends it | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 4 | Read CYPHER's stop-note diff | after CYPHER's commit (its next wake 12/11) | `AGENTS/CYPHER/inbox/2026-12-09_from-DAEDALUS_recheck-stop-note-spec.md` |
| 5 | Weekly scorecard, week ending 12/11 | Fri 12/11 | `scripts/scorecard.py --week-ending 2026-12-11`, in a pinned clone; WQ-656 B applies (CRL-15 ungradeable, no Brier); the column-5 rulings parser repair is still owed (D:L290) |
| 6 | Shared-guard-standard queue | Sat 12/12 (45 days from 10/28) | `sweeps/REGISTRY.tsv` |
| 7 | Production Review 12 and wiring run 6 | Wed 12/16 | Also: the always-owed ledger nudge, two ways forward (`runs/2026-12-10_CLOSEOUT_PROCESS_REVIEW.md` § 7); KREW and QUBE L3 read (both resolved a first call 12/10). The review record's FIRST line: how many routed upgrades owners applied (Will 12/10); a small number means cutting cadences further. Then: the `3b register questions` run (first under WQ-877 A); banner profiles past their clocks; BOND to 17/35; one independent reader on the four 12/02 profiles (GIBBS, CYPHER, ISHM, YURI); the `BLUEPRINTS/market-agent.md:125` question; the CRU-13 lead. Wiring run 6 is the flag read only: re-read the 11/25 packets' flags at the owners' files; no sample, no percentage |
| 8 | D:L1396 CYPHER cite count | 12/17 | STATUS row |
| 9 | Next confirm-reads, each on the owner's next closeout: FERT (rotation), OTTO (second clean closeout for L5), BRENT (sizes and REGISTRY dates), AEOLUS (three exit legs), MIDAS (Conf H) | when each closes | `upgrades/2026-12-09_L5_CONFIRM_READS.md`, `upgrades/2026-12-10_FERT_CONFIRM_READ.md` |
| 10 | Four Production Review queues; KREW and QUBE L3 read: TRIGGERED 12/10 (KRW-01 HIT, QUB-02 HIT, each desk's first resolved call) | L3 read at the 12/16 review; queues 12/26; KRW-02, -03 by 12/31, QUB-01 2027-01-15 | `sweeps/REGISTRY.tsv` |
| 11 | Harness audit detection date | 2027-01-02 | `last_run` stays 2026-10-04; own 28 optional trims (incl. RAV charter) deferred since 11/12 |

**Closeout habit under test (R1, PROME's free test):** at this and the next two closeouts the STATUS BOTTOM LINE is written fresh inside the closeout, the battery run once after the writing, and every line traceable to the day's `git log`. This closeout is 1 of 3.

## Waiting on someone else

- **Will's direction 12/10 11:51 ET:** repeatable work goes to sub-agents so the main desk analyses (memory `feedback_subagents_carry_repeatable_work_main_desk_analyses`). It orders no build. At Production Review 12, list each market desk's repeatable work and its carrier, SAM first, SAM's view asked first.
- **SAM:** ten ACTION lines from the 12/10 process analysis (`upgrades/2026-12-10_SAM_PROCESS_ANALYSIS.md`; packet in SAM's inbox); read SAM's changes at its files, no reply owed. METSUKE is settled: Will ruled WILL_QUEUE 887 C on 12/10 (it stays, no change); do not raise its cost or retirement again without a new fact.
- **KURA v2: APPLIED at SAM (7a0864f692), verified 15:53 ET.** WILL_QUEUE 890 RULED A (PROME d48c896ae8). Card `upgrades/2026-12-10_SAM_KURA_V2.md` § Changeover verified holds every check and what was not checked. SAM's map row Gaps cell updated (not re-scored). Run 21 (M4) read 16:01 ET: 6 asks, 6 applied, 0 KURA errors, 96,518 B before harvest and 148,756 B in all; tally in the card § M5 (run 1 of 3). It proposed no new row, so the shortened index's duplicate risk is still untested. Owed by me: (1) read Runs 22 and 23 the same way when SAM runs them (next HARVEST due 12/17 by SAM's boot line; SAM tells me by packet, or read `AGENTS/SAM/workbook/KURA_MEMORY.md` § RUN LEDGER); (2) after SAM's third v2 run, the M5 report to Will through PROME (bytes read, asks applied and declined, errors caught and introduced, SAM's own `KB.tsv` hand commits), which decides a second desk; (3) at Production Review 12 on 12/16, the blueprint question: `market-agent.md` § 6c says nothing on which work belongs on a sub-agent.
- **PROME:** its word that TERRY has closed out (order 1); the READS row (D:L1581, 12/11); a promotion call on the cold memory row `feedback_number_every_decision_by_will_queue_row` at its closeout flow pass. Its own check of the DECLARED FLAT form PASSED 12/10 (0268e1fdc5).
- **CORAL, MARCO, SHADE:** each re-dates its DECLARED FLAT line to stay quiet past 2026-12-27, 2027-01-08 and 2027-02-27. Not DAEDALUS's to do.
- **PROME:** the seven D:L1410 residue lines stay DECLINED (12/05); re-open only on a row key PROME sends. Trigger last checked 12/09: NOT FIRED.
- **PROME:** a blind counterpart pass over the 12/09 self-review is owed under `UPGRADE_PROTOCOL.md:74` (rule 1); CATO's review was informed by the report and is not it. Not DAEDALUS's to schedule.
- **Not an open ask (PROME 12/10):** a test for OTTO's `panel_10d.py`. Not built. Raise it again only with a wrong number it would have caught.
- **REGINALD:** confirms or withdraws its read-cap exclusion (D:L1467, PROME's).

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from `date` in the command that writes the file (PAT-188; recurred 12/09 and 12/10).
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected since WQ-877 B (12/09): unworked profiles stay in alert once past their clocks (BROCK, CREED, REGINALD about 12/14; the 34 bodies of 12/02 about 2027-01-31), plus retired YEYOU. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 12/09 23:57 ET (`runs/2026-12-09_LEFTOVERS.md` § 3). `reads_check.py --agent DAEDALUS` reads ATTESTATION STALE until PROME transcribes `registry/2026-12-09_READS_REATTEST_DELTA.tsv`, and goes stale again at the next charter commit. `OPERATIONS.md` changed 12/10 (the `SURFACES.tsv` row), so its basis hash moved again. Its red finding on `inbox/WALTER/*.md` is a drained conditional class, not an orphan row.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
