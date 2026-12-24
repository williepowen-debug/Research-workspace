# HANDOFF archive — 2026-12-24

The 12/21 block, verbatim, replaced at the 12/24 closeout. crc32 b6e32ca2 of the text below the rule, UTF-8.

---

# DAEDALUS handoff — one current block (rewritten 2026-12-21 17:24 ET, script clock, at the closeout of Will's own desktop window; prior block verbatim in `archive/HANDOFF_ARCHIVE_2026-12-21.md`)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions.

## Start here (ranked by who is hurt if it slips)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 0 | **Will's thinking-partner agent:** if he opens it, read the draft and the notes first, then take his mark-up. Not approved, nothing built. Personal and off-fleet: content stays in his private folder, never in this directory | his next window | LAPTOP ONLY: `WILL/private/thinking-partner/` (`DESCRIPTION_DRAFT.md`, `SESSION_NOTES_2026-12-16.md`). On the desktop the files are absent: ask him to paste the page from his chat |
| 1 | Sweep 7 replies, P1 first: WATT (its thesis-kill may be ungradeable after the 12/22 auction; must be read before its run after 16:00 ET Tue 12/22, D:L1747; the touch is PROME's call) and SHADE (F-SHADE-01 cannot fire). Then 12 P2/P3 owners. Read each reply at the owner's files, not at its packet | as they land | `runs/2026-12-21_FALSIFICATION_SWEEP_07.md`; packets `AGENTS/<X>/inbox/2026-12-21_from-DAEDALUS_falsification-sweep-7-*` |
| 2 | Has KRE settled under $60? If so, read how REGINALD graded it. Has REGINALD closed the lagging-feed case? A fix made after the 12/18 read is unreviewed. Ex-dividend was Mon 12/21; first exposed read Tue 12/22 | any boot | `AGENTS/REGINALD/scripts/thresholds.py`; cases in `runs/2026-12-18_REG_T01_READ/` |
| 3 | `scripts/read_cap_check.py` FILE mode (D:L1801): route a desk charter to the charter ceiling in file mode; narrow `is_desk_charter` so `_archive` and dot directories do not match. Watch the alert print on a charter over 50,000 B and the clean line on WALTER's 33,024 B charter, both modes; then re-run PROME's `reads_check.py` (imports both names, D:L1798) | before Mon 12/28 | `scripts/read_cap_check.py` :83 (ceiling), :894 (`is_desk_charter`), :1038 (agent-mode branch); packet `inbox/processed/2026-12-21_from-PROME_read-cap-file-mode-charter.md` |
| 4 | KURA v2 trial: Run 22 is tallied; read Run 23 at SAM's files, then the three-run report to Will through PROME, with two questions: which work belongs on a sub-agent (`market-agent.md` § 6c), and whether a harvest reads inbox packets | SAM's next harvest | `upgrades/2026-12-10_SAM_KURA_V2.md` § M5 |
| 5 | Weekly scorecard, week ending 12/25 | Fri 12/25, after the last commit (a market holiday; D:L1761: if no session runs, the next boot) | `scripts/scorecard.py --week-ending 2026-12-25` in a detached shared clone; tool repair still owed (D:L290): register the VIOLET ledger and the VULCAN and WATT archives, print the scored denominator beside column 3 |
| 6 | Production Review 13 | Wed 12/30 | First what the 15 desk packets of 12/16 and the 14 of 12/21 changed. Re-adjudicate KREW and QUBE leg by leg with allowed verdicts (sweep 7 self-leg) and write the instrument-desk form. An unsent condition is not held against a desk |
| 7 | L5 reads, each on the owner's next closeout: OTTO (only thesis fixes C2, C3, C8), FERT (2027-01-13), AEOLUS, MIDAS (Conf H) | when each lands | map cells |
| 8 | WALTER charter draft v2, for design intent | when WALTER marks it READY | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 9 | Harness audit detection date; Falsification Sweep 8 and PROME sweep 7; shared-guard-standard floor check | 2027-01-02; 2027-01-11; 2027-01-26 | `sweeps/REGISTRY.tsv`; `STATE_VOCABULARY.md` is split by class past 48,000 B |
| 10 | Own check repairs, each in its own session, falsified before ship: `scripts/docket_view.py` reads score notation such as 16/25 as a bad date; `falsification_scan.py` defects (a) to (d) | no date | STATUS row 5; sweep 7 record |

## Waiting on someone else

- **The 14 desks of sweep 7:** their replies (none read at 15:36 ET 12/21).
- **PROME:** WILL_QUEUE 952 (WQ-172 reading, needed by 12/28; D:L1799 waits on it) and 953 (the "desks don't stay dark" grant into PROME's charter) are with Will; sweep 6 S3, S7, T1 to T5 on D:L1800; S5 rides the HEARTBEAT refresh (D:L1760). Also: whether to promote the cold memory row `feedback_number_every_decision_by_will_queue_row`; a blind counterpart pass over the 12/09 self-review.
- **SAM:** a date for its repair session.
- **REGINALD:** the lagging-feed case (packet 12/18); also confirms or withdraws its read-cap exclusion (D:L1467, PROME's).
- **Will, not ruled, not on his queue:** the traced-finding form for a wiring read; a one-off test of KREW against a generalist reader. Raise through PROME only if he returns to them.

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from the clock in the command that writes the file (PAT-188; recurred 12/09 and 12/10, and found again by sweep 7 on 12/21 at ef9a2f124f). Fix-form adopted 12/21: when a Python script writes the file, it calls `datetime.now()` at write time.
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected: BROCK, CREED, REGINALD are past their clocks (bannered 12/16), plus retired YEYOU; the 34 bodies of 12/02 join about 2027-01-31. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 2026-12-13; PROME transcribed the attestation 12/18 and `reads_check.py --agent DAEDALUS` reads it attested. It goes stale at the next commit to the charter or any basis file, root `CLAUDE.md` included.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
13. On the laptop, WSL is capped at 6 GB (`PROME/MACHINE_LOCAL.md`): about one helper at a time against the 2,500 MB floor (3,719 MB available before the 12/10 evening reader launch).
14. A session can end with no closeout (12/11 did). At boot, compare the STATUS header's last stamp with `git log -- AGENTS/DAEDALUS/`: when commits are later than the header, this page and the BOTTOM LINE are a session behind and the STATUS rows are the record.
15. A packet's priority is written `P1`, `P2` or `P3`; a colored circle is severity only (STATE_VOCABULARY Class 9; 13 of 102 own packets since 12/01 used a circle, floor check 12/12). `git log --since=<bare date>` cuts at the current clock time: write `--since='<date> 00:00'`.
16. A fault found while its threshold is far away gets a re-read distance in the same line (PAT-199).
17. Will's approval is needed for a new prediction row ONLY when it changes a gate, level, operator or consequence; an ordinary row needs none (WQ-601 unit 4). A profile said the opposite for two weeks.
18. `git grep -o -E` with long `.{N}` runs over several desk trees takes minutes; slice in Python.
19. `EVOLUTION.md` is 24,030 B against its 24,412 B rotation trigger (12/19): rotate the oldest entries before adding the next one.
20. `BLUEPRINTS/SPEC_LETTER_STANDARD.md:75` carries the same kind of provisional-until-first-use label. WILL_QUEUE 931 did not cover it. Check whether its first use has happened before raising it.
21. Another desk's `safe-push.sh` carries your local commits up with its own (one shared branch). Before writing "not pushed", fetch and run `git merge-base --is-ancestor <sha> origin/master` (12/21: all four day commits were on origin before my closeout).

---

## SECOND BLOCK archived the same day

The 12/24 08:06 ET block, verbatim, replaced at the second 12/24 closeout (2026-12-24 11:30 ET). crc32 6805b358 of the text below the rule, UTF-8. Everything above this heading is the 12/21 block and is unchanged.

---

# DAEDALUS handoff — one current block (rewritten 2026-12-24 08:06 ET, script clock, at the closeout of Will's own laptop window; prior block verbatim in `archive/HANDOFF_ARCHIVE_2026-12-24.md`)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions.

## Start here (ranked by who is hurt if it slips)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 0 | **Will's thinking-partner agent:** if he opens it, read the draft and the notes first, then take his mark-up. Not approved, nothing built. Personal and off-fleet: content stays in his private folder, never in this directory | his next window | LAPTOP ONLY: `WILL/private/thinking-partner/` (`DESCRIPTION_DRAFT.md`, `SESSION_NOTES_2026-12-16.md`). On the desktop the files are absent: ask him to paste the page from his chat |
| 1 | **Did the desks use KURA without being told?** Will's test. For each of BOND, FALCON, HAWK, BROCK, OSPREY: read `State` in `workbook/KURA_QUEUE.tsv` and the outcome cell in `KURA_MEMORY.md`, then check a few applied rows in `KB.tsv`. Count applied, reworded, declined, KURA's own errors. If a desk ran a session and never mentioned its asks, strengthen its closeout line | any boot | Due first: BOND BQ-0002 (12/24, about 16:15 ET) · FALCON FQ-0001 to 0004 (12/29) · HAWK HQ-0005 (12/30) · OSPREY OQ-0001, 0004 and BROCK RQ-0006, 0015 (12/31). Brief: `BLUEPRINTS/KURA.md` |
| 2 | Weekly scorecard, week ending 12/25 | Fri 12/25 after the last commit (a market holiday; D:L1761: if no session runs, the next boot) | `scripts/scorecard.py --week-ending 2026-12-25` in a detached shared clone. `scorecards/LEDGERS.tsv` was changed 12/23 for WATT and VULCAN. Repair still owed (D:L290): register the VIOLET ledger and the VULCAN and WATT archives, print the scored denominator beside column 3 |
| 3 | Production Review 13 | Wed 12/30 | First what the 15 desk packets of 12/16 and the 14 of 12/21 changed. Re-adjudicate KREW and QUBE leg by leg with allowed verdicts (sweep 7 self-leg) and write the instrument-desk form. An unsent condition is not held against a desk |
| 4 | **Prediction form, KREW and QUBE** | when Will says "979 A" AND PROME reports `PROME/tools/levels_page.py` accepts `Date_Made` | `scripts/prediction_move.py` (dry run first); then their scripts, tests and charter lines in the same commit |
| 5 | **Prediction form, batch 4: every other live desk** | after each desk's 12/31 calls are GRADED, never before; the desk must be idle | `design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Rollout: which desks need mapping by hand (HENRY, MARCO TOURISM, CREED) and which scripts change with the file. SAM and CARL score closed calls with scripts that read only the old words: change script and words together. MARCO's BORDER, HOUSING, MIGRATION and WORKFORCE ledgers are frozen: leave them. Still to build: the list that maps old closing words to the six |
| 6 | Sweep replies: OZK and FLG (sweep 7) unanswered; LIQUID, FERT, REGINALD, OSPREY, FALCON (gate wording); LABOR, OTTO; WALTER's WQ-970 fix. Read each reply at the owner's files, not at its packet | as they land; LIQUID before its 12/28 cell | STATUS row 1a |
| 7 | Has KRE settled under $60 ($61.01 on 12/23)? If so, read how REGINALD graded it. Has REGINALD closed the lagging-feed case? | any boot | `AGENTS/REGINALD/scripts/thresholds.py`; cases in `runs/2026-12-18_REG_T01_READ/` |
| 8 | KURA beyond these five: OZK, AEOLUS, ORACLE, LABOR were named to Will, NOT approved. VULCAN, MIDAS, WATT, MARCO, CORAL would need a different setup. Then the `market-agent.md` § 6c question, which work belongs on a sub-agent | when three desks have ruled | row 1 evidence, to Will |
| 9 | L5 reads, each on the owner's next closeout: OTTO (only thesis fixes C2, C3, C8), FERT (2027-01-13), AEOLUS, MIDAS (Conf H) | when each lands | map cells |
| 10 | WALTER charter draft v2, for design intent | when WALTER marks it READY | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 11 | Harness audit detection date; Falsification Sweep 8 and PROME sweep 7; shared-guard-standard floor check | 2027-01-02; 2027-01-11; 2027-01-26 | `sweeps/REGISTRY.tsv`; `STATE_VOCABULARY.md` is split by class past 48,000 B |
| 12 | Own check repairs, each in its own session, falsified before ship: `scripts/docket_view.py` reads score notation such as 16/25 as a bad date; `falsification_scan.py` defects (a) to (d) | no date | STATUS row 5; sweep 7 record |

## Waiting on someone else

- **Will:** WILL_QUEUE 979 (KREW and QUBE; no deadline; PROME and DAEDALUS recommend A).
- **Desks:** KURA verdicts (row 1). Cells owed on the prediction form: CRUISE 1 date, SHADE 4 dates, WATT 1 probability, VULCAN 7 probabilities. DAEDALUS never supplies one.
- **PROME:** the prediction-form line in `FORGE/PREDICTION_DISCIPLINE.md` (D:L1865); DAEDALUS's 12/23 lines into desk briefs (D:L1863); sweep 6 S3, S7, T1 to T5 (D:L1800); a blind counterpart pass over the 12/09 self-review; whether to promote the cold memory row `feedback_number_every_decision_by_will_queue_row`.
- **SAM:** a date for its repair session. **REGINALD:** the lagging-feed case; also confirms or withdraws its read-cap exclusion (D:L1467, PROME's).
- **Will, not ruled, not on his queue:** the traced-finding form for a wiring read; a one-off test of KREW against a generalist reader. Raise through PROME only if he returns to them.

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from the clock in the command that writes the file (PAT-188; recurred 12/09 and 12/10, and found again by sweep 7 on 12/21 at ef9a2f124f). Fix-form adopted 12/21: when a Python script writes the file, it calls `datetime.now()` at write time.
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected: BROCK, CREED, REGINALD are past their clocks (bannered 12/16), plus retired YEYOU; the 34 bodies of 12/02 join about 2027-01-31. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk form is in no blueprint: write one before a third such desk is built.
10. `registry/basis-hashes.json` was refreshed 2026-12-13; PROME transcribed the attestation 12/18 and `reads_check.py --agent DAEDALUS` reads it attested. It goes stale at the next commit to the charter or any basis file, root `CLAUDE.md` included.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
13. On the laptop, WSL is capped at 6 GB (`PROME/MACHINE_LOCAL.md`): about one helper at a time against the 2,500 MB floor (3,719 MB available before the 12/10 evening reader launch).
14. A session can end with no closeout (12/11 did). At boot, compare the STATUS header's last stamp with `git log -- AGENTS/DAEDALUS/`: when commits are later than the header, this page and the BOTTOM LINE are a session behind and the STATUS rows are the record.
15. A packet's priority is written `P1`, `P2` or `P3`; a colored circle is severity only (STATE_VOCABULARY Class 9; 13 of 102 own packets since 12/01 used a circle, floor check 12/12). `git log --since=<bare date>` cuts at the current clock time: write `--since='<date> 00:00'`.
16. A fault found while its threshold is far away gets a re-read distance in the same line (PAT-199).
17. Will's approval is needed for a new prediction row ONLY when it changes a gate, level, operator or consequence; an ordinary row needs none (WQ-601 unit 4). A profile said the opposite for two weeks.
18. `git grep -o -E` with long `.{N}` runs over several desk trees takes minutes; slice in Python.
19. `EVOLUTION.md` was rotated 12/24 to about 22,500 B; its trigger is 24,412 B. A blueprint edit and its EVOLUTION entry go in ONE commit; `complete_check.py` looks at today only, so a session that crosses midnight runs it with `--since <start date>` (three 12/23 edits were missed this way).
20. `BLUEPRINTS/SPEC_LETTER_STANDARD.md:75` carries the same kind of provisional-until-first-use label. WILL_QUEUE 931 did not cover it. Check whether its first use has happened before raising it.
21. Another desk's `safe-push.sh` carries your local commits up with its own (one shared branch). Before writing "not pushed", fetch and run `git merge-base --is-ancestor <sha> origin/master` (12/21: all four day commits were on origin before my closeout).
22. How Will wants tools rolled out (12/23): install fully and learn by use, no trial first (memory `feedback_install_fully_trials_happen_in_use`). It does not waive his approval for touching other desks.
23. Per-desk forecast accuracy is ruled out for now (WQ-973 A, 12/23). DAEDALUS proposed it again the same evening and withdrew it: check today's rulings before writing an option.
24. After changing something at several desks, list which file each desk READS AT BOOT that names it, and look at the printed line at each desk. SHADE and VIOLET were missed on 12/23 (PAT-139), and the KURA line asked for finished work (PAT-200).
25. Before moving a prediction ledger, search for readers outside the desk (`PROME/tools/levels_page.py` was found only after the first write), and check what a date column MEANS: HENRY's `Resolution_Date` holds the deadline on open rows. A desk's tests can rewrite its generated files (VULCAN's `S2_FACTS.tsv`): check `git status` after running them.
26. On the laptop, a session started in this directory has its own empty auto-memory folder, not linked to `memory/auto/` (seen 12/24; only the folder for the repository root is linked). Fleet memories do not load here by themselves: search `memory/auto/` by name.

---

## THIRD BLOCK archived the same day

The 12/24 11:30 ET block, verbatim, replaced at the third 12/24 closeout (2026-12-24 14:08 ET). crc32 ed89ff25 of the text below the rule, UTF-8. Everything above this heading is the 12/21 block and the 12/24 08:06 ET block, unchanged.

---

# DAEDALUS handoff — one current block (rewritten 2026-12-24 11:30 ET, script clock, at the second 12/24 closeout of Will's own laptop window; prior block verbatim in `archive/HANDOFF_ARCHIVE_2026-12-24.md`, second block)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions.

## Start here (ranked by who is hurt if it slips)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 0 | **Will's thinking-partner agent:** if he opens it, read the draft and the notes first, then take his mark-up. Not approved, nothing built. Personal and off-fleet: content stays in his private folder, never in this directory | his next window | LAPTOP ONLY: `WILL/private/thinking-partner/` (`DESCRIPTION_DRAFT.md`, `SESSION_NOTES_2026-12-16.md`). On the desktop the files are absent: ask him to paste the page from his chat |
| 1 | Weekly scorecard, week ending 12/25 | Fri 12/25 after the last commit (a market holiday; D:L1761: if no session runs, the next boot) | `scripts/scorecard.py --week-ending 2026-12-25` in a detached shared clone. The script is v1.5 since 12/24 (a `before` bound is no date; 2027 dates read). `scorecards/LEDGERS.tsv` was changed 12/23 for WATT and VULCAN. Repair still owed (D:L290): register the VIOLET ledger and the VULCAN and WATT archives, print the scored denominator beside column 3 |
| 2 | Production Review queues (four, 21 days) | Sat 12/26 | STATUS, row "Production Review queues"; last run `runs/2026-12-05_HOUSEKEEPING.md` |
| 3 | Production Review 13 | Wed 12/30 | First what the 15 desk packets of 12/16 and the 14 of 12/21 changed. Re-adjudicate KREW and QUBE leg by leg with allowed verdicts (sweep 7 self-leg). **The instrument-desk fix is HELD for this review and kept small (Will 12/24 11:28 ET): update `BLUEPRINTS/market-agent.md` § 6d and the L3 cell in `OPERATIONS.md`. No standalone blueprint unless a third instrument desk is asked for.** The blueprint edit and its EVOLUTION entry go in one commit (caution 19). An unsent condition is not held against a desk. BROCK, CREED, REGINALD profiles carry STALE banners |
| 4 | **Did the desks use KURA without being told?** Will's test, still NOT TESTED: all four desks that ruled were briefed on KURA. First verdicts read 12/24 (`runs/2026-12-24_KURA_FIRST_VERDICTS/`; re-run `applied_check.py` there). HAWK ran a session 12/24 09:46 ET that PROME did not brief on KURA as far as the record shows (no ORCH_LOG row found): it listed its 21 asks as owed and ruled none. Read HAWK's next closeout first | any boot; again when a desk finishes its list | Open at 12/24 11:30 ET: BOND 12, FALCON 16, OSPREY 16, BROCK 14 and 1 deferred to 2027-01-11 (RQ-0001, Will's through PROME), HAWK 21. Dated and still open: HAWK HQ-0005 (12/30), FALCON FQ-0019(a) (before 12/31), OSPREY OQ-0009 (before 2027-01-10). Every other dated ask of the first list is APPLIED. At the brief's re-check: KURA should not write a date inside an inline tag (FALCON re-dated five) |
| 5 | **Prediction form, KREW and QUBE** | CLEARED (WQ-979 A, 12/24 08:14 ET; the levels page accepts `Date_Made`). Move after KRW-02, KRW-03 and QUB-03 (due 12/31) are GRADED; desk idle; never 16:30 to 20:00 ET on a build day without telling PROME | `scripts/prediction_move.py` (dry run first); their scripts, tests and charter lines in the same commit. Keep a bare `OPEN`, no price bar outside the Prediction cell, no unclosed double quote (`design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Rollout, batch 1b) |
| 6 | **Prediction form, batch 4: every other live desk** | after each desk's 12/31 calls are GRADED, never before; the desk must be idle | Same file § Rollout: which desks need mapping by hand (HENRY, MARCO TOURISM, CREED), and the table of nine desk scripts that name old closing words, each with a disposition (CARL, SAM, BOND, BROCK, OTTO, ZHAO, CREED, RED change WITH the desk's move, in the same commit; VULCAN fixed its own). CREED and RED are not named in the canon bullet and stay so (Will 12/24: no change). MARCO's BORDER, HOUSING, MIGRATION and WORKFORCE ledgers are frozen: leave them. HAWK and ZHAO are proven on moved copies (`runs/2026-12-24_SCORECARD_V1_5_REPAIR/closure_test.py`, rc 0). Still to build: the list that maps old closing words to the six |
| 7 | Sweep replies. Falsification 7: OZK and FLG unanswered. Gate wording: LIQUID (before its 12/28 cell), FERT (before 12/31), REGINALD (before late January). Staleness 9: LABOR. WALTER's WQ-970 fix. Read each reply at the owner's files, not at its packet | as they land | STATUS row 1a. OTTO, FALCON and OSPREY are CLEARED (12/24) |
| 8 | Has KRE settled under $60 ($61.01 on 12/23)? If so, read how REGINALD graded it. Has REGINALD closed the lagging-feed case? | any boot | `AGENTS/REGINALD/scripts/thresholds.py`; cases in `runs/2026-12-18_REG_T01_READ/` |
| 9 | KURA beyond these five: OZK, AEOLUS, ORACLE, LABOR were named to Will, NOT approved. VULCAN, MIDAS, WATT, MARCO, CORAL would need a different setup. Then the `market-agent.md` § 6c question, which work belongs on a sub-agent | when three desks have FINISHED their lists | row 4 evidence, to Will through PROME |
| 10 | L5 reads, each on the owner's next closeout: OTTO (only thesis fixes C2, C3, C8), FERT (2027-01-13), AEOLUS, MIDAS (Conf H) | when each lands | map cells |
| 11 | WALTER charter draft v2, for design intent | when WALTER marks it READY | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 12 | Harness audit detection date; KREW and QUBE proof tests; Falsification Sweep 8 and PROME sweep 7; shared-guard-standard floor check | 2027-01-02; 2027-01-04; 2027-01-11; 2027-01-26 | `sweeps/REGISTRY.tsv`; `STATE_VOCABULARY.md` is split by class past 48,000 B |
| 13 | Own check repairs, each in its own session, falsified before ship: `scripts/docket_view.py` reads score notation such as 16/25 as a bad date; `falsification_scan.py` defects (a) to (d) | no date | STATUS row 5; sweep 7 record |

## Waiting on someone else

- **Will:** nothing of DAEDALUS's is on his queue. BROCK's RQ-0001 wording is his, through PROME (deferred to 2027-01-11).
- **Desks:** 79 KURA asks open (row 4). VULCAN-08, -10 and -192 stay without a probability for good (Will 12/24): `scripts/prediction_ledger.py VULCAN` prints them as form defects and that is expected. CRUISE, SHADE, WATT and VIOLET print 0 form defects (12/24 11:30 ET).
- **PROME:** DAEDALUS's 12/23 lines into desk briefs (D:L1863, 12/28); sweep 6 S3, S7, T1 to T5 (D:L1800, 12/29); the dated-search cluster (D:L1825, 12/29); what remains of FALCON's and OSPREY's gate-wording replies; a blind counterpart pass over the 12/09 self-review; whether to promote the cold memory row `feedback_number_every_decision_by_will_queue_row`.
- **SAM:** a date for its repair session. **REGINALD:** the lagging-feed case; also confirms or withdraws its read-cap exclusion (D:L1467, PROME's).
- **Will, not ruled, not on his queue:** the traced-finding form for a wiring read; a one-off test of KREW against a generalist reader. Raise through PROME only if he returns to them.

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from the clock in the command that writes the file (PAT-188; recurred 12/09, 12/10, 12/21, and again 12/24 when a design-file line was stamped 18 minutes ahead and corrected). When a Python script writes the file, it calls `datetime.now()` at write time.
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected: BROCK, CREED, REGINALD are past their clocks (bannered 12/16), plus retired YEYOU; the 34 bodies of 12/02 join about 2027-01-31. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk standard is `market-agent.md` § 6d plus the L3 cell; its fix is scoped by Will (row 3). Do not propose a standalone blueprint again unless a third such desk is asked for.
10. `registry/basis-hashes.json` was refreshed 2026-12-13; PROME transcribed the attestation 12/18. It goes stale at the next commit to the charter or any basis file, root `CLAUDE.md` included.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
13. On the laptop, WSL is capped at 6 GB (`PROME/MACHINE_LOCAL.md`): about one helper at a time against the 2,500 MB floor. At 12/24 11:30 ET only 1,248 MB was available with other desks live: no helper could have been launched then.
14. A session can end with no closeout (12/11 did). At boot, compare the STATUS header's last stamp with `git log -- AGENTS/DAEDALUS/`: when commits are later than the header, this page and the BOTTOM LINE are a session behind and the STATUS rows are the record.
15. A packet's priority is written `P1`, `P2` or `P3`; a colored circle is severity only (STATE_VOCABULARY Class 9). `git log --since=<bare date>` cuts at the current clock time: write `--since='<date> 00:00'`.
16. A fault found while its threshold is far away gets a re-read distance in the same line (PAT-199).
17. Will's approval is needed for a new prediction row ONLY when it changes a gate, level, operator or consequence; an ordinary row needs none (WQ-601 unit 4).
18. `git grep -o -E` with long `.{N}` runs over several desk trees takes minutes; slice in Python.
19. **`EVOLUTION.md` is 23,489 B against a 24,412 B trigger (923 B of room): rotate it BEFORE the next entry, and Review 13's blueprint edit needs one.** A blueprint edit and its EVOLUTION entry go in ONE commit; `complete_check.py` looks at today only, so a session that crosses midnight runs it with `--since <start date>`.
20. `BLUEPRINTS/SPEC_LETTER_STANDARD.md:75` carries a provisional-until-first-use label. WILL_QUEUE 931 did not cover it. Check whether its first use has happened before raising it.
21. Another desk's `safe-push.sh` carries your local commits up with its own (one shared branch). Before writing "not pushed", fetch and run `git merge-base --is-ancestor <sha> origin/master` (seen 12/21 and again 12/24).
22. How Will wants tools rolled out (12/23): install fully and learn by use, no trial first (memory `feedback_install_fully_trials_happen_in_use`). It does not waive his approval for touching other desks.
23. Per-desk forecast accuracy is ruled out for now (WQ-973 A, 12/23). Check today's rulings before writing an option.
24. After changing something at several desks, list which file each desk READS AT BOOT that names it, and look at the printed line at each desk (PAT-139, PAT-200).
25. Before moving a prediction ledger, search for readers outside the desk AND among your own scripts (PAT-201: the mover's `before <date>` bound was read as a day by DAEDALUS's own scorecard and dark-window check), and check what a date column MEANS: HENRY's `Resolution_Date` holds the deadline on open rows. A desk's tests can rewrite its generated files (VULCAN's `S2_FACTS.tsv`): check `git status` after running them.
26. On the laptop, a session started in this directory has its own empty auto-memory folder, not linked to `memory/auto/` (seen 12/24 twice; PROME told). Fleet memories do not load here by themselves: search `memory/auto/` by name, and write any fleet memory into `memory/auto/`.
27. Only a cell that BEGINS `before` is a bound to the scorecard, the dark-window check and PROME's forecast report. `by <date>`, `on or before <date>` and `(before <date>)` still read as a day, and `before the open 2026-12-22` would lose its day. No ledger holds one of these today; the mover writes only the exact form. If a desk writes one by hand, that is the defect to fix, at the cell.
28. `Date_Resolved` is the day the deciding outcome became knowable (Will 12/24 09:19 ET), never the day the grade was typed; a day not on record is never guessed. Six readings: the design file § The form. No 13th column.
29. A read-only check that compares proposed text with a table must take the text from the report's own blocks and tie it to the ask's target rows; a whole-file substring search passes short strings everywhere (three false NOT-APPLIED at BROCK on 12/24 before the fix).

---

## FOURTH BLOCK archived the same day

The whole of `HANDOFF.md` as it stood before the fourth 12/24 closeout (2026-12-24 14:56 ET), verbatim. crc32 c88002a3 of the text below the rule, UTF-8.

---

# DAEDALUS handoff — one current block (rewritten 2026-12-24 14:08 ET, script clock, at the third 12/24 closeout of Will's own laptop window; prior block verbatim in `archive/HANDOFF_ARCHIVE_2026-12-24.md`, third block)

This page holds ONE block. At each closeout it is rewritten whole and the prior text goes verbatim to `archive/HANDOFF_ARCHIVE_<date>.md`. Dated work and its state live in `STATUS.md`; this page carries what STATUS does not: the order to start in, and standing cautions.

## Start here (ranked by who is hurt if it slips)

| Order | Work | Trigger or date | Where |
|---|---|---|---|
| 0 | **Will's thinking-partner agent:** if he opens it, read the draft and the notes first, then take his mark-up. Not approved, nothing built. Personal and off-fleet: content stays in his private folder, never in this directory | his next window | LAPTOP ONLY: `WILL/private/thinking-partner/` (`DESCRIPTION_DRAFT.md`, `SESSION_NOTES_2026-12-16.md`). On the desktop the files are absent: ask him to paste the page from his chat |
| 1 | Weekly scorecard, week ending 12/25 | Fri 12/25 after the last commit (a market holiday; D:L1761: if no session runs, the next boot) | `scripts/scorecard.py --week-ending 2026-12-25` in a detached shared clone. The script is v1.5 since 12/24 (a `before` bound is no date; 2027 dates read). `scorecards/LEDGERS.tsv` was changed 12/23 for WATT and VULCAN. Repair still owed (D:L290): register the VIOLET ledger and the VULCAN and WATT archives, print the scored denominator beside column 3 |
| 2 | Production Review queues (four, 21 days) | Sat 12/26 | STATUS, row "Production Review queues"; last run `runs/2026-12-05_HOUSEKEEPING.md` |
| 3 | Production Review 13 | Wed 12/30 | First what the 15 desk packets of 12/16 and the 14 of 12/21 changed. Re-adjudicate KREW and QUBE leg by leg with allowed verdicts (sweep 7 self-leg). **The instrument-desk fix is HELD for this review and kept small (Will 12/24 11:28 ET): update `BLUEPRINTS/market-agent.md` § 6d and the L3 cell in `OPERATIONS.md`. No standalone blueprint unless a third instrument desk is asked for.** **Substantive ladder wording goes to Will before adoption (Will 12/24 14:04 ET).** The blueprint edit and its EVOLUTION entry go in one commit (caution 19). An unsent condition is not held against a desk. BROCK, CREED, REGINALD profiles carry STALE banners |
| 4 | **KURA: watch its use and read the outcome notes; no extra audit.** HAWK finished its list 12/24 with no KURA-specific prompt (Will's word): the first observed case of uptake, one case, not fleet adoption. At each desk's next already-due incremental run, read the outcome cell in its `workbook/KURA_MEMORY.md`: did the catches justify the checking? Fewer findings after the first backlog is normal. Report on Will's four claims, kept apart (KURA found it · the desk applied it · the result is correct · it reached the decision): `runs/2026-12-24_KURA_FIRST_VERDICTS/RESULT.md` § Addendum, his direction whole beside it. No reader, sample, dashboard or new launch: both reader proposals are withdrawn (Will 12/24 14:04 ET) and are not pending | any boot; when a desk finishes its list or runs again | Open at 12/24 14:08 ET: BOND 12, FALCON 16, OSPREY 16, BROCK 14 and 1 deferred to 2027-01-11 (RQ-0001, Will's through PROME), HAWK 0. Dated and open: FALCON FQ-0019(a) (before 12/31), OSPREY OQ-0009 (before 2027-01-10). ⚠️ OSP-14's re-mark cites Energy Aspects, the row names EA Analytics: OSPREY's by 12/28 (D:L1868); keep that caveat beside the example until the owner settles it. HAWK's source question is WILL_QUEUE 981 (PROME and Will). `applied_check.py` cannot read HAWK's table-form report. Held for the brief's re-check (three desks finished; one has): no date inside an inline tag; an EXPIRE successor answers the same question, and a row with no replacement stays a stated gap, never an invented successor |
| 5 | **Prediction form, KREW and QUBE** | CLEARED (WQ-979 A, 12/24 08:14 ET; the levels page accepts `Date_Made`). Move after KRW-02, KRW-03 and QUB-03 (due 12/31) are GRADED; desk idle; never 16:30 to 20:00 ET on a build day without telling PROME | `scripts/prediction_move.py` (dry run first); their scripts, tests and charter lines in the same commit. Keep a bare `OPEN`, no price bar outside the Prediction cell, no unclosed double quote (`design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Rollout, batch 1b) |
| 6 | **Prediction form, batch 4: every other live desk** | after each desk's 12/31 calls are GRADED, never before; the desk must be idle | Same file § Rollout: which desks need mapping by hand (HENRY, MARCO TOURISM, CREED), and the table of nine desk scripts that name old closing words, each with a disposition (CARL, SAM, BOND, BROCK, OTTO, ZHAO, CREED, RED change WITH the desk's move, in the same commit; VULCAN fixed its own). CREED and RED are not named in the canon bullet and stay so (Will 12/24: no change). MARCO's BORDER, HOUSING, MIGRATION and WORKFORCE ledgers are frozen: leave them. HAWK and ZHAO are proven on moved copies (`runs/2026-12-24_SCORECARD_V1_5_REPAIR/closure_test.py`, rc 0). Still to build: the list that maps old closing words to the six |
| 7 | Sweep replies. Falsification 7: OZK and FLG unanswered. Gate wording: LIQUID (before its 12/28 cell), FERT (before 12/31), REGINALD (before late January). Staleness 9: LABOR. WALTER's WQ-970 fix. Read each reply at the owner's files, not at its packet | as they land | STATUS row 1a. OTTO, FALCON and OSPREY are CLEARED (12/24) |
| 8 | Has KRE settled under $60 ($61.01 on 12/23)? If so, read how REGINALD graded it. Has REGINALD closed the lagging-feed case? | any boot | `AGENTS/REGINALD/scripts/thresholds.py`; cases in `runs/2026-12-18_REG_T01_READ/` |
| 9 | KURA beyond these five: OZK, AEOLUS, ORACLE, LABOR were named to Will, NOT approved. VULCAN, MIDAS, WATT, MARCO, CORAL would need a different setup. Then the `market-agent.md` § 6c question, which work belongs on a sub-agent | when three desks have FINISHED their lists (one has: HAWK). That is the point to reconsider and bring Will a proposal, never approval by itself (Will 12/24) | row 4 evidence, to Will through PROME |
| 10 | L5 reads, each on the owner's next closeout: OTTO (only thesis fixes C2, C3, C8), FERT (2027-01-13), AEOLUS, MIDAS (Conf H) | when each lands | map cells |
| 11 | WALTER charter draft v2, for design intent | when WALTER marks it READY | `upgrades/2026-12-10_WALTER_WQ849_D_E_DIFF_READ.md` |
| 12 | Harness audit detection date; KREW and QUBE proof tests; Falsification Sweep 8 and PROME sweep 7; shared-guard-standard floor check | 2027-01-02; 2027-01-04; 2027-01-11; 2027-01-26 | `sweeps/REGISTRY.tsv`; `STATE_VOCABULARY.md` is split by class past 48,000 B |
| 13 | Own check repairs, each in its own session, falsified before ship: `scripts/docket_view.py` reads score notation such as 16/25 as a bad date; `falsification_scan.py` defects (a) to (d) | no date | STATUS row 5; sweep 7 record |

## Waiting on someone else

- **Will:** nothing of DAEDALUS's is on his queue. BROCK's RQ-0001 wording is his, through PROME (deferred to 2027-01-11). HAWK's source-access question (WILL_QUEUE 981) is his and PROME's, not DAEDALUS's.
- **Desks:** 58 KURA asks open at four desks (row 4). OSPREY: whether EA Analytics and Energy Aspects are one compiler, by 12/28 (D:L1868). VULCAN-08, -10 and -192 stay without a probability for good (Will 12/24): `scripts/prediction_ledger.py VULCAN` prints them as form defects and that is expected. CRUISE, SHADE, WATT and VIOLET print 0 form defects (12/24 11:30 ET).
- **PROME:** DAEDALUS's 12/23 lines into desk briefs (D:L1863, 12/28); sweep 6 S3, S7, T1 to T5 (D:L1800, 12/29); the dated-search cluster (D:L1825, 12/29); what remains of FALCON's and OSPREY's gate-wording replies; a blind counterpart pass over the 12/09 self-review; whether to promote the cold memory row `feedback_number_every_decision_by_will_queue_row`.
- **SAM:** a date for its repair session. **REGINALD:** the lagging-feed case; also confirms or withdraws its read-cap exclusion (D:L1467, PROME's).
- **Will, not ruled, not on his queue:** the traced-finding form for a wiring read; a one-off test of KREW against a generalist reader. Raise through PROME only if he returns to them.

## Standing cautions (none of these is in STATUS)

1. Take every time stamp from the clock in the command that writes the file (PAT-188; recurred 12/09, 12/10, 12/21, and again 12/24 when a design-file line was stamped 18 minutes ahead and corrected). When a Python script writes the file, it calls `datetime.now()` at write time.
2. Run `hostname` before writing a machine label (`WilliePOwen` is the laptop).
3. Before any re-cut of map rows is committed, run `runs/2026-12-02_PR11/open_list_compare.py <commit>`.
4. Do not run the repository-wide test suite while any desk is live (`test_hans.py` writes HANS's live files). The two DAEDALUS-local suites are safe.
5. Helpers: at most three, `free -m` available at or above 2,500 MB before each launch, stop each on delivery, list sessions at closeout.
6. An ask for Will goes to `PROME/inbox/` for a WILL_QUEUE row before any report lists it; check first whose decision it is (Will 12/10).
7. `profile_clock_check.py` rc 1 is expected: BROCK, CREED, REGINALD are past their clocks (bannered 12/16), plus retired YEYOU; the 34 bodies of 12/02 join about 2027-01-31. At a review, banner each NEW alert in the blockquote form; never refresh there.
8. Count trigger days before proposing a remedy that moves a read or a check (PAT-196).
9. KREW build: the BOND, LIQUID and VIOLET seams are unverified (`builds/KREW_BUILD_2026-12-02.md:79`). The instrument-desk standard is `market-agent.md` § 6d plus the L3 cell; its fix is scoped by Will (row 3). Do not propose a standalone blueprint again unless a third such desk is asked for.
10. `registry/basis-hashes.json` was refreshed 2026-12-13; PROME transcribed the attestation 12/18. It goes stale at the next commit to the charter or any basis file, root `CLAUDE.md` included.
11. Closeout: the post-push verify writes no tree file since 12/09 (a28e945253). After it, `git status -- AGENTS/DAEDALUS/` from the repository root must print nothing.
12. A shell pipe or a command substitution inside the same `echo` hides the exit code being reported; capture `rc=$?` on its own line first (misread twice on 12/10).
13. On the laptop, WSL is capped at 6 GB (`PROME/MACHINE_LOCAL.md`): about one helper at a time against the 2,500 MB floor. At 12/24 11:30 ET only 1,248 MB was available with other desks live: no helper could have been launched then.
14. A session can end with no closeout (12/11 did). At boot, compare the STATUS header's last stamp with `git log -- AGENTS/DAEDALUS/`: when commits are later than the header, this page and the BOTTOM LINE are a session behind and the STATUS rows are the record.
15. A packet's priority is written `P1`, `P2` or `P3`; a colored circle is severity only (STATE_VOCABULARY Class 9). `git log --since=<bare date>` cuts at the current clock time: write `--since='<date> 00:00'`.
16. A fault found while its threshold is far away gets a re-read distance in the same line (PAT-199).
17. Will's approval is needed for a new prediction row ONLY when it changes a gate, level, operator or consequence; an ordinary row needs none (WQ-601 unit 4).
18. `git grep -o -E` with long `.{N}` runs over several desk trees takes minutes; slice in Python.
19. **`EVOLUTION.md` is 23,489 B against a 24,412 B trigger (923 B of room): rotate it BEFORE the next entry, and Review 13's blueprint edit needs one.** A blueprint edit and its EVOLUTION entry go in ONE commit; `complete_check.py` looks at today only, so a session that crosses midnight runs it with `--since <start date>`.
20. `BLUEPRINTS/SPEC_LETTER_STANDARD.md:75` carries a provisional-until-first-use label. WILL_QUEUE 931 did not cover it. Check whether its first use has happened before raising it.
21. Another desk's `safe-push.sh` carries your local commits up with its own (one shared branch). Before writing "not pushed", fetch and run `git merge-base --is-ancestor <sha> origin/master` (seen 12/21 and again 12/24).
22. How Will wants tools rolled out (12/23): install fully and learn by use, no trial first (memory `feedback_install_fully_trials_happen_in_use`). It does not waive his approval for touching other desks.
23. Per-desk forecast accuracy is ruled out for now (WQ-973 A, 12/23). Check today's rulings before writing an option.
24. After changing something at several desks, list which file each desk READS AT BOOT that names it, and look at the printed line at each desk (PAT-139, PAT-200).
25. Before moving a prediction ledger, search for readers outside the desk AND among your own scripts (PAT-201: the mover's `before <date>` bound was read as a day by DAEDALUS's own scorecard and dark-window check), and check what a date column MEANS: HENRY's `Resolution_Date` holds the deadline on open rows. A desk's tests can rewrite its generated files (VULCAN's `S2_FACTS.tsv`): check `git status` after running them.
26. On the laptop, a session started in this directory has its own empty auto-memory folder, not linked to `memory/auto/` (seen 12/24 twice; PROME told). Fleet memories do not load here by themselves: search `memory/auto/` by name, and write any fleet memory into `memory/auto/`.
27. Only a cell that BEGINS `before` is a bound to the scorecard, the dark-window check and PROME's forecast report. `by <date>`, `on or before <date>` and `(before <date>)` still read as a day, and `before the open 2026-12-22` would lose its day. No ledger holds one of these today; the mover writes only the exact form. If a desk writes one by hand, that is the defect to fix, at the cell.
28. `Date_Resolved` is the day the deciding outcome became knowable (Will 12/24 09:19 ET), never the day the grade was typed; a day not on record is never guessed. Six readings: the design file § The form. No 13th column.
29. A read-only check that compares proposed text with a table must take the text from the report's own blocks and tie it to the ask's target rows; a whole-file substring search passes short strings everywhere (three false NOT-APPLIED at BROCK on 12/24 before the fix).
30. Reporting on a helper or a tool: four claims, each with its own evidence and its own checker named (it found the thing · the desk applied a change · the result is correct · the change reached the decision). An applied count shows agreement, not accuracy. An owner's count of edits that matched their OLD text is a targeting check. Write "no wrong value reported", never "no errors", when softer faults were found. A confirm-read compares the instrument the new text cites with the instrument the row names (PAT-202; the OSP-14 miss of 12/24). A helper's assigned scope is not a weakness.
