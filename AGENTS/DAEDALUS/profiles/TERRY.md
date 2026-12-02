# Agent Profile — TERRY

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `AGENTS/TERRY/CLAUDE.md`, `AGENTS/TERRY/STATUS.md` · by head and structure: `RISK_RULES.md` (all headings, Non-Negotiables 1 to 8, findings 1 to 13, construction index 14 to 23), `RISK_RULES_CONSTRUCTION.md` (head, rule list), `RISK_SCORING.md` (sections), `CLOSEOUT.md` (sections, :55, :79), `TRADE_CARD_TEMPLATE.md` (sections), `POSTMORTEMS.md` (head, :440), `README.md`, `MEMORY.md`, `REG-T-02_FIRE_PROCEDURE.md`, `GATE-TERRY-007_GRADING_PROCEDURE.md`, `qqq/README.md`, `setups/INDEX.md` (head), ledger headers (`SETUPS.tsv`, `PAPER_BOOK.tsv`, `CARD_LEDGER.tsv`, `CALIBRATION.tsv` with its 10 rows by state, `SIGNALS.tsv`, `board_log.tsv`, `daytrading/LEDGER.tsv`), `workbook/LEDGER_GLOB`, docstrings of `scripts/boot.py` and `scripts/ledger_sweep.py`; outside the desk: `PROME/ROSTER.md` (TERRY row and note), `PROME/GATES.tsv` (TERRY rows), `PROME/DOCKET.tsv:1373`, FLEET_MAP row · listed only: `archive/`, `research/`, `inbox/processed/`, `outbox/delivered/`, `setups/` card bodies, `options/`, `daytrading/` bodies, other scripts.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes (today: CONTRACT · IDENTITY · HARD BOUNDARIES · PRIMARY PRODUCT: TRADE CARD · MODES · BOOT · WRITE-BACK · KEY FILES · TERRY STANDARD) · (T2) the set of files the BOOT section tells TERRY to read changes (today: STATUS, RISK_RULES, RISK_SCORING, CHART_OPTIONS_WORKFLOW, TRADE_CARD_TEMPLATE, RISK_RULES_CONSTRUCTION, TRADE_BOOK, SETUPS.tsv) · (T3) the numbering of any of `RISK_RULES.md`'s cited lists changes (today: Non-Negotiables 1 to 8, break-test 1 to 2, findings 1 to 13, construction index 14 to 23) · (T4) the class cell in FLEET_MAP or TERRY's ROSTER section changes, or `daytrading/LEDGER.tsv` loses its FROZEN banner · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} && echo "T1 $(git show $R:AGENTS/TERRY/CLAUDE.md | grep '^## ' | cut -c4-30 | tr '\n' '|')" && echo "T2 $(git show $R:AGENTS/TERRY/CLAUDE.md | sed -n '/^## BOOT/,/^## WRITE-BACK/p' | grep -E '^[0-9]+[a-z]?\. Read ' | grep -oE 'AGENTS/TERRY/[A-Za-z_]+\.(md|tsv)' | sort -u | tr '\n' '|')" && echo "T3 $(git show $R:AGENTS/TERRY/RISK_RULES.md | grep -oE '^[0-9]+\.|^\| \*\*[0-9]+\*\*' | tr -d '*|. ' | tr '\n' ',')" && echo "T4 class=$(git show $R:AGENTS/DAEDALUS/FLEET_MAP.tsv | awk -F'\t' '$1=="TERRY"{print $2}') roster=$(git show $R:PROME/ROSTER.md | awk '/^### /{s=$0} /^\| TERRY \|/{print s; exit}' | cut -c5-30) daytrade=$(git show $R:AGENTS/TERRY/daytrading/LEDGER.tsv | head -1 | cut -c3-8)"`
*Values at cutoff:* T1 = the nine headings above · T2 = the eight paths above · T3 = 1..8, 1..2, 1..13, 14..23 · T4 = class=Utility, roster=DOMAIN ACTIVE (17), daytrade=FROZEN.

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Trade expression, timing, risk structure, chart and level work, options and expiry selection, execution rails | `CLAUDE.md:3` |
| Class | **FLEET_MAP: Utility. ROSTER: DOMAIN ACTIVE** (Will ruling 2026-08-05: canon owner of trade-construction rules is a domain owner). The two surfaces disagree; see §4 and §7. | `FLEET_MAP.tsv:23`; `ROSTER.md:58`, `:82` |
| Role | Tactical trading desk: turns another desk's thesis into a survivable trade plan, or vetoes the expression. Owns no thesis. | `CLAUDE.md:4`, `:20` |
| Authority | Proposes only. Will approves or rejects every card; TERRY never executes. Root rules 6 and 7 are TERRY's canon (root `CLAUDE.md`). | `CLAUDE.md:37`, `:45` |
| Consumers | Will (approval gate, direct chat surface) and PROME (fire-path coordination) | `CLAUDE.md:13` |
| Launch | Will's own window or a PROME spawn; also a conversational desk surface | `CLAUDE.md:5`, `:66` |
| Standing pauses | October 20 operator override: held-line card commissions and expiry-reminder duty PAUSED. Day-trading review DORMANT from 2026-12-01 (WQ-798 A) | `CLAUDE.md:95`, `:125` |

Market-desk wording that does not apply: TERRY has no thesis, no convergence score and no domain predictions of its own; its "predictions" are per-card trigger forecasts in `CALIBRATION.tsv`.

## 2. File anatomy (tracked at `46bee4f26c`)

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| top level | 29 | 674,740 | charter, STATUS, rules, templates, ledgers |
| `research/` | 429 | 10,829,496 | dated notes and studies (listed only) |
| `inbox/` | 773 | 2,069,506 | packets; 2 loose at cutoff (FALCON, VIOLET, both 12-02) |
| `setups/` | 83 | 1,664,897 | 64 top-level files (cards, `INDEX.md`, `IDEA_SHELF.md`), 19 in `_archive/` |
| `archive/` | 99 | 1,101,107 | STATUS rotations, ledger rotations (listed only) |
| `scripts/` | 15 | 357,265 | boot card, ledger sweep, paper-book marker, chain tools, graders |
| `outbox/` | 43 | 251,154 | 1 open packet at top level, rest delivered |
| `options/` | 10 | 188,214 | external options research lane |
| `daytrading/` | 5 | 64,285 | dormant sub-desk with its own ledger |
| `qqq/` | 4 | 35,651 | QQQ lane (playbook, research, one script) |
| `registry/` · `workbook/` · `charts/` | 1 · 2 · 1 | 8,315 · 361 · 0 | corrections receipts · `LEDGER_GLOB` · placeholder |

| File | Holds | Richness |
|---|---|---|
| `CLAUDE.md` (24,510 B) | contract, boundaries, modes, boot 0 to 14, write-back, KEY FILES | charter |
| `STATUS.md` (23,525 B, 136 lines) | ★ CURRENT STATE block (:3), 43 rotation-pointer lines and an index of the same rotations (:73 to :118), LIVE CANON standing rules and risk unit (:121) | live state |
| `RISK_RULES.md` (23,990 B) | Prime Directive, Non-Negotiables 1 to 8, the root-rule-6 break test, findings 1 to 13, hot index of construction rules 14 to 23 | durable canon, boot-read |
| `RISK_RULES_CONSTRUCTION.md` (23,582 B) | full text of construction rules 14 to 23; live, not an archive | cold register |
| `RISK_SCORING.md` | checklist, edge score, effective-N, Kelly, execution block, calibration, postmortem taxonomy | method |
| `TRADE_CARD_TEMPLATE.md` / `_FIRE.md` | card form; invalidation field, trigger forecast §8b, approval line | product form |
| `setups/INDEX.md` + `setups/*.md` | master card registry and the cards | product |
| `SETUPS.tsv`, `TRADE_BOOK.md`, `PAPER_BOOK.tsv`, `CARD_LEDGER.tsv`, `CALIBRATION.tsv`, `SIGNALS.tsv`, `board_log.tsv` | setup tracker, human ledger, shadow book, Will's rulings and results, trigger forecasts and Brier grades, context ledger, BOARD consumption | permanent record |
| `POSTMORTEMS.md` (95 KB), `MEMORY.md` (38,893 B) | dated postmortems; durable lessons | not boot-read |
| `CLOSEOUT.md` | tiers, Chunks 1 to 4, banner discipline, mandatory ledger sweep | protocol |

*Grading map:* current judgment = `STATUS.md:3`; rules = `RISK_RULES.md`; output = `setups/` + `CARD_LEDGER.tsv`; calibration = `CALIBRATION.tsv` + `PAPER_BOOK.tsv` + `POSTMORTEMS.md`; closeout = commit messages plus `ledger_sweep.py`.

## 3. Per-dimension local representation (trade-construction form)

| Dimension | Where it lives | Local form |
|---|---|---|
| Thesis structure | N/A for class: no thesis; boundary 3 defers to owners and instrument desks | `CLAUDE.md:47` |
| Convergence / scoring | `RISK_SCORING.md` §2 edge score, §2b effective-N; template §6a mandatory effective-N audit | per card |
| Invalidation / exit | each card's `Invalidation:` field and §7 management; Non-Negotiables 2, 5, 6, 7; registered `GATE-TERRY-*` rows in `PROME/GATES.tsv` | per card, per gate |
| Thresholds | entry triggers on cards; gate rows are PROME-owned; the risk unit and per-idea cap live only in STATUS's LIVE CANON section | `STATUS.md:121` to `:125` |
| Predictions | `CALIBRATION.tsv`: 10 rows at cutoff, 8 graded, 2 open (CAL-0007, CAL-0010); one row per future card with a dated falsifier (WQ-493 A) | `CALIBRATION.tsv:2`, `:20` |
| Cross-agent routing | inbox packets get a card or a reasoned NO CARD; BOARD pull is TERRY's only WALTER channel (boot 5a, `board_log.tsv`); PROME inbox for coordination | `CLAUDE.md:107` |

## 3b. Invalidation-surface inventory

TERRY owns no thesis, so it has **no thesis falsification surface**. Its kill surfaces are per trade and per its own forecasts:

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `setups/*.md` (each card) | the trade: `Invalidation:` field and management/kill lines | per card header; registry stamp `setups/INDEX.md:4` "**Latest update:** 2026-12-01T18:26:51-05:00" | card state token (NOT-FIRED, FIRED, CLOSED, NO TRADE) mirrored in `SETUPS.tsv`, `INDEX.md`, `TRADE_BOOK.md`; `ledger_sweep.py` check A enforces agreement |
| `CALIBRATION.tsv` | a pre-registered trigger forecast | `:7` "# Last real data refresh: 2026-11-18 — CAL-0006 graded 1" | `outcome` 1/0 plus `brier` and `graded_date` filled |
| `PROME/GATES.tsv` rows `GATE-TERRY-*` and `GATE-OP-SCALE-01` (PROME-owned; TERRY grades) | registered action gates; OP-SCALE-01 is TERRY's operation-level falsifier | per row `last_checked` cell | gate state cell per `PROME/GATES_README.md` |

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| FLEET_MAP class Utility beside ROSTER responsibility class DOMAIN ACTIVE | **not a conflict** (two axes: the map's Class picks the maturity ladder; ROSTER's responsibility class is descriptive only, root § Roster; corrected by DAEDALUS at install) | `FLEET_MAP.tsv:23`; `ROSTER.md:82` |
| Three cited numbered lists in one file, plus a cold register for rules 14 to 23 | **better** (hot/cold split kept numbering intact; citation form enforced at `:129`) | `RISK_RULES.md:127`, `:129` |
| STATUS keeps both a pointer line per rotation (43 lines) and an index row for the same rotations | **debt** (duplication, about 59% of STATUS bytes per reader B; not a breach) | `STATUS.md:11` to `:71`, `:73` |
| STATUS index row `:113` lacks the `> ` blockquote prefix the other rows carry | **debt** (render break, cosmetic) | `STATUS.md:113` |
| Boundary 3 points at the seam-answers packet in `AGENTS/DAEDALUS/inbox/`; at cutoff it sits in `inbox/processed/` | **debt** (stale pointer) | `CLAUDE.md:47`; processed file `:1` |
| KEY FILES names `grades/` (no such tracked folder) and omits `CARD_LEDGER.tsv`, `CALIBRATION.tsv`, `MEMORY.md`, `qqq/` and the two procedure files | **debt** | `CLAUDE.md:185` |
| Ledgers at top level, enrolled by a glob file instead of a `workbook/` home | **equivalent** (deliberate, path-referenced) | `workbook/LEDGER_GLOB:2` |
| Self-push at closeout | **equivalent** (root names TERRY as a self-sweep exception) | `CLAUDE.md:141` |

Changed since the prior body: the declared 150,000 B STATUS budget is gone (rotated 11/12); STATUS is bound by the root read cap only.

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Why | Evidence |
|---|---|---|---|
| 1 | Numbering of Non-Negotiables 1 to 8, findings 1 to 13 and construction rules 14 to 23 | cards, packets and other desks cite them by number; root forbids renumbering | `RISK_RULES.md:12`, `:87`, `:127` |
| 2 | `RISK_RULES_CONSTRUCTION.md` is live canon, not an archive; never retire or freeze it | rules 14 to 23 bind at card build (boot step 7) | `RISK_RULES_CONSTRUCTION.md:3`; `CLAUDE.md:111` |
| 3 | The "Breaking root rule #6" test is the only legitimate break; no hard guard relaxed | root cites this section by name | `RISK_RULES.md:37`, `:60` |
| 4 | Approval line on every card, word for word | Will's gate; template and charter both carry it | `CLAUDE.md:59`; `TRADE_CARD_TEMPLATE.md:122` |
| 5 | STATUS `Standing rules + risk unit` section: only home of the risk unit; do not rotate | rotating it would remove live canon | `STATUS.md:121`, `:124` |
| 6 | `ledger_sweep.py` exit 1 blocks closeout on A to H; check I is advisory by design and never blocks; never widen `COMPATIBLE` or the check to silence a finding | anti-drift guard across card, SETUPS, INDEX, TRADE_BOOK | `CLAUDE.md:134`, `:175` |
| 7 | `chain_fetch.py` flags: never make `NONMONO` fatal, never widen a flag to pass a leg | fire-time guard | `CLAUDE.md:177` |
| 8 | `board_log.tsv` is the warrant for TERRY's BOARD exemption; never log a row not read | PROME's `exempt_gap.py` reads it from outside | `CLAUDE.md:107`, `:187` |
| 9 | `workbook/LEDGER_GLOB` must not be deleted | it is the staleness-check wiring | `workbook/LEDGER_GLOB:2` |
| 10 | STATUS current-state block on top, rewritten in place | closeout banner discipline | `CLOSEOUT.md:55` |
| 11 | `PAPER_BOOK.tsv` is paper only; never delete a losing row | survivorship | `PAPER_BOOK.tsv:1`; `CLAUDE.md:173` |
| 12 | Scripts run wrapped from repo root | TERRY launches from its own dir; bare paths fail | `CLAUDE.md:115` |

Old items: Non-Negotiables numbering and the rule-6 test **still true**; "check I advisory, fix wording not exit contract" **still true**; "declared 150,000 B / 480 ln budget, leave it" **dead** (`STATUS.md:53`); "POSTMORTEMS header carries its own defect record" **changed**: the header at `:3` is now a plain scope line and the self-defect paragraph survives at `:440` as history.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv:23` (Utility class at cutoff; ROSTER disagreement in §4). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` present; boot `REQUIRED` list in `scripts/boot.py` |
| L1 live current judgment | `STATUS.md:3` CURRENT STATE stamp |
| L2 logging | `SETUPS.tsv`, `CARD_LEDGER.tsv:2` refresh line, `PAPER_BOOK.tsv` header, `board_log.tsv` |
| L3 rubric applied | inbox reads each closed with a card or NO CARD (`STATUS.md:8`); template §6a and §8b filled on new cards |
| L4 consumed | cards reaching Will (`CARD_LEDGER.tsv` rulings); `GATE-TERRY-*` rows in `PROME/GATES.tsv` |
| L5 clean closeouts | `ledger_sweep.py` A to H result and BOARD scan line in each closeout commit message (`CLAUDE.md:134`, `:135`); due DOCKET rows naming TERRY (e.g. `DOCKET.tsv:1373`) |
| Role ceiling: realized vs constructed | `CALIBRATION.tsv` Brier rows, `PAPER_BOOK.tsv` closed rows, `POSTMORTEMS.md` |

## 7. Open questions / comprehension gaps

- **Class** settled at install: Utility is the ladder family in FLEET_MAP; DOMAIN ACTIVE is ROSTER's descriptive responsibility class. No ruling is owed.
- `PROME/registry/READS.tsv` has no TERRY row at cutoff; I did not verify whether TERRY's whole reads are declared elsewhere.
- Two dated re-triggers fall on 2026-12-03: `RISK_RULES.md:5` (re-measure both halves) and `SETUPS.tsv:1` (size recheck). Not verified as performed.
- `MEMORY.md` is 38,893 B, over the 32,550 B read cap; it is not on the boot list, but `CLOSEOUT.md:63` has TERRY update it. Whether any step reads it whole is unverified.
- `DOCKET.tsv:1373` (CoreWeave 12/02 close grade) was handed to PROME at the 12/02 closeout per reader B; not re-checked here.
- Not read: card bodies in `setups/`, script bodies beyond docstrings, `options/`, `daytrading/` and `qqq/` bodies, `research/`, archives. `ledger_sweep.py` checks D to I were taken from the charter's summary (`CLAUDE.md:175`), not from the code.
