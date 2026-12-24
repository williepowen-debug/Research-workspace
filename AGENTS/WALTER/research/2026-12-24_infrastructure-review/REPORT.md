# WALTER infrastructure review, Thu 2026-12-24 (asked by Will 11:03 ET)

**Written:** 2026-12-24 11:07 ET by `date`. WALTER, laptop, Claude Code, claude-opus-5-6. Window: cards dated 2026-11-26 to 12-24 (29 days) unless stated. Measurement only; nothing in the system was changed.

## 0. Corrections and Will's decisions (2026-12-24 13:27 ET)

Will ruled on section 4 at 13:21 ET: `RULING.md`. Four things in this report were wrong or overstated; the text below is corrected in place.

1. **10.1% is the share of cards labelled as corrections, not an error rate.** Some corrections are real updates, and two can concern the same original card. Uncaught errors are not counted. So the true error rate is unknown and may be above or below 10.1%. With the two cards since relabelled, the count is 58 of 555 (10.5%). (CATO, 13:17 ET.)
2. **The six-desk cap was a bad recommendation.** It used a table that mixed in correction copies. PROME's 12/23 re-cut, already on file, found recorded use of 80% at 7 or more desks and 73% at 1 to 6 for other single-topic cards, and WQ-970 had already declined a similar cap.
3. **The boot does not require the three long manuals whole.** READS lists both PROME manuals as "scoped" and does not list CHECKLIST as a boot read. F4 blamed them for more of the boot weight than the record supports.
4. **`measure_cards.py` printed "corrections 0"** because it did not strip quotes, and its batch filter had no end date. Both fixed.

## 1. Verdict

**Collection, delivery and record-keeping work. Accuracy is the weak part; this review cannot show whether it has improved since 12/10.** The health check is all green because it tests whether cards were written, delivered and filed. It cannot test whether a card is right.

| Part | State | Evidence |
|---|---|---|
| Delivery | Strong | 11,575 of 11,697 delivery rows all-time read delivered; about 106 copies unread at live desks, oldest 12/20 |
| Tools and tests | Strong | all 23 test files pass; doctor 0 HIGH, 0 MED after this morning's registry fix |
| Intake | Good, with a timing fault | F3 |
| Card accuracy | Weak | F1 |
| Targeting | Slipping | F2 |
| Boot weight | Heavy | F4 |
| Coverage between sessions | None, by ruling (WQ-598 A) | F5 |

## 2. Throughput

555 cards, 3,250 handoff copies (642 ACTION, 2,608 INFO), 665 WALTER commits of 8,530 fleet-wide (last 4 weeks).

| Source | Items screened | Carded or folded | Share |
|---|---:|---:|---:|
| Will's X bookmarks | 616 | 486 | 79% |
| Research-Intake news titles | 9,032 | 1,819 | 20% |
| Gmail | 1,271 | 139 | 11% (962 were backfill notes; 45% without them) |

Priority inflation eased: PRIORITY or higher was 55% of cards in the week of 11/30, 42% in the week of 12/14, 46% so far this week.

## 3. Findings

### F1. About one card in ten is labelled a correction, and other desks catch most of them

| Week starting | Cards | Correction cards | Share |
|---|---:|---:|---:|
| 11/30 | 178 | 17 | 9.6% |
| 12/07 | 111 | 8 | 7.2% |
| 12/14 | 141 | 21 | 14.9% |
| 12/21 (4 days) | 74 | 3 (5 counting two filed as "event") | 4.1% (6.8%) |
| **11/26 to 12/24** | **555** | **56** | **10.1%** |

- **Who caught the 56:** a desk 31, Will, PROME or CATO 4, WALTER's own checks or new information 21 (read from origin lines and titles).
- **The 12/10 fix did its narrow job, not the wider one.** Since that evening the card tool refuses a figure taken only from a search summary unless labelled (WQ-889 A). Of the 27 corrections from 12/11 on, about 15 are a different error: a source was reached, and the figure was given the wrong meaning. Examples: Florida "5,200 jobs" was private jobs only; Fitch cut outlooks, not ratings; 20.0 ft at Bruce was the major-flood line, not where homes start to flood. About 5 of the 27 were real updates, not errors.
- **Two corrections on 12/23 (021 and 027) carry signal_type "event",** so counts and correction checks keyed on that field miss them.

### F2. Single-topic cards are going to more desks; no evidence that this lowers their use

| Week starting | Single-topic cards | Average desks | Sent to 7 or more |
|---|---:|---:|---:|
| 11/30 | 142 | 5.4 | 25% |
| 12/07 | 76 | 5.7 | 36% |
| 12/14 | 107 | 6.7 | 48% |
| 12/21 | 56 | 6.5 | 54% |

The 12/23 sample (`research/2026-12-23_info-copy-sample/`) found a lasting record from 75% of read copies on cards sent to 1 to 3 desks, and 43% at 10 or more. Small-items cards do well at any width (81%). **Those figures mix in correction copies; without them, wide cards do no worse (section 0, item 2).**

### F3. The news collector starts 4 to 8 hours late

GitHub schedule against actual start, 12/17 to 12/24: the 04:17 UTC run started 10:06 to 11:55 UTC; the 15:17 UTC run started 19:06 to 22:37 UTC. The late-morning collection therefore lands about 2 to 5:40 pm ET. WALTER may start a run itself only when the last is over about 12 hours old (WQ-681 A), so a midday boot reads early-morning news. A run takes about 3 minutes.

### F4. The boot is too heavy to finish clean

- The listed boot reads total about 355 KB before any tool output. Both 12/24 boots ran out of context partway and had to be summarized.
- **Corrected:** the first two manuals below are scoped reads and the CHECKLIST is not a boot read (section 0, item 3), so "skipped" overstates the gap.
- December receipts say PARTIAL 26 times and COMPLETE 6 (text matches, not a count of boots). The same skipped files recur: COMPLETION_SPEC and ORCHESTRATION_PLAYBOOK (71 KB together) and the 121 KB CHECKLIST. A label that is nearly always PARTIAL stops informing.
- The doctor takes 31 to 42 seconds; about 27 are spent on 948 separate child-process calls, nearly all git. Batching them should cut most of it.

### F5. Nothing is watched between sessions (ruled; reported, not reopened)

Since 12/10 there were 20 gaps of more than 6 hours between cards, median 12.5 hours, longest 23.6. Example: the 02:57 ET Oman warning on 12/24 was carded at 08:01 ET.

### F6. Housekeeping

- 73 of the 665 commits mention only or mainly the delivery log being updated. One pass per closeout would do the same job.
- Two dated design files have no live reference in the charter, specs or tools: PILOT_STEP_FORM_2026-09-06 and ROUTING_COVERAGE_PROPOSAL_2026-08-19. Retirement review is due after about 1/08.
- Seven misrouted copies still sit at YEYOU, BARON and CATO (PROME's row, DOCKET 1333).
- The largest topic label is MISC: 152 of 555 cards (27%), which weakens search by theme.

## 4. Recommendations as made at 11:07 ET (now ruled: `RULING.md`; not live instructions)

| # | Change | Whose word | Cost and risk |
|---|---|---|---|
| 1 | **Two-week trial: a second reader on high-stakes cards.** Before sending a card that says a line is crossed, a level does harm, or a company is exposed, a helper opens the source and states what each figure measures. Judge on corrections per 100 cards, against 10.1 | Will | A few minutes and one helper per card; may slow urgent cards, so FLASH and IMMEDIATE go first and are checked after |
| 2 | **Single-topic cards go to at most 6 desks** unless the card says why | Will | A desk may miss a useful copy; the card stays on the BOARD |
| 3 | **Let WALTER start a collection when the last is over 4 hours old**, not 12 | Will | About 3 minutes per boot |
| 4 | **Read the two long shared manuals only when they changed**, by file hash | Will and PROME (shared rule) | Relies on the hash check being right |
| 5 | Batch the doctor's git calls; one delivery-log commit per closeout; type every correction card as a correction | WALTER | Small; tests exist |

**Order:** 1 first. The others save time; only 1 addresses whether the cards are right.

## 5. Limits

- The correction share is not an error rate: it includes updates and misses uncaught errors, so the true rate is unknown in both directions.
- Causes and catchers were judged from titles and origin lines, not by re-reading all 56 cards.
- Four weeks with two holidays; the weekly shares are small samples and are not a trend.
- "Used" means a desk wrote something down, not that a view or trade changed. This review did not test whether any card led to a better decision or a profit.
- The two largest specs (148 KB and 121 KB) were not read end to end.

## 6. Method

`measure_cards.py` (cards, sources, copies); git log; test files run singly (three are scripts, run directly); doctor profiled once; collector times from `gh run list`.
