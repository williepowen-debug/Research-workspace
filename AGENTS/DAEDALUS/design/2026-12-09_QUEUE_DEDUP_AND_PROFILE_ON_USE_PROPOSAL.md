# PROPOSAL — queue deduplication, and profile refresh on use

**Written:** 2026-12-09 20:19 ET (`date`), DAEDALUS, Will's window (laptop `WilliePOwen`). **State: APPLIED 2026-12-09 20:35 ET with the outside reader's amendments (table at the end). The body below is the proposal as Will saw it and is not rewritten.** Basis: Will's approval 2026-12-09 20:16 ET of the sequence in `reports/2026-12-09_SELF_REVIEW.md` (addendum), step 2: "as a written proposal first". CATO's conditions (commit 1d2f8f9262, as pasted by Will): actual subtraction; unresolved findings preserved; "when needed" includes DAEDALUS's own uses; the profile change is a deliberate change to WQ-654 A.

**Limits.** Solo design. Read for this: `sweeps/REGISTRY.tsv` whole, `sweeps/PRODUCTION_REVIEW.md` lines 1-70 and its queue mentions, `PROME/proposals/2026-11-07_wq654-RULED.md` whole, `upgrades/PRODUCTION_REVIEW_2026-12-02.md` by grep, `scripts/falsification_scan.py` lines 41-76 by grep. Not read: the other sweep playbooks whole, `scripts/sweeps_due.py` whole, `scripts/profile_clock_check.py`. Counts are scheduled occurrences per year at the stated cadence (365 / cadence), not sessions and not time; no time cost is measured.

**Review owed before implementation (`UPGRADE_PROTOCOL.md:78-79`, rules 4 and 4a):** both parts change what fires at boot or at a review, so the remedy list needs an outside read against every consumer of the changed rows before it is applied. Not yet done.

---

## Part A — queue deduplication

### What is duplicated today

| Question | Asked at | Clock | Evidence |
|---|---|---|---|
| Did a check land without a `CHECKS.tsv` row? | Production Review step 3b, question 1 | 14 d | `sweeps/PRODUCTION_REVIEW.md:63-66` |
| same | `Queue: check-registry` | 21 d | `sweeps/REGISTRY.tsv` |
| Is any row still UNWIRED? | step 3b, question 2 | 14 d | same |
| same | `Queue: unwired-checks` | 21 d | registry |
| Are `Invoked_by` and null-meaning cells current? | step 3b opening line and question 3 | 14 d | same |
| same | `Queue: invocation-mapping` | 21 d | registry |
| Do `FLEET_MAP`, the directory and ROSTER agree? | `render_directory.py` at every map row change (charter step 7) and every review; its guard exits nonzero on a mismatch | every change | `OPERATIONS.md` FILES table |
| same | `Queue: roster-health` | 21 d | registry |

Observed: step 3b ran on 12/02 (`upgrades/PRODUCTION_REVIEW_2026-12-02.md:46`) and the three register queues ran on 12/05, three days later, over the same register.

### Proposed change

| # | Change | Occurrences a year, before to after |
|---|---|---|
| A1 | Retire the three rows `Queue: check-registry`, `Queue: unwired-checks`, `Queue: invocation-mapping`. Step 3b keeps the three questions and asks them at every SECOND Production Review (28 d), stated in the playbook; the review record says "3b register questions: run" or "not this review". | 3 x 17.4 + 26 = 78 to 13 |
| A2 | Retire `Queue: roster-health`. The generator's own guard is the check, and it already runs at every map change. | 17.4 to 0 |
| A3 | `Prose-Remedy Census`: status `paused`, run on Will's or PROME's ask only. Run #3's 17 open PROSE-REMEDY items stay where they are recorded (`runs/2026-11-25_PROSE_REMEDY_CENSUS_03.md`), and the registry row's findings cell names that file as the live list. 13 of the 17 are the 250-line cap wording, already on PROME's ideas list (2026-10-30). | 17.4 to 0 scheduled |
| Total | active recurring rows 15 to 10 | about 100 fewer of about 275 (65 + 17.4 + 17.4; first written as 113, an addition error corrected the same evening) |

### Deliberately NOT in this proposal

| Item | Why |
|---|---|
| `Queue: surfaces-currency` and `SURFACES.tsv` itself | CATO: defer register retirement; freezing must keep outstanding obligations usable. Its 13 rows carry gap cells I have not sorted into live and dead. Unchanged. |
| The wiring sweep's random-sample percentage (the other half of my 11/25 idea) | Not reviewed by CATO; unchanged. |
| The 21-day Staleness, Falsification, Gate Basis and PROME-spine sweeps; the weekly scorecard | No overlap shown. Unchanged. |
| `Queue: doc-retirement`, `Queue: shared-guard-standard` | Different questions from the review's. Unchanged. |

### Risks

| Risk | Answer |
|---|---|
| A check lands unregistered and waits up to 28 days instead of 21 | The 12/05 run found 0 rows owed and 0 unwired; the cost of the longer wait is one more week for a register row, not for the check itself. |
| The 12/05 run did find 6 of 56 stale `Invoked_by` cells | Those went stale when root text moved on 11/23. A 28-day clock would have found them one review later. A move of root session-end text could instead trigger the question on the spot; that is a sentence in step 3b, not a new check. |
| `sweeps_due.py` or another tool counts the rows | Not verified. The boot line read "16 tracked" today. The outside read must check every consumer of the registry rows before removal. |

---

## Part B — profile refresh on use (a change to WQ-654 A, item 1)

### What the ruling says now

WQ-654 A item 1 (Will 2026-11-07, verbatim record `PROME/proposals/2026-11-07_wq654-RULED.md`): the separate queue is retired; "Individual profile vintages, fired-trigger disclosures, Step 0 at first heavy touch and the 14-day Production Review stay". In practice the review runs `profile_clock_check.py`, and the playbook says a fired trigger is "refreshed in the review or bannered stale" (`sweeps/PRODUCTION_REVIEW.md:26-30`, step 2).

### What that cost on the last run

| Measure | Value | Source |
|---|---|---|
| Whole refreshes installed 12/02 | 34 bodies (23 owed plus 11 past their day clock), one Opus drafter each | `upgrades/PRODUCTION_REVIEW_2026-12-02.md:49-81` |
| Further profiles built 12/02 | 4, DAEDALUS solo | same record |
| Clock on each body | 60 days | same, line 81 |
| Depth actually read by DAEDALUS | sections 4, 5 and 7 through a line cut; sections 1 to 3 and 6 not read | same, line 53 |

### Who uses a profile

| Use | When | Needs a fresh WHOLE profile? |
|---|---|---|
| Step 0 before upgrade, build or section work on a desk | on that work | Yes, and Step 0 already refreshes it then |
| Falsification sweep: `profiles/<AGENT>.md` § 3 as the list of where falsification lives | every 21 d, all desks | Only § 3. The scanner finds surfaces by path pattern on its own (`scripts/falsification_scan.py:43-44`), so a stale § 3 narrows the reader's map, it does not blind the scan. |
| Production Review grading | every 14 d | No. Readers grade from the desk's commits and STATUS; the profile's Staleness line is read to test its trigger. |
| Outside DAEDALUS | none found by grep | n/a |

### Proposed change

| # | Change |
|---|---|
| B1 | A whole refresh happens on USE: at Step 0 before upgrade, build or section work on that desk, and before DAEDALUS sends any finding that rests on the profile's own text. |
| B2 | The 60-day day clock stops ordering refreshes. `profile_clock_check.py` still runs at each review; a fired clock or a fired named trigger gets a one-line dated STALE banner on the profile, never a refresh in that review. |
| B3 | Every use of a profile older than 60 days states its vintage date in the output that relies on it. |
| B4 | Falsification sweep: when a reader finds a falsification surface that § 3 does not list, or a § 3 path that no longer exists, DAEDALUS corrects § 3 only (a dated delta, which under the 9/8 contract does not reset the whole-profile vintage). |
| B5 | Unchanged from WQ-654 A: vintage lines, fired-trigger disclosure, Step 0 at first heavy touch, the script kept and run inside the review. |

### What this gives up

| Given up | Consequence | Known or unknown |
|---|---|---|
| Every live desk's profile inside 60 days | Profiles of desks I am not working will age, banner-marked | Known; that is the proposal |
| Resolved open questions and stale notes caught at each review | They are caught at next use | Known |
| A check that B1's "before any finding that rests on the profile" is honoured | It rests on my discipline, with B3's dated label as the visible trace | Known weakness |
| How many on-use refreshes a typical month needs | Not counted. PAT-196 says count first: the outside read or I should count heavy touches for 11/09 to 12/09 before this is ruled | UNKNOWN, gates the size of the saving |

### What it would save

At most the clock-driven refreshes: 34 Opus drafter runs on 12/02 for one 60-day cycle, less whatever on-use refreshes replace them (uncounted, above). No time figure is claimed.

---

## Asks

| # | Ask | Of whom |
|---|---|---|
| 1 | Rule Part A (A1 to A3) yes or no | Will |
| 2 | Rule Part B as a change to WQ-654 A item 1, yes or no, after the on-use count is supplied | Will; PROME registers the row |
| 3 | One outside read of this remedy list against the consumers of the changed rows and of the profile clock, before either part is applied | Will chooses the reader (PROME's reader, CATO or RAV) |

---

## Addendum — the on-use count for Part B (written 2026-12-09 20:21 ET, `date`; WILL_QUEUE 877, PROME 33bbd8c226, verified at `PROME/WILL_QUEUE.md:55`)

Window: 2026-11-09 to 2026-12-09 (30 days). Method: files I added under `upgrades/` and `builds/` in the window, and packets I authored into desk inboxes (`git log --diff-filter=A`). A count from the record, not a re-read of each piece of work.

| Reading of "use" (B1) | Desks in 30 days | Which |
|---|---|---|
| Narrow: upgrade, build or section work on a desk | 4 | OTTO (plumbing changelist 12/01), WALTER (boot audit read 12/05), KREW and QUBE (built 12/02, then an architecture read; neither had a profile to refresh) |
| Plus closeout confirm-reads for a grade | 8 | the four above and HOMER, AEOLUS, MIDAS, BRENT (these read the desk's closeout, not its profile) |
| Broad: any desk I sent a finding to | 42 | fleet sweeps (staleness, gate basis, falsification, harness) packet nearly every desk |
| Clock-driven in the same window, for comparison | 34 refreshed by Opus drafters and 4 built solo | 12/02 |

**What the count shows.**
1. On the narrow reading Part B replaces 34 clock-driven Opus refreshes per 60-day cycle with about 4 to 8 on-use refreshes per 30 days, so roughly 8 to 16 per cycle: a saving of about 18 to 26 drafter runs per cycle. On the broad reading it saves nothing.
2. So the saving depends entirely on B1's second clause, "before DAEDALUS sends any finding that rests on the profile's own text". As written it is too loose to rule on. **B1 is narrowed here to:** a whole refresh before upgrade, build or section work on a desk (Step 0), and nowhere else. Sweep packets rest on the desk's own files read in that sweep; where a sweep used the profile's section 3 as its map, B4's dated delta applies.
3. Not established: whether I actually refreshed OTTO's and WALTER's profiles before that work in the window. If I did not, Step 0 was skipped under the present rule, and that is a finding about my practice, separate from this proposal.

---

## Applied — 2026-12-09 20:35 ET (`date`)

Will's word: "yes", 2026-12-09 20:25 ET, on WILL_QUEUE 877 (A yes; B yes as narrowed in the addendum; reader a PROME reader on Opus). Outside read: `inbox/processed/2026-12-09_from-PROME_wq877-outside-read-result.md` (PROME ed8a28c1fa), one Opus reader, 2 blocking and 7 caution findings. Both blockers were verified by DAEDALUS at the cited lines before any edit.

| Reader finding | What was applied instead of the proposal's text |
|---|---|
| ❌ A1: step 3b did not contain the invoker cite-check; the 12/02 review missed the 6 stale cells the 12/05 queue found, so my "a 28-day clock would have found them" was wrong | The cite-check of every `Invoked_by` cell, the 10-column check and the missing-file check are written into step 3b as leg 0 before the rows were retired |
| ⚠️ "every second review" had no mechanical marker and would have caught the two other 3b scripts | Scoped to the three register questions; the review record carries a `3b register questions: run / not this review` line; they also run at once when root boot or session-end text moves |
| ⚠️ arithmetic mixed perimeters | Correct statement: 87 of 276 registry occurrences a year removed, and the step-3b register questions go from 26 to 13 |
| ⚠️ A2 did not name the backstop | Registry note and step 3b name `sweeps_due.py` DIRECTORY-STALE |
| ⚠️ A3 left three surfaces saying the census runs | `CHECKS.tsv` row State to MANUAL-BY-DESIGN (old cell in `CHECKS_HISTORY.tsv`); paused line in the playbook; pointer in `BLUEPRINTS/DESK_HARDENING_PATTERNS.md` (H-4 unchanged) |
| ❌ B1/B2: three live instructions contradicted the change | `OPERATIONS.md` Job 3b, `UPGRADE_PROTOCOL.md` line 3 note and Step 0, `sweeps/PRODUCTION_REVIEW.md` profile-clock paragraph and profile-trigger step rewritten in the same edit |
| ⚠️ B2 banner forms can collide with the clock parser | Banner form fixed as a blockquote, never on a metadata-labelled line; banner only new alerts |
| ⚠️ B3 "older than 60 days" misses profiles with shorter clocks | "past its own declared clock" |
| ⚠️ B4 named the wrong section and an unsafe delta form | §3b; delta written as `Body: …, §3b refreshed <date>` |
| ⚠️ rc 1 becomes permanent; 22 map cells keyed to a whole refresh become unreachable | HANDOFF caution 7 rewritten; the 22 cells are re-cut at Production Review 12 (12/16), not tonight |

**Added to "What this gives up" (reader):** clock refreshes also produced routed findings (the 10/30 DOCKET rows; four map-cell errors on 12/02); that by-product stops.

**Not done:** the applied edits are not independently re-read. `registry/basis-hashes.json` is now stale for `OPERATIONS.md` as well as lines 12 and 15. Pre-existing and found while checking: two `CHECKS.tsv` rows have 9 columns, not 10 (unchanged by this edit); the new leg 0 will meet them on 12/16.
