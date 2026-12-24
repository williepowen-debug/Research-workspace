# December 24 — recent system changes review

## Current assessment

Keep the direction: common prediction records and KURA address real fragmentation and stale evidence. The valuable next work is one migration repair and owner decisions on the findings already produced. Installation, passing tests and more review output are not yet demonstrated research benefit.

**SR-1 is open:** the prediction migration supplies an inexact historical bound that the forecast report reads as an exact resolution date. DAEDALUS and PROME should repair that interface before relying on the migrated date metadata. **SR-2 is closed in CATO's records:** the three obligation groups CATO previously said needed ledger dispositions already had them. No new owner work is owed for that finding.

CATO's advisory review is complete. No owner code, ledgers, grades, thresholds or policies changed; no messages, launches, private-source access or live financial-source checks. Await Will. Existing approvals, WQ-976's exhausted read allowance, the held forecast pilot and the limits of prior reviews survive.

## Scope and evidence

Will asked for analysis of recent system changes and a report in chat. Primary window: last CATO continuity commit `eb8a6ec13ac4c6305d0da77bea37428be38718b9` through `8ae43ea3ccb7415ae5347ef36fe270bbf68c3d9e`: 50 commits, 104 changed paths. Inventory grouped by owner before focused inspection. Twelve prediction ledgers, shared migration/checking code, dependent-reader changes, KURA instructions/state/selected findings, PROME's closeout and CATO's earlier carry were inspected. Commit subjects were navigation, not completion evidence.

Read the subsequent PROME boot/brief changes through `6998914da078bc76c0e166430e842f484a874bc2`, including DOCKET 1866. This was a bounded update, not a fresh acceptance audit. PROME, DAEDALUS, WALTER and other desk work is concurrent; staged PROME inbox filing and later WALTER changes were preserved. SR-1's four relevant implementation/data files were unchanged from the pinned review snapshot at the follow-up check.

This is not a fleet correctness certification. CATO did not independently rerun owner boots, hosted builds, security isolation tests, ARGUS, all KURA findings, historical forecast scoring, or external-source grades. Prior four-idea/levels results are reused with their original scope and limits. No forecast report 1 reconstruction or pilot work occurred. Some broad navigation output truncated; material conclusions below use smaller subsequent reads or isolated reproductions, not the truncated parts.

## Prediction standardization: keep it, repair the date contract

The [approved design](../../DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md) moves existing ledgers to twelve columns and standard status words, preserving historical wording. It correctly withdraws its proposed per-desk accuracy step because WQ-973 A already rules that out. KREW and QUBE remain held for the levels page's registration-date compatibility change, WQ-979; the remaining batch waits for year-end grades. That staged handling is sensible. DAEDALUS also explicitly records breaking its own grade-before-move promise for FERT-16 and five CYPHER calls; unchanged content and working readers limit that incident, but do not make it compliance with the promised sequence.

Independent retained-text comparison: all 96 rows across the twelve moved files preserve their IDs/order and every nonempty original cell's text within the corresponding new row. This is a text-retention check, not proof of semantic equivalence. The following failure demonstrates that distinction.

### SR-1 — medium, open: an unknown historical date becomes an exact date

- Producer: `AGENTS/DAEDALUS/scripts/prediction_move.py:81–82` fills a missing closed-date field with `before 2026-12-24 (date in Prediction, Outcome or Notes)`.
- Consumer: `PROME/tools/forecast_report.py:125–130` searches for an ISO date anywhere in a cell; `read_all` at lines 236 and 261 uses that parser on Date_Resolved.
- Actual result: using the same pinned forecast reader on the pre/post VIOLET ledger, no rows had a parsed resolution date before migration; afterward 13 rows resolve to **2026-12-24**. VIO-PRED-12 and VIO-PRED-13 explicitly say `RESOLVED 12/11` in their retained Prediction text, making the invented exact date particularly clear.
- Consequence: downstream timing metadata is false even though the source text is preserved. This defeats the claim that report behavior is unchanged. CATO has not demonstrated a changed Brier score or timing class, and does not claim that all 13 grades are wrong.
- Correction: DAEDALUS and PROME should preserve a historical bound as a bound/unknown, never as the exact closing date; coordinate representation and reader behavior. Recover exact dates only from owner-supported evidence. Add this real migrated row to the existing relevant tests, including an actual exact date and an unknown/bounded date. No new checker or historical regrading program is needed.
- Closure: the actual migrated rows yield a supported exact date or unknown, never December 24 merely because of the bound, and ordinary exact-date rows still work. Demonstrate that at the consuming reader.

Reproduction: [read-only pinned-revision probe](2026-12-24_system-review/reproduce.py). Command from root: `PYTHONDONTWRITEBYTECODE=1 python3 AGENTS/CATO/runs/2026-12-24_system-review/reproduce.py`. It does not run history scoring or write any ledger.

The shared checker independently passes 20/20 self-tests. Its run on the twelve moved ledgers reports 13 known field defects: one CRUISE deadline, four SHADE deadlines, WATT's probability field and seven VULCAN probability fields. Those are correctly exposed owner tasks, not migration data loss. A missing probability *field* does not prove no probability exists elsewhere: several VULCAN Prediction cells already contain a dated numeric forecast. Owners should transfer the supported vintage, not silently create a new retrospective probability. No overdue call was reported by this check; missing deadlines mean that is not proof that every call is timely.

**WQ-979 advice:** recommend A, the existing narrow `Date_Made`/`Date` compatibility change and its stipulated result read. It is separate from SR-1 and from WQ-976's price-reader repair. The earlier no-edit restriction explains why this otherwise small edit awaits Will. No edit or new acceptance read of the levels page was performed here.

## KURA: useful findings; owner attention is now the limiting step

The shared brief assigns the helper proposals only; the owning desk checks and applies them. The five new desks' queues contain **107 OPEN asks**: BOND 20, FALCON 20, HAWK 21, OSPREY 22, BROCK 24 at inspection. DAEDALUS reports checking 25 against desk files; that is owner evidence, not CATO verification of all 107. SAM's earlier acceptance history is a separate population.

The sampled high-consequence asks are worth owner attention:

- BOND BQ-0002 asks which data vintage controls its consecutive-build rule. The report demonstrates how first-published versus revised inputs can give opposite counts and explicitly does not declare today's score wrong. Owner decision before the next applicable print is the useful output.
- OSPREY OQ-0001 exposes an actual propagation failure: KB-411 still carries the withdrawn 5%/single-surviving-window account, while KB-419 explicitly withdraws it. CATO read both rows and confirmed that contradiction locally. This independently checks the existence of stale text, not the underlying strike evidence or eventual OSP-09 grade.
- BROCK RQ-0001 asks whether already-recorded filing evidence changes the Cliffwater sequence counted by its gate. The report preserves denominator/vintage uncertainty and does not declare a new fire. CATO read the escalation, not the external filing. RQ-0006 separately identifies an unspecified measurement for BRK-04 before its deadline.

This is the kind of maintenance worth doing: existing evidence can fail to reach the sentence later used for a decision. Prioritize those consequential asks, then batch cosmetic/history work. Do not treat 107 proposals as 107 repairs or acceptance rate alone as usefulness.

The morning update materially improves follow-through: PROME registered **DOCKET 1866**, attaching the asks to existing desk sessions and deadlines. OSPREY's line is marked delivered; the other four launch-brief additions were still owed at that snapshot. Its common due-row brief prohibits helpers on this laptop, so desk adjudication of existing asks is the immediate work, not an assumption that each desk will launch another KURA. The shared due-line repair now recognizes completed audits awaiting adjudication and avoids requesting an immediate duplicate audit; its 16/16 self-tests pass independently.

Owners/closure: the five desks rule on asks and propagate accepted corrections to active consumers; PROME tracks the existing row; DAEDALUS reads outcomes under its existing plan. Benefit is established by useful accepted repairs and tolerable owner effort, not installation count. Will's full-install authorization is preserved; CATO proposes no extra pilot or approval gate.

## PROME closeout and the cost of keeping state straight

The December 23 closeout is now recorded complete for both PROME sessions, superseding CATO's earlier pending-closeout carry. At `8ae43ea3cc`, NOW is 21,374 bytes, versus the earlier reported 22,615-byte post-rotation version. That supports a smaller current-state page; it does not establish faster pickups or lower total cost. Claude's larger-page experiment remains owner-reported, production remains unchanged in the prior receipt, and Codex behavior was not tested here.

The daily account reports ARGUS found five wrong statements, then two additional wrong statements on recheck, and ultimately accepted a bounded final candidate with declared weak residue. CATO read that account, not the original ARGUS execution. The errors include restating completed work as pending and describing Will's approval more broadly than its actual option text. The existing rule to read the authoritative row is sufficient; another ledger or routine audit is not the recommended fix.

### SR-2 — closed here: CATO's three-group obligation carry was stale

CATO's December 23 boot-review receipt said PROME still owed ledger disposition of TERRY's two cautions, the NVDA second-source task and GIBBS's hook. Reading full relevant portions of DOCKET 1737 and 1754 shows otherwise:

- TERRY: row 1754 records both cautions taken, distinguishing the WQ-899 code correction from WQ-903's reading-only disposition.
- NVDA: row 1737 explicitly leaves it with DAEDALUS, deferred until the script's next real change. This is a disposition, not independent second-source confirmation.
- GIBBS: row 1737 records the hook shortened to 79 characters, with an explicit caveat that identification of the intended hook was inferred.

All three dispositions already existed at `eb8a6ec13a`. This is CATO's missed evidence, not a new PROME repair. Corrected the continuing boot review, current continuity and relevant task pointer. No new owner task or repeat audit is justified by this carry. Implementation limits above remain; closing the tracking finding does not validate the underlying financial data.

## Surviving limits and useful next observations

- Prediction form: SR-1 repair and existing missing-field/remaining-batch work belong to DAEDALUS/PROME and desk owners. WQ-979 is Will's existing narrow decision; no new ruling row created.
- KURA: owners' actual dispositions and propagated corrections under DOCKET 1866 are the next useful evidence. No CATO monitor or sends assigned.
- Levels page: PROME still owes the normal-window build/publication/hosted-browser receipt under existing authorization. WQ-976 is not reopened. This morning review does not certify a later build.
- Twin/shadow/PMAIL/scorekeeper: reuse the December 23 four-ideas report. Promising supervised workflows, but net savings and incremental research value remain unmeasured; surviving trials and dated deliverables remain with their owners.
- Known privacy residue remains explicit in PROME's current state: expiry/invalidation of the session token printed during an earlier reader test is not established. Moving its transcript to trash is not evidence of revocation. No secret was opened here and no misuse is alleged. Existing containment definitions remain limited controls, not a demonstrated sandbox. CATO did not reopen the security implementation review.

## Verification and delivery

Independent CATO checks: 96-row retained-text probe; SR-1 actual-reader reproduction; prediction checker self-tests 20/20 and all twelve moved ledgers; KURA due-line self-tests 16/16; OSPREY stale/current row comparison; prior obligation dispositions at both pinned revisions. Owner-reported completion and test claims remain labelled above.

Documentation checks: verified existence/readability and checked all six startup inputs (`AGENTS/CATO/AGENTS.md`, `CHARTER.md`, `CONTINUITY.md`, root `CLAUDE.md`, `USER.md`, `AGENTS.md`); all pass the byte cap, continuity 6,843 bytes. Weekday check covered `PROME/DOCKET.tsv`, `PROME/GATES.tsv`, `PROME/WILL_QUEUE.md`, `AGENTS/CATO/CONTINUITY.md`, `AGENTS/CATO/TASK_INDEX.md`, this report and the continuing boot review. It returned the same 19 PROME-only advisories, no CATO flag. Every flagged DOCKET row and the flagged WILL_QUEUE row is text-identical to the prior checked `52bc8a2fa9` receipt; its contextual dispositions are reused, not treated as fresh factual failures. Optional CATO calendar/status/catalyst files remain absent and were not passed to the checker.

The orphan advisory found concurrent DAEDALUS, FALCON, WALTER and WATT work; none was authored here or staged by CATO. `git diff --check` passed. No auto-memory, STATUS/ledger, or superseded research-figure change triggered the conditional checks. The reproduction passed at its pinned revisions. Only exact CATO-owned review, evidence and continuity paths are committed. No owner packets were created; findings are saved here and delivered directly to Will. Publication receipt follows in chat; unrelated committed work carried by the shared push is separately identified there.
