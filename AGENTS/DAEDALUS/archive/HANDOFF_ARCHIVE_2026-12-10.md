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
