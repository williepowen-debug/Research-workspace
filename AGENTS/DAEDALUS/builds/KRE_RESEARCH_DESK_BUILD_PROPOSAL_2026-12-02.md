# KRE research desk: build proposal and charter draft (PROPOSED, awaiting Will)

**Written:** 2026-12-02 13:05 ET (`date`), DAEDALUS session daedalus-20, desktop. **Status:** PROPOSED. Nothing scaffolded, moved, registered or wired.

**Basis, Will's words:** (1) PROME's chat 12:49 ET 12/02, verbatim in `inbox/2026-12-02_from-PROME_wills-words-QQQ-KRE-desks-not-a-build-ruling.md`. (2) DAEDALUS's window 13:02 ET 12/02 (prompt-hook clock), verbatim, the whole message: *"I think REGINALD already has too much going on.  REGINALD can care about KRE and track it too.  But for saving images, research, historical trends, etc.  I think its too much for REGINALD to do with all the banks."* These set the purpose. They are not yet a build approval, a name, a seat or a class.

**Correction to my 12/02 assessment** (`design/2026-12-02_QQQ_KRE_SUBAGENT_ASSESSMENT.md`): it measured boot reading only and recommended no KRE desk. Will's point is the work done inside REGINALD's sessions, which that measurement does not see. The collection's own history supports him: `AGENTS/REGINALD/research/KRE/` was built in 20 commits on 11/02 and 11/03, 13 of them PROME's ("Organized by PROME at Will's request"), and it has had no commit since 11/03. It has no working owner.

## 1. Proposal

| | |
|---|---|
| **What** | One small desk, spawned as needed, that owns the KRE record: Will's saved images, the study archive, the fund's own history (holdings, creations and redemptions, shares outstanding, short interest, options) and historical trend series. It answers KRE questions and writes one short brief that REGINALD reads. |
| **Why** | REGINALD carries all the banks plus four sibling desks' pages. KRE archive and study work has no owner today and lands in REGINALD's or PROME's window. |
| **What REGINALD keeps** | Everything it grades: the regional-bank thesis, the KRE price line (`REG-T-01`, KRE <$60, charter lines 33, 106, 136), its STATUS KRE row, bank fundamentals, signals from WALTER. |
| **What TERRY keeps** | Trade construction. The new desk proposes no trades. |
| **Effort** | One build session (scaffold, move, pointers, own registration); PROME's ROSTER row and one batched route-map edit with its two reads; REGINALD's accept and three small edits. |
| **Expected value** | KRE material gets a filing home and a reader in a context of about 60 KB instead of REGINALD's 100 KB or more; REGINALD's boot reading grows by one brief of at most 3,000 B and by nothing else. |
| **First step** | Will rules the four items in section 6. |

## 2. Design conditions (each from a measured lesson)

| Condition | Why |
|---|---|
| REGINALD reads the brief only, never the new desk's STATUS | the earlier bank splits put four sibling STATUS pages (about 106,000 B) into REGINALD's boot; this one must not add a fifth |
| Thin floor only: no KB, VX, convergence matrix, TRADE file or predictions ledger at launch | utility blueprint, DARWIN guard: forced market machinery becomes dead files |
| No fetcher wired into boot at launch | PAT-048; the collection's own fetch script is known to omit eight tickers (`OPEN_QUESTIONS.md`) |
| A named wake: Will's own launch, or PROME on a KRE question or an ASK from REGINALD or TERRY. No cadence | PAT-051; Will's standing preference for fewer rules |
| Copy; REGINALD's folder stays as the frozen original (Will ruled COPY 2026-12-02 13:16 ET; the drafted condition was a move with a pointer stub, see § RULING) | 12 live files outside the folder cite `AGENTS/REGINALD/research/KRE`, one of them a script (`PROME/reports/2026-11-02_kre-cato-sensitivity/check.py`); with a copy all 12 keep resolving |
| Increment 1 moves `research/KRE/` only | `research/market-technicals/` and `domain/sources/2026-10-12_KRE_*` are copied into REGINALD's EGBN hub, which has a verifier; REGINALD decides those |
| The desk's name is not the bare ticker | "KRE" is a ticker on REGINALD's rows and in 100+ files; a desk of the same name would be matched by every name-keyed check (docket, corrections, routing) on rows that are REGINALD's |
| A dated proof test | section 5 |

## 3. Charter draft (target under 10,000 B; `<NAME>` to be ruled)

> **`<NAME>` — KRE research and archive desk.** Class: Utility (proposed). Seat: spawned as needed (proposed). Directory `AGENTS/<NAME>/`. Reports to PROME; launched by Will or PROME.
>
> **Boot card:** resolve the repository root; read root `CLAUDE.md`, `AGENTS.md`, `USER.md`, this charter, `STATUS.md`, `inbox/`. Read `collection/SYNTHESIS.md` when the task is analysis. Prices are live, never from a saved page. Commit only `AGENTS/<NAME>/`; push at closeout per root.
>
> **Contract.** PRODUCES: (1) the KRE collection, kept current and reproducible; (2) `REGINALD_BRIEF.md`, at most 3,000 B, dated, stating what changed in the KRE record and what it does not show; (3) answers to KRE questions as dated memos. CONSUMED BY: REGINALD (the brief), TERRY (a memo on request), Will. PROOF OF CONSUMPTION: a consumer citing the brief or a memo by path and date.
>
> **Owns:** Will's KRE images and supplied studies, filed with a hash manifest; the fund's own record (holdings and weights, creations and redemptions, shares outstanding, short interest, options activity); historical trend series against banks, the broad market, rates and credit; the open-questions and correction queue.
>
> **Does not own:** the regional-bank thesis, any threshold or gate, bank fundamentals, signal intake, trade construction, any forecast. A study's suggested test is not a monitoring duty and not an approval. Adopting a forecast or a gate is Will's.
>
> **Role rubric** (the collection's existing rules, unchanged): keep return performance, daily co-movement, fundamentals and forecasts apart; mark every result reproduced, reported-only or interpretive; two calculations on one vendor's data are not independent validation; preserve source snapshots with observation dates and do every refresh in a new dated folder; saving a report is not accepting its conclusions; do not infer bank-credit resolution from ETF strength.
>
> **Record:** `collection/EVIDENCE_GUIDE.md` (the study catalog) and `collection/OPEN_QUESTIONS.md` are the structured record. Truth-loop, to build later, not at launch: results marked reproduced that a later check corrected.
>
> **STATUS.md:** current judgment in five lines, what changed, open asks, next trigger. BOTTOM LINE in the fleet's four-line form. Declared caps: 120 lines and the root read cap.

## 4. Registration (canonical list `builds/REGISTRATION_CHECKLIST.md`; rows not listed are NO-OP for this build)

| Row | Surface | Owner | Action |
|---|---|---|---|
| 1 | `PROME/ROSTER.md` | PROME, on Will's ruling of seat and class | row first (PAT-047); DAEDALUS sends exact text |
| 4, 6 | `AGENTS/_INDEX.md`, `AGENTS/_CREDIT.md` | shared | one line each, by PROME packet |
| 5 | `AGENTS/_NETWORK.md` | root, Will-gated | one batched edit: `<NAME>` to REGINALD ("KRE record brief"), `<NAME>` to TERRY (on request) |
| 7 | WALTER routing | WALTER | NO-OP proposed: KRE and bank news keeps going to REGINALD; the new desk is not a signal recipient |
| 8, 9, 12 | `FLEET_MAP.tsv`, directory regen, `maturity_scan.py` class map | DAEDALUS | after the ROSTER row lands |
| 10, 13 | REGINALD's surfaces and behavioural registries | REGINALD (ASK: accept, partial, decline) | pointer in `ROADMAP.md`; add the brief as a declared read; confirm `REG-T-01` and `.kre_float_state.json` stay; say whether market-technicals and the 10/12 sources follow later |
| 14 ② | name the unrepresentable shock | DAEDALUS at build | a KRE event with no row-shape in the collection (index rebalance, a fund closure or share-class change, a constituent failure): written down with REGINALD as owner of the bank side |
| — | `PROME/registry/READS.tsv` | the desk declares, PROME transcribes | at first boot |

## 5. Proof test, dated 30 days after launch (PROME's docket row)

| Measure | Pass |
|---|---|
| KRE material Will supplied in the window | filed by the new desk, 0 filed by REGINALD or PROME |
| REGINALD's declared boot reading | grew by the brief only (at most 3,000 B) |
| Consumption | at least 1 dated citation of the brief or a memo by REGINALD, TERRY or Will |
| Sessions | at least 1; with 0 sessions the folder moves back under REGINALD and the desk is retired (one `git mv`) |

## 6. For Will

1. **Build it as described?** Recommended: yes.
2. **Name.** A human first name, not "KRE". DAEDALUS has no preference beyond that.
3. **Seat and class** (PROME registers): spawned as needed; Utility.
4. **REGINALD's files:** DAEDALUS moves `research/KRE/` and leaves the pointer stub while REGINALD is idle, on Will's word; REGINALD's own three edits go to it as an ASK.

**Not known:** whether REGINALD wants the 10/12 studies and sources moved too; how Will's images reach the desk in practice (the existing three came with a hash manifest; the path he saves them to is not recorded); whether the 59 MB of report bundles should stay in git or be thinned. QQQ is a separate proposal and waits on Will's answer about thesis ownership.

---

## AMENDMENT 1 (2026-12-02 13:07 ET, `date`): the desk as the place research turns into an instrument view. PROPOSED, supersedes sections 1 and 3 where they differ; WILL_QUEUE 813 was registered on the text above and is behind this amendment

**Will, DAEDALUS's window, 13:05 ET 12/02 (prompt-hook clock), verbatim, the whole message:** *"Here is another thought:  I think its hard for the agents to be able to switch over from research mode into trade mode.  I think maybe this way KRE can consult with REGINALD etc."*

**DAEDALUS's reading (mine, not his words):** the ticker desk is the trade-facing desk for one instrument. It does not ask a research desk to change modes; it consults the research desks and holds the view on the instrument itself.

**Evidence for his observation, checked 13:06 ET:**

| Fact | Source |
|---|---|
| Of 26 desk trade files, 13 are current, 11 FROZEN, 2 STALE | `scripts/ledger_staleness.py --trade --all` (current means not older than STATUS, not that it fed a trade) |
| Three earlier rulings addressed the same gap one finding at a time: trade ideas loosened (10/20), always look for the trade (11/10), the trade-assessment handoff WQ-696 (11/16) | `USER.md`; `PROME/COMPLETION_SPEC.md` |
| TERRY forms no thesis by its Hard Boundary 3 and reads owner files "only as needed" | `AGENTS/TERRY/CLAUDE.md:47, :114` |
| An instrument lane already exists once: `AGENTS/TERRY/qqq/`, created 2026-08-04 at Will's direction | its `README.md` |

**Three layers, one job each:**

| Layer | Desk | Answers | Unchanged? |
|---|---|---|---|
| Research | REGINALD, and HENRY, LIQUID, BOND, VIOLET as consulted | what is true in the domain | yes |
| Instrument | the new desk | what that means for KRE itself: direction, horizon, levels, odds, what would prove it wrong, what is unknown; grounded in KRE's own record | new |
| Construction | TERRY | how to express it: structure, size, entry, exit; the card Will approves (root rule #5) | yes |

**What changes from sections 1 and 3:**

| Item | Was | Now |
|---|---|---|
| Purpose | archive and research only | archive and research, plus a standing instrument view on KRE |
| Forecasts | none | registered, dated calls on KRE itself, graded; REGINALD's bank thesis and `REG-T-01` stay REGINALD's |
| Output to TERRY | a memo on request | `INSTRUMENT_VIEW.md`, at most 4,000 B, in the WQ-696 fields (what the evidence implies, horizon, what would invalidate it, what is unknown, or "no implication" and why); TERRY builds a card or answers NO CARD |
| Consulting | not specified | a dated ASK in the research desk's inbox (doorbell if that desk is live), after reading that desk's own brief; the answer is the research desk's; the new desk never re-researches bank fundamentals and never edits another desk's file |
| Ladder class (DAEDALUS's `FLEET_MAP` class, not a roster section) | Utility | Market: it holds a view that can be wrong, so it needs resolving predictions and a dated falsification surface. Thin at launch: one predictions ledger, no convergence matrix, no TRADE file (TERRY's cards are the trade surface) |
| Roster seat (PROME's section) | "spawned as needed" | TIER-2, the section GIBBS, CYPHER and DEWEY sit in; no new roster class is proposed |
| Proof test, added rows | — | at least 1 instrument view answered by TERRY with a card or a reasoned NO CARD; at least 1 registered call |

**Conditions added:** construction stays TERRY's alone (no strikes, sizes or entry mechanics from the new desk); where the new desk and REGINALD publish the same metric they reconcile to one figure; the brief to REGINALD and the view to TERRY each say which read is the instrument's and which is the bank desk's, because the collection's own finding is that ETF strength does not show bank-credit health.

**What this does not fix (carried so it is not lost):** TERRY's QQQ record of 2026-08-04 found that the losses were "not coming from the analysis" and that four of five failure modes were a rule written and not followed. A desk with a better view improves the view and its grading; it does not change what happens at the order. That record is QQQ only and four months old.

**For Will, replacing section 6 item 3 and adding item 5:** 3. seat TIER-2, ladder class Market. 5. Is this the role: the new desk holds the instrument view and consults the research desks, and TERRY remains the only desk that constructs a trade?

**Amendment 1a (2026-12-02 13:08 ET, `date`; closes the gap PROME named on row 813, PROPOSED):** when the two desks disagree, TERRY takes the instrument call on KRE from the new desk; `REG-T-01` (KRE under 60 dollars) stays REGINALD's bank-stress trigger and is not a price forecast; the new desk's view page must carry REGINALD's current read and that trigger's state as named inputs, and a disagreement it cannot resolve goes on TERRY's card as two labelled reads for Will, never averaged and never silently picked.

## AMENDMENT 2 (2026-12-02 13:12 ET, `date`): a desk Will talks to, that notices patterns. PROPOSED

**Will, DAEDALUS's window, 13:12 ET 12/02 (prompt-hook clock), verbatim, the whole message:** *"To be clear I do want the agent to be able to converse with me notice patterns and trends.  Not merely just a tool"*

**Effect on the design:** it confirms a full desk with its own window, charter and memory (the roster-desk form, option A or B on WILL_QUEUE 813) and rules out the tool-class worker form for KRE. The worker-brief alternative in `design/2026-12-02_QQQ_KRE_SUBAGENT_ASSESSMENT.md` section 3 (form C) is withdrawn for KRE. His words are not yet a choice between A and B, a name, or approval of the folder move.

**Added to the charter draft:**

| Addition | Why |
|---|---|
| Will's own window is a first-class way to run the desk (`cd AGENTS/<NAME> && claude`); conversation with Will is a named function, beside the brief to REGINALD and the view to TERRY | his words |
| An observation log, one dated line per thing noticed (what, the figure, its date and source), appended every session | a session starts with no memory; a trend can only be noticed across sessions if each session's observations are written down |
| A short "patterns forming" section in STATUS: each pattern with its first-seen date and its count of observations; a pattern is stated as a pattern only with the count beside it | keeps "I noticed a trend" checkable; no new rule, the desk's own page |
| Set-up per `PROME/COMBINATION_WATCH.md` at build | existing fleet capability for small items that matter in combination (Will 11/05, WQ-622 A) |
| A forward view on material patterns: what it expects, why, the alternative, the horizon, what would change its mind | existing rule (Will 11/19, `USER.md`); no quota |
| When Will posts a capture with KRE lines, the desk may read the trades for pattern and give a forward view; no expiry reminders; position truth stays off-repo and the mirror stays PROME's | existing rules (`USER.md`, 11/27 and 10/20) |

---

## RULING — recorded 2026-12-02 13:23 ET (`date`)

**Will, DAEDALUS's window, 2026-12-02 13:16 ET (prompt-hook clock), verbatim, the whole message:** "1. A, 2. KREW, 3. COpy it over for now"

It answered three numbered asks in DAEDALUS's message just before it: 1 = A, B or C (WILL_QUEUE 813 as PROME re-cut it: A build with the instrument view, B archive only, C do not build); 2 = a name; 3 = may REGINALD's KRE research folder be moved to the new desk.

| Item | Ruled | Effect on this proposal |
|---|---|---|
| WILL_QUEUE 813 | A | build per §1 to §5 with Amendments 1, 1a and 2 |
| Name | KREW | every `<NAME>` above reads KREW |
| Folder | COPY, "for now" | **supersedes the "move, do not copy" condition in §2.** REGINALD's `research/KRE/` stays in place as the frozen original; KREW holds the working copy. A later move is a new ask to Will, not implied |

Build record: `builds/KREW_BUILD_2026-12-02.md`.

