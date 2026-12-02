# Agent Profile — HAWK

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `thesis/FALSIFICATION.md` (section list, K table, §4, §6, §7, §EURMIL head), `thesis/PREDICTIONS.tsv` (tally line, header, state counts, OPEN rows), `workbook/FLOW.tsv`, `VX.tsv`, `CATALYSTS.tsv` (IDs, states), `KB.tsv` (last row), `SCRATCH.md`, `NEXUS_BRIEF.md`, `LESSONS.md` (entry list), `FILES.md`, `SOURCES.md`, `MEMORY.md`, `STATUS_COLD.md`, `domain/europe-rearm/LADDER.md`, both aggregates, frozen-file banners (`TRADE.md`, `LAST_COMPLETION.md`, `DECK_EVIDENCE.md`, `CALENDAR.md`, `OUTBOX.md`, `workbook/EXIT_PROTOCOL.md`, `thesis/THESIS.md`, `thesis/CHANGELOG.md`), `scripts/derived_freshness.py` docstring, refusal guards in the six frozen scripts, `PROME/ROSTER.md:71`, `AGENTS/_NETWORK.md` HAWK edges, `PROME/registry/READS.tsv` (grep) · listed only: `archive/`, `audits/`, `research/`, `proposals/`, `design/`, `domain/sources/`, `inbox/**/processed/`, `outbox/`
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes (md5 prefix at cutoff `b7c5eabb`); (2) the boot read set changes (at cutoff: `STATUS.md`, `SCRATCH.md`, `LESSONS.md`, both sibling `NEXUS_BRIEF.md` files, plus the scoped `thesis/PREDICTIONS.tsv` slices); (3) the `thesis/` file set changes, or `thesis/FALSIFICATION.md` gains a FROZEN banner; (4) the charter's no-book line ("HAWK holds no trade book") disappears · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)/AGENTS/HAWK" && (grep '^## ' CLAUDE.md | md5sum | cut -c1-8; grep -oE '^[0-9]+\. Read `[^`]+`' CLAUDE.md | tr '\n' ' '; echo; ls thesis/ | tr '\n' ' '; echo; head -3 thesis/FALSIFICATION.md | grep -c FROZEN; grep -c 'holds no trade book' CLAUDE.md)`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Cross-war geopolitical synthesis plus a dormant geopolitical book (Taiwan Strait, Venezuela, US-China trade war, Suez/Malacca, European military posture, sanctions regime) | `CLAUDE.md:3`, `:104` |
| Class | Market (FLEET_MAP row: L4 / H, last scored 2026-12-02); roster row active | `FLEET_MAP.tsv`; `PROME/ROSTER.md:71` |
| Three jobs | (a) reconcile OSPREY (Russia/Ukraine) and FALCON (Iran/Gulf) reads with no double count; (b) own the oil-decoupling thesis, canonical home FLOW-HAWK-19, and the war-risk/shipping/shadow-fleet-enforcement synthesis; (c) re-sweep the dormant book | `CLAUDE.md:4`, `:14` |
| Method | Reconcile by belligerent dyad, not by agent-theater (KB-HAWK-238); STATUS is pointers plus reconciliation deltas, not an event log | `CLAUDE.md:29-30` |
| Trade book | None by charter; trade-assessment line in STATUS (WQ-696) hands tradeability to TERRY | `CLAUDE.md:18`; `STATUS.md:77-79` |
| Oil boundary | Prices, storage, tankers are BRENT's; acute 🔴 theater signals go sibling → BRENT direct, HAWK copied | `CLAUDE.md:8`, `:133` |
| Topology | In: OSPREY, FALCON, YURI, BARON, WALTER. Out: BRENT (reconciled oil-risk read), VULCAN (Taiwan chip chokepoint), MIDAS (PGM) | `_NETWORK.md:115-122`, `:134`, `:150`, `:166`, `:184` |
| Live state at cutoff | STATUS header dated December 1; a December 2 block exists, cut short by the machine switch with four closeout items not done | `STATUS.md:3`, `:5`, `:13` |

## 2. File anatomy

Tracked at cutoff: 902 files, 13,146,801 B (`git ls-tree -r -l 46bee4f26c AGENTS/HAWK/`).

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| (root) | 15 | 390,842 | `CLAUDE.md` 18,683 B, 149 lines (37% of the 50,000 B charter ceiling); `STATUS.md` 21,202 B, 104 lines (65% of 32,550 B); `SCRATCH.md` 5,057; `LESSONS.md` 10,116 (14 dated entries); `NEXUS_BRIEF.md` 8,110; `MEMORY.md`; `SOURCES.md` (not boot-read); `FILES.md` 26,951 (lifecycle inventory); `board_log.tsv` 212,224 (live disposition log); `STATUS_COLD.md` (verbatim 8/22 history); frozen `TRADE.md`, `LAST_COMPLETION.md`, `DECK_EVIDENCE.md`, `CALENDAR.md`, `OUTBOX.md` |
| thesis/ | 9 | 235,650 | `FALSIFICATION.md` 43,377 B (live; 133% of 32,550 B); `PREDICTIONS.tsv` 103,699 B (never read whole); `PREDICTIONS_ARCHIVE.md`; `HAW-19_CONSOLIDATION.md`; Canada pre-registered read and HAW-21 adjudication (history); frozen `THESIS.md`, `CHANGELOG.md`, `TIMELINE.md` |
| workbook/ | 12 | 807,961 | `KB.tsv` 587,754 B (last row KB-HAWK-581, 12/02); `VX.tsv` 90,624 B (11 rows); `FLOW.tsv` 45,128 B (8 rows, FLOW-HAWK-10..21); `CATALYSTS.tsv` 34,290 B; `SCHEMA.tsv`; frozen `EXIT_PROTOCOL.md`, `BOOT_LOG.md`, `PRICE_BREACHES.tsv`, `POLITICAL_SUSTAINABILITY_MODEL.md`, two pre-split STATUS archives |
| domain/ | 53 | 8,582,119 | `energy-strikes/CROSS_WAR_SUMMARY.md` and `war-risk/CROSS_THEATER_WAR_RISK.md` (regenerate-only aggregates); `europe-rearm/LADDER.md`, `INCURSIONS.tsv`, `README.md`; `sources/` raw (listed only) |
| scripts/ | 8 | 77,942 | `derived_freshness.py` (sole live checker); six frozen legacy scripts that refuse with rc 2; `PLAN.md` |
| design/ | 7 | 58,127 | `BOOT_REFERENCE.md` (split history, on demand); `WORKBOOK_REFERENCE.md`; `VX_GUARDS_AND_CODIFICATION.md`; drafts |
| registry/ | 2 | 11,473 | `corrections_receipts.tsv`; `derived_inputs.json` (aggregate fingerprints) |
| inbox/ | 663 | 1,894,573 | mostly processed; 5 unprocessed WALTER cards dated 2026-12-02 at cutoff |
| outbox/ | 45 | 160,139 | dated packets; delivered copies |
| archive/ | 18 | 247,958 | verbatim STATUS, LESSONS, FALSIFICATION-review and aggregate rotations (listed only) |
| audits/ · research/ · proposals/ | 30 · 30 · 8 | 337,257 · 270,979 · 67,432 | listed only |
| memory/ · templates/ | 1 · 1 | 2,228 · 2,121 | `templates/SCRATCH.template.md` (closeout step 14) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling |
|---|---|---|
| Thesis structure | `workbook/FLOW.tsv` FLOW-HAWK-19 (decoupling), -20 (Gulf → Taiwan buffer tail), -21 (tanker index → equity) | Thesis lives in FLOW rows, not a thesis doc; `thesis/THESIS.md` is frozen pre-split |
| Current judgment | `STATUS.md:55-75` "Reconciliation, December 1 — current read" | Per-owner table, double-count check `:69`, combined oil-risk read `:71`, war-risk aggregate `:73`, next falsifiers `:75` |
| Convergence / scoring | None by design | Owner legs restated, never summed; double-count check is the discipline |
| Invalidation / exit | `thesis/FALSIFICATION.md` | K table (K1, K2), §3 transit falsifier, §4 dormant gates, §5 coupling ladder, §7 stated non-coverage, §EURMIL E1–E6 |
| Thresholds | `STATUS.md:39-52` "Decisions and thresholds (top)"; dormant bands in `VX.tsv` | Gates stated as band transitions (`FALSIFICATION.md:111`) |
| Predictions | `thesis/PREDICTIONS.tsv`; summary `FALSIFICATION.md:162-176` | HAW-NN from HAW-18; tally 7 CONFIRMED / 9 FAILED / 1 PARTIALLY / 1 VOIDED / 2 REHOMED / 1 DEFECTIVE-INSTRUMENT / 5 OPEN |
| Dated obligations | `workbook/CATALYSTS.tsv` | 20 PENDING rows; 6 carry dates before 12/02 (rows dated 9/09, 9/11 ×2, 9/30, 11/01, 11/09) |
| Cross-agent routing | `CLAUDE.md:118-133` send table; `NEXUS_BRIEF.md` | Brief rewritten only when a figure, threshold or send changed (WQ-719 A) |
| Bottom line | Rule `CLAUDE.md:139`; instance `STATUS.md:96` | Dated paragraphs, newest first |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/FALSIFICATION.md` §1 K1 (`:43`) | FLOW-HAWK-19 branch (c): a willingness step with no crude transmission over 5 settles | `:11` "**Refreshed: 2026-12-01** (prior 11-29, …" | Status cell of the K row (currently "UNMEASURED") plus a dated review line at the file head |
| `thesis/FALSIFICATION.md` §1 K2 (`:44`) | FLOW-HAWK-19 branch (a): irreversible crude capacity loss repriced on supply | same `:11` | Status cell "PARTIAL COVERAGE ONLY"; K2 successor withdrawn by Will (WQ-698, `STATUS.md:47`) |
| `thesis/FALSIFICATION.md` §4 (`:109-127`) | Dormant VX row bands, one gate per row | same `:11` | Mark cell of the §4 row; VX row mark; Will/PROME rule any RED promotion (`CLAUDE.md:65`) |
| `thesis/FALSIFICATION.md` §EURMIL (`:190`) | VX-HAWK-EURMIL-01 claim, tests E1–E5 | same `:11`; native 14-day check in `domain/europe-rearm/LADDER.md:3` "Reviewed October 25, 2026; …" | ORANGE → RED on E1 (Article 4 request) |
| `thesis/PREDICTIONS.tsv` OPEN rows (`:45-49`) | HAW-22 (resolves 12/22), HAW-23..26 (12/31) | `:2` "RESOLVED + REGISTERED 2026-11-06 …" | Status column set to CONFIRMED / FAILED / PARTIALLY / EXPIRED, with Date_Resolved and Outcome (`CLAUDE.md:89`) |
| `workbook/FLOW.tsv` FLOW-HAWK-21 (`:10`) | Tanker index → equity transmission; WQ-772 terms A1/B2 | Notes cell (encoded 12/01, `STATUS.md:44`) | Q3 NOT MET recorded in Notes; Q4 prints graded Jan–Feb 2027 |

K3 (level-vs-willingness) is not a kill row: it is declared untestable in §7 (`FALSIFICATION.md:180`). `workbook/EXIT_PROTOCOL.md` is frozen and must not be scanned as live (`:3`).

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| No trade book; L4 trade leg read through TERRY's NO CARD on HAWK's read | Equivalent (no-book reading A) |
| Thesis in FLOW rows, falsification in one derived file, no thesis doc | Equivalent; better for a synthesis desk |
| No convergence score | Better by design: a composite would double count siblings |
| `FALSIFICATION.md` 43,377 B exceeds 32,550 B and is re-read whole at closeout 13b (`CLAUDE.md:69`); HAWK has 0 rows in `PROME/registry/READS.tsv` | Debt: read-cap applicability undeclared |
| `FALSIFICATION.md:5` size banner still says "34,306 B as of 2026-09-18" | Debt: stale self-description |
| `derived_freshness.py:4` names readers "boot 6a-3 and closeout 13b"; the charter records fingerprints at 13a-2 (`CLAUDE.md:68`) | Debt, minor: docstring pointer drift |
| `CATALYSTS.tsv` holds 6 PENDING rows dated before the cutoff | Debt: owed-list not current |
| STATUS header (`:3`) dated December 1 under a December 2 block (`:5`) | Debt: closeout tail unfinished (`:13`) |
Changed since the prior body: the explicit-read boot step (`CLAUDE.md:41`) and root 1b–1e citation (`:72`) now exist.

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence |
|---|---|---|
| 1 | Never read `thesis/PREDICTIONS.tsv` whole; scoped slices only; HAW-01..17 frozen; never trim rows | `CLAUDE.md:47-50` |
| 2 | Provenance IDs never renamed at the siblings (VX/FLOW/KB/HAW); KB writes 224+ only | `FLOW.tsv:1`; `VX.tsv:2`; `CLAUDE.md:64` |
| 3 | Aggregates regenerate-only; record fingerprints only after both are reconciled, never to hide drift | `CLAUDE.md:66-68` |
| 4 | Frozen legacy scripts stay unwired; all six now refuse direct execution with rc 2 | `CLAUDE.md:147`; `scripts/boot.py:211-212` |
| 5 | Frozen chains (TRADE, CALENDAR, OUTBOX, EXIT_PROTOCOL, THESIS, CHANGELOG, TIMELINE, DECK_EVIDENCE, LAST_COMPLETION) are history; never execute or refresh | `CLAUDE.md:147`; each file's banner |
| 6 | VX is eyeball-graded by declaration; 11 rows including SUPERSEDED CEASEFIRE, which is excluded from scheduling; a VX count change edits the charter count | `VX.tsv:1`; `CLAUDE.md:55` |
| 7 | EURMIL's 14-day native check is separate from VX's 45-day backstop; search date never replaces evidence date | `CLAUDE.md:54` |
| 8 | K2 successor is withdrawn by Will (WQ-698); a barrels-lost source later is a new question through PROME, not a reopening | `STATUS.md:47` |
| 9 | "A CONFIRM on this letter is a claim about what was DISCLOSED, never about capacity" (HAW-22) travels with the row | `STATUS.md:45`; `FALSIFICATION.md:44` |
| 10 | NEXUS_BRIEF rewritten only on a changed figure, threshold or send (WQ-719 A, WQ-721 A) | `CLAUDE.md:71` |
| 11 | Prices are BRENT's; HAWK cites, never keeps its own copy | `CLAUDE.md:8`, `:90` |

Old items dead: "boot.py would append to frozen BOOT_LOG" (it now refuses, item 4); "TRADE-01 hits 45d backstop 10/25" (MOFCOM No. 59 extends to 2027-01-27, `STATUS.md:86`); WQ-470 qualifier "after 10/27" (C3 graded 11/27, `STATUS.md:43`).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (HAWK row: L4 / H, last scored 2026-12-02). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0–L2 structure, live state, accruing record | `CLAUDE.md:36-72`; `STATUS.md:1-13`; `KB.tsv` last row; `CATALYSTS.tsv` states |
| L3 convergence (dormant bands) | `VX.tsv`; marks `STATUS.md:83` |
| L3 exit rules | `FALSIFICATION.md:37-65`, `:109-127` |
| L3 predictions resolving | `PREDICTIONS.tsv:2` tally; `STATUS.md:45-48` |
| L3 dated falsification | `STATUS.md:44-46`; `FALSIFICATION.md:162-176` |
| L4 trade leg | `CLAUDE.md:18`; `STATUS.md:77-79`; TERRY NO CARD (fea86b6efe, per reader E) |
| L4 signals flowing | `NEXUS_BRIEF.md:3-6`; OSPREY C3 kill from HAWK's limb-2 grade (`STATUS.md:43`) |
| L5 clean closeouts | `STATUS.md:13` (not-done list); header `:3` vs block `:5` |

Upgrade card: `upgrades/HAWK_CARD.md` (not opened this pass).

## 7. Open questions / comprehension gaps

- Not read: raw `domain/sources/`, `audits/`, `research/`, `proposals/`, processed mail, `archive/` bodies; FALSIFICATION §2, §3, §5 and §EURMIL bodies beyond their heads; individual PREDICTIONS letters; VX and FLOW cells beyond IDs.
- Not verified: whether `war_monitor.py`'s old escalation-branch defect survives (the old profile's `int("5-10")` claim; only a `"D +5-10%"` string found at `:192`); whether `FILES.md` matches the tree beyond the rows checked.
- Five WALTER cards dated 12/02 sat unprocessed at the cutoff; their content is unknown here.
- The TERRY NO CARD commit (fea86b6efe) is cited from reader E, not opened.
- Ownership of the read-cap question for `FALSIFICATION.md` (declare a non-whole read in READS, or rotate) is HAWK's and PROME's; this profile does not settle it.
