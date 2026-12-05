# DAEDALUS housekeeping pass — 2026-12-05

**Authority:** Will, DAEDALUS window, 2026-12-05 15:51 ET, "Lets work on these next" with the list pasted (four review queues, KREW and QUBE map updates, closeout, the smaller carried items). Written 2026-12-05 15:56 ET (`date`), session daedalus-0c, Claude Code, Fable 5.2, desktop.

## 1. Production Review queues (each 21 days, last 11/12, 2 days over)

| Queue | Result |
|---|---|
| check-registry | 1 file added under root `scripts/` since 11/12: `scripts/tests/test_orch_log_resolves_L1410.py`, a test of a registered tool; test files carry no row (0 of the 56 rows is one). Own additions: two test files. **0 rows owed.** `CHECKS.tsv`: 56 rows, every row 10 columns, 0 rows naming a missing file. Scope limit, same as 11/12: agent-local checks at other desks were not re-enumerated. |
| invocation-mapping | Mechanical cite-check of every row's named invoker (26 clean, 15 misses, 15 rows with no file-shaped invoker), then each miss re-read by hand. **6 stale cells corrected**, old cells in `CHECKS_HISTORY.tsv`: `consumer_check.py`, `claim_check.py`, `check_memory_length.sh` (their root session-end steps 1c, 1e, 1d are still mandatory, but the step text moved from root `CLAUDE.md` to `docs/GIT_WORKTREE_PROCEDURES.md` on 11/23 under WQ-744, and root no longer names the scripts); `claim_check.py` also re-pointed from `prome_gate.py:1557` to its call at lines 1579 to 1580; `brief_pin_check.py` (NEXUS charter line 51 to boot step 6, line 33); RED `status_mirrors.py` (lines 65, 74 to 66, 75); `walter_route_check.py` (`sweeps/WIRING_SWEEP.md` no longer names it; no live doc does). The other 9 misses were artifacts of the mechanical resolver (several files named `CLAUDE.md`) or cells that correctly say no invoker stands. |
| unwired-checks | **0 UNWIRED rows.** States: 22 WIRED-SINGLE-INVOKER, 11 WIRED, 11 MANUAL-BY-DESIGN, 5 WIRED-HARNESS, 3 SETUP-ONLY, 2 NOT-A-CHECK, 1 RETIRED, 1 WIRED-MANUAL. `dark_window_check.py` is MANUAL-BY-DESIGN with "owner to confirm intended cadence"; the owner is DAEDALUS and the cadence is still unconfirmed (carried, not new). |
| roster-health | `render_directory.py` rc 0: 48 agents (34 ACTIVE, 9 TIER-2, 2 DORMANT, 3 SPECIAL); HERMES and YEYOU dropped by design. Up 2 from 11/12 (KREW, QUBE). The renderer fails loud on a roster row it cannot place; no SELF-ROW or DIRECTORY-STALE line fired at this boot. |

Not run in this pass: the coverage doctor and canon-conformance check of playbook step 3b (they ran at Production Review 11 on 12/02), and question 3 of the register review (whether each row's Null_meaning still matches its script) beyond `read_cap_check.py`, whose row was updated at today's install.

Pattern in the invocation drift: line-number citations go stale on any edit above them, and a moved step text leaves the cell pointing at a file that no longer names the script. The six corrected cells now cite the step or section by name and give the line number only with its date.

## 2. KREW and QUBE map rows re-scored (both stay L2 / M)

| Desk | 12/02 | 12/05 | L3 gap now |
|---|---|---|---|
| KREW | OBSERVATIONS 13, RELATIONSHIPS 15, CHART_MARKS 7, PREDICTIONS 0; every row dated one day | 89, 49, 11, 3 OPEN (KRW-01 to -03, by 2026-12-31); rows dated on 3 days; `routine.py` (selftest PASS) and `fundcal.py`; THESIS.md v4; READS declared and attested, read-cap rc 0 | one registered call RESOLVED and graded; a dated falsification surface for the thesis |
| QUBE | 20, 10, 13, 1 OPEN | 78, 36, 14, 1 OPEN (QUB-01, 2027-01-15); rows dated on 3 days; `routine.py` (selftest PASS, 9 checks); the combination stack built 12/04; READS declared and attested, read-cap rc 0 | one registered call RESOLVED and graded (only QUB-01 exists, 2027-01-15); a dated falsification surface |

Accrual across sessions, the first half of the old L3 gap, is met at both desks. The level does not move because no registered call has resolved. Not read: KREW's THESIS method and Q-series tests, QUBE's stack rules, either desk's WALTER route. Before-images in `FLEET_MAP_HISTORY.tsv`. `open_list_compare.py HEAD`: KREW OPEN=3 and QUBE OPEN=1, every ID number present in its row. Directory regenerated.

## 3. Carried items

| Item | State |
|---|---|
| L5 confirm-reads | MIDAS (closeout c6552c9a60, 12/04) and BRENT (closeout cc1df4b0b6, 12/04) are eligible and are being read; result in § 4. OTTO, AEOLUS and HOMER have no owner closeout dated after 12/02 (`git log --since=2026-12-03 -- AGENTS/<desk>`), so their reads stay owed. |
| HOMER's Gate Basis Sweep 4 reply | Still out; HOMER has had no owner session since the packet. 10 of 11 owners have replied. |

## 4. Confirm-reads (added 16:0x ET)

MIDAS and BRENT both stay L4. MIDAS: one closeout step failed (the brief for other desks not rewritten). BRENT: one of five conditions closed; three neither fixed nor dated; the closeout's brief contradicts its own graded rows. Record: `upgrades/2026-12-05_L5_CONFIRM_READS.md`. Owner packets in both inboxes. Map rows re-cut (Next_upgrade and Last_scored), before-images in `FLEET_MAP_HISTORY.tsv`, directory regenerated.

