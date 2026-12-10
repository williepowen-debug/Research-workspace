# SAM process analysis — 2026-12-10

**Written:** 2026-12-10 11:38 ET (`date`), DAEDALUS, DESKTOP-BC6EF81. **Asked by:** Will, 11:29 ET ("Can you analyze SAM processes"), after he pasted SAM's 12/10 report. **Kind:** analysis only. No SAM file edited, no upgrade card opened, no score changed. SAM's profile (`profiles/SAM.md`, vintage 2026-12-02) was not relied on.

**Method:** two independent read-only readers on Opus, one pass each (boot/session/closeout; the three sub-agents), reports filed verbatim at `runs/2026-12-10_SAM_PROCESS/SESSION_PROCESS.md` (cksum 3789439570) and `SUBAGENT_PROCESS.md` (cksum 3402979541); DAEDALUS's own measurements of the 35 boot-run files, the prediction ledger and commit history; 19 reader claims re-checked at SAM's files by DAEDALUS (table at the end). Window: 2026-11-10 to 2026-12-10, 16 sessions; boot runs 2026-09-10 to 2026-12-10.

## Bottom line

SAM's core routine works: every session writes its state back, the calendar and its machine feed move together, the inbox is near zero, and its fail-closed data checks refuse bad inputs. The process problems sit around that core, in four places: an alarm that is always on, sub-agents that only run when Will asks and keep getting heavier, a charter that no longer describes what sessions do, and checks that run without leaving a record. None changes a market figure SAM gave on 12/10.

## Findings, ranked by who is hurt

| # | Finding | Measured (basis, date) | Who is hurt | Smallest fix | Owner |
|---|---|---|---|---|---|
| 1 | The boot's result is a failure code almost every time | 33 of 35 recorded runs rc 1 (9/10 to 12/10). 32 are `boj_ois.py` exiting 2 because the Tokyo Tanshi chart changed and needs a by-eye review; it passed 3 times (9/10, 11/6, 11/30) | SAM and whoever launches it: a real script failure looks the same as the daily review. Real failures in the same runs: `oil_roll_check.py` 5 of 29, `rate_differential.py` 3 of 35, `cftc_jpy.py` 2 of 35 | `boot.py` reports an unreviewed chart as REVIEW DUE and keeps rc 1 for script failures | SAM |
| 2 | Nothing starts the sub-agents except Will | The last three batches (10/20, 11/30, 12/10) were each Will's ask. No sub-agent ran for 41 days (10/20 to 11/30). No script reads a last-run date. KURA is in no closeout step (charter lines 19, 90, 209 only) | SAM's knowledge base: KURA's 11/30 run found 8 top-graded rows still stating the intervention record from before November (reader INFERRED the gap as the cause) | One line in boot's existing output: days since each sub-agent's last run | SAM |
| 3 | Sub-agent state files grow; the roll rule has not been applied since 9/29 | Bytes read per spawn (spec + state, 12/10 vs the 8/20 table): KOYOMI 176,009 vs 136K; KURA 390,856 vs 334K; METSUKE 391,619 vs 390K. Report-only rollers show about 113K removable (KOYOMI 42K, KURA 26K, KURA proposals 44K, METSUKE 1K) | Cost of every sub-agent run (about 98K tokens of state for KURA and for METSUKE before any work) | Fix `kura_proposal_roll.py` (match on ID plus Date; a ruled decline releases its block), mark applied PENDING headings CLOSED, then apply the rolls | SAM |
| 4 | METSUKE watches two documents that are frozen | `TRADE.md` and `STRATEGY.md` are bannered historical since 2026-08-07, last changed 11/30. METSUKE's last run (11/30) found 0 flags in its categories and 1 optional wording item. Its state file is 366,647 B and cannot shrink under its own rules (126K hints section is protected) | Cost only; nothing downstream reads its product except SAM | NONE: **RULED C, no change, by Will 12/10 11:45 ET (WILL_QUEUE 887)**. METSUKE stays as it is. This row is a record of the measurement, not an open item | CLOSED |
| 5 | The charter no longer matches what sessions do | (a) `git pull --rebase` succeeded in 0 of 8 sessions 12/1 to 12/10 (refused on other desks' dirty files, or skipped on PROME's launch). (b) SAM recorded 0 pushes; notes say "PROME pushes"; the charter says push with `safe-push.sh`. (c) Peer packets are drained in ordinary sessions; the charter allows that only in a dedicated spawn. (d) The charter's KEY THRESHOLDS table says USD/JPY below 147 is "Forced carry unwind" and JGB 30Y above 4.0% is "Insurer-stress"; `thesis/THESIS.md` re-scoped both (147 "investigation level", 4.0% "contested zone") | A fresh SAM session reads the charter first and takes the old meaning of 147 and 4.0% as current | Replace the charter table with a pointer to the thesis table; write the real pull, push and inbox practice into the charter | SAM for (c), (d); PROME for (a), (b), which are PROME's launch terms |
| 6 | The final closeout check leaves no record | `closeout_check.py` prints and writes nothing; 1 evidenced run in 16 sessions (11/29). SAM told Will on 12/10 that it passed | Anyone verifying a closeout later | One line in the session note: date, PASS or FAIL, the failing legs | SAM |
| 7 | A restructure broke tooling and nobody ran the tests | The 11/30 rewrite removed three anchors `--orient` needs and changed wording two closeout tests check; found 12/10, 10 days later. SAM reports 7 of 133 tests failing (not run by DAEDALUS) | SAM's own tooling; no market figure | Before repairing `--orient`, SAM decides whether any session uses it: it is not a boot step and was broken 10 days unnoticed. Removing it removes the repair | SAM |
| 8 | Repeated small errors of the same kinds | Clock typed from narrative in at least 5 sessions (11/12, 11/18, 11/29, 11/30, 12/1); three claims corrected the same day on 12/10; a sub-agent edit matched a heading as a bare substring at least three times (KOYOMI Run 25 and KURA Run 19 on 11/30; KOYOMI calls its own "the documented trap, third time") | Readers of SAM's records | None new: the fleet already has the `date`-in-the-same-command rule and SAM's own lesson line | SAM |
| 9 | One board card sat unlogged | `inbox/WALTER/SIG-W-20261210-006.md` arrived 09:25 ET in the commit that carried -007; `board_log.tsv` has 0 rows for it at 11:36 ET | WALTER's routing record | SAM logs it at its next step | SAM |
| 10 | `docket/CALENDAR.md` is 172 B under the read cap | 32,378 B vs 32,550 B (12/10). SAM reads only its forward rows, so this is not a breach | None today | Prune resolved rows at the next KOYOMI run | SAM |

**Correction to finding 5 (a) and (b), 2026-12-10 11:42 ET:** PROME confirmed that the skipped pulls and absent pushes are its launch terms, not a SAM defect. Its common brief for a day when other desks share the checkout says "Do not pull and do not push; PROME pushes for everyone" (`PROME/reports/2026-12-10_thursday-due-rows/BRIEF.md:30`, read by DAEDALUS). SAM's charter lines 40 and 94 stand for a session Will launches from `AGENTS/SAM`. The open part is one optional sentence in SAM's charter saying a launch brief may suspend both; that edit is SAM's own. The METSUKE question was WILL_QUEUE row 887; **Will ruled C, no change, 12/10 11:45 ET**: "I dont think Metsuki is a problem.  Its a sub agent that is spawned occasionally" (verified at `PROME/WILL_QUEUE.md` § RECENTLY DONE row 887, PROME 6508494c48; written 2026-12-10 11:45 ET). DAEDALUS recommended A; the recommendation is closed and is not raised again without a new fact (a wrong output, or a cost Will has not seen). SAM logged the WALTER card (finding 9) at 11:41 ET (9d9f6d6781).

## What works (with the measure)

| Process | Evidence |
|---|---|
| Write-back | STATUS and MEMORY written in 11 of 11 completed sessions 11/29 to 12/10; research output in 10 of 11 |
| Calendar and machine feed in step | CALENDAR and CATALYSTS moved together in 12 of 12 sessions that touched either |
| Inbox | 0 peer packets outstanding; 459 board cards processed, 1 outstanding |
| Fail-closed instruments | `boj_ois.py` refuses an unreviewed chart and writes no quote; each session then did the review (28 review files) |
| Boot is recorded | 35 run files with per-script exit code, output and timing; median 35 s of script time per boot; 0 orphan or missing scripts |
| Predictions | 36 rows, 2 OPEN (SAM-33 to 12/31; SAM-43, the December Bank of Japan hike, registered 12/02); the tool derives the open set from the file |
| Sub-agents propose, SAM applies | 11/30 and 12/10 batches applied in the same session; declines recorded; no write outside a sub-agent's write-set in the receipts read |
| Sub-agents catch more than they break | Reader's sample, not exhaustive: about 14 dated catches of real defects vs about 9 errors a sub-agent, its tooling or the apply step introduced |
| Output reaches a consumer | 8 packets to TERRY 11/29 to 12/09; 119 SAM commits since 11/10 |

Where sessions went (16 sessions, classified by headline task, INFERRED): about 12 market reads and gradings, about 4 script repair or maintenance, all four in the last 16 days.

## Read against Will's direction of 11:51 ET (written 2026-12-10 11:53 ET)

Will, verbatim: "I think the ultatmite goal or future is having these agents like SAM having their mundane/repeatable actions tied to sub agents.  The idea is to keep the main analytical agent freed up to handle research, analysis, synthesis." Memory: `memory/auto/feedback_subagents_carry_repeatable_work_main_desk_analyses.md`. This section is DAEDALUS's reading of the 12/10 measurements under that goal. It proposes no build.

**Where SAM stands.** By lines written since 11/10, research and thesis are about 71% of SAM's output (10,952 of 15,438 lines; reader's `git log --numstat` count). By files touched, upkeep is about 79% (516 of 652 touches: status, notes and their archives 141; workbook 115; calendar 40; board log 33; inbox moves 187; against research 101 and thesis 35). Touches are not time; the two figures bracket the answer and neither measures attention.

| Repeatable work | Done now by | Measure (12/10) | Under the direction |
|---|---|---|---|
| Calendar upkeep | KOYOMI when it runs; SAM by hand between runs | KOYOMI ran 10/20, 11/30, 12/10; calendar files in 8 SAM commits 12/02 to 12/10 | KOYOMI, on a trigger that is not Will's ask |
| Knowledge-base filing and corrections | KURA when it runs; SAM by hand between runs | KURA ran the same three dates; `KB.tsv` in 8 SAM commits 12/02 to 12/10 | KURA, same |
| Trade-document check | METSUKE | Run 26 on 11/30 | As now (Will, WILL_QUEUE 887 C) |
| Daily Bank of Japan pricing chart review | SAM, every session | 28 review files; the cause of 32 of 33 failed boots | Candidate: a sub-agent prepares the review, SAM signs it |
| Grading the prior dollar-yen session against 160 | SAM, every session 12/1 to 12/10 | Session notes | Candidate |
| Bank of Japan operations audit for prediction SAM-33 | SAM | 11/18, 11/30, 12/8, 12/9 | Candidate |
| Logging WALTER's news cards | SAM at boot | 459 processed; 1 missed for 2 hours on 12/10 | Candidate |
| Status-page rotation under the size limit | SAM | 5 rotations in 10 days | Candidate |
| Session notes, archive moves, closeout checks | SAM | Every session | Candidate in part; the closeout check is already a script |

**What the 12/10 findings mean under this goal.**
1. Finding 2 becomes the main one. A sub-agent that starts only when Will asks leaves the repeatable work with SAM between runs. The trigger is part of the design.
2. Finding 3 is the enabler, for the sub-agents that would run more often. KURA reads 390,856 B before any work; that is acceptable occasionally and costly every session. (METSUKE is settled and not part of this point.)
3. The propose-then-apply rule already keeps judgment with SAM and is the part to copy: both recent batches were applied in the same session.
4. DAEDALUS's blueprint treats a desk's sub-agents only as a file layer to keep tidy (`BLUEPRINTS/market-agent.md` § 6c). It says nothing about which work belongs on a sub-agent. That is the gap in the standard under this goal.
5. DAEDALUS's own recommendation to stop METSUKE counted the sub-agent's cost and not the attention it frees. Will ruled the other way.

**Next step in DAEDALUS's lane:** at Production Review 12 (12/16), list each market desk's repeatable work and its carrier, with SAM as the worked case and SAM's own view asked first. Any new sub-agent duty, trigger or blueprint text comes to Will as a queue row through PROME.

## Limits

- Each reader made one pass and neither read the other's report. DAEDALUS re-checked 19 claims, not all of them.
- Not run by anyone here: SAM's tests, `closeout_check.py`, default `boot.py`, `catalyst_countdown.py`. The 7-of-133 figure is SAM's.
- Not read: PROME's launch messages for the 12/5 to 12/9 wakes, so whether they authorised the skipped pulls, the absent pushes and the packet drains is not established. Finding 5 (a) and (b) may be PROME's terms working as intended and the charter merely silent.
- Not read whole: METSUKE's 126K hints section, the three archive files, `STATUS_REFERENCE.md`, `MAINTENANCE.md`.
- No market fact in SAM's work was checked.
- A session reader item, "STATUS line 10 still waits on TERRY's reads", was already cleared by SAM when DAEDALUS looked at 11:36 ET.

## Reader claims re-checked at SAM's files by DAEDALUS (11:36 to 11:37 ET)

| Claim | Result |
|---|---|
| 33 of 35 boot runs rc 1; `boj_ois.py` fails 32 | CONFIRMED (own count from the run files) |
| `--tools` rc 0, 21 tools, 14 boot-wired | CONFIRMED |
| `--predictions` rc 0, 2 OPEN of 36 | CONFIRMED |
| `--orient` exits 1 on the missing thesis boundary | CONFIRMED |
| Charter lines 40, 74, 94 read as quoted | CONFIRMED |
| Charter threshold table vs `thesis/THESIS.md` lines 118, 120 | CONFIRMED |
| `closeout_check.py` has no file write | CONFIRMED (grep) |
| WALTER card -006 present, 0 rows in `board_log.tsv` | CONFIRMED |
| CALENDAR 32,378 B; STATUS_REFERENCE 26,725 B; MAINTENANCE 147,948 B | CONFIRMED |
| STATUS line 10 waits on TERRY's reads | NOT REPRODUCED (already cleared) |
| KURA.md roll-rule heading deleted in 42a083d8f4, absent today | CONFIRMED |
| METSUKE spec 24,972 B, state 366,647 B; TRADE 55,005 B, STRATEGY 74,473 B | CONFIRMED |
| TRADE.md bannered historical as of 2026-08-07; last commit 11/30 | CONFIRMED |
| Run dates: KOYOMI 26 on 12/10, 25 on 11/30, 24 on 10/20; KURA 20, 19, 18 same dates; METSUKE 26 on 11/30 | CONFIRMED |
| PENDING headings still read open (KURA_MEMORY 414, 426; METSUKE_MEMORY 472) | CONFIRMED |
| No script reads a sub-agent last-run date | CONFIRMED (grep) |
| KURA named in charter only at lines 19, 90, 209 | CONFIRMED |
| `kura_proposal_roll.py` default run rc 0, SAM tree unchanged | CONFIRMED |
| 41-day dark stretch 10/20 to 11/30 | CONFIRMED (run headings) |

## Routed

- SAM: `AGENTS/SAM/inbox/2026-12-10_from-DAEDALUS_process-analysis-ten-findings.md`.
- PROME: `PROME/inbox/2026-12-10_from-DAEDALUS_sam-process-analysis-metsuke-ask.md` (the METSUKE decision, ruled C 12/10; finding 5 (a), (b)).
