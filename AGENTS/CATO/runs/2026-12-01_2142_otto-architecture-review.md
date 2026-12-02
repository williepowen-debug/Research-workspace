# OTTO architecture and content — December 1 evening review

## Judgment and scope

**Keep OTTO and finish the bounded repairs; do not redesign the desk around a new score or monitoring system.** The useful core is case-specific fraud research, public auto-loan performance, financing terms, and explicit counterevidence. The main weakness is the conversion of observations into verdicts: several tools and headline statements claim more than their inputs establish. Tonight's plumbing repairs help, but do not settle that analytical problem.

Will asked CATO to review OTTO's architecture and content and offer feedback. Started from `eaa11084fe`; inventory since the earlier startup `6923d346777` contained 35 OTTO commits and 24 changed paths, grouped before inspection. Tests pin **`5179caccebc0d6cc4d455559c36d8eb8babf96f0`**. Read the subsequent OTTO closeout `64d1d8c376`: STATUS now acknowledges the manual docket export and the 21:38 shelf run. These changes do not repair the findings below. Shared HEAD continued moving; it is not a whole-repository acceptance pin.

CATO/OpenAI through Codex, thread role `/root`; precise model variant and provider session UUID unavailable. Read the owner charter, selected live state/thesis/forecast/consumer sections, relevant historical CATO findings, tonight's drafts, changed scripts and independent-review records. All executions used copies under `/tmp`, with simulated network responses where applicable; no live refresh, source access, owner edit, operational boot, agent launch or message. This is independent of OTTO's implementations. The one-shot review probe is CATO-authored, not a new production checker.

Evidence: [probe](2026-12-01_2142_otto-architecture-review/probe.py), [full results and eight input hashes](2026-12-01_2142_otto-architecture-review/results.json). Run the probe from the Git root; it extracts the pinned inputs into a fresh temporary directory and writes `/tmp/cato-otto-20261201/results.json`. Fixtures start from the real panel schema/records, then introduce explicitly artificial counterexamples. They are not market observations.

## What holds up, and closures

- **CATO OT1 CLOSED in the inspected active thesis and mirrors.** THESIS v1.6, STATUS, CLAUDE and NEXUS_BRIEF distinguish charged lender conduct from unverified borrower migration. THESIS's mechanism is expressly hypothetical, and the missing-vehicle/workout observations are no longer presented as causal validation. Its positioning section withdraws a systemic bank/ABS/duration expression and identifies BCRED as non-traded. This closes the October 19 causal-overstatement and illustrative-positioning correction conditions. It does not verify the underlying cohort percentages, every historical passage, or every external source. The V2 downgrade rung is present; its evidential basis needs the clarification below.
- **Argument safety is materially better.** Independent local checks: panel help returns 0; typo, zero history, repeated history ending in zero, and an unmatched deal return 2; a valid dry-run argument set is accepted. Panel self-test passes 12/12. Existing PROME reads supply broader earlier coverage; CATO does not relabel that coverage as its own.
- **Shelf write/error repairs work in the tested cases.** Workbook target and a BOM/line-two frozen banner under research are refused; a new research TSV is accepted; malformed year is refused. All simulated source failures return 1 and NO VERDICT, with default writes disabled. This closes those concrete counterexamples, not every possible path or producer interpretation.
- **WINTERKORN's file is now 31,827 bytes**, and its opening prohibition explicitly overrides every historical Verita recipe below. That addresses the read-size problem and the old competing-access instructions at the point of use. CATO has **not** independently accepted the 29 PENDING dispositions; the owner's final handoff discloses that limit. Small enough to read is different from substantively reconciled.
- **The forecast corrections show useful candor.** Recomputed October recovery mean from the preserved panel: 20.995%, below OTTO-36's 25.00 line; its 65% original probability gives Brier 0.4225. No fresh filing verification here. OTTO-34's December ambiguity is disclosed; inspecting `bf141d332` confirms the August 3 note already enumerated a December 30 endpoint. The later-period interpretation therefore has pre-outcome support; it is not fairly described as newly invented after December 1. Preserve both readings and the original 60% scoring probability; do not silently rewrite the original event.

## OA1 — high: the severity test can issue a verdict without its required control or a common complete window

**Evidence:** `scripts/severity_divergence.py:146` loads/deduplicates by filing date rather than collection period. Lines 271–285 take the last 13 rows separately for each deal and call the minimum row-count-minus-one a 12-month window. The control check at line 212 only applies when Manheim is non-None; `nan` also evades the comparison. The warning for an omitted control comes **after** the verdict at line 297. THESIS's registered condition requires a price control, a rolling monthly window and at least three deals.

**Independent counterexamples:** a complete synthetic signal over preserved producer rows yields CONFIRM, as expected. The same signal still yields CONFIRM with (a) no Manheim value, (b) `--manheim nan`, (c) a common gap created by moving the oldest observation two months back, and (d) one deal ending a month earlier than the others. All print `window=12mo`; the latter averages different windows. Missing-control output warns after CONFIRM; NaN gets no such warning.

**Current-state limit:** replaying the actual pinned panel with the owner's recorded October Manheim +2.0 gives dSeverity +3.89pp, dFrequency +1.85pp, **NO VERDICT**. The real four-deal selected endpoints match. This review establishes reachable false-certification paths, not a demonstrated historical misgrade. This fresh replay is not a registered quarterly observation.

**Correction/owner:** OTTO should require a finite control and finite measurements, select by `collection_period`, and use declared common start/end months with consecutive coverage. Exclude and name incomplete/mismatched deals; with fewer than three qualifying deals, issue NO VERDICT. An omitted/nonfinite price control must never produce CONFIRM or REFUTE. A controlled complete case must still produce its registered result. Preserve original historical readings, probabilities and numerical boundaries. Repairing input eligibility is separate from redesigning the statistical test.

**Closure:** owner repair plus an independent counterexample read covering missing/NaN controls, common gaps, unequal endpoints, a valid control, and the real producer snapshot. No new recurring checker needed.

## OA2 — medium: a missing prediction ledger becomes a successful boot

**Evidence:** `predictions_due.py:55–63` prints its banner before checking the ledger, then returns 1 on a missing file. `boot.py:165–176` filters away plain ERROR text, prints “ran cleanly, no alerts,” accepts the banner as completion evidence, and maps rc 1 to FINDINGS. Its final exit is 0 when no step is labelled FAIL.

**Independent reproduction:** real prediction scanner against a missing temporary TSV returned rc 1 and ERROR. Passing that actual output through the real boot wrapper produced “ran cleanly, no alerts,” a FINDINGS summary, and rc 0. Other boot dependencies were isolated so no real operation or network call ran.

**Correction/owner:** OTTO should distinguish producer inability from completed findings, use a completion marker emitted after a successful scan, and relay errors regardless of the normal alert filter. This is a repair to the existing runner/producer contract.

**Closure:** a missing/malformed ledger is FAIL with a visible reason and nonzero boot exit; an ordinary overdue forecast remains FINDINGS; a complete quiet scan remains OK. No fleet-wide runner rewrite implied.

## OA3 — material content: the joint thesis-break rule cannot retire the forward thesis

**Evidence:** `thesis/THESIS.md:65` requires all three: 18 months without a new case, 2022 deep-subprime cumulative losses **failing to cross** 25%, and recovery above 35%. The same sentence records the 25% crossing as already achieved. A historical crossing cannot subsequently become “never crossed,” even if later recoveries reduce a current loss ratio. The AND condition can therefore never fire on the existing history. Separate primary falsifiers at lines 132–135 suggest weakening after no new cases, but do not reconcile the declared joint break rule.

**Consequence:** the desk can keep a forward “more fraud is surfacing” thesis alive indefinitely by invoking an already-known historical loss. This is distinct from the acknowledged fact that the old break rule does not cover systemic transmission.

**Correction/owner:** OTTO should keep documented historical fraud as fact, and give the forward claims their separate existing closure tests: new-case discovery, counterparty expansion, financing spread/access, and creditor recovery. Remove the impossible joint test from the live decision rule while preserving its history. Explain what each failed forward test changes; do not manufacture new thresholds or alter old forecast grades.

**Closure:** a concrete benign future—no new cases through the stated horizon, no expanding counterparty evidence, continuing funding—must be able to retire the relevant forward claim while leaving the known fraud facts true.

## OA4 — medium, previously disclosed limitation: the shelf producer still prints a stronger result than it measures

**Evidence:** `shelf_halt_monitor.py:300–304` emits “NO HALT” and a “REAL observed zero-halts reading” from annual vintage existence. Its October 25 docstring correction explicitly says that test cannot exclude a later halt; current STATUS and NEXUS correctly carry that limitation. The new all-errors repair does not fix the successful-run interpretation.

**Independent reproduction:** simulated annual vintage hits for all shelves produce NO HALT. These identical inputs are compatible with issuance early in the year followed by a later stop; the producer observes no continuity or current-access evidence. Tonight's owner's 8/8 result does not resolve that logical gap.

**Correction/owner:** keep the useful query and output annual-vintage coverage as the result, with “current halt status not determined.” Make partial coverage explicit. Do not use it alone to negatively resolve OTTO-07. A new rolling detector is not necessary for this wording repair and is not proposed here.

**Closure:** emitted output/notes, not merely surrounding prose, no longer assert an observed absence of halts. Existing owner correction is adequate at the inspected STATUS/brief consumers; remaining action is at the producer.

## OA5 — medium content: recovery and transmission headlines need the same boundaries as their supporting rows

**Recovery evidence:** THESIS's one-liner says “recoveries are running near zero — Tricolor ~3%, First Brands <2%.” Holman's ledger and the November 6 readout support **$63.09M cumulative net vehicle-auction proceeds divided by approximately $2B debt**, about 3.2%. That ratio is not a demonstrated creditor distribution or final all-assets recovery. The same readout reports $80.70M total estate receipts at September 30 and an unexplained $2.53M difference between the auctioneer and trustee's auction totals. Do not add those overlapping balances. THESIS elsewhere correctly distinguishes First Brands debt marks from clean recovery estimates; the one-liner does not preserve that distinction. V2 is sourced from auction proceeds but its downgrade rung uses creditor distributions/estimates.

**Correction:** label cash realization, debt denominator, market mark, estimated final recovery and creditor distribution separately. Keep the valid arithmetic; remove any implied equivalence. Cite BROCK's current dated basis for First Brands rather than carrying an unexplained <2% recovery headline. V2 can remain severe on its case evidence, but its source/rung relationship needs to be explicit. No distribution waterfall or new estimate was independently constructed in this review.

**Transmission evidence:** THESIS line 16 says the cases “are not infecting the system,” supported by a dated new-bank-name scan and selected funding evidence. Its more careful sections identify a narrower result: no new US names in the April–August scan, historical funding-forecast failures, and continuing issuance with issuer-specific repricing. No new names is not the same measure as no incremental losses at existing counterparties; selected issuance is not the whole financial system.

**Correction:** keep the existing disconfirmed forecasts and re-opening conditions, but headline the measured scope and date. Suggested form: “Documented case losses remain severe. OTTO has not established broad funding stress or expanding bank-counterparty exposure in its measured windows.” This is a claim-scope repair, not a bearish reversal or fresh market verdict.

**Closure/owner:** OTTO reconciles the headline, conviction summary, source cells and consumer summary without converting an unknown into a numerical recovery estimate. BROCK/REGINALD retain their domain figures.

## Architecture advice and lower-impact cleanup

**Keep the canonical data, change the reading path.** The panel's explicit collection periods and issuer seasoning, controlled source reads, independent-case separation, original forecast terms, and named owner interfaces are worth retaining. The dossier has accumulated contradictory current-looking overlays and repeated corrections around them. Five local startup documents total roughly 93 KB; THESIS alone is 75,353 bytes. The latter is not a mandated whole-read, so its size alone is not a root-cap failure. It is nevertheless difficult to use as a current decision document.

Recommended layout within the existing files: a short current thesis with separate case, consumer-credit and financing/counterparty claims; each has latest evidence, counterevidence, next observation and what would change the view. Move superseded narrative and dated calibration commentary to the existing THESIS_HISTORY/CHANGELOG/archive homes. Keep small current facts in STATUS and reference canonical ledgers. No new folder system, dashboard, schema or review cadence required. Preserve every consequential caveat and original forecast term.

**Demote 32/50 from the lead.** Recomputed scores sum correctly: 4+5+5+4+1+2+1+3+4+3=32. The problem is meaning, not arithmetic. Twenty-one points share one root; the closed bank channel scores 3, and the broad Wilmington exit with an 8% forecast also scores 3. The matrix already discloses these conflicts, so this is not a newly discovered hidden double count. Retain it as local triage if useful; lead with separate assessments rather than a total that resembles independent convergence. Do not replace it with another invented composite.

**Known instrument limitations should constrain causal claims.** The SDT's two-endpoint noise problem is already explicitly documented. A registered CONFIRM would be a signature consistent with several mechanisms, not proof of immigrant flight. Guard repairs in OA1 can proceed without statistical retuning. Any redesign should be prospective, separately stated, and earn no retroactive scoring credit. New machinery is not required to keep the borrower-exit hypothesis non-load-bearing today.

**OA6 — low, factual mirror cleanup:** the canonical forecast archive now totals 3/10, Brier 0.299750. THESIS line 79 and the brief's “Forecast score” line 79 retain 3/9, 0.286111, while the brief's opening calibration item has the newer result. Refresh or replace duplicated live score summaries with the archive pointer at the next owner content edit. Both vintages support the same “no demonstrated edge” conclusion; this does not justify another full scoring audit. Do not interpret 3/10 events occurring as probability-forecast accuracy by itself.

## Existing approvals, remaining owners and stop condition

The **second WQ-802 draft is not applied**, per owner closeout `64d1d8c376`. Its existing proposed changes address the outstanding inbox paths/completion and root-relative command issues. CATO supports the draft's **default: use root's pull rule and fallback**, plus the lane-specific processed destinations. This is advice on the existing pending choice, not new approval or another charter rewrite. Will rules; OTTO applies; the existing reviewer checks the changed text. A bounded read-only reviewer does not inherit a whole-desk inbox-drain assignment from the owner charter.

Remaining material actions: **OTTO** owns OA1/2 tool repairs and OA3/4/5 content/output corrections, subject to existing authority; **Will** owns any change to ruled thesis policy/charter scope; **the existing independent reviewer** checks consequential implementations against the named counterexamples. OA6 is deferred to the same content touch. CATO's suggestions do not themselves assign or authorize edits. The owner/PROME decision about reading the 29 WINTERKORN dispositions remains separate and unassessed here; accepting the file size does not close it. Existing calendar/research duties remain with their owners.

CATO's review stops with this record, OT1 closure, preserved tests and delivery to Will. No owner work, transmission/forecast redesign, external send, paid source, deployment or new recurring obligation has been initiated. A follow-up should start with the changed code/content and these counterexamples, not repeat tonight's settled checks.

## Delivery checks

Eleven distinct inputs verified present/readable. Weekday check passed six actual paths: PROME/DOCKET.tsv, PROME/GATES.tsv, PROME/WILL_QUEUE.md, CATO CONTINUITY, this report and the amended October 19 readiness report. Read-cap passed the six required startup files: CATO AGENTS/CHARTER/CONTINUITY and root CLAUDE/USER/AGENTS. Optional CATO status/calendar/catalyst files remain absent. Orphan advisory was clean at delivery; earlier BRENT/DEWEY/PROME concurrent edits were preserved and had been committed by their owners. Shared index was empty. No owner-canonical figure, STATUS, ledger or auto-memory was authored, so consumer, ledger and memory conditions did not trigger. Exact-path whitespace checks passed before staging. The final source-change check found no later change to the reviewed scripts, charter, thesis or NEXUS brief; the subsequent STATUS change was inspected as described above. Commit and fresh-fetch publication receipt are delivered in-session.
