# Group C: is the ten-reader spine audit the best use of its cost? PROME's assessment

**Written** Sun 2026-12-20 by PROME session prome-d78 (context d78c254a, laptop), for Will, under his assignment of 14:08 ET (`ASSIGNMENT.md` in this folder). DOCKET line 1779. Decision row: WILL_QUEUE 949. No audit, reader or study was commissioned for this; it is built from the three existing reports (audits 21, 22, 23), git history, and CATO's review.

## Basis and its limits

| Fact | Value | Kind |
|---|---|---|
| Audit 23 cost | 1,169,165 reader tokens, about 127 seconds, 10 agents on Opus | DEMONSTRATED (workflow receipt) |
| Audits 21 and 22 cost | not recorded | UNKNOWN; assumed similar (same script, same files) |
| Per-reader cost | not recorded; only the total | UNKNOWN; savings below assume readers cost about the same each |
| Blocking findings | audit 21: 9 · audit 22: 4 · audit 23: 3 (16 in all) | DEMONSTRATED (the reports) |
| Minor findings | 66 · 70 · 49 | DEMONSTRATED as reader flags; almost none checked at the file |
| Interval between runs | 12, 8 and 17 days against a 7-day rule | DEMONSTRATED |
| Coverage | nine readers, two files each, one read per file; one calendar reader, at most eight rows | DEMONSTRATED |

Classification of the 16 blocking findings below is PROME's own reading of the report text, one reader, no second rater.

## What the 16 blocking findings were

| Class | Count | Which | Should an existing procedure have prevented it? |
|---|---|---|---|
| A page still showed work or state that an event had already closed | 9 | SCRATCH ×3 · HEARTBEAT ×2 · MACHINE_LOCAL ×3 · ACTIVE_DECISIONS (CORAL, audit 23) | Yes. The closeout's current-state step and the row-resolve touch. Three were on the NOW page, which every end-of-day closeout already re-reads; one was stale by minutes because the audit ran mid-session |
| A rule or fact changed at its home and a copy elsewhere did not follow | 5 | GIT_COORDINATION (23) · SYSTEM (22) · AUTONOMY ×2 (21, 22) · ACTIVE_DECISIONS (collector schedule, 21) | Yes. The mirror sweep that the mirror map in SYSTEM.md exists for, at the moment of the change. It was missed each time |
| A runner left out a step its manual requires | 2 | the boot runner ×2 (audit 21) | No. Nothing else compares a runner with its manual; this needed a reader |

So 14 of 16 are failures of procedures PROME already has, found late by the audit. Two needed an independent read by their nature. That is the main finding: the audit is mostly catching what the closeout and the change-time sweep let through, and the cheaper fix for those is at the point of change, not a bigger audit.

**Where they were:** MACHINE_LOCAL 3 (one every audit) · SCRATCH 3 · HEARTBEAT 2 · ACTIVE_DECISIONS 2 · AUTONOMY 2 · the boot runner 2 · SYSTEM 1 · GIT_COORDINATION 1. Eleven of the nineteen audited items produced no blocking finding in three audits: root CLAUDE.md, PROME's charter, BOOT, CLOSEOUT, STATUS, HANDOFF, COMPLETION_SPEC, the closeout runner, CLOSEOUT_PROCEDURES, BOOT_MODULES and the calendar sample (which did produce one real minor each time, twice a stale row description).

**Rediscovery:** audit 23's 49 minors include at least 10 the readers themselves marked as carried from audits 21 or 22; audit 22's report uses the word 12 times. The minors have never been triaged (0 of 66, 0 of 70, 1 of 49 fixed), so each run pays readers to re-describe them. How many tokens that is cannot be measured from what was recorded.

**Unchanged files are not automatically safe.** Seven of the 18 files had no commit between audits 22 and 23. One of them, GIT_COORDINATION, still produced a blocking finding, because the root rule it copies changed. "Skip what did not change" alone would have missed it.

## Two designs compared

**Current:** all 18 files and the calendar sample, every run, ten readers.

**Core-and-full (the cheaper design):**
- **Core run, five readers:** (1) boot runner against BOOT and BOOT_MODULES; (2) closeout runner against CLOSEOUT and CLOSEOUT_PROCEDURES; (3) ACTIVE_DECISIONS and MACHINE_LOCAL, the two state pages no daily control re-reads; (4) the copies of any rule home that changed since the last audit, chosen by `git log` on root CLAUDE.md, USER.md, PROME's charter and ROSTER against the mirror map (when nothing changed, this reader is not launched); (5) the calendar sample, as repaired.
- **Full run, every fourth audit:** today's scope less HANDOFF.md (a 707-byte retired stub, unchanged since 11/09; it shares a reader with AUTONOMY, so dropping it alone saves no reader).
- **Out of the core:** SCRATCH (re-read at every end-of-day closeout and by the daily ARGUS audit) and HEARTBEAT (rebuilt weekly under its own blind plan and result reads). Root CLAUDE.md and PROME's charter are read in the core only as the reference the others are checked against; an edit to either already takes its own blind reads.

| | Current | Core-and-full |
|---|---|---|
| Readers per four audits | 40 | 3 × 5 + 10 = 25 at most |
| Estimated saving | none | about 35 to 40 percent of reader tokens. ESTIMATE: assumes equal cost per reader and audit 23's total as typical; neither is measured |
| Of the 16 blocking findings in audits 21 to 23, would have been caught at the same audit | 16 (demonstrated) | 10 (PROME's estimate): the boot runner 2, MACHINE_LOCAL 3, ACTIVE_DECISIONS 2, GIT_COORDINATION 1, AUTONOMY 2 |
| Found later or elsewhere | none | 6: SCRATCH 3 and HEARTBEAT 2 (ASSUMED caught by the next closeout or weekly base; not shown) and SYSTEM 1 (a band wording that, on PROME's inference from the October date of the rule it contradicts, earlier full audits had also read past; next full run) |

## What I recommend

1. **Fix recurrence at the source first, inside existing work (no approval needed; DOCKET line 1778):** when a DOCKET row is resolved or a ruling recorded, the same touch greps its key in ACTIVE_DECISIONS, MACHINE_LOCAL, SCRATCH and HEARTBEAT, as an added line in the existing closeout step, not a new checker; and the mirror sweep is run at every edit of a rule home. Triage the carried minors once, into accepted, deferred and fixed, and hand readers the accepted list so they stop re-reporting it.
2. **Adopt core-and-full for the audit's scope** (needs your approval, row 949): five readers on three runs in four, the full ten less HANDOFF on the fourth.
3. **Frequency:** keep the weekly intent, but it has run at 8 to 17 days because a ten-reader run waits for your word each time. If you approve the core, I recommend your standing word for the core run only (the full run still asks), so the cheap run actually happens weekly. That is a change to my authority and is yours alone; it is option A2 on the row.
4. **Models:** unchanged. Opus for every reader (your rule for multi-file auditors); the calendar reader stays on Opus because it judges sources, not one page.

## Tradeoffs and blind spots

- Six of sixteen past findings would have surfaced later under the core design; for five of them "later" rests on my assumption that the closeout and the weekly HEARTBEAT base catch them. The evidence cuts both ways: audit 21's two HEARTBEAT findings were left unresolved until the next base anyway.
- A file outside the core that goes wrong for a reason other than a rule-home change waits up to four audits.
- The calendar sample is eight rows of about 230. Repaired, every row is reachable over about 29 runs on a fixed list; the real list changes daily, so no coverage claim holds. It tests whether a row disagrees with its own source, never whether a row is missing.
- Each file still gets one reader. A reader's "clean" means it reported no blocker, not that a second reader agreed.
- The savings figure is an estimate from one measured run.

## What would change my mind

- The first full run after two or three core runs finds a blocking defect in a file the core skipped that was older than one core run: the core is too narrow; widen it.
- Recorded tokens for a core run are not materially below a full run (the runner and manual readers may dominate): the saving is not real; return to the full design.
- Blocking findings in the state pages do not fall after the source fixes in point 1: the audit is not the problem and the closeout step needs the attention.

## What needs your approval

Superseded 2026-12-20 14:39 ET: the row's recommendation moved to A1 (prove it first; no standing word, so not A2), and Will ruled A1 at 14:40 ET (WILL_QUEUE 949, RECENTLY DONE; DOCKET line 1781). Points 2 and 3 above are the 14:20 ET recommendation, not the ruling. The repairs in Group B2 and B3 go ahead regardless; they are inside existing authority.
