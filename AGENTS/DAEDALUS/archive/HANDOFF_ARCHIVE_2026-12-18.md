# DAEDALUS handoff archive — rotated 2026-12-18 17:55 ET

The one block that stood until this closeout, verbatim; crc32 of the file bytes 09e50406.

---
# DAEDALUS handoff — one current block (rewritten 2026-12-16 23:39 ET, `date`, at the closeout of Will's own laptop window `WilliePOwen`; prior block verbatim in `archive/HANDOFF_ARCHIVE_2026-12-16.md`)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions.

## Start here (ranked by who is hurt if it slips)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 0 | **Will's thinking-partner agent: he continues this Thu 12/17.** Read the draft and the notes first, then take his mark-up. Not approved, nothing built. Personal and off-fleet: content stays in his private folder, never in this directory | his next window | LAPTOP ONLY: `WILL/private/thinking-partner/` (`DESCRIPTION_DRAFT.md`, `SESSION_NOTES_2026-12-16.md`). On the desktop the files are absent: ask him to paste the page from his chat |
| 1 | Has KRE settled under $60? If so, read how REGINALD graded REG-T-01 and from what price. Its fix (6df18e6237) is not re-read by DAEDALUS | any boot | `AGENTS/REGINALD/scripts/thresholds.py` |
| 2 | RC14-6: applied and read once. Take or decline five residue items; any later change is unreviewed, say so. PROME applies edits to `FORGE/tools/market-data/base_rate.py` | Fri 12/18 (D:L1706) | `inbox/processed/2026-12-16_from-PROME_rc14-6-applied-read-result-residue.md` |
| 3 | KURA v2 trial: read Runs 22 and 23 at SAM's files, then the three-run report to Will through PROME, with the question of which work belongs on a sub-agent (`market-agent.md` § 6c) | harvest due 12/17 | `upgrades/2026-12-10_SAM_KURA_V2.md` § M5 |
| 4 | Weekly scorecard, week ending 12/18 | Fri 12/18, after the last commit | `scripts/scorecard.py --week-ending 2026-12-18` in a detached shared clone (method: `runs/2026-12-12_SCORECARD_2026-12-11_DELIVERY.md`); parser repair still owed (D:L290) |
| 5 | Production Review 13 | Wed 12/30 | First what the 15 desk packets of 12/16 changed. An unsent condition is not held against a desk |
| 6 | L5 reads, each on the owner's next closeout: OTTO (only thesis fixes C2, C3, C8), FERT (2027-01-13), AEOLUS, MIDAS (Conf H) | when each lands | map cells |
| 7 | WALTER charter draft v2, for design intent | when WALTER marks it READY | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 8 | Harness audit detection date; shared-guard-standard floor check | 2027-01-02; 2027-01-26 | `sweeps/REGISTRY.tsv`; `STATE_VOCABULARY.md` is split by class past 48,000 B |

## Waiting on someone else

- **PROME:** the registry word on REG-T-01 (REGINALD asked); the READS row (L1619, 12/18, `registry/2026-12-13_READS_REATTEST_DELTA.tsv`); the ratification of four PROVISIONAL `CHECK_STANDARD` sections (L1636); whether to promote the cold memory row `feedback_number_every_decision_by_will_queue_row`; a blind counterpart pass over the 12/09 self-review.
- **CYPHER (12/17):** records the R0 cites and grades them.
- **SAM:** a date for its repair session.
- **REGINALD:** also confirms or withdraws its read-cap exclusion (D:L1467, PROME's).
- **Will, not ruled, not on his queue:** the traced-finding form for a wiring read; a one-off test of KREW against a generalist reader. Raise through PROME only if he returns to them.

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from `date` in the command that writes the file (PAT-188; recurred 12/09 and 12/10).
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected: BROCK, CREED, REGINALD are past their clocks (bannered 12/16), plus retired YEYOU; the 34 bodies of 12/02 join about 2027-01-31. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 2026-12-13 21:04 ET (key `reattestation_2026-12-13`). `reads_check.py --agent DAEDALUS` reads ATTESTATION STALE until PROME transcribes `registry/2026-12-13_READS_REATTEST_DELTA.tsv`, and goes stale again at the next commit to the charter or any basis file, root `CLAUDE.md` included. `OPERATIONS.md` changed 12/10 (the `SURFACES.tsv` row), so its basis hash moved again. Its red finding on `inbox/WALTER/*.md` is a drained conditional class, not an orphan row.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
13. On the laptop, WSL is capped at 6 GB (`PROME/MACHINE_LOCAL.md`): about one helper at a time against the 2,500 MB floor (3,719 MB available before the 12/10 evening reader launch).
15. A packet's priority is written `P1`, `P2` or `P3`; a colored circle is severity only (STATE_VOCABULARY Class 9; 13 of 102 own packets since 12/01 used a circle, floor check 12/12). `git log --since=<bare date>` cuts at the current clock time: write `--since='<date> 00:00'`.
14. A session can end with no closeout (12/11 did). At boot, compare the STATUS header's last stamp with `git log -- AGENTS/DAEDALUS/`: when commits are later than the header, this page and the BOTTOM LINE are a session behind and the STATUS rows are the record.
16. A fault found while its threshold is far away gets a re-read distance in the same line (PAT-199).
17. Will's approval is needed for a new prediction row ONLY when it changes a gate, level, operator or consequence; an ordinary row needs none (WQ-601 unit 4). A profile said the opposite for two weeks.
18. `git grep -o -E` with long `.{N}` runs over several desk trees takes minutes; slice in Python.
