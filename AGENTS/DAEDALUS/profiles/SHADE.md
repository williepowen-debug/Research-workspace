# Agent Profile — SHADE

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `TRADE.md`, `thesis/PREDICTIONS.tsv`, `SCRATCH.md` (body), the open PROME inbox packet (head) · by head and structure: `MEMORY.md`, `REFERENCE.md` (section list, §10b), `MAINTENANCE.md` (entry list, newest entry), `NEXUS_BRIEF.md`, `LAST_COMPLETION.md`, `instruments/` (both headers), `research/L185_Q3_INSURER_READ_2026-11-06.md` §11, `domain/sources/` 01, 05, 08 headers, `sources/athene_statutory_2026-06-15/MANIFEST.md` header, `PROME/registry/READS.tsv` (desk column) · listed only: `archive/`, `inbox/` and `inbox/WALTER/` (open and processed), `outbox/`, `research/`, `sources/`, `board_log.tsv` (line count)
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes (fingerprint at cutoff `f8a9292f`); (2) the boot whole-read set changes (at cutoff: `STATUS.md`, `SCRATCH.md`, `MEMORY.md`; `REFERENCE.md` on demand by section); (3) `TRADE.md` disappears or loses its DECLARED FLAT banner, or the `thesis/` file set changes (at cutoff: `PREDICTIONS.tsv` only); (4) a READS row with desk SHADE appears in `PROME/registry/READS.tsv` (at cutoff: none) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)/AGENTS/SHADE" && (grep '^## ' CLAUDE.md | md5sum | cut -c1-8; grep -oE '^[0-9]+\. \*\*Read `[^`]+`' CLAUDE.md | tr '\n' ' '; echo; grep -c 'DECLARED FLAT' TRADE.md 2>&1; ls thesis/ | tr '\n' ' '; echo; awk -F'\t' '$2=="SHADE"' ../../PROME/registry/READS.tsv | wc -l)`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | PE-owned life insurers: captive and affiliated reinsurance, offshore entities, statutory forensics, FABN/FHLB funding, NAIC/SVO and rating machinery | `CLAUDE.md:4`, `:24-30` |
| Core question | When private-credit stress enters an insurance wrapper, does it become hidden leverage, funding fragility, or forced capital pressure? | `CLAUDE.md:9` |
| Class | Market (FLEET_MAP row: L4 / M, scored 2026-12-02) | `FLEET_MAP.tsv` |
| Boundary | BROCK owns fund, BDC and gate facts; SHADE adds the insurer balance-sheet, regulatory and funding consequence, cited `[CONF BROCK date]` | `CLAUDE.md:15-22` |
| Primary target | Apollo/Athene; single firing vector is Delaware Life (single-name) | `CLAUDE.md:57`; `STATUS.md:6` |
| Routing | To BROCK, LIQUID, REGINALD, NEXUS/PROME; reads owners, never re-derives | `CLAUDE.md:168-172`; `STATUS.md:105` |
| Live state at cutoff | 🟠 structural/latent; T-SHADE-01 NOT MET at the 11/27 close; composite 20/30; TRADE declared flat | `STATUS.md:6`, `:66`; `TRADE.md:3` |
| Last desk session | 2026-11-29 23:14 ET (`2835f9834d`) | `STATUS.md:3` |

## 2. File anatomy

Tracked at cutoff: 451 files, 5,278,572 B (`git ls-tree -r -l 46bee4f26c AGENTS/SHADE/`). No `scripts/` folder: the desk's code lives in `research/`.

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| (root) | 13 | 466,969 | `CLAUDE.md` 28,676 B, 191 lines; `STATUS.md` 22,250 B, 144 lines (68% of 32,550 B); `SCRATCH.md` 4,011 B; `MEMORY.md` 23,123 B; `REFERENCE.md` 44,173 B (over the cap, declared by-section); `MAINTENANCE.md` 63,453 B; `NEXUS_BRIEF.md` 16,347 B; `TRADE.md` 2,536 B; `board_log.tsv` 213,065 B, 313 rows; legacy `LAST_COMPLETION.md` (10/15), `OPEN_THREADS_2026-07-09.md`, `ARCH_REPORT_2026-06-26.md`, the 8/4 Athene grade card |
| thesis/ | 1 | 3,146 | `PREDICTIONS.tsv`: SHD-01..03 |
| research/ | 57 | 1,022,276 | per-session records (newest `SUNDAY_NIGHT_W3_CH3_FHLB_COLLATERAL_2026-11-29.md`); L673 close snapshots (JSON); NPORT crawlers (`.py`); `L781_scripts/` classifier for DLIC Schedule D |
| instruments/ | 2 | 28,250 | FABN supply-adjusted canary spec (8/13, "REGISTERED, NOT YET GRADED"); Key Ratios #2/#4 adopted letter (WQ-473 A / WQ-474 A) |
| domain/ | 8 | 221,650 | `domain/sources/01-08` KB reports, `LAST_REVIEWED: 2026-03`, stale-flagged |
| sources/ | 31 | 1,322,143 | Athene statutory text with `MANIFEST.md` (6/15); 10/12 freshness, gap-investigation and primary-gap receipts (AG55 PDF and template) |
| inbox/ | 286 | 842,172 | **17 open at cutoff:** 1 PROME packet (11/30 SoftBank/S&P) + 16 WALTER cards (11/30 to 12/02); rest processed |
| outbox/ | 16 | 69,585 | packets and receipts to PROME, HENRY, BROCK (7/09 to 10/13); `delivered/` holds only `.gitkeep` |
| archive/ | 36 | 1,297,784 | crc-stamped STATUS rotations (eight `STATUS_ROTATED_SECTIONS_*`, two `PRE-ROTATION`), MEMORY rotations, prior T-SHADE-01 letter, `tmp_aaia_extract/` |
| registry/ | 1 | 4,597 | `corrections_receipts.tsv` |

*Changed since the prior body:* `thesis/PREDICTIONS.tsv`, `TRADE.md` and the Key Ratios adopted letter now exist; STATUS fell from 32,462 B to 22,250 B.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `CLAUDE.md:66-70` Kill Paths (4 Independent); `STATUS.md` §1 `:46`, §4 `:80` (stages 1, 2, 3, 4, 4b, 5; full map `REFERENCE.md` §4) | Four independent kill paths plus a staged transmission map; no thesis file | Yes |
| Convergence / scoring | `STATUS.md:50-66` §3 Signal dashboard | 9 vectors on a 5-point stackable handle with an Independence column; composite over #1–5 and #7 = 20/30; single-name guard | Yes |
| Invalidation / exit | Kill paths `CLAUDE.md:66-70`; T-SHADE-01 `:86-106`; Delaware Life ladder `STATUS.md:88`; F-SHADE-01 in a research record | See §3b | Yes |
| Thresholds | `CLAUDE.md:72-80` environment band; Key Ratios `:32-55` with the adopted letter in `instruments/` | Band and T-SHADE-01 level leg disagree by construction, stated at `:108` | Yes |
| Predictions | `thesis/PREDICTIONS.tsv` | 3 rows: SHD-01 NO-VERDICT (11/16), SHD-02 HIT (11/18), SHD-03 OPEN to 12/31; confidence at registration; no Resolve_By column, dates in free-text Timeframe | Thin but resolving |
| Trade surface | `TRADE.md` | DECLARED FLAT 11/29 with four existing-letter conditions that send a finding to TERRY | Present |
| Cross-agent routing | `CLAUDE.md:168-172`; `STATUS.md:105-112` §7; `NEXUS_BRIEF.md` | "Read the OWNER, never re-derive"; CCC channel one owner each | Yes |
| Session handle | `STATUS.md:140-142` BOTTOM LINE; `SCRATCH.md` | Plain-language dated bottom line; SCRATCH is the canonical handoff | Yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `CLAUDE.md:66-70` Kill Paths | The insurer-wrapper thesis, four ways (FABN rollover, AG 55, Egan-Jones, war/macro) | `:67` "(Currently YELLOW per 6/22 ladder" (the only stamp; live colour is at `STATUS.md:72`) | Path colour; RED = FABN spread >250 bp or a pulled syndication (`:67`, `:75`); routed to TERRY per `TRADE.md:13` |
| `CLAUDE.md:86-106` T-SHADE-01 | Arms the pre-registered statutory dig (STATUS §10 item 8, a→d) | `:99` "registered 2026-10-12T16:53:12-04:00"; `:102` WQ-756 A "Will 2026-11-26 12:41 ET" | Dated reading MET / NOT MET at a named close in STATUS Signal Status (`STATUS.md:6`) and §6 (`:89`); records in `research/L673_*`; on MET, the dig (`:106`) |
| `CLAUDE.md:72-80` environment band | Credit-environment colour only, not an arming condition | none in-row; live values `STATUS.md:6`, `:74` | Green/yellow/red per signal |
| `STATUS.md:88` Delaware Life escalation ladder | Vector #1 escalation, rungs (0)–(6), independent | in-row: "(0) … ✅ MET 8/28", "(4) … EXECUTING (Q3 Note 22, 11/18)" | Status cell "Live — (0) MET, (4) EXECUTING"; rungs 1, 2, 3, 6 route to TERRY (`TRADE.md:14`) |
| `STATUS.md:98-99` W3 and W2 tests (shared with BROCK) | W3: the deterioration read; W2: the bloc's instrument set (retraction owed) | W3 row dated 2026-11-30; W2 "Standing" | W3 graded by BROCK; SHADE channel 3 NOT REVERSED (`:32`) |
| `research/L185_Q3_INSURER_READ_2026-11-06.md:262-266` F-SHADE-01 | Withdraws "live transmission channel" for Athene; re-score proposal to PROME | `:262` "written 2026-11-06"; test date 2027-03-31; gate HY >300 bp on 30 sessions | Pointer only in `STATUS.md:124`; not in charter or `thesis/` |
| `thesis/PREDICTIONS.tsv` | Each SHD row's Invalidation column | `:2` "# Created 2026-11-06" (no as-of scoreboard line) | Status cell HIT / NO-VERDICT / OPEN + Date_Resolved + Outcome |
| `instruments/FABN_SUPPLY_ADJUSTED_CANARY_SPEC_2026-08-13.md` | Kill-path-1's supply-adjusted second reading (S1/S2/S3) | `:3` "**Dated spec:** 2026-08-13 · **State:** REGISTERED, **NOT YET GRADED**" | State token in the header |

The scanner should also read `TRADE.md:3` (flat state) and `STATUS.md:3` (Last Updated) as clocks, not kill surfaces.

## 4. Deviations from standard

| Deviation | Verdict | Evidence |
|---|---|---|
| No thesis file; thesis is the charter's kill paths plus STATUS §1, §3, §4 | Equivalent, but the thesis falsifier F-SHADE-01 sits in a research record reached only by a STATUS pointer | `STATUS.md:124`; `research/L185…:262` |
| Charter never names `TRADE.md`, `thesis/PREDICTIONS.tsv` or F-SHADE-01; Files table lists neither | Debt (stale charter anatomy) | `CLAUDE.md:177-188` |
| Charter §Source Documents still says "If future `domain/sources/` scaffolding is built"; it exists | Debt (stale pointer, carried from the prior body) | `CLAUDE.md:175` |
| No READS rows for SHADE although STATUS, SCRATCH and MEMORY are whole boot reads | Debt; PROME commits READS | `CLAUDE.md:129-131`; READS desk column, 0 rows |
| `PREDICTIONS.tsv` has no Resolve_By column; resolve dates are free text | Debt | `PREDICTIONS.tsv:3` |
| STATUS §1 top-line still cites the 11/6 close while the header carries 11/25 and 11/27 | Debt (stale line) | `STATUS.md:46` vs `:6` |
| Glued words in STATUS §3 and §10 ("FiveQ2AMAPS positions$13.515B namedfloor") | Debt against the root Output Canon | `STATUS.md:71`, `:133-134` |
| 17 inbox items open since the last session (11/29) | Debt (currency) | inbox listing |
| `REFERENCE.md` over the read cap, declared on-demand by section | Equivalent, declared | `CLAUDE.md:132`; `REFERENCE.md:3` |
| Symmetric read→write boot/closeout pairing | Better | `CLAUDE.md:123` |
| Session delta in `research/`, STATUS keeps verdict and live rails | Better; this is what holds the byte budget | `CLAUDE.md:154`; `STATUS.md:21` |
| No desk check scripts; closeout uses root `read_cap_check.py` | Equivalent | `CLAUDE.md:163` |

## 5. Load-bearing context / DO NOT TOUCH

1. **crc-stamped verbatim rotations.** Each archived STATUS block carries a crc32 and a `tail -n +N` offset; verify by recomputing, never by the banner (`STATUS.md:4`, `:39`; `CLAUDE.md:163`). Never edit archived copies.
2. **T-SHADE-01 letter.** The sign leg is directional, not relative (`CLAUDE.md:96`); it is a dated reading, never a standing state (`:103`); the window-sensitivity guard (`:97`); the 10/12 prospective window with no retrofit (`:99-100`); the WQ-756 A branch (`:102`). All are ruled text.
3. **Ownership split:** LIQUID owns the HY OAS series and its readings; SHADE keeps no parallel series or sustain count (`CLAUDE.md:98`; `STATUS.md:108`). X1 and T-SHADE-01 stay two named tests (WQ-644 A, `STATUS.md:108`).
4. **T-SHADE-01's sign leg ≠ BROCK's wrapper half** (`CLAUDE.md:105`); **T-SHADE-01 ≠ the HY environment band** (`:108`). Cite each by name.
5. **CCC ratios: SHADE registers neither;** agreement between the two is arithmetic (`STATUS.md:109`).
6. **Live guards:** 12× leverage retracted (filing says 5.1×); n=2 distributors, "paused" ≠ terminated, refutation pre-registered; never quote S2 without S1 (`STATUS.md:42`).
7. **Four Delaware Life denominators** — quote the pair (`REFERENCE.md:193`).
8. **Peer-relative sub-row on funding spreads** (`MEMORY.md:31`).
9. **No dig absent a trigger** (`CLAUDE.md:106`; `STATUS.md:135`).
10. **BROCK boundary and `[CONF BROCK date]` form;** no duplicate BROCK dashboard (`CLAUDE.md:22`).
11. **Key Ratios #2 and #4 adopted letter:** "transcribe, never improve"; any change is Will-gated (`instruments/KEY_RATIOS_2_4_ADOPTED_LETTER.md:5`; `CLAUDE.md:34`, `:51`).
12. **board_log.tsv is searched with grep, never read** (over the cap; a truncated read drops the newest rows) (`CLAUDE.md:140`).
13. **NEXUS_BRIEF fold only on change, and then last** (`CLAUDE.md:162`).
14. **TRADE.md creates no consequence;** its conditions cite existing letters only (`TRADE.md:9`). Do not add thresholds there.
15. Statutory provenance tree (`sources/athene_statutory_2026-06-15/MANIFEST.md`) and the NPORT crawlers in `research/`.

*Old items now dead:* "No post-pause flow figure exists" guard — retired 11/18 (`STATUS.md:42`). Every line number in the prior body's list has moved; items 1–6, 9–10 and 14 of the old list survive under the citations above.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (SHADE row: L4 / M, 2026-12-02). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0 skeleton | `CLAUDE.md` §SPAWN PROTOCOL `:119-164` |
| L1 live state and judgment | `STATUS.md:3`, `:6`, BOTTOM LINE `:140-142`; §1 `:46` (stale) |
| L2 accruing record | `thesis/PREDICTIONS.tsv`; `research/` records; `board_log.tsv` row count; `REFERENCE.md` §2 |
| L3 convergence | `STATUS.md:50-66` |
| L3 exit rules | `CLAUDE.md:66-70`, `:72-80`, `:86-106` |
| L3 predictions resolving | `PREDICTIONS.tsv:4-6` Status column |
| L3 dated falsification | F-SHADE-01 `research/L185…:262-266`; T-SHADE-01 dated reads `STATUS.md:6`, `:89` |
| L4 trade leg | `TRADE.md:3`, `:9-17` |
| L4 signals flowing | `NEXUS_BRIEF.md:5`; W3 channel 3 to BROCK `STATUS.md:32`; TERRY no-card notes (TERRY's tree) |
| L5 currency | open inbox count; READS rows; `STATUS.md:46` against `:6` |

Upgrade card: `upgrades/SHADE_CARD.md` (not opened this pass).

## 7. Open questions / comprehension gaps

- **Inbox count disagrees with FLEET_MAP.** At the cutoff I count 16 WALTER cards plus 1 PROME packet (17 items); the FLEET_MAP row and the reader say 17 WALTER cards plus one PROME packet.
- Not read: `research/` bodies (except F-SHADE-01 §11), `MAINTENANCE.md` beyond its entry list and newest entry, `MEMORY.md` beyond lines 30–34, `REFERENCE.md` beyond §10b and headers, `NEXUS_BRIEF.md` past its header, `outbox/` bodies, WALTER cards, archives. `upgrades/SHADE_CARD.md` not opened.
- TERRY's no-card notes (11/18, 11/26) were not re-read; the L4 signals leg relies on the reader's citations.
- Whether `falsification_scan.py` now sees `thesis/PREDICTIONS.tsv` or F-SHADE-01 was not tested (no scripts run).
- The FABN canary spec still says NOT YET GRADED while STATUS quotes S1 and S2 readings (`STATUS.md:72`, `:97`); whether a graded reading exists was not established.
- REFERENCE §10b still lists the predictions ask as 🔴 OPEN (`REFERENCE.md:90`) after the ledger was built: a stale cold-half line, not checked further.
- The open PROME packet asks SHADE to correct an "S&P negative outlook since March 2026" line; where that line lives was not traced.
- WQ-678 Changelist B (nine optional charter trims) deferred, none applied (`STATUS.md:129`); contents not read.
