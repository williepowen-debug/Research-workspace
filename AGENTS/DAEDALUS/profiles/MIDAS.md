# Agent Profile — MIDAS

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `SCRATCH.md` · by head and structure: `OPEN_ITEMS.md` (§ Open now whole), `THESIS.md` (headings, top stamps, § M1), `TRADE.md` (header, scope, outlook lines, unfreeze), `NEXUS_BRIEF.md`, `README.md`, `LESSONS.md` head, `workbook/PREDICTIONS.tsv` (header, Status counts, every OPEN row), `workbook/VX.tsv` (ids, Source column), `workbook/KB.tsv` (header, last row), `boot.py` (docstring, `predictions_due`, leg list), `metals_watch.py` (docstring, constants), `sources/SOURCES.md` (Treasury row), heads of the WQ-451 letter, the WQ-763 grade, the retired M1 successor draft, the 11/30 sweep `grade.py`, `kernel/staged_submissions/README.md`, the undrained PROME packet · listed only: `inbox/`, `outbox/`, `archive/`, `analysis/`, `gold/`, `shared/`, `sources/`, the other metal folders, `reports/`; `cot_*.py`, `grade_*.py`, `settle_check.py`, `refresh_metal_kbs.py` and the three test files were not opened.
**Staleness:** refresh when ANY fires — (T1) the charter's `## ` section list changes · (T2) the boot read set changes (today: SCRATCH, STATUS, OPEN_ITEMS, then `boot.py`) · (T3) `TRADE.md` stops reading `# LIVE ledger.` / DECLARED FLAT, or a root-level EXIT or KILL file appears · (T4) STATUS loses `## Exit / invalidation` or its `Kill rail re-derived:` stamp line, or the PREDICTIONS.tsv header changes · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && R=${REV:-HEAD} M=AGENTS/MIDAS && echo "T1 $(git show $R:$M/CLAUDE.md | grep '^## ' | cut -c4-24 | tr '\n' '|')" && echo "T2 $(git show $R:$M/CLAUDE.md | sed -n '/^## BOOT SEQUENCE/,/^## CLOSEOUT/p' | grep -oE '(Read|Run) `[A-Za-z_]+\.(md|py)`' | tr '\n' '|')" && echo "T3 $(git show $R:$M/TRADE.md | sed -n 2p) flat=$(git show $R:$M/TRADE.md | grep -c 'DECLARED FLAT') kill_files=$(git ls-tree --name-only $R $M/ | grep -ciE 'EXIT|KILL')" && echo "T4 exit=$(git show $R:$M/STATUS.md | grep -cE '^## Exit / invalidation|^\*\*Kill rail re-derived:') pred=$(git show $R:$M/workbook/PREDICTIONS.tsv | head -1 | tr '\t' ',')"`
*Values at cutoff:* T1 = 17 headings, IDENTITY through BOTTOM LINE · T2 = Read SCRATCH, Read STATUS, Read OPEN_ITEMS, Run boot.py · T3 = `# LIVE ledger.`, flat=2, kill_files=0 · T4 = exit=2, `id,made,channel,prediction,resolve_date,status,conf_tier,if_falsified,criteria,resolution`.

---

## 1. Identity

| Item | At cutoff | Evidence |
|---|---|---|
| Domain | Metals as two macro tells: monetary (gold, silver) and industrial (copper, platinum, palladium), through four channels M1, M2, I1, I2 | CLAUDE:4-5, :80-94 |
| Class | Market (charter "Market-agent"; FLEET_MAP Class `Market`, L4 / H) | CLAUDE:4 |
| ROSTER | "Full domain authority; proof criteria pending", built by DAEDALUS 2026-07-11 | ROSTER:93 |
| Transmission | `{BOND, ZHAO} ↔ MIDAS → {LIQUID, HENRY}`; HAWK for PGM supply geopolitics | CLAUDE:6, :69-74 |
| Guard | channels-first; never "track commodities broadly"; silver, platinum, palladium are first-class coverage (Will 2026-09-25), which adds depth, not channels | CLAUDE:23-24, :67 |
| Book | none; TRADE is DECLARED FLAT; TERRY constructs, Will approves | TRADE:9 |
| Spawned by | PROME or Will (last session launched by PROME on Will's word) | SCRATCH:5 |

## 2. File anatomy (tracked at `46bee4f26c`)

1,140 tracked files, 115,207,887 bytes.

| Folder | Files | Bytes | Role |
|---|---:|---:|---|
| (root) | 24 | 320,543 | charter, STATUS (13,400 B, 41% of 32,550), SCRATCH (1,291 B), OPEN_ITEMS (9,330 B), THESIS (24,213 B), TRADE (11,126 B), NEXUS_BRIEF, README, LESSONS (index only), METALS_CATALOG, KB_METALS, `board_log.tsv`; eight tools and three tests |
| `workbook/` | 6 | 438,681 | KB (306 rows, last KB-MIDAS-307), PREDICTIONS (22 rows), VX (5), FLOW (5), SCHEMA, MIDAS-06 Kernel companion |
| `analysis/` | 69 | 1,325,521 | dated analyses plus the monthly `*_ARCHIVE_*` files (STATUS, SCRATCH, OPEN_ITEMS, NEXUS_BRIEF, THESIS, LESSONS bodies) |
| `gold/` | 278 | 27,999,655 | gold research and dated source bundles (WQ-451 letter, WQ-763 grade) |
| `shared/` | 271 | 40,335,593 | multi-metal research and bundles, incl. the 11/30 band producer `grade.py` |
| `sources/` | 256 | 34,882,050 | SOURCES register, COT consumed ledgers, FROZEN COT reference distributions |
| `copper/` `platinum/` `palladium/` `silver/` | 14 / 9 / 3 / 2 | 1,510,476 / 7,530,259 / 88,559 / 51,923 | per-metal README, generated KB view, research |
| `inbox/` | 169 | 515,256 | 84 in `processed/`, 82 in `WALTER/processed/`; 3 pending (below) |
| `outbox/` | 23 | 66,436 | sender copies |
| `kernel/` | 4 | 15,054 | three staged MIDAS-06 commands, "NOT SUBMITTED, NOT LIVE COMMANDS" |
| `archive/` `reports/` `registry/` | 9 / 2 / 1 | 88,947 / 36,952 / 1,982 | July–August outbox and sweep; August attribution reports; corrections receipts |

Pending at cutoff: PROME's 12/01 Treasury curve-link packet and WALTER signals SIG-W-20261201-008 and -018. No MIDAS session since 11/30 (`40b460fa6b`).

## 3. Per-dimension local representation

| Dimension | Where it lives | Form | Rich? |
|---|---|---|---|
| Current judgment | STATUS § Current state (:5-14) | four-row box, composite 11/20 (2+4+1+4), one shared root | yes |
| Gold rules | STATUS:16-22 (stated once); THESIS:31 "Standing rules retained" paragraph | six numbered rules: flip, instrument, latch, contract, kill line, not settled | yes |
| Convergence | STATUS § Domain and scoring state (:32-49) | charter columns plus ETF band table; producer named (:49) | yes |
| Thresholds | CLAUDE § THRESHOLDS (:125-160) | metric bands; silver/PGM T, C, S legs; max-of-legs and shared-root rules | yes |
| Exit / invalidation | STATUS § Exit (:51-62) | standing rule / state @ level / FIRED triad, fired-count 1 of 4 | yes |
| Predictions | `workbook/PREDICTIONS.tsv` | 10 columns incl. `if_falsified`, `criteria`; 22 rows: HIT 10, MISS 1, NO-FIRE 2, INDETERMINATE 2, RESOLVED-c 2, OPEN 5 | yes |
| Action list | OPEN_ITEMS § Open now | the one list; SCRATCH and STATUS:70-74 point to it | yes |
| Learning | LESSONS.md hooks; bodies in `analysis/LESSONS_ARCHIVE_2026-08.md` and `-09.md` | index plus archive; both places at closeout (CLAUDE:55) | yes |
| Routing | CLAUDE § CROSS-AGENT ROUTING; NEXUS_BRIEF (one current block) | direct packets; NEXUS rewritten only on change (WQ-719 A, CLAUDE:54) | yes |
| Trade interface | TRADE.md | DECLARED FLAT, outlook lines, three-part unfreeze | yes |

Open predictions at cutoff (every OPEN row):

| ID | Channel | Resolves | Claim (short) |
|---|---|---|---|
| MIDAS-12 | M1 | 2027-01-20 | GLD return positive from the October 19 reference |
| MIDAS-18 | M1 | 2026-12-31 | GLD trust at least 1,045.64 t |
| MIDAS-19 | M2 | 2026-12-31 | SLV d200 above −20% (silver leaves red) |
| MIDAS-21 | I2 | 2026-12-04 | palladium COT net/OI (as-of 12/01) above −30% |
| MIDAS-22 | I1 | 2026-12-18 | LME copper stock at least 350,000 t |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `STATUS.md` § Exit / invalidation (:51-62) | M1 (three legs: $3,317 with DFII10 < 2.6; WGC CB < 100 t a quarter; three-week re-decouple), M2 GSR > 95, I1 copper −20% AND LME +100%, I2 SA/Russia outage | :53 `**Kill rail re-derived: 2026-08-07.**`; per-cell `[11/27 …]` | FIRED? column `**🔴 FIRED historically**` / `NOT-FIRED`; `**Fired-count: 1 of 4**` (:62) |
| `STATUS.md` § Gold (M1) rules (:16-22) | M1 score: flip to 2 and the latch (only rule 3 lifts it) | :3 `**As of 2026-11-30 00:34 ET, on the Friday 11/27 closes …` | `(FIRED; run since 11/10)`; latest weekly endpoint in rule 3 |
| `THESIS.md` M1/M2/I1/I2 sections | mechanism falsifiers per channel | :3 `**November 29, 23:30 ET (WQ-771 A):**`; each section opens with `**Current state, November 30 (11/27 closes):**` | prose per section |
| `workbook/PREDICTIONS.tsv` | each registered claim; `if_falsified` carries the consequence | `made` and `resolve_date` columns | `status` token (HIT, MISS, NO-FIRE, INDETERMINATE, RESOLVED-c, OPEN) |
| `TRADE.md` § Existing outlook invalidation lines (:40-53) | one- and three-month GLD leans | :3 `Last real data refresh: 2026-11-29 (…)` | `**CROSSED**` / `Not crossed`; accumulation line fired, lean NEUTRAL (:48) |
| `gold/research/2026-10-23_WQ451-decomposition-letter.md` | WQ-451 L1/L2/L3 (liquidation, haven, official flow) | :3 `**MIDAS · dated 2026-10-23 (Fri), committed 14:05:12 ET …` | frozen letter; grades live in OPEN_ITEMS:16 and dated grade files |
| `analysis/2026-10-12_M1-successor-DRAFT.md` | nothing: retired | :3 `RETIRED 2026-10-29 00:03 ET` (WQ-522) | do not scan as live |

## 4. Deviations from standard (+ why)

| Deviation | Verdict | Evidence |
|---|---|---|
| Kill-rail stamp stays 2026-08-07 while M1 leg 1 was re-specified by Will 11/27–11/29 (WQ-758 A, 770 A, 771 A); the desk says no leg was re-derived | debt, small; errs toward stale (the safe direction); reader D2 calls it arguable | STATUS:53, :21 |
| Charter and STATUS cite "`THESIS.md` § Standing rules"; THESIS has no such heading, only a bold "Standing rules retained" paragraph | debt (navigation) | CLAUDE:139, STATUS:16, THESIS:31 |
| Silver/PGM band legs are computed by a dated producer, not the boot watch; STATUS and VX say so | equivalent (declared; the old M-F2 is closed) | STATUS:49, VX:3, VX:5 |
| Two real-10Y sources: boot watch reads FRED DFII10 (MIRROR); grades read the Treasury real par curve (PRIMARY). Treasury's old CSV links return 404 since 12/01; SOURCES.md still names the old form; PROME's packet is undrained | debt, live; the next grade producer that copies an old `capture.py` fails loudly | metals_watch:13, STATUS:17, SOURCES:68, inbox packet :1 |
| `metals_watch.py` docstring says Westmetall is "scraped with a browser UA"; the code sends the honest `research-bot/1.0` | debt (docstring drift) | metals_watch:26, :352 |
| Charter test line "42 passed 2026-10-23" is an October count; not re-run | unverified | CLAUDE:244 |
| OPEN_ITEMS is the one action list; STATUS carries a Codes glossary | better | OPEN_ITEMS:3, STATUS:24-30 |
| MIDAS has no rows in `PROME/registry/READS.tsv` (most desks have none) | observation, not a desk defect | READS.tsv at cutoff |

Changed since the prior body: M1 is 2 on a ruled MIRROR instrument, so "authenticated settlement gates M1" is dead.

## 5. Load-bearing context / DO NOT TOUCH

| # | Item | Evidence |
|---|---|---|
| 1 | Gold M1 rules are stated once in STATUS § Current state and in full in THESIS; do not restate them elsewhere | CLAUDE:139 |
| 2 | The latch: once 2, M1 leaves 2 only by rule 3 (gold up with real yields up, endpoint to endpoint over three weeks); a rebound above $4,050 alone does not restore 4. History 10/23 → 11/09 is not re-graded (WQ-768 B) | STATUS:19, :62 |
| 3 | The price instrument is the vendor bar cross-checked against Hammerstone, carried as MIRROR, not an exchange settlement; a bar read after the evening reopen belongs to the next session | STATUS:18 |
| 4 | Kill line $3,317 fires only with DFII10 under 2.6%, on the same vendor pair and contract month as the flip | STATUS:21 |
| 5 | OPEN_ITEMS § Open now is the only forward list; SCRATCH holds a pointer plus the last session note | OPEN_ITEMS:3, SCRATCH:3, CLAUDE:226 |
| 6 | Live prediction rows stay in `workbook/PREDICTIONS.tsv` because `grade_midas07.py` and `scripts/asmade_audit.py` read it verbatim | CLAUDE:173 |
| 7 | `grade_cot3.py`, `grade_midas07.py`, `settle_check.py` are not boot-wired on purpose (closed questions) | boot.py:35, CLAUDE:35 |
| 8 | COT consumed ledgers: clear a boot flag by appending a row after reading; a row means read, not published | CLAUDE:35, :240 |
| 9 | FROZEN COT reference distributions are never re-fit | CLAUDE:241, :243 |
| 10 | Generated metal KB views come from `workbook/KB.tsv` plus `KB_METALS.tsv`; never hand-edit them | CLAUDE:215 |
| 11 | Dated `capture.py` files importing `curl_cffi` are records, never re-run | OPEN_ITEMS:19 |
| 12 | Top-level tool paths (boot, watch, COT pullers, graders) stay put; `metals_watch.py` imports FORGE `fetch.py`, a FORGE edit if extended | CLAUDE:209 |
| 13 | New lessons go in both places: body in `analysis/LESSONS_ARCHIVE_2026-08.md`, hook in LESSONS.md | CLAUDE:55 |
| 14 | MIDAS-06 Kernel staged commands are not submitted and confer no grant | kernel/staged_submissions/README:1 |

Old items kept after re-check: channels-first scope, frozen letters and tool paths, MIRROR vs settlement distinction, consumed means read, generated views, MIDAS-06 not live. Dead: "authenticated settlement still gates official M1"; "current missing certified-price input cannot be called new clear/fired" (STATUS:57 now gives a dated not-fireable read); "hot files near read cap" (STATUS 41%); M-F1, M-F3, M-F4 as open findings (repaired 11/06 `f8fcba81c1`, run 20 of 20 by DAEDALUS: `runs/2026-12-02_MIDAS_GUARD_RUNS.md`); M-F5 overdue contract map (next review 12/04, metals_watch:130); M-F6 divergent forward lists.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (L4 / H). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | CLAUDE.md sections (T1 list) |
| L1 current judgment | STATUS:3-14; bottom line :76-83 |
| L2 logging | PREDICTIONS.tsv; KB.tsv; `board_log.tsv` |
| L3 convergence | STATUS:32-49 |
| L3 exit rules | STATUS:51-62 |
| L3 predictions resolving | PREDICTIONS.tsv `status` column; MIDAS-11, -13, -20 HIT and -17 MISS since 11/18 (reader D2 (a)) |
| L3 dated falsification | § 3b rows; STATUS:53 stamp |
| L4 trade leg | TRADE:9 DECLARED FLAT, :55-63 unfreeze; TERRY NO CARD records |
| L4 signals flowing | NEXUS_BRIEF:3; packets to TERRY, ZHAO, HENRY |
| L5 clean closeouts | the next owner closeout (the 12/04 session), read against OPEN_ITEMS:7-11 and the undrained packet |
| L5 mechanical QC | N/A (WQ-181 ②) |

No `upgrades/MIDAS_CARD.md` exists in the working tree.

## 7. Open questions / comprehension gaps

1. **Guards read by behaviour only:** the 11/06 repairs passed DAEDALUS's 20 cases today; the repaired code was not read by a second reader, and I read only `predictions_due` and constants.
2. **Not opened:** `cot_gold.py`, `cot_metals.py`, `grade_cot3.py`, `grade_midas07.py`, `settle_check.py`, `refresh_metal_kbs.py`, the three tests, FLOW.tsv, KB rows, NEXUS_BRIEF beyond line 3, THESIS M2/I1/I2 bodies, any archive, the two pending WALTER signals.
3. **Treasury link:** whether any current MIDAS producer, rather than only dated captures, reads the retired CSV form; SOURCES:68 suggests the register still names it.
4. **Kill-rail stamp:** whether quantifying "without a yield spike" as DFII10 < 2.6 counts as a re-derivation is a DAEDALUS standard question, not settled here.
5. **I1 design question** (copper bands ORANGE/RED while I1 scores 1) and the GSR pair after December (DOCKET L1303, 12/11) are open with PROME and Will (OPEN_ITEMS:12, :20).
6. **After the cutoff:** the 12/04 contract switch and weekly endpoint will change STATUS rules 3 and 4; they do not fire T1 to T4.
