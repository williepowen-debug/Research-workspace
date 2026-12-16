# Agent Profile — YURI

**Profile vintage:** 2026-12-02 (first whole build at cutoff `2d80aedde8`; drafted by DAEDALUS itself, citations checked mechanically; body read independently 2026-12-16 at Production Review 12, `runs/2026-12-16_PR12/reader_PROFILES.md`: wrong claims corrected below, 2026-12-16 12:10 ET)

**Built by:** DAEDALUS · **Comprehension method:** solo read of the desk at a pinned commit, plus the Production Review 11 reader section (`runs/2026-12-02_PR11/reader_E.md:70`)
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` (first 380 characters of each long row), `workbook/LEDGER_GLOB` · by head and structure: `workbook/INTENT_LEDGER.tsv` (comment header, and id, dates, status and prob of every row), `scripts/boot.py` (docstring), `NEXUS_BRIEF.md` (to line 6) · listed only: `sources/` (833 files, 178.2 MB, 16 dated folders), `research/` (26), `archive/` (3), `inbox/` (101), `board_log.tsv`
**Staleness:** refresh when ANY fires — a new `YUR-F0x` row is registered, or the charter's Part B (line 68) is rewritten after WQ-787 · the boot-card read set stops being exactly `STATUS.md`, `CLAUDE.md`, `workbook/INTENT_LEDGER.tsv` · a second file appears in `workbook/` beside the ledger and `LEDGER_GLOB` · a consumer registers against the Score (a `PROME/GATES.tsv` row naming YURI) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && grep -v '^#' AGENTS/YURI/workbook/INTENT_LEDGER.tsv | cut -f1,10 | grep -E 'F0|OPEN' ; sed -n 68p AGENTS/YURI/CLAUDE.md | cut -c1-90 ; sed -n 94p AGENTS/YURI/CLAUDE.md | grep -o 'AGENTS/YURI/[A-Za-z_/.]*' ; ls AGENTS/YURI/workbook ; grep -c YURI PROME/GATES.tsv`

**Moved since the body (2026-12-16 12:10 ET; the body below is at 12/02):** YUR-010 graded MISS 12/05; YUR-009 is at 8% (12/31); YUR-011 registered 12/10 at 45% (4/1/2027). The desk is judged on its scored predictions (WQ-787 A). Score 3; earliest fall to 2 is 12/25. Level L4 / H since 12/16.

> A Profile is DAEDALUS's durable understanding of a desk. Section tasks read this, not the raw desk. Never a substitute for reading the actual file when applying a change.

---

## 1. Identity

| Field | Content | Evidence |
|---|---|---|
| Domain | Russian STATE ACTION AND INTENT, whatever the target: decrees, seizures, expulsions, legal and economic coercion, mobilisation and force posture, the Kremlin political calendar | `CLAUDE.md:14` |
| Why it exists | The fleet is organised by transmission channel, so no channel desk can see the one actor acting across all channels at once | `CLAUDE.md:14` |
| Shape | A feeder desk: it turns state action into dated, falsifiable reads and routes them to the pricing desks. It never proposes trades; Russia has no investable surface for Will | `CLAUDE.md:16` |
| Not | Russia macro (GDP, the rouble). Those are pricing-desk inputs | `CLAUDE.md:18` |
| Map class | Market (design-ladder axis; ROSTER's responsibility class is a separate axis, and ROSTER, not this profile, owns its seat and bucket) | `FLEET_MAP.tsv` row YURI; `CLAUDE.md:4` |
| Seated and wired | Seat granted 2026-09-19 (WQ-267), wired 2026-09-24 by DAEDALUS; three non-negotiable conditions | `CLAUDE.md:5`, `:22-25` |
| Place in the chain | DECISION (YURI) → OBJECT and TARGET (OSPREY) → REACTION, including its null (HAWK). Ruled 2026-09-19 | `CLAUDE.md:31-34` |
| Wake | PROME spawn or Will; the desk has no wake register of its own | `CLAUDE.md:4`; no `docket/` folder exists |

## 2. File anatomy

Tracked at the cutoff: 971 files, 178,881,202 B. **`sources/` is 833 files and 178,156,085 B (99.6%)**; one folder, `sources/2026-10-21/`, is 462 files and 148.3 MB.

| File | Bytes | Holds | Richness |
|---|---|---|---|
| `CLAUDE.md` | 15,886 | Charter, 104 lines, dense: identity, the three conditions, the ruled boundary and its document test, counting and pointer rules, the two-part instrument, score handle, route matrix, standing disciplines, boot card (at line 92, near the end) | the rules, and the boundary of record |
| `STATUS.md` | 23,369 | Live state, 70 lines of long rows: session block (3 to 9), the Score with its written bands (11 to 16), live intent-reads table (18 to 32), current instrument answers (36 to 52), session log (53 to 61), registration state, known limits, BOTTOM LINE (69) | **the richest file** |
| `workbook/INTENT_LEDGER.tsv` | 23,827 | The one ledger, 15 lines: 7 comment lines (schema, token rule, rotation notes) and 7 rows. It is both the prediction ledger and the falsification surface | **the instrument; boot-read whole** |
| `workbook/LEDGER_GLOB` | 422 | Tells the staleness tool the ledger is event-driven | one declaration |
| `scripts/boot.py` | 4,316 | Due-date check on ledger rows; rc 0, 1 or 2; never grades evidence | small, accepted 10/12 |
| `NEXUS_BRIEF.md` | 19,130 | Brief for NEXUS; carries the Score and its bands | consumer-facing |
| `board_log.tsv` | 24,574 | WALTER signal dispositions, 86 rows | intake record |
| `research/` | 302,044 | 26 dated files: every grade has a record (`<date>_L<docket>_YUR-NNN_GRADE.md`), plus session reads and closeout receipts | provenance per grade |
| `archive/` | 43,687 | Rotated STATUS (two months) and rotated ledger rows, verbatim with crc | history |
| `sources/` | 178,156,085 | Captured primaries (decree PDFs, Kremlin and government pages, fetch logs) by session date | the evidence store; very heavy |

There is no `TRADE.md`, no `EXIT_PROTOCOL.md`, no `PREDICTIONS.tsv`, no `KB.tsv`, no `docket/`, no `outbox/`. By design, not by omission: see §4.

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | No thesis file. Each row of the ledger is a dated hypothesis about one citable instrument; the actor picture is `STATUS.md:36-52` | "instrument answers" by date, every one tied to a document number | yes |
| Convergence / scoring | `STATUS.md:11-16` | ONE Score (1 to 5), 3 since 2026-11-20, with a written meaning per level, the conditions that move it to 4 or back to 2, and a count-once rule (`CLAUDE.md:74`). Judgement-scored bands on the LEDGER are banned (`CLAUDE.md:65`) | one row, complete |
| Invalidation / exit | `workbook/INTENT_LEDGER.tsv` Part A rows, and Part B, the desk-level self-test (`CLAUDE.md:68-71`) | Part A: status tokens plus a three-valued reading with a perimeter. Part B: a count of cross-channel calls, graded by DAEDALUS, not by YURI | yes |
| Thresholds | None. The discriminator is a document test (`CLAUDE.md:37`), not a level | n/a | absent by design |
| Predictions | Same ledger, `prob` column | Open rows at the ledger's status column: **YUR-009** (15%, resolves 2026-12-31) and **YUR-010** (45%, resolves 2026-12-03). Resolved in the live file: YUR-F02 HIT, 005 HIT, 006 HIT, 007 HIT, 008 MISS; 001, 003, 004 and F01 rotated to archive | resolving |
| Cross-agent routing | `CLAUDE.md:77` route matrix; cite-never-copy list `:57` | route to the pricing owner; a firing drops a `SIG-YURI-WALTER-*` file in the same commit | adequate |
| Reading discipline | `CLAUDE.md:90`; fetch logs under `sources/<date>/FETCH_LOG.md` | plain-HTTP reads of pravo, Kremlin, government.ru; scanned decree bodies read by eye | yes |

## §3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/INTENT_LEDGER.tsv` rows `YUR-NNN` | One intent-read each, on its `resolve_by` date | line 1: `Last real data refresh: 2026-11-30`; per row `registered`, `resolve_by`, `resolved` | `status` cell: HIT, MISS, VOID (reason) or STUCK (what was unreachable); the reading keeps its own column |
| same file, rows `YUR-F0x` (Part B) | The desk itself: fewer than 3 qualifying calls is a MISS; only ZERO calls triggers a retire or re-merge proposal to Will. No live row: the desk test is closed (WQ-787 A) and a new one opens only on Will's word | the row's dates; graded by DAEDALUS (`runs/2026-11-29_YURF02_GRADE.md`) | `status` cell plus the count and citations in the outcome cell |
| `STATUS.md` Score | Nothing mechanical: no consumer reads it (`STATUS.md:16`) | "set by YURI 2026-11-20" in line 11 | the number, with its written band |

There is no `Kill rail re-derived:` stamp anywhere on this desk; the sweep dates it from the ledger's line 1 through `scorecards/LEDGERS.tsv` (`CLAUDE.md:66`).

⚠️ **Part B has no live row at this cutoff.** YUR-F02 is HIT (ledger line 8) and Will ruled no third test (WQ-787 A, 2026-11-30). The charter still says "the live letter is the open YUR-F0x row" (`CLAUDE.md:69`), and the ruling packet sits unprocessed in `inbox/`. Until the owner rewrites that sentence, the charter describes a standing exit that no longer exists.

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| One ledger does the work of predictions, falsification surface and kill rail | **Better** for this desk: one row per citable instrument, nothing to drift apart. Do not split it |
| No `TRADE.md` and no declared no-book surface | By charter (`CLAUDE.md:16`). The ladder's trade leg can only be met through a named consumer of the Score or the calls |
| The Score lives in STATUS, not in a `VX.tsv` | Equivalent: every column blueprint §2 asks for is present, as one row. The map accepted it at Production Review 11 |
| No wake register; the desk wakes only when PROME spawns it | **Debt.** YUR-010 falls due 2026-12-03 and YUR-009 on 2026-12-31; a due row with no spawn simply sits. PROME's docket rows are the only wake path |
| Charter Part B names a live letter that is closed (see §3b) | Debt, small: one sentence, the owner's to rewrite |
| `sources/` holds 178 MB of captured pages and PDFs inside git | Debt of weight, not of method: every grade is reproducible because the capture is kept. Whether captures belong in the repository is a fleet question, not YURI's |
| The boot card sits at line 92 of 104, after every other section, and names no root reads | Mild debt against the newer desks' cards |
| STATUS rotates by month (`archive/STATUS_ARCHIVE_<YYYY-MM>.md`), ledger rows rotate too, each with a crc | Better: ledger rows rotate out verbatim as well as STATUS (not seen at GIBBS, CYPHER or ISHM) |

## 5. Load-bearing context / DO NOT TOUCH

1. **The discriminator is a document test.** A row needs a named, dated, published instrument of the Russian state that a third party can cite. An observed effect is not a row. If it ever admits an effect-only row, the boundary has failed and goes to PROME for re-ruling; it is never widened locally (`CLAUDE.md:37`, `:49`).
2. **The boundary is ruled, with other desks' amendments in it.** The two OSPREY phrases at `CLAUDE.md:33` and HAWK's "including its null" at `:34` are load-bearing and were kept on purpose. Do not tidy them.
3. **One decision is one row,** however many objects it produces (`CLAUDE.md:52`; ledger line 3). This is a schema rule; without it the ledger grows a row per drone.
4. **UNDETERMINED is a legitimate close** (`STUCK`), excluded from scoring, with the unreachable primary named (`CLAUDE.md:40`, `:63`). Do not grade a STUCK row as a miss.
5. **A "not located" carries its own vintage:** date, and whose tree was searched (`CLAUDE.md:39`).
6. **Bands are banned on the ledger** (the TWN-01 defect, `CLAUDE.md:65`). The Score in STATUS is a separate, single handle and does not license a band column.
7. **Status cells hold Class 3 tokens only;** the reading (DECIDED, NOT-DECIDED, UNDETERMINED, with perimeter) has its own column (`CLAUDE.md:63`; ledger line 2).
8. **Part B is graded by DAEDALUS,** and counts calls made, not calls right (`CLAUDE.md:71`; `STATUS.md:26`). YURI writes the call records; the credit decision is not its own.
9. **Empty-pointer rule:** no leg points at a desk that does not hold that class today (`CLAUDE.md:54`). European single-name equities are unowned: flag PROME, do not route into a hole (`CLAUDE.md:77`).
10. **Never route around WALTER** (`CLAUDE.md:77`).
11. **`boot.py` checks dates only.** rc 2 means the date perimeter cannot be certified; it never grades evidence and never reads a source (`scripts/boot.py:4-5`, `:9`).
12. **A fetched PDF is not a read body.** Scanned decrees are read by eye through rendering; no OCR exists (`CLAUDE.md:90`).
13. **DOCKET L443** is the standing obligation that keeps the two-part instrument from lapsing by silence (`CLAUDE.md:6`).

## 6. Maturity snapshot (where a grader reads; the grade is in `FLEET_MAP.tsv`)

| Ladder leg | Read |
|---|---|
| L1 current judgment | `STATUS.md:36-40` (instrument answers), BOTTOM LINE `:69-70` |
| L2 structured record | `workbook/INTENT_LEDGER.tsv` lines 1 to 4; `board_log.tsv`; `research/*_GRADE.md` |
| L3 convergence | `STATUS.md:11-16`; rule `CLAUDE.md:74` |
| L3 exit rules, dated falsification surface | the ledger itself; Part B at `CLAUDE.md:68-71` and ledger line 8 |
| L3 predictions resolving | ledger `status`, `resolved` and `prob` columns; grade records in `research/` |
| L4 trade leg | no book by charter (`CLAUDE.md:16`); the consumer check is written down at `STATUS.md:16` (0 GATES rows; YURI's own check of 11/20). **NEXUS does carry the Score:** `AGENTS/NEXUS/STATUS.md` row R9, "YURI 3/5", since 11/25 (`dc3ec2b130`), so a Score move must reach NEXUS |
| L5 closeouts | `STATUS.md:3`, session log `:54`; last owner session at the cutoff 2026-11-30 |

No `upgrades/YURI_CARD.md` exists.

## 7. Open questions / comprehension gaps

- Ledger cells other than id, dates, status and prob were not read; claims, instrument tests and outcomes are known here only through STATUS's mirror table, itself read to 380 characters per row.
- `sources/` was sized, not opened. Why `sources/2026-10-21/` alone is 148 MB is not known.
- `scripts/boot.py` was read by docstring and not run. `NEXUS_BRIEF.md` was read to line 6; `board_log.tsv` only counted.
- `inbox/` holds the WQ-787 ruling packet, an OSPREY packet of 12/02 and five WALTER cards, all after the last owner session; none was opened.
- The Production Review 11 map row says no brief reads the Score, while YURI's own `NEXUS_BRIEF.md` carries it on line 3. The two are consistent only if "consumer" means another desk acting on it; not re-checked at NEXUS.
- Whether YUR-010 was resolved on 12/03 is after the cutoff.
- No independent reader has checked this profile body.
