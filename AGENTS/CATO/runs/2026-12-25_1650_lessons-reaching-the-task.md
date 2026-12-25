# Do the lessons reach the task? — December 25, 2026

## Assessment and recommendation

**The existing record does not justify treating “an old lesson covers this” as “this agent knew and applied it.”** Three selected historical lessons really existed and fit the named failures. Recent session traces, however, distinguish at least two failures: a specific instruction not retrieved for the task, and a lesson delivered earlier but not connected to later work. The general memory index was supplied in every one of the 78 model-bearing parent sessions examined. That establishes recorded delivery of an index, not comprehension, retention or effective use of its underlying files.

Recommend using the existing task-brief and owner-document paths to bring the relevant prior example to the actual decision. For a retrospective like TERRY's, compare the proposed finding with the old postmortem before calling it new. For WALTER's confidence field, read the short canonical field instruction at filing time. The proposed smaller habits page may reduce reading cost, but these cases do not establish that it would solve either failure. Do not restart bulk lesson-writing or install a general checker on this evidence.

Investigation complete; advice only. No owner files, tools, memory index or launch procedures changed. No messages, launches, new recurring obligations or implementation authorization. CATO awaits Will or a relevant return.

## Scope, evidence and limits

Will asked CATO to investigate whether agents actually “already knew” lessons and whether relevant experience reaches them. Baseline: clean shared `master`, `6ffc2bc1749b804581ee6c18a01c42a0857ac85e`. This follows the startup pull already completed in this session; no second pull was needed to begin the investigation. Ten pre-existing local commits were ahead of origin. A clean tree does not establish owner inactivity.

Read PROME's `reports/2026-12-25_lessons-sort/NOTE.md`, relevant daily notes, named memory files at a pre-October revision, current memory-loading documentation and owner rules, selected TERRY/WALTER artifacts, and local Claude Code session records. Session inspection used instruction-file attachments, metadata, public messages and tool calls/results. No private reasoning is reproduced or used as evidence of an agent's justification. No raw session export is committed. [Evidence metadata](2026-12-25_1650_lessons-reaching-the-task-evidence.json) preserves the sampled file IDs/hashes, inclusion counts and selected trace locations; local originals may later become unavailable.

The sample comprises the parent JSONL files directly in the laptop's PROME, TERRY and WALTER project folders, excluding files with no recorded model. No subagent census, other-desk census, desktop inspection or October session replay. This is a purposive investigation, not a representative fleet performance estimate. No financial result, source authenticity, pricing calculation, error rate or causal effect of memory was independently re-evaluated. Some historical artifacts reference earlier CATO work; this is not an independent acceptance review of those implementations.

## LR-1 — the old lessons are real; “already known” is mostly a weaker claim

**Material evidence distinction; settled for the three sampled mappings, not the whole corpus.** At pre-October revision `9cd230f300f034d2513ee3cfa38277032c66bdfa`, all three files below existed and appeared in the shared memory index:

| Prior lesson | Existed from | Later example and what it establishes |
|---|---|---|
| `finding_asymmetric_rigor_counterparty_claims` | July 16, 2026; `4e0c3fe154` | October 1 daily note names relaying another desk's claim without checking its owner artifact. The prior file explicitly requires verifying claims about counterparties. This is a substantive match, not merely a similar title. |
| `finding_unquoted_heredoc_expands_dollar_figures` | September 25, 2026; `6e91c863cf` | October 8 note records dollar amounts corrupted in BOND's brief, and names this lesson. The pre-existing instruction explicitly says to quote the heredoc terminator and shell search patterns. `ecf9dfd280` identifies the affected BOND/BRENT briefs. |
| `finding_a_stamp_written_from_narrative_drifts_from_the_wall_clock` | September 24, 2026; `73049da275` | October 1 evening note reports three premature stamps caught using `date` before commit. The old lesson says to compute the timestamp inside the write command. This is owner-reported prevention of publication, not independent reconstruction of the checks. |

Sources: `memory/2026-10-01.md:43,59–70`; `memory/2026-10-08.md:40`; the three `memory/auto/<slug>.md` files at the pinned revision. Historical sessions for these episodes were not recovered. Thus prior existence and applicability are established; pre-error delivery/attention are not. A retrospective label can be correct without proving that the working agent consulted the lesson.

The record also contains a counterexample to a clean “extensions stopped from October 1” boundary: the October 1 afternoon session actually appended the counterparty lesson, documented both at `memory/2026-10-01.md:45` and in that lesson's dated extension. The evening session then reported another such relay failure and no extension. October 23's daily note also records extensions. PROME's falling maintenance counts can still be accurate, but selected “none extended” closeouts do not establish universal cessation.

**Closure:** these sampled “existing lesson” references are supported. What remains unknown is whether the historical sessions had the specific instruction available at the decisive moment. No claim that agents fabricated all their knowledge, and no claim that naming a real lesson proves learning.

## LR-2 — the shared index reaches sampled sessions; it is not the lesson library

**Observed delivery, useful positive evidence.** Parsed each selected JSONL file once, selecting files with a recorded model. Read only metadata and file attachments for this count; zero parse errors.

| Parent-session folder | Included files | Shared index attached | No-model files excluded |
|---|---:|---:|---:|
| PROME | 45 | 45 | 14 |
| TERRY | 6 | 6 | 6 |
| WALTER | 27 | 27 | 16 |
| Total | 78 | 78 | 36 |

Recorded timestamps span November 24–December 25, 2026 UTC across the sample. File presence plus a model field is the inclusion rule, not proof every file represents a complete uninterrupted session. The attachments explicitly identify the shared `MEMORY.md` as `AutoMem` and contain the “Fleet Auto-Memory Index” text. Recent representative attachments name `/home/willi/.claude/projects/-home-willi-Research-workspace/memory/MEMORY.md`, even for launches in desk subfolders. That path resolves to the repository's `memory/auto` directory. Missing desk-local memory directories therefore do not, by themselves, prove failed loading.

The current index contains 84 unique memory slugs with short prompts; the underlying topic files are read on demand. `docs/AUTO_MEMORY.md:121–150` describes this distinction and the existing symptom-search approach. The evidence does not show that 84 full lessons were loaded, that every attachment survived later compaction, or that the model attended to any particular line. This Codex CATO session has its own explicit startup path; Claude attachment counts do not certify Codex or other runtime behavior.

Existing capability inspected: `scripts/memory_citation_census.py` counts slugs named in commit messages for advisory promotion/demotion. Its own header says it cannot see an agent who never knew a slug existed, and that no citation does not mean uselessness. It cannot answer the delivery/use question by itself; no need to build another census for this investigation.

**Closure:** a general failure to supply the shared index is not supported in this selected laptop sample. Retrieval of the relevant full lesson and its use remain separate questions.

## LR-3 — TERRY received the relevant lesson, then failed to connect it to the later review

**Material correction to the thread's explanation.** PROME told Will that TERRY re-found its August lesson because nothing in the review pointed back to it. The later task did not visibly prompt the comparison, but the broader session had received both the lesson and a direct pointer.

Trace: TERRY session `fb11819f-c11c-4f02-9e75-6d53a93c1a5e`, December 24–25, 2026; local JSONL line numbers below are snapshot-specific.

1. At December 24 11:00 ET (`16:00:29Z`, tool call line 341), TERRY read `RISK_RULES_CONSTRUCTION.md` with a 25,000-byte bound. The actual returned result at line 342 contains construction rule 16, **“MATCH THE EXPIRY TO THE VIEW'S HORIZON,”** its July–August worked example, and the explicit pointer to `POSTMORTEMS.md` August 4. Other output was truncated; this particular passage was visibly present, so the claim does not depend on the missing tail.
2. At 14:33 ET, a headings search of `POSTMORTEMS.md` returned the August 4 heading and **“the view was not the expensive part. The TENOR was.”** The headings alone are not a full postmortem read.
3. At 16:57 ET, TERRY wrote `research/2026-12-24_own-trades-vs-cards/NOTE.md`, reporting duration as the steadiest pattern without the later qualification that the same finding and some of the same trades were already in the August record.
4. At December 25 11:38 ET, it read the first 9,000 bytes of `POSTMORTEMS.md`, including the August body. Its public reply at 11:39 said rereading August found something it should have told Will yesterday.
5. At 11:41 ET, it amended the December 24 report: **“Not a new finding … the 8/04 postmortem and construction rule #16 already say it, on some of the same trades, so this is not independent confirmation.”** The corrected report remains the source of truth; no further correction to that report is owed from this investigation.

Several recorded compaction boundaries separate the early full-rule read from the later report. This makes loss of context a plausible contributor, not an established cause. A tool returning text is not proof of understanding or continued availability. The finding also concerns historical provenance and independence, not proof TERRY violated its expiry-construction rule in a new trade.

**Practical implication:** this case cannot be solved simply by proving that the file exists or adding another boot link. The missing action was comparison with relevant prior work during the retrospective. The next day's targeted reread successfully led to a qualification—evidence that retrieval can improve the output, without proving why it was missed earlier.

**Closure:** old lesson delivery and later correction independently observed in the trace. Exact cause of the missed connection remains unknown. No new TERRY task assigned.

## LR-4 — WALTER's specific confidence instruction was outside the portion read

**Material retrieval gap, bounded to one session.** The November 27 ruling exists (`PROME/proposals/2026-11-27_wq757-758-RULED.md`). Its canonical implementation is explicit at `AGENTS/WALTER/design/SIGNAL_FORMAT_SPEC.md:5,134`: write one of `confirmed`, `reports`, `assessed`, `unconfirmed` first, then optional explanatory text. It deliberately adds no checker. The checklist repeats it at line 242, currently byte offset 62,809.

Trace: WALTER session `e4d99c58-7223-4539-a74a-c41a5f5b1994`:

- At December 24 16:35 ET (`21:35:35Z`, line 220), WALTER ran `cat AGENTS/WALTER/design/SIGNAL_PROCESSING_CHECKLIST.md | head -c 30000`. The returned text at line 228 does not contain the confidence-word instruction. This is an explicit bounded read, not evidence that the application secretly lost the last part.
- The instruction attachments supplied root CLAUDE, WALTER CLAUDE and the shared index. A search of these attachments and public text/tool-result blocks found none of the inspected exact keyword-first formulations. No tool call naming `SIGNAL_FORMAT_SPEC` was found in this session. These are search-bounded observations, not proof that no paraphrase or inherited knowledge existed.
- Subsequent cards December 24 018–021 and December 25 001–002 all omit the required leading keyword. Their confidence lines begin “explosion confirmed,” “refusals,” “mostly posts,” “the statement,” “timing and rebound,” and “forecasts and gauge readings.” Full paths and lines are preserved in the evidence JSON. This is six observed cards from one session, not an independent reproduction of PROME's December-wide count.

WALTER's charter says to apply the checklist; it is not permission to omit the required confidence instruction. But the trace does not support saying this session read that particular rule and then ignored it. An existing short canonical instruction could be retrieved directly instead of reading the entire large checklist. WALTER owns this format and its filing workflow; PROME coordinates a proposed change.

The free-text fields still carry meaningful caveats about source access and evidence. Therefore missing the first keyword does not itself prove the card omitted all uncertainty or contained a false fact. A form could enforce the vocabulary, but cannot establish the truth of the selected confidence or of every row on a mixed card. Changing the no-checker ruling remains Will's decision; this report does not implement or approve it.

**Closure:** specific read gap plus six format failures observed. A proposed next observation is whether the existing canonical field instruction is consulted and followed on WALTER's next ordinary filing; not an automatic CATO monitoring assignment.

## LR-5 — the lesson-file measure omits other homes of learning

**Material limit on the interpretation, not a disputed recount.** PROME's history measurement uses `memory/auto/finding_*.md`. It is a useful maintenance series, but it cannot establish that agents stopped generalizing experience across all their records.

A concrete counterexample is WALTER's local `MEMORY.md:70`, lesson 74: before restating another desk's gate, read its current owner letter, not an anchor or earlier card. Git attributes its introduction to December 1, `7fd68f38a0`; it includes the November 30/December 1 repeated cases and a later December 20 instruction to retain it. This is a specific, durable generalization recorded after the supposed cessation, outside the measured shared-file family. TERRY's existing construction rule and the December 25 correction likewise live outside that family.

This does not establish that the local lesson reliably changes behavior. It closes the stronger inference that nobody is now recording the step from one error to a class of error. Nor do correction counts establish an error rate, preventive benefit, or failure of written guidance; PROME's own NOTE section 4 already preserves part of that limitation.

## Recommended disposition and remaining actions

| Question | Disposition / next owner action if taken up |
|---|---|
| Did the sampled old lessons exist and fit? | Yes; three mappings checked. Do not generalize that to every “already known” declaration. |
| Is shared memory reaching agents? | The index was recorded as supplied in 78/78 selected parent sessions. No blanket memory-loading repair is supported by this sample. |
| Did TERRY's report need a provenance correction? | Already corrected December 25. Preserve that result; do not reopen the completed report. For the next similar review, TERRY should compare with the old postmortem at the task stage. |
| Does WALTER have the confidence rule? | Yes in its canonical format spec; no observed delivery of that specific rule in the traced session. WALTER should use that existing short instruction during ordinary filing. A new form/checker still needs the appropriate ruling. |
| Should PROME put relevant experience in task briefs? | Sensible, with a concrete prior example and the action it should change. Existing proposal, not implemented by CATO. Do not substitute a generic “remember lessons” paragraph or assume boot delivery establishes use. |
| Should the habits page start now? | No new authorization inferred. It may reduce index cost; reliable task use remains unproven. Preserve specific rules, exceptions and examples if Will later starts it. |
| Should “already covered” prevent a duplicate lesson? | Often yes. But name the actual old lesson and distinguish duplicate storage from an unresolved retrieval/application failure. No new mandatory checklist proposed. |

The sufficient stopping point is reached: cases now distinguish storage, recorded delivery, task retrieval and observable application. More historical counting would not resolve agents' internal knowledge or establish a causal benefit. No open CATO execution, send or monitoring assignment remains.

Prior disposition retained: the [December 25 essay calibration](2026-12-24_1640_calendar-delegation-and-sam-subagents.md#december-25--essay-discussion-and-cato-calibration) remains accepted; disciplined judgment is achievable while consistent operation and net benefit at scale remain unproven. Calendar/SAM advice remains complete without implementation or retirement authority. Earlier [WQ-981 advice](2026-12-24_1525_wq981-n6-source-and-purpose.md), [KURA follow-through](2026-12-24_1325_kura-results-assessment.md#december-24--authorized-batch-2-owner-uptake-is-next) and [WALTER assessment](2026-12-24_1130_walter-infrastructure-review.md) retain their recorded scope and later owner rulings; this investigation did not refresh those separate cases. Other approvals and held trials survive.

## Delivery checks

All eleven intended inputs were verified to exist and be readable. Read-cap passed on the six actual startup files: `AGENTS/CATO/AGENTS.md`, `AGENTS/CATO/CHARTER.md`, `AGENTS/CATO/CONTINUITY.md`, root `CLAUDE.md`, `USER.md`, `AGENTS.md`. Weekday check covered `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`, CATO `CONTINUITY.md` and this report: 22 advisories, all in PROME, none in CATO. Although the root input files have changed elsewhere since the previous CATO closeout baseline `5b259aae42`, all 17 rows carrying these 22 advisories are byte-identical to that baseline. Reused the mixed-year assessment recorded in the [prior closeout](2026-12-24_1640_calendar-delegation-and-sam-subagents.md#december-25--essay-discussion-and-cato-calibration); no new date defect asserted or owner row edited.

Orphan advisory found no uncommitted work outside CATO. Evidence JSON parses, the 78 inclusion records and six card examples are present, and prior-disposition links resolve. Whitespace check passed; staged paths were empty before the exact-path delivery. No code or owner operational surface changed; no auto-memory, ledger, threshold or position figure changed. Conditional consumer/ledger/auto-memory checks do not apply. No runtime test or new checker is warranted. The intended commit set is this report, its evidence JSON and CATO continuity. Publication receipt will be delivered in chat; the shared push also carries the ten pre-existing PROME, NEXUS and RED commits, not reviewed as part of this task.
