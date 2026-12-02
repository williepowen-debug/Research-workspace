# Agent Profile — FALCON

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `SCRATCH.md`, `MEMORY.md`, `LESSONS.md`, `NEXUS_BRIEF.md`, `LAST_COMPLETION.md`, `SOURCES.md` (grep), `workbook/EXIT_PROTOCOL.md`, `VX.tsv`, `FLOW.tsv`, `WARRISK.tsv`, `KB.tsv` (Status and Stale_By columns), `thesis/THESIS.md`, `thesis/PREDICTIONS.tsv` (header, Status column), `thesis/CHANGELOG.md`, `domain/` instrument headers (VESSELS, CASUALTIES, STRIKES, CASUALTY_RATCHET, FRESH_LEG_BASELINE), all five `scripts/*.py` (docstring, exit paths), `templates/SCRATCH.template.md`, `board_log.tsv:272-273`, `PROME/GATES.tsv` row 8, `PROME/registry/READS.tsv` FALCON rows, `AGENTS/_NETWORK.md` FALCON edges, the 2026-10-30 DAEDALUS packet and FALCON's 11-04 reply · listed only: `archive/`, `inbox/` (all processed), `outbox/`, `research/`, `reports/`, `domain/sources/`, `domain/firms/`, `domain/tankermap/`
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes (md5 fingerprint at cutoff `a1a76ee5`); (2) the boot read set changes (at cutoff: `STATUS.md`, `SCRATCH.md`, `LESSONS.md`, `MEMORY.md`, `AGENTS/VOCABULARIES.tsv` + `workbook/SCHEMA.tsv`); (3) the tracked file set of `thesis/`, `scripts/` or `workbook/` changes (a script retired or added, `workbook/LEDGER_GLOB` appearing, the FAL-01 scaffold leaving) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)/AGENTS/FALCON" && (grep '^## ' CLAUDE.md | md5sum | cut -c1-8; grep -oE '^[0-9a-z]+\. \*\*Read `[^`]+`' CLAUDE.md | tr '\n' ' '; echo; git ls-files thesis scripts workbook | tr '\n' ' '; echo)`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | US/Israel/Iran–Gulf war theater: Hormuz, Gulf-state targeting, Iran leadership, tanker attacks, Bab al-Mandab/Houthi, Baghdad/Iraq PMF discriminator | `CLAUDE.md:4` |
| Class | Market (FLEET_MAP row, map L4 / H) | `FLEET_MAP.tsv` FALCON row |
| Origin | Spun out of HAWK 2026-07-12; sibling OSPREY; HAWK is parent and synthesis layer | `CLAUDE.md:5` |
| Routing | Routine reads via `NEXUS_BRIEF.md` to HAWK; acute 🔴 direct to BRENT with HAWK copied | `CLAUDE.md:126`, `:279` |
| Boundaries | Oil prices, storage, tankers belong to BRENT; Suez/Malacca and global war-risk synthesis to HAWK | `CLAUDE.md:8`, `:251-263` |
| Ladder | 3-tier B / C / D (no Scenario A) | `EXIT_PROTOCOL.md:43` |
| Live state at cutoff | B 1 / C 14 / D 85 held at the 12/02 weekly review; convergence 43/50; 7 confirmed ship losses | `STATUS.md:9`, `:106`, `:13` |

## 2. File anatomy

Tracked at cutoff: 753 files, 7,002,983 B (`git ls-tree -r -l 46bee4f26c AGENTS/FALCON/`).

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| (root) | 9 | 339,919 | `CLAUDE.md` 47,738 B (95.5% of the 50,000 B charter ceiling; history moved out 11/19); `STATUS.md` 28,976 B, 134 lines (89% of 32,550 B); `LESSONS.md` 24,319 B (74.7%); `MEMORY.md` 23,886 B (73.4%); `SCRATCH.md`; `NEXUS_BRIEF.md`; `LAST_COMPLETION.md`; `SOURCES.md`; `board_log.tsv` 171,660 B (grep-only cold) |
| thesis/ | 6 | 201,731 | `THESIS.md` v3.1; `PREDICTIONS.tsv` 30,619 B (94%); `PREDICTIONS_ARCHIVE.md`; `TIMELINE.md`; `CHANGELOG.md`; `FAL-01_REREGISTRATION_SCAFFOLD.md` |
| workbook/ | 7 | 889,616 | `KB.tsv` 742,271 B; `VX.tsv` 10 vectors; `FLOW.tsv` 5 rows; `FLOW_HAWK_MIGRATED_FROZEN.tsv`; `EXIT_PROTOCOL.md` v4 19,264 B; `WARRISK.tsv`; `SCHEMA.tsv` |
| domain/ | 75 | 1,174,801 | gate and baseline letters (FRESH_LEG_BASELINE, BYPASS_INTEGRITY_BASELINE, FALSE_FIRE_REGISTER, CASUALTY_RATCHET, GCC_INPORT_HULL_WATCH, IRAQ_PMF review, KHARG source); ledgers `vessel-incidents/VESSELS.tsv`, `casualties/CASUALTIES.tsv`, `energy-strikes/STRIKES.tsv` + 6 dated ANALYSIS files; `firms/` 9, `tankermap/` 13 raw pulls; `sources/` 37 STATUS rotations |
| scripts/ | 9 | 41,137 | 5 watchers + 4 state JSONs |
| inbox/ · outbox/ | 499 · 25 | 1,578,575 · 124,920 | inbox fully processed (0 open packets); outbox 22 legacy memos 7/17–8/20 + 2 later, `delivered/` empty |
| archive/ | 10 | 243,294 | `CHARTER_HISTORY_2026-11-19.md`, EXIT v2/v3 archives, PREDICTIONS snapshots |
| research/ · reports/ · proposals/ · registry/ · templates/ | 46 · 63 · 2 · 1 · 1 | 1,664,018 · 715,219 · 18,978 · 8,733 · 2,042 | dated grade reports; `corrections_receipts.tsv`; SCRATCH template |

*Changed since the prior body:* charter under its ceiling after the 11/19 move-out; PREDICTIONS grew from 73% to 94%.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling |
|---|---|---|
| Current judgment | `STATUS.md:5-21` "Current marks and authority" + `## BOTTOM LINE` (`:122`) | per-state table: marks, rung, losses, each FAL, gate, WARRISK, EXIT/prices |
| Convergence | `STATUS.md:89-106` | 10 vectors, 43/50, threshold column, Last Updated with KB ids |
| Exit / falsification | `workbook/EXIT_PROTOCOL.md` v4 | §0 two true statements · §1 kill 0/7 · §2 ladder · §2a production rung D 85→92 · §3 eight D indicators · §4 owners' thresholds · §5 review clock and rewrite trigger |
| Thesis | `thesis/THESIS.md` v3.1 | five channels; dated rewrite trigger in footer (`:81`) |
| Predictions | `thesis/PREDICTIONS.tsv` | FAL-01..13: 4 CONFIRMED, 3 FAILED, 1 PARTIALLY, 5 OPEN (FAL-08..12, all 12/31); `# As of` header lines carry interim grades |
| Gate | `PROME/GATES.tsv:8` GATE-FALCON-001; letter in `domain/FRESH_LEG_BASELINE.md` | weekly owner grade; leg 2 NOT MET 78.2% vs ≤65% on 12/01 |
| Trade | none by charter; FALCON asks TERRY for tradeability reads | commits `e0edb52c00`, `a8cb1c0739`; TERRY NO CARD `c61578d605` |
| Read perimeter | `PROME/registry/READS.tsv:699-714` | 14 rows + attestation, registered 2026-11-04 |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` §1 | 100% geopolitical overlay exit; 7 conditions all required | `:27` "all 7 required; status 2026-11-06" | per-row Status cell; STATUS:21 "Thesis-kill 0/7" |
| `EXIT_PROTOCOL.md` §2a | production rung D 85→92 | `:6` "Amended 2026-10-01" | STATUS:11 "ARMED, NOT FIRED" |
| `EXIT_PROTOCOL.md` §3 | Scenario D confirmation indicators (8) | `:76` "(8; status 2026-11-06)" | 🔴 LIT / not met per row |
| `EXIT_PROTOCOL.md` §5 | weekly review clock + rewrite trigger | `:105` "**Next due 2026-12-02.**" | dated limb; ⚠️ not advanced after the 12/02 review (§4 D1) |
| `thesis/THESIS.md` | thesis structure; rewrite trigger FAL-08 or 2026-12-31 | `:3` "**Version:** 3.1 (2026-11-06" | version line + CHANGELOG |
| `thesis/PREDICTIONS.tsv` | FAL rows (append-only) | `:3` "# As of 2026-11-25 19:59 ET" | Status + Date_Resolved; interim grades as header lines |
| `domain/FRESH_LEG_BASELINE.md` | GATE-FALCON-001 legs | dated "Leg state as of" lines | FIRED / NOT MET per leg |
| `workbook/WARRISK.tsv` | war-risk premium falsifier legs | `:5` "# Last real data refresh: 2026-09-25" | per-row EXPIRED; STATUS:20 CANNOT-FIRE |

## 4. Deviations from standard

**Carried findings (10/30 packet numbering; at cutoff `46bee4f26c`).** The numbers 6–13 are the 10/30 DAEDALUS packet's, not the old profile table's (the old table merged items and runs 1–12). Item 6 (charter size) is closed: 47,738 B under the 50,000 B ceiling.

| # | Restatement | Verdict | Evidence |
|---|---|---|---|
| 7 | Route matrix lacks the canon FERT and CRUISE edges; oil-as-a-trade points at LIQUID, not TERRY | STANDS | `CLAUDE.md:271-279` (no FERT/CRUISE row), `:259`; `_NETWORK.md:160-161` |
| 8 | Boot reads at or over the 75% rotate line | STANDS, worse | PREDICTIONS 30,619 B (94%); STATUS 28,976 B (89%); LESSONS 24,319 B (74.7%); MEMORY 23,886 B (73.4%) |
| 10 | Charter internals: A/B/C/D wording, FILES table gaps, 250-line STATUS cap, "dir doesn't exist" clauses, spawned card omits 7b, no explicit root-canon / COMPLETION_SPEC read | STANDS | `CLAUDE.md:8,38,225,290`; FILES `:310-342` has no VESSELS, WARRISK, FRESH_LEG, CASUALTY, LAST_COMPLETION or script rows; `:145`; `:233`; card `:31`; grep COMPLETION_SPEC = 0 |
| 11 | No `workbook/LEDGER_GLOB`; FLOW data clock behind its rows; CASUALTY-01 not recomputed | STANDS | file absent; `FLOW.tsv:2` 2026-10-01; `CASUALTY_RATCHET.md:20` recomputed 11-06; `STATUS.md:116` owed |
| 12 | Scripts: kharg dead but in the triad; transit docstring on the retired 18/day bar and 7/5 fallback; WARRISK row checker skips short rows | CHANGED | kharg demoted to optional (`CLAUDE.md:31`, `:81`) but still listed; `hormuz_transit_watch.py:12,32,143` unchanged; `warrisk_row_staleness.py:106-107` still `continue`; new: `baghdad_watch.py:68` withdrawn in code |
| 13 | Hygiene: SOURCES gaps, KB stale/off-enum rows, HAWK titles, FAL-01 scaffold, legacy outbox, BOTTOM LINE length, LAST_COMPLETION | CHANGED | fixed: `LAST_COMPLETION.md:1` dated 12-02; stands: SOURCES has 0 hits for NAVAREA, IMO, TankerMap; KB 120 ACTIVE rows past Stale_By and 4 off-enum Status values; `SCRATCH.template.md:1` and `CHANGELOG.md:3` titled HAWK; scaffold and 22 legacy outbox memos present; BOTTOM LINE 5 sentences vs `CLAUDE.md:306` "2-4" |

**Other deviations found at the cutoff.**

| # | Sev | Deviation | Evidence |
|---|---|---|---|
| D1 | 🟡 | EXIT §5, the declared single home for review dates, still reads last review 11/25 and "Next due 2026-12-02" after the 12/02 review was held | `EXIT_PROTOCOL.md:4`, `:105`; `STATUS.md:9` |
| D2 | 🟡 | Charter points at "STATUS.md ⚖️ Scenario Posture", a section STATUS no longer has (it is "Current marks and authority") | `CLAUDE.md:225`, `:292`; `STATUS.md:5` |
| D3 | 🟡 | STRIKES sweep mark 11/25, 7 days behind; ANALYSIS last regenerated 11/11 | `STRIKES.tsv:2`; `STATUS.md:114` |

## 5. Load-bearing context / DO NOT TOUCH

Kept from the old profile (verified at cutoff):
- **`VX-HAWK-` ID prefix** kept for provenance (`VX.tsv:1`).
- **Interim grades append as dated `# As of` header lines; FAL rows are never edited** (`PREDICTIONS.tsv:3`).
- **`bypass_watch.py`'s empty-series guard fails toward "unknown"** (`:126`); never remove it.
- **Oil levels and oil-as-a-trade stay out of FALCON** (`CLAUDE.md:8`, `:259-263`); the L4 trade leg (TERRY tradeability reads) rests on it. Re-pointing the trade line to TERRY (item 7) must keep the exclusion.
- **NEXUS_BRIEF pin equals the STATUS commit** when the brief is written (`CLAUDE.md:104`); since WQ-719 A the brief is rewritten only when a figure, threshold or send changes, so an older pin is not a defect.
- **`board_log.tsv` is grep-only and must not be rotated**; the phrasing at `CLAUDE.md:87-88` is load-bearing for `read_cap_check.py`'s literal matcher.

New:
- **Rc-inverted scripts:** bypass and kharg read rc 0/1 opposite to the others (`CLAUDE.md:32`).
- **WARRISK 7-day override** (`CLAUDE.md:51-54`): never widen `--days` to quiet it.
- **Charter `[H<n>]` markers** point into `archive/CHARTER_HISTORY_2026-11-19.md` (`CLAUDE.md:3`); keep them when editing.
- **EXIT §5 is the single home of review dates** (`EXIT_PROTOCOL.md:4`); fix dates there, not in copies.
- **Four loss instruments are never summed** (`STATUS.md:111`).

Dead from the old profile: FAL-06 dated-search letter as a live model (FAL-06 resolved 11/06); "FAL-07 OFFENSIVE wording" (resolved by WQ-559); "11/04 review after the midterms"; IRAN-02 "model row" (not re-checked).

## 6. Maturity snapshot (where a grader reads; grade lives in FLEET_MAP)

| Level | Leg | Read |
|---|---|---|
| L0 | dir + charter | `CLAUDE.md` (size by `git cat-file -s`) |
| L1 | current judgment | `STATUS.md:5-21`, BOTTOM LINE `:122-124` |
| L2 | structured record accruing | `workbook/KB.tsv` high-water id; `VESSELS.tsv`; `STRIKES.tsv`; `board_log.tsv` tail (grep) |
| L3 | convergence matrix | `STATUS.md:89-106` |
| L3 | exit rules | `EXIT_PROTOCOL.md` §1–§5 |
| L3 | predictions resolving | `PREDICTIONS.tsv` Status column + `:3` header |
| L3 | dated falsification surface | `EXIT_PROTOCOL.md:105-106`; `THESIS.md:81` |
| L4 | signals flowing | `NEXUS_BRIEF.md:6` pin; HAWK STATUS citations; `PROME/inbox` memos |
| L4 | trade leg (no book by charter) | `CLAUDE.md:259-263`; FALCON → TERRY commits; TERRY replies |
| L5 | clean closeouts / current | `LAST_COMPLETION.md`; `STATUS.md:116,120` carry list; root read-cap run record |
| L5 | mechanical QC | N/A (WQ-181 ②) |

## 7. Open questions / comprehension gaps

- Not run: any script, including `read_cap_check.py`, `ledger_staleness.py` and the watchers; percentages are `git cat-file -s` over 32,550 B, not the tool's verdict.
- Not read: VX.tsv row cells (BABMANDAB Notes repair and IRAN-02 not re-verified), KB rows beyond two columns, TIMELINE, PREDICTIONS_ARCHIVE, research/reports bodies, the FRESH_LEG_BASELINE gate letter body.
- The transit-script ArcGIS token question (KB-493 per the reader) and the 12/01 "PortWatch pull WORKED again" vs the convergence cell's "12/1 fetch failed" (`STATUS.md:21` vs `:95`) were not reconciled.
- Whether FERT and CRUISE edges are still wanted is PROME's (L890); item 7 can close as DECLINED if PROME retires them.
- FAL-13 void window closed 12/02 per SCRATCH; no PROME receipt checked.
