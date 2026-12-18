# Agent Profile — CYPHER

**Profile vintage:** 2026-12-02 (first whole build at cutoff `2d80aedde8`; drafted by DAEDALUS itself, citations checked mechanically; body read independently 2026-12-16 at Production Review 12, `runs/2026-12-16_PR12/reader_PROFILES.md`: wrong claims corrected below, 2026-12-16 12:10 ET)

**Built by:** DAEDALUS · **Comprehension method:** solo read of the desk at a pinned commit, plus the Production Review 11 reader section (`runs/2026-12-02_PR11/reader_E.md:198`)
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `workbook/EXIT_PROTOCOL.md`, `FILES.md`, `TRADE.md` · by head and structure: `boot.py` (docstring to leg 10), all seven workbook ledgers (header lines, row counts, the prediction Status column), `docket/CATALYSTS.tsv`, `board_log.tsv` · listed only: `inbox/` (165 files), `research/` (97), `archive/` (17), `banking/` (2), `DATA_ROUTES.md`, `NEXUS_BRIEF.md`, `CHARTER_PROVENANCE.md`, `FIRST_SESSION.md`, `scripts/test_boot.py`
**Staleness:** refresh when ANY fires — the boot-card read set stops being exactly `CLAUDE.md`, `STATUS.md`, `workbook/ESCALATION_WATCH.tsv` · a second `Wave_ID` appears in `ESCALATION_WATCH.tsv` or WAVE-2026-10 is closed · the R0 review of 2026-12-17 changes the desk's form · a file is added to or removed from `workbook/` · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && sed -n 13p AGENTS/CYPHER/CLAUDE.md | grep -o 'AGENTS/CYPHER/[A-Za-z_/.]*' ; grep -v '^#' AGENTS/CYPHER/workbook/ESCALATION_WATCH.tsv | cut -f1 | sort -u ; sed -n 12p AGENTS/CYPHER/workbook/EXIT_PROTOCOL.md | cut -c1-40 ; ls AGENTS/CYPHER/workbook`

**Moved again (2026-12-18 17:54 ET):** composite 27/40 raw, 21/40 adjusted since 12/17 (VX-CYP-02 3 to 4); R0 graded CONTINUE 12/17 on thin counts (`AGENTS/CYPHER/research/2026-12-17_r0-and-due-rows/RECORD.md` § 1).

**Moved since the body (2026-12-16 12:10 ET; the body below is at 12/02):** both charter debts in the deviation table are fixed (12/03, `8a1e66d7c7`); WAVE-2026-12 opened 12/15 with rows 1 and 2 FIRED; composite 26/40 raw, 17/40 adjusted; R0 is reviewed 12/17. Omitted from the body: Will's 10/29 bank-vendor cluster watch (STATUS, CATALYSTS:3), whose outage limb was met 12/10.

> A Profile is DAEDALUS's durable understanding of a desk. Section tasks read this, not the raw desk. Never a substitute for reading the actual file when applying a change.

---

## 1. Identity

| Field | Content | Evidence |
|---|---|---|
| Domain | Any cyber event that can move money: bank and core-vendor incidents, exploited flaws in widely used products, supply-chain compromises, insurer aggregation, attacks on energy, shipping and grid systems, market-infrastructure outages, state campaigns | `CLAUDE.md:37` |
| The split that defines it | CYPHER owns the EVENT (what happened, confirmed or not, class, dates, escalation state); the desks that own the money own the CONSEQUENCE and CYPHER never grades it | `CLAUDE.md:39` |
| Map class | Market (design-ladder axis; ROSTER's responsibility class is a separate axis) | `FLEET_MAP.tsv` row CYPHER |
| Tempo | Tier-2, event-driven: wakes on a routed cyber item, a fired escalation row or a dated catalyst | `CLAUDE.md:3` |
| Built | 2026-10-22 by DAEDALUS on Will's word, against DEWEY's recorded recommendation of a WALTER watch instead of a desk | `CLAUDE.md:4`, `:82` |
| Book | None, by charter | `TRADE.md:3` |
| One owned consequence | Crypto-exchange and stablecoin-issuer hacks, narrowly: does the event reach the US-dollar system (WQ-589 B-narrow) | `CLAUDE.md:72` |

## 2. File anatomy

Tracked at the cutoff: 303 files, 2,541,733 B. `research/` is 97 files and 1,286,090 B; `inbox/` 165 files.

| File | Bytes | Holds | Richness |
|---|---|---|---|
| `CLAUDE.md` | 23,480 | Charter, 205 lines: boot card, scope and consequence-owner table, the recorded disagreement, six guardrails, escalation watch, matrix and map, chokepoint map, wake, falsification, predictions, routing | the rules |
| `STATUS.md` | 23,990 | Live state, 122 lines: session block (3 to 9), `## Current judgment` (15), gauge table (26 to 34), open-wave table (40 to 52), incidents worth knowing (54 to 75), standing conditions, data walls, dated next, BOTTOM LINE (120) | the current read |
| `workbook/INCIDENTS.tsv` | 222,125 | Incident ledger, 101 rows by STATUS's count, IDs `CYB-INC-NNN`, desk-local Class and Event_State enums in the header | **the desk's main record** |
| `workbook/ESCALATION_WATCH.tsv` | 19,868 | Nine rows for WAVE-2026-10; `State_As_Of` is each row's vintage | **the spine; boot-read** |
| `workbook/KB.tsv` | 118,563 | 13-column atomic-claim ledger; rows 001 to 012 seeded by the builder | base rates and facts |
| `workbook/CHOKEPOINTS.tsv` | 43,439 | The shared-supplier map, 42 rows by STATUS's count, `Wave_Touch` per row | where to look first |
| `workbook/VX.tsv` | 25,448 | Convergence matrix, nine vectors, 1 to 5 score or UNKNOWN, MECHANISM or THERMOMETER kind | scored |
| `workbook/FLOW.tsv` | 14,687 | Transmission map, 22 mechanisms, each keyed to a vector | which channels have actually transmitted |
| `workbook/PREDICTIONS.tsv` | 17,385 | Eight rows, CYP-01 to CYP-08 | all open |
| `workbook/EXIT_PROTOCOL.md` | 9,997 | Dated kill rail: R0 premise, R1 per-wave stance, dated context notes, the 11/20 R1 result | falsification surface |
| `boot.py` | 37,724 | Boot instrument with ten numbered legs, three of them live network checks (CISA KEV, SEC 8-K Item 1.05, SEC 8-K Item 8.01) plus a news leg | the heaviest desk boot script in the Tier-2 set |
| `scripts/test_boot.py` | 23,695 | Drill suite for `boot.py`; must pass after any edit | guard |
| `docket/CATALYSTS.tsv` | 15,716 | Wake register, 14 rows, no comment header | wake path |
| `board_log.tsv` | 58,018 | WALTER signal dispositions, 147 rows | intake record |
| `FILES.md`, `DATA_ROUTES.md`, `CHARTER_PROVENANCE.md`, `FIRST_SESSION.md` | 2,510 · 9,035 · 1,674 · 2,182 | Charter text moved out for the read cap; first-session list is spent | pointers |
| `banking/` | 9,361 | Will's 10/29 bank-vendor thread | one thread |

*When grading: stance and counts are in `STATUS.md`; row states are in `ESCALATION_WATCH.tsv`; the rule each state is graded by is in `EXIT_PROTOCOL.md`.*

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | No thesis file. `EXIT_PROTOCOL.md:5`: a strong prior and no thesis. Current stance in `STATUS.md:17` | Per-wave stance, MECHANICAL or systemic, against a 0-of-5 base rate | yes |
| Convergence / scoring | `workbook/VX.tsv` | Nine vectors; composite counts MECHANISM rows only; raw and shared-root-adjusted totals reported together (25/40 raw, 16/40 adjusted, `STATUS.md:29`) | yes |
| Transmission | `workbook/FLOW.tsv` | CONFIRMED, NOT-OBSERVED, MODELED, UNTESTED; a NOT-OBSERVED row flips on one documented instance | yes |
| Invalidation / exit | `workbook/EXIT_PROTOCOL.md` | R0 with two positive instruments and a review date; R1 with a dated two-way flip and a recorded result | yes |
| Thresholds | The nine escalation rows are the triggers; states are Class 2 tokens (`CLAUDE.md:101`). No `registry/THRESHOLDS.tsv` | Row 2 and row 4 machine-flagged, owner sets State | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | Open rows at the ledger's Status column: **CYP-01, CYP-02, CYP-03, CYP-04, CYP-05, CYP-06, CYP-07, CYP-08** (all eight; none resolved). Five resolve by 2026-12-31 | thin record, none graded |
| Cross-agent routing | `CLAUDE.md:51-66` consequence owners; `:161-176` send and receive | A FIRED row goes to its consequence owner by packet, P1, the same session | yes |
| Wake | `docket/CATALYSTS.tsv` plus WALTER's routing; a listing or filing while the desk is idle wakes no one (`CLAUDE.md:138`) | dated rows | adequate |

## §3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` R0 | The desk's premise against DEWEY's WALTER-watch alternative; both instruments zero means a recommendation to Will, never automatic | line 3: `**Kill rail re-derived: 2026-10-22**`; review date on line 12 (2026-12-17) | a result row in the R0 table (none yet) |
| `workbook/EXIT_PROTOCOL.md` R1 | WAVE-2026-10's stance, both directions, tested 2026-11-20 | same line 3 stamp. ⚠️ Later dated sections (`## R1 context note`, `## R1 RESULT — 2026-11-20`) deliberately do not move it ("not a re-derivation") | `## R1 RESULT — <date>` section; line 61 holds the current state |
| `workbook/ESCALATION_WATCH.tsv` | Each row's State; row 1 FIRED after 11/20 flips R1 back the same session | per-row `State_As_Of`; header line 1 two-clock | State cell FIRED with date and evidence |
| `workbook/VX.tsv` | Band per vector | per-row `As_Of`; header line 1 | Score and band cell |
| `TRADE.md` | Nothing; frozen no-book declaration with a re-arm condition | line 3: `FROZEN 2026-10-22` | re-stated LIVE |

The scanner reading only the line 3 stamp will see a 41-day-old rail at this cutoff although the rail was exercised on 11/20. The honest reading is: rule unchanged since 10/22, result dated 11/20.

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| The "You own" table in the charter is broken at lines 43 and 44: the incident-ledger row points at `workbook/CHOKEPOINTS.tsv` with the chokepoint description fused onto it, and `workbook/INCIDENTS.tsv` sits alone on the next line | **Debt** (a splice). A cold reader is told the incident ledger is the chokepoint file. `FILES.md:19` has it right |
| The boot card (line 13) and BOOT SEQUENCE (lines 24 to 31) do not name the explicit root reads (root `CLAUDE.md`, `AGENTS.md`, `USER.md`) that GIBBS's card carries | Debt, mild: the spawn brief in `PROME/COMPLETION_SPEC.md` supplies them, the charter does not |
| Desk-local enums (Class, Event_State, Type, FLOW State) beside the fleet vocabulary | Equivalent: each is declared in its ledger's header as the charter requires (`CLAUDE.md:191`) |
| R1 context notes and the R1 result are appended without moving the kill-rail stamp | Deliberate and labelled; see §3b |
| Eight predictions, none resolved; five fall due 12/31 | Not debt yet; it is why the map holds the desk at L2 |
| `docket/CATALYSTS.tsv` has no freshness header | Deliberate (`CLAUDE.md:192`) |
| Four charter sections live in sibling files (`FILES.md`, `DATA_ROUTES.md`, `CHARTER_PROVENANCE.md`) | Better: moved verbatim for the read cap with a crc (`FILES.md:3`) |

## 5. Load-bearing context / DO NOT TOUCH

1. **Event, not consequence.** CYPHER never grades a bank-credit or insured-loss effect; it hands the fired row to the owner (`CLAUDE.md:39`). All 11 boundary owners confirmed (`STATUS.md:85`).
2. **"No compromise confirmed" is weak evidence, never an all-clear;** `ATTEMPTS-ONLY` never becomes "no damage" (`CLAUDE.md:14`). The current stance is written as a quiet about names, not damage (`EXIT_PROTOCOL.md:62`).
3. **Guardrails:** no scanning or probing of named institutions; no list of exposed banks to the BOARD, names on EXPOSURE lists stay in research files and packets to the BOARD carry counts (`CLAUDE.md:90-91`). A CONFIRMED victim is the opposite case: it goes to its owner BY NAME, P1 (`CLAUDE.md:166`). Never strip that name.
4. **A FALSE row is kept** so the claim is not re-ingested (`CLAUDE.md:46`, `:94`). Do not prune FALSE rows as dead weight.
5. **The machine flags, the owner sets State** on rows 2 and 4 (`CLAUDE.md:104`). `KEV-SEEN:<CVE>@<date>` tokens in Watch_Keys silence an adjudicated listing (`boot.py:24`).
6. **Composite arithmetic:** MECHANISM rows only; VX-CYP-07 is a THERMOMETER; VX-CYP-06 is the common antecedent of the bank, payment and insurance rows inside one wave, so the shared-root-adjusted total travels with the raw one (`CLAUDE.md:115`).
7. **Row 1 needs a NAMED organisation.** Vendor-confirmed but unnamed compromises do not fire it; the desk flagged the letter risk and changed nothing (`EXIT_PROTOCOL.md:55`).
8. **R0 is reviewed 2026-12-17** with a count at the consequence owners' own files that is not CYPHER's alone to make (`EXIT_PROTOCOL.md:12-15`; PROME DOCKET L1396). A quiet first cycle is the expected outcome and does not by itself fail R0 (`:17`).
9. **`scripts/test_boot.py` must pass after any `boot.py` edit** (`CLAUDE.md:201`). `boot.py` rc 2 is "a leg could not certify", never quiet (`CLAUDE.md:25`).
10. **The recorded disagreement is carried, not re-opened** (`CLAUDE.md:82`).
11. **Crypto ownership is narrow:** dollar-system reach only, with a wake bar; LIQUID keeps the stablecoin-to-T-bill figure (`CLAUDE.md:72`).

## 6. Maturity snapshot (where a grader reads; the grade is in `FLEET_MAP.tsv`)

| Ladder leg | Read |
|---|---|
| L1 current judgment | `STATUS.md:15-24` |
| L2 structured record | `workbook/INCIDENTS.tsv` lines 1 to 5 (enums), `ESCALATION_WATCH.tsv` lines 1 to 5, `KB.tsv` lines 1 to 3 |
| L3 convergence matrix | `workbook/VX.tsv` header lines 3 to 5; totals `STATUS.md:29` |
| L3 exit rules, dated falsification surface | `workbook/EXIT_PROTOCOL.md:25-26` (flips), `:58-63` (result) |
| L3 predictions resolving | `workbook/PREDICTIONS.tsv` Status column: none resolved at the cutoff |
| L4 trade leg (reading A, no book and signals reach a consumer) | `TRADE.md:3`; consumer evidence is the R0 instrument, unrun until 12/17 |
| L5 closeouts | `STATUS.md:3`; last owner session at the cutoff 2026-12-01 |

No `upgrades/CYPHER_CARD.md` exists.

## 7. Open questions / comprehension gaps

- No ledger row was read beyond headers and the prediction Status column. Row counts were counted at the cutoff and match STATUS: INCIDENTS 101, CHOKEPOINTS 42, FLOW 22, VX 9, ESCALATION_WATCH 9.
- `boot.py` was read to line 45 of 37,724 B; legs were not traced and the script was not run. `scripts/test_boot.py` was not read.
- `DATA_ROUTES.md`, `NEXUS_BRIEF.md` (22,221 B), `CHARTER_PROVENANCE.md`, `banking/` and all of `research/` were listed, not read.
- Whether any consequence owner has cited a CYPHER row (the R0 instrument) is unknown until the 12/17 count.
- STATUS line 9 lists ten incident re-checks overdue for a 12/03 session; whether they ran is after the cutoff.
- No independent reader has checked this profile body.
