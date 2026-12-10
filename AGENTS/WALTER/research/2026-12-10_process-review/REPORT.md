# WALTER process review, Thu 2026-12-10 (asked by Will 09:57 ET)

Written 2026-12-10T15:00Z by WALTER (desktop, Claude Code, Opus 5.5). Every figure below was measured by a command this morning (commands in section 8) unless marked otherwise. This review does not re-open what Will already ruled; where a finding overlaps a ruling, the ruling and its state are named.

## 1. The short version

WALTER's controls mostly work: its 22 test files pass, corrections are issued and tracked, the stop list and batch manifests catch what they were built for, and today's CPI card went out 32 minutes after the release with the figure read at the issuer. The problem is accuracy. **One card in eight is a correction** (69 of 563 cards since 11/10), and most of those errors are caught by the receiving desk, not by WALTER. The lessons for those errors are written down, but memory lines have not stopped them from repeating; the errors that did stop were the ones fixed inside a tool. The second problem is weight: about 1 MB of design documents, a 64-step charter, and a doctor whose 55 output lines are mostly informational. Will already approved the fixes for the weight on 12/05 (WQ-849); they start landing today. This report adds five findings that WQ-849 did not cover.

## 2. What is already decided (so it is not proposed again)

| Subject | Ruling | State today |
|---|---|---|
| Boot weight, the boot's COMPLETE/PARTIAL verdict, precedence inflation (62% of cards PRIORITY or higher), small-items copies sent whole to every desk, unused tools, charter rewrite | WQ-849, Will 12/05 12:39 ET, "Okay approved go ahead in order" (items B to G; A withdrawn by WALTER) | Drafts ready; cut-over allowed from today, nothing landed yet |
| WALTER sees nothing between sessions | WQ-598 A: no self-wake, no unattended runs; PROME starts WALTER at a weekday boot | Unchanged; not re-opened here |
| Fewer checkers and rules | Will 10/31: fix the instance or extend an existing control; a new checker needs a recurring miss and his word | Applies to every recommendation below |
| Card accuracy practices | Will 11/17, four practices from two outside audits (label every figure's basis, blocked primary in the headline, "reported, page not read", source date on every claim) | Adopted as practice; one is mechanical in the card tool |

## 3. What works

| Control | Evidence |
|---|---|
| Tool tests | 22 of 22 test files pass (run 10:0x ET today) |
| Corrections loop | Every correction gets its card, a banner on the original and a register row; today's Nscale correction went out 16 minutes after PROME relayed VULCAN's read |
| Verification helpers | Both of today's bookmarks were checked at the source before routing; both X headlines overstated, and the cards say so |
| Stop list | No stopped site was contacted today; helper briefs carried the list |
| Batch manifests | Today's 23-title batch closed 23 of 23 |
| Delivery | 3,265 handoff copies written since 11/10; 1,858 of the cards from 11/10 on are filed as processed by their desks |

## 4. Findings

### F1. One card in eight is a correction, and the receiving desks catch most of them (most important)

| Measure (11/10 to 12/10, 28 days with cards) | Value |
|---|---|
| Cards | 563 (20 a day on average, 46 on the busiest day) |
| Correction cards | 69 (12.3%), about 2.5 a day |
| Corrections WALTER issued in its register | 55 |
| Who caught them (from each correction's origin line) | mostly owners (FALCON, CYPHER, YURI, VULCAN, CARL, HOMER, OTTO, SAM, ORACLE, BRENT, LIQUID, ZHAO), then PROME and Will; a minority were WALTER's own re-reads |

**The same few causes repeat** (WALTER's MEMORY counts each recurrence):

| Cause | Recurrences recorded | Example |
|---|---|---|
| A claim or a "not found" taken from a search summary or secondary relay instead of the primary | MEMORY lines 12, 28 and 73: more than ten instances since 11/10 | Card 016's Nscale termination claim (corrected today, card 005) |
| The right number under the wrong label or basis (period, unit, production vs supply, close vs intraday) | MEMORY line 43 and the 11/17 audit ("mostly the right number under the wrong label") | ATTOM H1 read as Q2; retail sales "ex-autos" that included autos |
| Times typed from memory instead of taken from the clock | MEMORY line 34: about eight sessions | Fixed before commit each time, at a cost each time |
| Another desk's gate or trade clause restated from an old note | MEMORY line 74: three in two days | GATE-LIQ-069 read backwards |
| Duplicate check run after the item was carded | MEMORY line 2: five or more | Car-Mart 8-K carded after BROCK graded it |

**What this means:** every correction costs the receiving desk a second read and costs Will trust in the board. The lessons are recorded, yet each line keeps adding "n+1". The 11/17 audit already said it: memory-only lessons recur; lessons inside a tool hold. The weekday test built into the card tool on 11/17 shows both halves: it refused a wrong weekday before it shipped (card 045 on 12/1), but a form it does not test (a secondary's weekday words dated against the wrong week) still reached a card on 12/7. A tool holds exactly what it tests, nothing more.

**Option (needs Will's word, because it changes what the card tool accepts):** extend the existing card tool, not a new checker, so that a card cannot carry a claim graded S (search summary only) as a fact. Such a row must say "reported, page not read" or the tool refuses the card. This is the single largest recurring cause. Trade-off: some cards go out a few minutes later, or with more visible uncertainty. Expected effect: unknown until counted; a two-week count of corrections by cause, before and after, would show it.

### F2. Seven handoffs stranded at desks that do not run (CORRECTED 2026-12-10, commit 25bdb59265 10:04:36 ET)

Six handoffs from 11/24 and 11/25 sit unread in the inboxes of YEYOU (retired 2026-09-05 by Will, WQ-181) and BARON (dormant since 5/08), plus one from 10/19 in CATO's (Will's manual adviser, no routing eligibility).

**Correction to the first version of this finding:** it said the card tool should be made to refuse these recipients. It already does: commit e6dfcd83bf (2026-12-04, on PROME's yes) makes dispatch_card.py read PROME/ROSTER.md at every run and refuse retired, dormant, archive, tool-class, off-fleet and non-routing special names, failing closed; the same commit marked all seven delivery rows MIS-ROUTED. No mis-route has been written since. The only open item is the seven copies themselves, which PROME has on a DOCKET row for 12/11 (reads each card, records a live owner or NO OWNER). This review missed the 12/04 fix because it counted inbox files without checking the tool's history: the "not checking existing work before proposing" pattern, in the review itself.


### F3. A warning that is always on hid the day it was true

The doctor has flagged the news feed (newsweep) as "degraded" at a medium level since at least 12/03. On every one of those days the feed still delivered 44 to 140 Google News headlines. Today it delivered none (68 of 68 requests failed), and the warning looked exactly as it has for a week. The intake scan's separate "coverage anomaly" line did catch it, so the information existed; the doctor's standing warning did not distinguish it.

**Fix (instance):** the doctor should raise the level only when the batch is actually empty or far below normal, as the scan already measures, and stay quiet otherwise. This also cuts one line of standing noise from every boot.

### F4. The rulebook is too large to be read, so parts of it are not

| Surface | Size | Note |
|---|---|---|
| design/ (36 files) | 980 KB | the read cap for a whole-file read is 32.5 KB |
| BOARD_CONSUMPTION_SPEC.md (delivery rules) | 144 KB | 4.4 times the cap; read only in sections |
| SIGNAL_PROCESSING_CHECKLIST.md | 120 KB | 3.7 times the cap; read only in sections |
| Charter (CLAUDE.md) | 26 KB, 64 numbered steps and sub-steps, boot order not numerical | WQ-849 item G rewrites it |
| Doctor | 31 sections, 55 lines: 33 informational, 18 low, 4 medium | WQ-849 item F plans a catch table for its checks |

A rule nobody reads whole is enforced only where a tool enforces it, which ties back to F1. Several design files are dated plans and proposals (for example PILOT_STEP_FORM_2026-09-06, SCOUT_BUILD_PLAN, ROUTING_COVERAGE_PROPOSAL_2026-08-19, V0_9_STACK). They are over 60 days old and few files reference them. They are candidates for the existing retirement rule at the next retirement review (due after about 1/8), once each reference is checked. This is housekeeping, not a decision.

### F5. On data days WALTER's speed depends on when Will opens its window

Today's CPI was carded at 09:02 ET, 32 minutes after the 08:30 release, because WALTER was launched at 08:59. MEMORY line 26 records four earlier data days when a release had no card for hours (the 10/28 FOMC about 6.5 hours, Thanksgiving about 12 hours). Will ruled against self-waking (WQ-598 A), and PROME's weekday-boot rule is the cover; this morning PROME launched the grading desks at 09:03 ET on its own, so the owners were covered regardless. **Disposition: ruled; reported for completeness, not re-opened.** If Will wants it looked at again, the cheapest form would be PROME starting WALTER before a scheduled 08:30 release on days PROME is already up, which needs no new capability, only his word.

### F6. This morning's own errors (a fresh sample)

| Error | Caught by | Cost |
|---|---|---|
| A script truncated REGISTRY.tsv on a write error | WALTER, at once (restored from the last commit before any commit) | none lasting |
| Batch manifest items numbered off by one | WALTER, before closing the batch | none lasting |
| Card 016 (last night) carried a search-summary claim as if from the filing | VULCAN, via PROME | a correction card (005) |

The third is the F1 pattern again, one day after its line was written.

## 5. Recommendations, in order of value

| # | Recommendation | Needs Will? | Cost |
|---|---|---|---|
| 1 | Land WQ-849 B to G as already ruled, starting today | No (ruled 12/05) | a few hours across the week; DAEDALUS reads two diffs |
| 2 | Card tool refuses a search-summary-only claim stated as fact (F1) | **Yes**: it changes what a card may say | small tool change and test; some cards slower or more hedged |
| 3 | ~~Card tool refuses retired and dormant recipients (F2)~~ Already in place since 12/04 (e6dfcd83bf); PROME disposes of the 7 old copies (DOCKET row 12/11) | No | none for WALTER |
| 4 | Doctor's feed warning keyed to the batch actually being empty (F3) | No: fixes an existing check | small |
| 5 | Count corrections by cause each week for two weeks, to see whether 2 to 4 work | No: a measurement, not a rule | a few minutes a week |
| 6 | Retire stale design files at the next review (F4) | No: existing rule | an hour |

## 6. What I did not check

- I did not re-read the two largest specs end to end, so a rule inside them that contradicts the charter would not show here.
- The correction-cause counts come from MEMORY's own tallies and the cards' origin lines, not from re-reading all 69 corrections.
- Consumption: "processed" means a desk filed the copy, not that it acted on it.
- Time from release to card was measured for today only; earlier cases are MEMORY's records.

## 7. Forward view

If items 1 to 4 land this week, I expect the correction rate to stay near 12% for the first week, since WQ-849 targets weight, not accuracy, and to fall only if item 2 is approved. A fall to around 6 to 8% within two weeks would say the search-summary cause was the main one. No change would say the label and basis errors matter more, and the next fix would be in the card tool's figure fields instead. Unscored; this is a working expectation, not a registered prediction.

## 8. Commands used

Card and correction counts: a Python pass over BOARD/SIG-W-2026*.md from 20261110 reading precedence and signal_type. Register: registry/CORRECTIONS.tsv rows with corrector WALTER since 2026-11-10. Handoffs: glob AGENTS/*/inbox/WALTER/SIG-W-*.md (unprocessed) and processed/. Delivery: routed/delivery_log.tsv since 2026-11-10. Feed health: Research-Intake data/*/news.json item counts by source, 11/29 to 12/10. Tests: each tools/test_*.py run with the repository Python. Doctor: tools/walter_doctor.py output lines by level. Sizes: wc -c.

## 9. Updates after the first version

- 2026-12-10T15:04:29Z: F2 corrected in place (the refusal already existed since 12/04; see F2).
- 2026-12-10T15:04:29Z: F3 fixed. walter_doctor.py check_intake_liveness now reads each leg's request counts: MED when a leg failed outright (nothing succeeded, or half or more failed) or when no counts exist (fails closed); LOW when a leg lost a few requests. Today's line reads "feed newsweep degraded: google_news 0 of 68 requests succeeded". New test tools/test_doctor_feed_degraded.py (5 cases); all 23 WALTER test files pass. Boot-basis hash for the doctor re-attested.
- Google News 0 of 68 (PROME's question whether it is a site stop): the collector records only the exception class (HTTPError x68), no status code or body, from GitHub-hosted runners, so the kind of refusal cannot be determined. Recorded as UNKNOWN; not retried. The 11 runs before it failed 0 to 4 of 68 each.

- F1 and section 7 corrected by the weekly breakdown (CORRECTIONS-BASELINE.tsv): the correction share is already falling, 16.5% (week of 11/12), 14.1%, 11.9%, 7.4% (week of 12/03). "Mostly caught by the receiving desks" holds for 11/05 to 12/02; in the week of 12/03 the nine were caught evenly (3 owners, 3 WALTER, 3 PROME; hand-checked). The 12.3% figure is the 28-day average, not the current rate. Section 7's expectation ("stays near 12% without item 2") is withdrawn: the baseline to beat is about 7%, and one week is too few to call a trend.
