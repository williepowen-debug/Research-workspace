# Agent Profile — GIBBS

**Profile vintage:** 2026-12-02 (first whole build at cutoff `2d80aedde8`; drafted by DAEDALUS itself, citations checked mechanically; body read independently 2026-12-16 at Production Review 12, `runs/2026-12-16_PR12/reader_PROFILES.md`: wrong claims corrected below, 2026-12-16 12:10 ET)

**Built by:** DAEDALUS · **Comprehension method:** solo read of the desk at a pinned commit, plus the Production Review 11 reader section (`runs/2026-12-02_PR11/reader_C1.md:219`)
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `workbook/EXIT_PROTOCOL.md`, `TRADE.md`, `workbook/PREDICTIONS.tsv` · by head and structure: `boot.py` (docstring, function list), `workbook/PERIMETER.tsv`, `READS.tsv`, `KB.tsv`, `docket/CATALYSTS.tsv`, `NEXUS_BRIEF.md`, `board_log.tsv`, `inbox/PROTOCOL.md` · listed only: `inbox/` (147 files), `research/` (9), `archive/` (3), `outbox/` (4), `registry/` (1)
**Staleness:** refresh when ANY fires — the boot-card read set stops being exactly `CLAUDE.md`, `STATUS.md`, `workbook/PERIMETER.tsv` · `TRADE.md` line 3 stops opening with FROZEN · a file is added to or removed from `workbook/` · the charter's `## ` section list changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && sed -n 13p AGENTS/GIBBS/CLAUDE.md | grep -o 'AGENTS/GIBBS/[A-Za-z_/.]*' ; sed -n 3p AGENTS/GIBBS/TRADE.md | cut -c1-20 ; ls AGENTS/GIBBS/workbook ; grep -c '^## ' AGENTS/GIBBS/CLAUDE.md`

**Moved since the body (2026-12-16 12:10 ET; the body below is at 12/02):** GIB-02 registered 12/09 at 20%, resolves 2027-03-15. STATUS was rewritten and rotated, so its line cites below are stale. The judgment is now led by the 11/27 to 12/14 bank-stock fall.

> A Profile is DAEDALUS's durable understanding of a desk. Section tasks read this, not the raw desk. Never a substitute for reading the actual file when applying a change.

---

## 1. Identity

| Field | Content | Evidence |
|---|---|---|
| Domain | The 16 US firms in Fed Categories I to III, read for two questions only: Q1 is regional-bank stress industry-wide or regional-only; Q2 is large-lender lending to non-bank finance transmitting stress | `CLAUDE.md:38-42` |
| Map class | Market (DAEDALUS's design-ladder axis; ROSTER's responsibility class is a separate axis and is not restated here) | `FLEET_MAP.tsv` row GIBBS |
| Tempo | Tier-2, event-driven: wakes on quarterly prints and named regulatory events, never daily | `CLAUDE.md:3`, `:44` |
| Built | 2026-10-14 by DAEDALUS under WQ-426; origin is Will's 10/10 word via REGINALD | `CLAUDE.md:4-5` |
| Role in the chain | REGINALD's comparison group; shares one non-bank-lending figure with BROCK; takes the large-bank consequence of CYPHER's cyber events | `CLAUDE.md:40`, `:59`, `:66` |
| Existence premise | Since WQ-692 (Will 2026-11-16): the desk exists to pay attention to the bigger banks; it does not have to change what REGINALD and BROCK conclude | `workbook/EXIT_PROTOCOL.md:11` |
| Book | None, by charter | `TRADE.md:3` |

## 2. File anatomy

Tracked at the cutoff: 176 files, 790,196 B. `inbox/` is 147 files and 366,335 B of that.

| File | Bytes | Holds | Richness |
|---|---|---|---|
| `CLAUDE.md` | 19,828 | Charter, 183 lines: boot card, boot sequence, scope and exclusions register, THE TAG, data routes, wake triggers, falsification, predictions, routing, output rules | the rules |
| `STATUS.md` | 24,448 | Live state, 61 lines of very long rows: `## Current judgment` (line 9), work-item table (21 to 37), decisive observations (39 to 47), source limits, inbox, BOTTOM LINE (59) | **the richest file; every current figure is here** |
| `workbook/READS.tsv` | 52,191 | The four-item read ledger: 64 data rows for Q3 (16 firms by 4 items), each with Basis, Authority, Regional_Comparator and Scope_Tag | the desk's product |
| `workbook/KB.tsv` | 100,768 | 13-column atomic-claim ledger, KB-GIB-001 to 085; rows 001 to 008 seeded by the builder | the record |
| `workbook/PERIMETER.tsv` | 8,301 | The named 16, with category source, CIK, lead-bank RSSD, Q2 and Q3 assets, As_Of | boot-read; small and load-bearing |
| `workbook/EXIT_PROTOCOL.md` | 6,037 | Dated kill rail: R0 (premise), R1 (Q1), R2 (Q2) | falsification surface |
| `workbook/PREDICTIONS.tsv` | 1,577 | One row, GIB-01 (OPEN) | thin by design |
| `docket/CATALYSTS.tsv` | 5,078 | Wake register, 6 rows, PROME's summons schema, no comment header | wake path |
| `boot.py` | 9,650 | Boot instrument, four legs, one exit code | mechanical |
| `board_log.tsv` | 23,164 | WALTER signal dispositions, 113 rows | intake record |
| `NEXUS_BRIEF.md` | 8,402 | Brief for NEXUS, 65 lines | consumer-facing |
| `TRADE.md` | 743 | Frozen no-book surface with a re-arm condition | one banner |
| `research/` | 144,781 | Nine dated files: first-morning memo, two source receipts, print passes, the frozen GIB-01 card | provenance |

*When grading: current judgment and counts are in `STATUS.md`; the tag evidence is in `READS.tsv`; the kill rail is `workbook/EXIT_PROTOCOL.md`.*

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | No thesis file. `EXIT_PROTOCOL.md` says the desk holds two questions, not a thesis (line 5); the current answer to each is `STATUS.md:11-12` | Q1 and Q2 paragraphs under `## Current judgment` | yes, in STATUS |
| Convergence / scoring | **None.** The charter rules out thresholds and grades at build (`CLAUDE.md:84`); a 5-point score is required only "once you have one" (`CLAUDE.md:155`) | The Scope_Tag count stands in: 17 INDUSTRY-WIDE, 6 REGIONAL-ONLY, 41 NOT-YET-DETERMINABLE (`STATUS.md:23`) | a classification, not a score |
| Invalidation / exit | `workbook/EXIT_PROTOCOL.md` | R0 premise row with a struck dormancy consequence; R1 and R2 each carry a bidirectional flip, direction only | yes |
| Thresholds | None at build; WQ-426 left them not ruled, it did not prohibit them. Adding one needs Will's word. No `registry/THRESHOLDS.tsv` exists | n/a | absent by design |
| Predictions | `workbook/PREDICTIONS.tsv`, IDs `GIB-NN`; frozen card under `research/` | 1 row; open rows at the ledger's Status column: **GIB-01** (70%, Resolve_By 2027-03-15) | thin |
| Cross-agent routing | `CLAUDE.md:129-147` send and receive tables; seam paragraph with REGINALD | Packets committed into the recipient's inbox; the BROCK one-figure rule | yes |
| Wake | `docket/CATALYSTS.tsv`, read by PROME's summons check | six dated rows; next FIRM date 2027-01-14 (Q4 prints) | adequate |
| Intake | `inbox/PROTOCOL.md`, `board_log.tsv` | everything in `inbox/` is unprocessed by definition | yes |

## §3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` R0 | The desk's premise. No kill consequence remains: the "0 cites means dormancy" line is struck per WQ-692 | line 3: `**Kill rail re-derived: 2026-10-21**` (R0 restated 2026-11-19 on the same line) | a dated `**Result …**` row in the R0 table (line 18: 0 qualifying cites, 2026-11-16) |
| `workbook/EXIT_PROTOCOL.md` R1 | Direction of the Q1 answer per leg (funding, CRE); channel-level, does not kill Q2 | same line 3 stamp | re-written "State" row; tags in `READS.tsv` |
| `workbook/EXIT_PROTOCOL.md` R2 | Direction of the Q2 answer; one print moves the stance, never resolves BROCK's BRK-31 | same line 3 stamp | re-written "State" row |
| `TRADE.md` | Nothing; frozen no-book declaration with a re-arm condition | line 3: `FROZEN 2026-10-14` | would be re-stated LIVE |

The scanner should read line 3 of `EXIT_PROTOCOL.md` only. The R1 and R2 "State at build" rows still carry 2026-10-21 text after the Q3 10-Q pass of 11/08: by the stamp the rail is 42 days old at this cutoff.

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| No convergence matrix, no thresholds, no gates | **Absent at build** (WQ-426 left thresholds not ruled). Adding them needs Will's word. The map treats L2 as this desk's design ceiling; do not grade the absence as a gap |
| No thesis file; the falsification surface carries questions and flips, not kill levels | Equivalent for a comparison desk; an L3 "exit rules" leg cannot be met in this form and is not asked for |
| R0 has no consequence since WQ-692 | By Will's ruling. Any new usefulness test goes to Will through PROME (`EXIT_PROTOCOL.md:14`) |
| `STATUS.md` is 24,448 B, 36 B over the 24,412 B rotation trigger at the cutoff | **Debt**, small: the charter's own rule (`CLAUDE.md:154`) says rotate at 75% until under 70% |
| R1 and R2 state rows not re-derived since 10/21 although the 10-Q pass finished 11/08 | Debt, mild: STATUS carries the current read; the rail's own text lags it |
| `docket/CATALYSTS.tsv` has no freshness header | **Deliberate** (`CLAUDE.md:157`: PROME's reader takes line 1 as the header). Do not add one |

## 5. Load-bearing context / DO NOT TOUCH

1. **The perimeter is a named list, never an asset line.** Membership is re-read from `PERIMETER.tsv`, not derived from size (`CLAUDE.md:14`; `PERIMETER.tsv:2`). Northern Trust is in at $179B, Huntington out at $284B.
2. **Huntington stays REGINALD's** until a named hand-off recorded in both desks (`CLAUDE.md:46`, `:70`). GIBBS's 11/16 re-cut derives Huntington over the Category III line; REGINALD kept it in its frozen cohort (`STATUS.md:30`). Do not "fix" this.
3. **One figure with BROCK** for non-bank lending: for JPM, WFC and C, BROCK's figure is the figure; for the other 13 GIBBS produces it and sends it to BROCK first; the tie-break is the primary filing (`CLAUDE.md:59`).
4. **Same item, same quarter, same basis, or the tag is NOT-YET-DETERMINABLE** (`CLAUDE.md:84`). 41 of 64 Q3 slots carry that tag honestly; it is not a backlog to clear.
5. **`docket/CATALYSTS.tsv` schema and its missing header are fixed** by PROME's summons reader; priority cells hold `P1/P2/P3` text only (`CLAUDE.md:106`, `:157`).
6. **`boot.py` exit codes:** 0 quiet, 1 REVIEW, 2 a leg failed (`boot.py:19`). `GIBBS_BOOT_TODAY` is a drill-only clock override (`boot.py:20`).
7. **FFIEC NIC (FR Y-9C, Y-15) is blocked by CAPTCHA.** It is a standing route block, not an open task; only Will can fetch by hand (`CLAUDE.md:96`; `STATUS.md:30`).
8. **KB rows 001 to 008 are the builder's seed**, inherited evidence until GIBBS re-verifies (`KB.tsv:2`; `CLAUDE.md:5`).
9. **The exclusions register names two classes with NO OWNER** (foreign-bank US holding companies; enforcement events). GIBBS logs and flags PROME; it does not adopt them (`CLAUDE.md:65`, `:67`).
10. **NEXUS brief:** rewritten only when a figure, threshold or cross-desk send changed, and then last, after the final STATUS commit (`CLAUDE.md:31`).

## 6. Maturity snapshot (where a grader reads; the grade is in `FLEET_MAP.tsv`)

| Ladder leg | Read |
|---|---|
| L1 current judgment | `STATUS.md:9-19` |
| L2 structured record, valid schema, accruing | `workbook/KB.tsv` (header lines 1 to 3), `workbook/READS.tsv` (lines 1 to 4), `board_log.tsv`; independent floor acceptance `runs/2026-11-07_GIBBS_RECHECK_REVIEW.md` |
| L3 convergence, exit rules, predictions resolving, dated falsification surface | not applicable in this build form except: predictions (`PREDICTIONS.tsv:5`, none resolved yet) and the dated rail (`EXIT_PROTOCOL.md:3`) |
| L4 trade leg (reading A: no book by charter and signals reach a consumer) | `TRADE.md:3`; consumer evidence is the R0 result row, `EXIT_PROTOCOL.md:18` (0 cites that also MOVED something on 2026-11-16; the same row records use by REGINALD and BROCK, so signals do reach a consumer) |
| L5 closeouts | `STATUS.md:3` and `:51`; the last owner session at the cutoff is 2026-11-29 |

No `upgrades/GIBBS_CARD.md` exists.

## 7. Open questions / comprehension gaps

- `workbook/READS.tsv` and `KB.tsv` were read by header only; no row was checked against a filing.
- `boot.py` was read by docstring and function list; it was not run and its legs were not traced.
- `NEXUS_BRIEF.md` was read to line 4; its pin and As-of were not checked.
- `inbox/` (147 files) and `research/` were listed, not read. Whether every WALTER card has a `board_log.tsv` row was not checked.
- The R0 instrument ("a judgment at REGINALD's or BROCK's files that cites a GIBBS read and moved") returned 0 on 11/16; nobody has re-run it since. Whether any cite exists now is unknown.
- No independent reader has checked this profile body. Sections 4 and 5 are DAEDALUS's own reading.
