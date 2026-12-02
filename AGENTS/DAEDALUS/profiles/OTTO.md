# Agent Profile — OTTO

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md` (521 lines), `STATUS.md` (136 lines) · by head and structure: `LAST_COMPLETION.md`, `MEMORY.md`, `LESSONS.md`, `MAINTENANCE.md`, `STALE_PUNCHLIST.md`, `NEXUS_BRIEF.md`, `TRADE.md`, `thesis/THESIS.md` (header, sections, invalidation and break condition), `thesis/CHANGELOG.md` (headings), `thesis/PREDICTIONS.tsv` (header, state counts, every row's ID, date and status), first lines of every `workbook/` and `docket/` file, `workbook/LEDGER_GLOB`, `docket/WINTERKORN_MEMORY.md` (headings), `scripts/boot.py` (docstring, boot sequence, keyword filter, hand-off check), `scripts/predictions_due.py` (docstring, rc and marker), `panel_10d.py` and `shelf_halt_monitor.py` (argument and write guards only), `research/2026-12-02_break-rule/DRAFT.md` (head), `PROME/registry/READS.tsv` OTTO rows · listed only: `inbox/`, `archive/`, `research/`, `sources/`, `outbox/`, `STATUS_COLD.md`, `workbook/ML.tsv`, `thesis/PREDICTIONS_ARCHIVE.md`, `docket/WINTERKORN.md`, `catalyst_countdown.py`, `severity_divergence.py`.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the Startup Protocol step set changes (today: pull, STATUS, LAST_COMPLETION, MEMORY, LESSONS, PREDICTIONS scan via boot.py, calendar scan, R1 corrections check, inbox census, report) · (T3) the set of root-level files changes, `TRADE.md` loses its FROZEN line 3, or the THESIS `### Thesis break condition` heading is replaced (the WQ-807 draft going live) · (T4) the check labels `boot.py` grades (boot sequence and hand-off surfaces) change · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} O=AGENTS/OTTO && echo "T1 $(git show $R:$O/CLAUDE.md | grep '^## ' | cut -c4-22 | tr '\n' '|')" && echo "T2 $(git show $R:$O/CLAUDE.md | sed -n '/^## Startup Protocol/,/^### INBOX Processing/p' | grep -oE '^[0-9]+[ab]?\. \*\*[^*]{0,28}' | tr '\n' '|')" && echo "T3 $(git ls-tree --name-only $R $O/ | sed 's#.*/##' | tr '\n' ' ') trade=$(git show $R:$O/TRADE.md | sed -n 3p | cut -c1-16) break=$(git show $R:$O/thesis/THESIS.md | grep -c '^### Thesis break condition')" && echo "T4 $(git show $R:$O/scripts/boot.py | grep -oE '^    \("[A-Za-z_ -]+"' | cut -d'"' -f2 | tr '\n' '|')"`
*Values at cutoff:* T1 = 16 headings, Identity to Glossary · T2 = 0, 1, 2, 3, 3a, 4, 5, 5a, 5b, 6 · T3 = 13 root files plus 10 folders (files: CLAUDE, EDGAR_8K_MONITOR, LAST_COMPLETION, LESSONS, MAINTENANCE, MEMORY, NEXUS_BRIEF, RESEARCH_STATUS, STALE_PUNCHLIST, STATUS, STATUS_COLD, TRADE, board_log.tsv), trade=`> **FROZEN 2026-`, break=1 · T4 = Predictions Due, Catalyst Countdown, STATUS pointer, LAST_COMPLETION top, MEMORY LAST SESSION.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | auto industry fraud and stress: subprime auto lending, ABS, supply-chain invoice fraud, related-party manipulation | CLAUDE:10, :13 |
| Class | Market, Tier-2 (FLEET_MAP row `ROSTER:tier2`) | FLEET_MAP `OTTO` row |
| Theses | Primary "The Cockroach" (4 confirmed cases + Carvana carve-out); Secondary "The Invisible Exit", an unverified hypothesis | CLAUDE:61-62; STATUS:15-17 |
| Current state | fraud leg 🔴🔴; both systemic legs DISCONFIRMED (funding 7/4, bank contagion 8/14); convergence 32/50, 21 points one root | STATUS:3, :48 |
| Canonical thesis | `thesis/THESIS.md` v1.6 (2026-11-05) | THESIS:3; STATUS:13 |
| Sub-agent | WINTERKORN, docket steward, spawned at ≥7 days since last run plus T-3 pre-hearing; never commits | CLAUDE:336, :338 |
| Routing | signals via WALTER (`SIG-OTTO-WALTER-*`, committed by OTTO); direct packets only to answer a desk's own ASK | CLAUDE:328 |
| Trade | no book; TRADE.md FROZEN 2026-07-04; ideas go to TERRY | TRADE:3; CLAUDE:382 |

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 13 | 429,508 | charter, STATUS + STATUS_COLD, hand-off trio, LESSONS, logs, NEXUS_BRIEF, TRADE, `board_log.tsv` |
| `thesis/` | 5 | 272,347 | THESIS, THESIS_HISTORY, CHANGELOG, PREDICTIONS.tsv, PREDICTIONS_ARCHIVE |
| `workbook/` | 19 | 464,933 | ML (live, append-only), PANEL_10D (live, script-written), HOLMAN_MONTHLY (live); VX, VX_HISTORY, FLOW, KB, ABS_ISSUANCE, EXTENSION_PROXY, SHELF_ACTIVITY, CROSS_AGENT_LOG FROZEN; six `STATUS_archive_2026*.md`; `LEDGER_GLOB` |
| `docket/` | 5 | 374,337 | CATALYSTS (+ archive), WINTERKORN spec, memory, memory archive |
| `scripts/` | 6 | 120,104 | boot, predictions_due, catalyst_countdown, panel_10d, severity_divergence, shelf_halt_monitor |
| `registry/` | 1 | 2,550 | `corrections_receipts.tsv` |
| `outbox/` | 2 | 11,944 | `delivered/` only |
| `inbox/` | 159 | 422,247 | 1 top-level packet (DEWEY 12/02) and 3 WALTER cards unprocessed; 87 + 68 processed |
| `research/` | 405 | 40,458,516 | dated research folders, incl. `WAL/` and the break-rule draft |
| `sources/` | 2 | 213,700 | Gotham CVNA reports (text) |
| `archive/` | 68 | 1,085,293 | retired files and stubs |

Key sizes: `CLAUDE.md` 47,079 B (94% of the 50,000 B charter ceiling) · `STATUS.md` 23,609 B (72.5% of 32,550 B) · `STATUS_COLD.md` 204,046 B · `THESIS.md` 75,756 B · `PREDICTIONS.tsv` 85,913 B (22 rows) · `CATALYSTS.tsv` 101,581 B · `WINTERKORN_MEMORY.md` 32,200 B · `ML.tsv` 287,062 B. All four TSVs checked carry 0 CR bytes (LF).

| Question | Read |
|---|---|
| Current judgment | STATUS:3, :5 pointer, :136 BOTTOM LINE |
| Thesis and kill | THESIS:38-69 (risk table, break condition); CLAUDE:479-496 |
| Convergence | STATUS:31-49 |
| Predictions | `thesis/PREDICTIONS.tsv`; STATUS:102-117 mirror |
| Dated events | `docket/CATALYSTS.tsv`; STATUS:74-98 twin |
| Hand-off | LAST_COMPLETION:1-7; MEMORY:38, :45 |
| Structural history | MAINTENANCE.md (newest `###` entries first) |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | THESIS.md (377 lines, 11 `## ` sections); STATUS:11-27 mirror | two theses + Carvana carve-out, conviction decomposed, 7-stage transmission chain | yes |
| Convergence / scoring | STATUS:31-49 | universal table: score 1-5 = source cell colour, Independence column, roots A-F, composite as arithmetic | yes |
| Invalidation / exit | THESIS:38-69, :132, :229-237; CLAUDE:479-496 | risk table with MATERIALIZED stamps; three-leg break condition (defect acknowledged at THESIS:67; replacement DRAFT under WQ-807); SDT falsifier | yes, with a known defect |
| Thresholds | CLAUDE:459-473 (static single-metric); STATUS dashboard composite governs | 🟡/🟠/🔴 per metric; recovery on the deep-subprime 10-D panel | yes |
| Predictions | `thesis/PREDICTIONS.tsv` 9 columns incl. `Invalidation` | 22 rows: 6 OPEN, 1 STUCK, 1 NEEDS_VERIFY, 9 FALSIFIED, 5 CONFIRMED; confidence history inline | yes |
| Cross-agent routing | CLAUDE:299-330; NEXUS_BRIEF (Tier-2 opt-in) | trigger table → WALTER; board_log one row per consumed packet | yes |
| Instruments | `panel_10d.py` (sole writer of PANEL_10D), `severity_divergence.py` (SDT), `shelf_halt_monitor.py` | live EDGAR 10-D panel, 9 deals, 3 tiers | yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `thesis/THESIS.md` § Thesis break condition (:64-69) | primary Cockroach thesis: all of (a) 18+ months no new case, (b) 2022 deep-subprime CNL fails to cross 25%, (c) recovery >35% | THESIS:3 `**Version:** 1.6 (2026-11-05, s041; …` | prose amendment in place (THESIS:67); no token. Replacement in `research/2026-12-02_break-rule/DRAFT.md` is NOT live (its :3) |
| `thesis/THESIS.md` § RISK FACTORS / INVALIDATION (:38-49) | per-leg conviction cuts (Carvana −40%, pattern −30%, contagion −25%, Invisible Exit −30%) | THESIS:3 version line | Prob cell rewritten `**MATERIALIZED (Jul 4)**` / `MATERIALIZED (2026-08-14)` |
| `thesis/THESIS.md` § falsify Primary / Secondary, SDT (:132, :229, :237) | primary pattern utility; secondary via Severity-Divergence Test | THESIS:3; SDT run dates in rows | SDT verdict CONFIRM / REFUTE / NO VERDICT; OTTO-35 tracks it |
| `CLAUDE.md` § Invalidation Framework (:479-496) | weaken/strengthen table, pointer twin of THESIS | CLAUDE:3 `**Version:** 3.3 \| **Updated:** 2026-12-02` | `✅ met, applied THESIS v1.6, 2026-11-05` (CLAUDE:485) |
| `thesis/PREDICTIONS.tsv` | each OTTO-NN via its `Invalidation` column | `Made_Date`, `Resolve_Date`; dated confidence `[YYYY-MM-DD]` | Status token CONFIRMED / FALSIFIED / STUCK / NEEDS_VERIFY |
| `STATUS.md` § CONVERGENCE MATRIX (:35-47) | vector scores, via the ↑/↓ trigger column | STATUS:3 `**Last Updated:** 2026-12-02 (s055, …` | score change with rewritten arithmetic (STATUS:48) |
| `STATUS.md` Signal Triggers (:119-124) and CLAUDE:311-322 | outbound signal conditions (recovery <28%, Carvana 10-K) | in-cell dates | `✅ FIRED 9/2; ✅ RE-FIRED 11/05` |
| `thesis/CHANGELOG.md` | record of pivots, not a kill rule | newest `### 2026-12-01 — s051 …` (CHANGELOG:16) | Was → Is entry |
| `TRADE.md`, `workbook/VX.tsv`, `FLOW.tsv` | nothing: FROZEN | TRADE:3; VX:1; FLOW:1 | do not scan as live |

## 4. Deviations from standard (+ why)

| Deviation | Evidence | Verdict |
|---|---|---|
| Break condition cannot fire on what happened (systemic legs died without it); acknowledged in place, replacement in DRAFT under WQ-807 A, read 2 failed with 7 blocking items, owed by 12/08 | THESIS:67; DRAFT:3; FLEET_MAP row | debt, in owner's lane, dated |
| Charter thresholds run cooler than STATUS (4 cases = 🟡 in CLAUDE, 🔴 in STATUS); STATUS declared operative | CLAUDE:463-464; STATUS:37 | by design |
| 🔴🔴 double-red severity beyond the root 4-state key | STATUS:3 | local richness, keep |
| Exit bounds calendar-dated, not session-counted | PREDICTIONS `Resolve_Date`; CATALYSTS | adapted, not debt |
| Closeout order crosses boot order (catalysts swept before predictions resolved) | CLAUDE:134-136 | deliberate |
| OTTO-10 NEEDS_VERIFY with Resolve_Date 2026-09-30 passed; re-grade ~12/15 | PREDICTIONS row OTTO-10; STATUS:113 | carried with reason; boot flags it as unresolved non-OPEN (predictions_due:144) |
| PREDICTIONS.tsv rows average about 3.9 KB; a hand read exceeds one read (changelist item 11, DEFERRED, no fix agreed) | `PREDICTIONS.tsv` 85,913 B / 22 rows; changelist :55 | debt, open |
| TRADE.md correction banner has glued words ("correction2026-10-19", "historical$6B/October2027") | TRADE:5 | debt (Output Canon) |
| STATUS leans on `STATUS_COLD.md` (204 KB, not a boot read) by section pointer | STATUS:7, :15, :23 | by design; hot wins |
| WINTERKORN_MEMORY 32,200 B, 98.9% of the read cap, read whole by WINTERKORN | READS.tsv:758 (88,625 B on 12/01) | at the edge |

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why it matters | Evidence |
|---|---|---|---|
| 1 | Hand-off headings: STATUS pointer `> **sNNN`, LAST_COMPLETION `## COMPLETION — OTTO — … (sNNN`, MEMORY `## LAST SESSION — sNNN` | `boot.py` regexes them; a changed heading grades Hand-off Agreement FAIL | boot.py:124-128, :137 |
| 2 | `END OTTO …` completion markers in predictions_due and catalyst_countdown | boot grades on marker present, not rc; marker absent = FAIL | boot.py:61-62; predictions_due:170 |
| 3 | `boot.py` keyword filter and sticky RECENTLY FIRED / IMMINENT sections | child alert lines without 🔴/🟠/OVERDUE/IMMINENT/`OPEN \|` are hidden at boot | boot.py:222-225, :237 |
| 4 | `predictions_due` rc 1 = overdue found, rc 2 = error | not a failure; boot depends on it | predictions_due:118-120 |
| 5 | FROZEN first lines of workbook ledgers; `LEDGER_GLOB` names the scanned set | `ledger_staleness` reads the banner; VX is a partial freeze (Current_Value dead) | VX:1; SHELF_ACTIVITY:1; LEDGER_GLOB:5, :9 |
| 6 | `HOLMAN_MONTHLY.tsv` header `Last real data refresh:` | the live ledger's vintage clock; feeds matrix V2 | HOLMAN:1; CLAUDE:278 |
| 7 | PANEL_10D written ONLY by `panel_10d.py`; script refuses unknown flags | hand edits break the panel; a bare unknown flag used to trigger a full refresh | CLAUDE:279; panel_10d:705-707 |
| 8 | `shelf_halt_monitor.py` writes fresh readings only under `research/` | SHELF_ACTIVITY is FROZEN | shelf_halt_monitor:218 |
| 9 | Convergence score = the named source cell's colour; composite as arithmetic | no fresh judgment scores | STATUS:33; CLAUDE:144-146 |
| 10 | Canonical ↔ mirror pairs: CATALYSTS ↔ CRITICAL TIMELINE, PREDICTIONS ↔ STATUS block, THESIS ↔ STATUS § THESIS | event/claim set must match | CLAUDE:202-205 |
| 11 | WINTERKORN owns CATALYSTS and its memory; CALIBRATION is OTTO-owned | ownership split | CLAUDE:283-285 |
| 12 | Recovery trigger re-fires only on a new crossing or a clear | a continuing reading is a level update | CLAUDE:320 |
| 13 | WALTER drops committed by OTTO at authoring | uncommitted packet never arrives | CLAUDE:224-227 |
| 14 | OTTO-04 resolution convention Will-ratified (blended Fitch measure) | do not "fix" the metric | PREDICTIONS row OTTO-04 |
| 15 | NEXUS_BRIEF rewritten only when owed; protect CROSS-DOMAIN and CALIBRATION | Tier-2 opt-in schema | CLAUDE:194, :196-197 |
| 16 | 3-log split: CHANGELOG analytical, MAINTENANCE structural, STALE_PUNCHLIST forward | don't merge | CLAUDE:267-268, :291 |
| 17 | TSVs are LF | never "restore" CRLF | 0 CR bytes, four TSVs |

Old-profile items that are **dead**: "INBOX not processed on normal spawns" (reversed by WQ-802 A, CLAUDE:114); stub scripts `extension_proxy` / `abs_issuance` (archived 10/14, CLAUDE:282); disagreeing version stamps (both v3.3, CLAUDE:3, :521); SHELF_ACTIVITY "FROZEN + EVENT-DRIVEN" (FROZEN only, SHELF_ACTIVITY:4); WINTERKORN "weekly Tue" (≥7 days, measured by boot.py); STATUS at 99.8% of cap (now 72.5%); "20 rows, 11 OPEN"; old §7 grade table.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (row dated 2026-12-02, after this cutoff). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1); charter bytes against 50,000 B |
| L1 current judgment | STATUS:3, :5, :136 |
| L2 logging | `workbook/ML.tsv` (append-only); PREDICTIONS `Made_Date` |
| L3 convergence | STATUS:31-49 |
| L3 exit rules | THESIS:38-69; DRAFT (not live) |
| L3 predictions resolving | PREDICTIONS Status column; OTTO-36 FALSIFIED 12/01 (CHANGELOG:16) |
| L3 dated falsification | § 3b rows |
| L4 trade leg | TRADE:3, :10 (FROZEN with plain-text unfreeze condition) |
| L4 signals flowing | CLAUDE:311-330; `board_log.tsv`; WALTER `SIG-OTTO-WALTER-*` files |
| L5 clean closeouts | LAST_COMPLETION:1-7; MEMORY:38; boot.py Hand-off Agreement; commit `563c6ce821` (Will-caught repair) |
| L5 mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

1. **Break rule**: whether the WQ-807 replacement is encoded or withdrawn decides the exit-rules leg; nothing live changed at the cutoff.
2. **Not opened**: `STATUS_COLD.md`, `ML.tsv` rows, `CHANGELOG.md` bodies, `PREDICTIONS_ARCHIVE.md`, `WINTERKORN.md`, `catalyst_countdown.py`, `severity_divergence.py`, `EDGAR_8K_MONITOR.md`, `RESEARCH_STATUS.md`, NEXUS_BRIEF body, `research/WAL/`, every inbox packet. Signals-flowing was not re-verified at WALTER.
3. **Not verified**: `ledger_staleness.py` handling of `VX_HISTORY` (old "name-exempt" claim); whether `LEDGER_GLOB` is honoured as written; STALE_PUNCHLIST open items beyond the list.
4. **After the cutoff**: four packets (1 DEWEY, 3 WALTER) were unprocessed at the cutoff; FLEET_MAP's L5 condition needs two closeouts after the 12/02 hand-off check.
5. `upgrades/OTTO_CARD.md` not checked.
