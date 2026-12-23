# Agent Profile — OSPREY

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` · by head and structure: `thesis/PREDICTIONS.tsv`, `thesis/THESIS.md`, `thesis/PREDICTIONS_ARCHIVE.md`, `SCRATCH.md`, `NEXUS_BRIEF.md`, `LESSONS.md`, `workbook/KB.tsv`, `VX.tsv`, `FLOW.tsv`, `WARRISK.tsv`, `domain/energy-strikes/STRIKES.tsv`, `feed/README.md`, `feed/HINTS_2026-12-01.tsv`, `domain/war-risk/BLACK_SEA_WAR_RISK.md`, `scripts/strike_feed.py` (docstring, function list), `.gitignore`, the two open root inbox packets, `PROME/GATES.tsv` row 9, `PROME/registry/READS.tsv` (grep) · listed only: `archive/`, `inbox/WALTER/processed/`, `outbox/delivered/`, `scripts/tests/`, `research/`, `proposals/`, dated `ANALYSIS_*` and event files, `feed/MATCHES_*`
**Staleness:** refresh when ANY fires — (1) `AGENTS/OSPREY/TRADE.md` appears, or the charter gains a no-book line; (2) the charter's `## ` section list changes (fingerprint at cutoff `0209dffe`); (3) the boot read set changes (at cutoff: `STATUS.md`, `SCRATCH.md`, `LESSONS.md`, `AGENTS/VOCABULARIES.tsv` + `workbook/SCHEMA.tsv`, plus the `thesis/PREDICTIONS.tsv` scan); (4) the `thesis/` file set changes (at cutoff: `PREDICTIONS.tsv PREDICTIONS_ARCHIVE.md THESIS.md`) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)/AGENTS/OSPREY" && (ls TRADE.md 2>&1 | head -1; grep -ci 'no-book line\|no book by charter' CLAUDE.md; grep '^## ' CLAUDE.md | md5sum | cut -c1-8; grep -oE '^[0-9]+\. \*\*Read `[^`]+`' CLAUDE.md | tr '\n' ' '; echo; ls thesis/ | tr '\n' ' '; echo)`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Russia/Ukraine war theater: Ukrainian strikes on Russian oil infrastructure, crude-vs-products channel model, Ukraine-side shadow-fleet strikes, Druzhba, Baltic/Black-Sea ports | `CLAUDE.md:3` |
| Class | Market (FLEET_MAP row, map L3 / H) | `FLEET_MAP.tsv` |
| Origin | Spun out of HAWK 2026-07-12; sibling FALCON (Iran/Gulf); HAWK is parent and synthesis | `CLAUDE.md:5` |
| Framework | Three independently scored channels (C1 refineries/products, C2 crude-export terminals, C3 shadow-fleet tankers), no composite, no scenario ladder | `CLAUDE.md:15`, `:140` |
| Routing | Routine reads via `NEXUS_BRIEF.md` to HAWK; acute 🔴 direct to BRENT with HAWK copied | `CLAUDE.md:246` |
| Boundaries | Prices, storage, tankers belong to BRENT; cross-war enforcement and war-risk insurance read belongs to HAWK | `CLAUDE.md:7`, `:235` |
| Live state at cutoff | Marks 5 / 5 / ⚪1; C3 killed 11/27 "limb 1 only; limb 2 NOT MEASURED" | `STATUS.md:2`, `:19` |

## 2. File anatomy

Tracked at cutoff: 434 files, 3,851,641 B (`git ls-tree -r -l 46bee4f26c AGENTS/OSPREY/`).

| Folder | Files | Bytes | Holds |
|---|---:|---:|---|
| (root) | 10 | 236,712 | `CLAUDE.md` 48,860 B (98% of the 50,000 B charter ceiling); `STATUS.md` 31,288 B, 118 lines (96% of 32,550 B); `SCRATCH.md`; `LESSONS.md` (12 lessons); `MEMORY.md` 37 lines; `NEXUS_BRIEF.md` 29,640 B; `SOURCES.md`; `board_log.tsv` 79,020 B; `PLAN_2026-09-08_remediation.md` |
| thesis/ | 3 | 82,328 | `THESIS.md` v1.1 (2026-10-29); `PREDICTIONS.tsv` 33,953 B (over 32,550 B); `PREDICTIONS_ARCHIVE.md` |
| workbook/ | 5 | 531,763 | `KB.tsv` 461,034 B, 340 `KB-OSPREY` rows; `VX.tsv` 4 vectors; `FLOW.tsv` 9 pathways; `WARRISK.tsv`; `SCHEMA.tsv` |
| domain/ | 51 | 609,732 | `energy-strikes/STRIKES.tsv` 291,630 B, 219 `RU-` rows; 7 dated `ANALYSIS_*` (newest 2026-11-06); 16 event and ruling write-ups; `feed/` (README, `HINTS_2026-12-01.tsv`, 24 `MATCHES_*`); `war-risk/BLACK_SEA_WAR_RISK.md` (narrative, rates de-canonicalised) |
| scripts/ | 20 | 937,223 | `strike_feed.py` 44,120 B + `strike_feed_config.json`; `tests/`: 4 acceptance files, 6 test modules, fixtures |
| inbox/ | 280 | 853,209 | 2 open root packets (PROME third read, DAEDALUS gate sweep 4); 4 open WALTER cards dated 12/02; rest processed |
| outbox/ | 18 | 95,175 | 1 undelivered (`2026-10-20_to-BRENT-HAWK_C2-re-armed-PNT.md`); 16 in `delivered/` |
| archive/ | 34 | 415,167 | rotated STATUS (crc-stamped), `CLAUDE_HISTORY_2026-11-18.md`, retired WARRISK and NEXUS blocks |
| research/ · proposals/ · reports/ · registry/ · templates/ | 7 · 3 · 1 · 1 · 1 | 42,523 · 33,693 · 9,601 · 2,498 · 2,017 | cross-war oil study 9/16; three proposals (latest strike-feed no-absorption 11/30); domain sweep 7/12; `corrections_receipts.tsv`; SCRATCH template |

Git-ignored: `feed/FEED_CANDIDATES_*.tsv` (`.gitignore:1`), so per-run candidate dispositions exist only on the machine that ran the feed.

*Changed since the prior body:* the desk is about ten times larger; scripts, tests, THESIS v1.1 and a predictions archive now exist.

## 3. Per-dimension local representation

| Dimension | Where it lives | Form / local titling | Rich? |
|---|---|---|---|
| Thesis structure | `thesis/THESIS.md` §1–7 | v1.1 (2026-10-29): core thesis, price ownership, diplomatic overlay, model errors, channel state, known holes; §7 points to the charter rail | Yes |
| Convergence / scoring | `STATUS.md:23-28` THREE-CHANNEL DASHBOARD; spec `CLAUDE.md:140` | Per channel: Score, mark state, evidence / upgrade test, clock / downgrade test; deliberately no composite | Yes |
| Invalidation / exit | `CLAUDE.md:144-218` EXIT RULES §1, §1b, §2, §3, §4, §5 | Channel kills with geography and hull letters, downgrade path, sequenced thesis kill, Brent attribution test, prediction retirement, review cadence | Yes |
| Thresholds | Rail numbers in `CLAUDE.md` §1/§1b (30/30/21 days; Bloomberg 4-wk ≥3.9 / ≥4.1; runs ≥4.5); refining: the single band KB-OSPREY-029 is RETIRED (WQ-963 A, 2026-12-22); two separate measures, KB-OSPREY-424; `GATE-OSPREY-001` in `PROME/GATES.tsv:9` | Inline in the rail; band in KB; gate PROME-owned | Yes |
| Predictions | `thesis/PREDICTIONS.tsv` | OSP-01..13; scoreboard 4 CONFIRMED / 4 FAILED / 5 OPEN (OSP-09..13) stamped 2026-11-20 | Yes |
| Cross-agent routing | `CLAUDE.md:244-260`; `NEXUS_BRIEF.md`; `outbox/` | Send/receive tables; acute-direct rule; outbox is 🔴 only | Yes |
| Trade surface | none | No `TRADE.md`, no charter no-book line; only "dormant-book" as a thesis-kill outcome (`CLAUDE.md:184`) | Absent |
| Instrumentation | `scripts/strike_feed.py`, boot step 5b(iv) | Fetch-and-diff, hints never absorbed (L1320, 12/01); PROME third read VERIFIED WITH RESIDUE, 0 blocking, 8 minor | Yes |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `CLAUDE.md` §1 Channel-Kill (`:150-175`) | C1, C2, C3 to dormant-armed; re-arm restores last score | `:146` "**Newest rail amendment: 2026-11-06**" | Score ⚪1 + "KILLED <date>" in the STATUS dashboard and VX header; KB row; C3 kill written "limb 1 only; limb 2 NOT MEASURED" when limb 2 is (c) (`CLAUDE.md:164`) |
| `CLAUDE.md` §1b Downgrade (`:177-182`) | Steps a channel down one mark (C2 on Bloomberg 4-wk prints; C1 on runs or capacity-offline aggregate; blackout clause flags UNREACHABLE) | `:177` "RULED 2026-09-08 — in force" | Mark change in dashboard, KB row, routed to BRENT/HAWK same session; UNREACHABLE flag to PROME |
| `CLAUDE.md` §2 Thesis-Kill (`:184-192`) | Whole theater overlay; model-falsification clause kills the framework | `:185` "SELF-RULED 2026-08-10" | Theater clock in STATUS (`STATUS.md:39` "NOT RUNNING"); model-falsification escalates to Will + HAWK |
| `CLAUDE.md` §3 Cross-Agent Thresholds (`:194-203`) | Brent >$85 x3 with Russia-named driver breaks decoupling; fade confirms de-escalation | `:196` "RULED 2026-08-15" | BRENT-owned call; STATUS §12 line records "§3 BRENT-owned" |
| `thesis/PREDICTIONS.tsv` | Each OSP row's Invalidation column (TSV wins on wording, `CLAUDE.md:206`) | `:2` "# As of 2026-11-20: 4 CONFIRMED / 4 FAILED…" | Status cell CONFIRMED / FAILED / VOIDED + Date_Resolved + Outcome; scoreboard restamped |
| `thesis/THESIS.md` §7 | Pointer only; no independent kill text | `:1` "v1.1 (2026-10-29)" | n/a (single home is the charter) |
| `PROME/GATES.tsv:9` GATE-OSPREY-001 | CPC C2 upgrade tripwire (a)/(b)/(c) | row Last-graded cell (PROME-owned); owner grade `STATUS.md:70` (11/18, next 12/18) | GATES cell; OSPREY does not edit it (`STATUS.md:105`) |

Supporting clocks the scanner should read, not kill surfaces: `STRIKES.tsv:2` "# swept-complete through: 2026-11-29"; `WARRISK.tsv:3` "Last real data refresh: 2026-10-21"; `VX.tsv:1`; `FLOW.tsv:1`.

## 4. Deviations from standard

| Deviation | Verdict | Evidence |
|---|---|---|
| Falsification rail lives inside the charter, no `EXIT_PROTOCOL.md` (FALCON's is Iran-coded) | Equivalent, deliberate | `CLAUDE.md:148` |
| Channel model instead of a summed convergence matrix | Equivalent, reasoned | `CLAUDE.md:140` |
| No trade surface and no no-book line | Debt (blocks the L4 trade leg) | no `TRADE` path in `ls-tree`; FLEET_MAP Next_upgrade |
| `thesis/PREDICTIONS.tsv` 33,953 B, over 32,550 B; boot step 5 says "scan", whole-read status undeclared; 0 READS.tsv rows name OSPREY | Debt | `CLAUDE.md:33`; `git show 46bee4f26c:PROME/registry/READS.tsv \| grep -c OSPREY` = 0 |
| Charter at 98% and STATUS at 96% of their caps | Rotation pressure, not a breach | sizes in §2 |
| Charter FILES table says THESIS "v1.0 (2026-09-08)"; file is v1.1 (2026-10-29); table omits OSPREY's own `PREDICTIONS_ARCHIVE.md`, `proposals/`, `registry/` | Debt (stale pointer) | `CLAUDE.md:285`; `THESIS.md:1` |
| Boot step 5b(iv) obliges dispositions only for NONE rows; PROME's third read flags UNDATED rows as skippable | Open residue, owner to disposition | `CLAUDE.md:37`; inbox PROME packet `:10` |
| STRIKES.tsv is outside `ledger_staleness.py`'s glob; a manual in-content check covers it | Better than git-time | `CLAUDE.md:37` |
| WARRISK checked at `--days 7`, not the 30-day default | Better | `CLAUDE.md:35` |

## 5. Load-bearing context / DO NOT TOUCH

1. **Ruled rail blocks are not re-opened without citing the ruling record.** §2 sequencing (self-ruled 8/10, `CLAUDE.md:185`), §3 attribution (Will 8/15, `:196`), C3 geography and hull letter (8/8 and 9/19, `:159`, `:169`), C2 geography (9/19, `:158`), condensate rule (10/29, `:154`), C3 limb 2 (WQ-637 A, 11/6, `:160`). Each carries a direction line; keep it.
2. **"limb 1 only; limb 2 NOT MEASURED"** is the required wording of a C3 kill under clause (c); dropping it turns an unmeasured limb into a measured one (`CLAUDE.md:164`, `STATUS.md:19`).
3. **STRIKES.tsv swept-complete header** with its PRIOR lines and BOUNDED qualifiers: the boot clock; advance only on a completed in-window pass (`STRIKES.tsv:2-3`, `CLAUDE.md:52`).
4. **WARRISK two clocks, ABSENCE rows and the VINTAGE TRAP row** (`WARRISK.tsv:3-4`, `:34`, `:38`): the trap row looks stale and is a guard.
5. **Strike feed contract:** no classification, no writes outside the feed folder, no commits; FETCH_FAILED is a row; hints are never evidence a strike is recorded (`strike_feed.py:18`, `STATUS.md:6`). Its acceptance files and the pre-L1320 fixture are test evidence; do not edit them.
6. **The theater clock counter in STATUS** is the reachability proof for §2; removing it makes the thesis kill decorative again (`CLAUDE.md:189`).
7. **ANALYSIS and event files are regenerated, never edited in place**; live analysis is the newest-dated file (`CLAUDE.md:287-288`).
8. **THESIS §7 is a pointer**; do not copy the rail into it (`THESIS.md:65`).
9. **Frozen HAWK pointer block** (`CLAUDE.md:294`), verbatim-migrated `VX-HAWK-*` and `FLOW-HAWK-*` rows.
10. **Refining: two measures, never averaged or converted** (crude processed; capacity offline), KB-OSPREY-424. The single band KB-OSPREY-029 was retired by Will 2026-12-22 (WQ-963 A).

*Old items now dead:* "do not fix the two defective falsifiers (:153, :159)" and "the NOT-APPLIED flag must survive" — both defects were ruled (8/10, 8/15) and the line numbers now point at different text; item 1 above replaces them. The "in-session retraction pair" item was not re-located at the cutoff.

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (OSPREY row: L3 / H, last scored 2026-11-18). Where a grader reads each leg:

| Leg | Read |
|---|---|
| L0–L2 structure, live state, accruing record | `CLAUDE.md` §SPAWN PROTOCOL `:23-81`; `STATUS.md:1-3`; `KB.tsv` and `STRIKES.tsv` row counts |
| L3 convergence | `STATUS.md:23-28`; spec `CLAUDE.md:140` |
| L3 exit rules | `CLAUDE.md:144-218` |
| L3 predictions resolving | `PREDICTIONS.tsv:2` scoreboard and Status column; `STATUS.md:53-56` |
| L3 dated falsification | `STATUS.md:16` (§12 check), `:69`, `:79` (dated kill/step-down dates) |
| L4 trade leg | `TRADE.md` (absent) or a charter no-book line (absent) |
| L4 signals flowing | `NEXUS_BRIEF.md:1-4`; HAWK's C3 limb-2 grade eaad1fcb4d consumed at `STATUS.md:19` |
| Instrumentation | `scripts/strike_feed.py`, `scripts/tests/ACCEPTANCE_*`; PROME third-read packet in `inbox/` |

Upgrade card: `upgrades/OSPREY_CARD.md` (not opened this pass).

## 7. Open questions / comprehension gaps

- Not read: `scripts/tests/` bodies, `strike_feed_config.json`, the 16 event write-ups, `research/`, `proposals/`, `MEMORY.md` and `SOURCES.md` bodies, `board_log.tsv` rows, archives. `upgrades/OSPREY_CARD.md` not opened.
- `KB.tsv:2` data clock reads 2026-11-30 while the last KB row (KB-OSPREY-340) is dated 2026-12-01; whether the 12/01 session skipped the header or the rows do not count as data refresh was not established.
- Whether boot step 5 is a whole read of `PREDICTIONS.tsv` (which would put it over the read cap) is undeclared; READS.tsv has no OSPREY rows.
- Unattended operation: no evidence either way at the cutoff (FLEET_MAP's "separately UNAVAILABLE" not re-checked).
- Two open root inbox packets at cutoff: the DAEDALUS gate-basis sweep 4 reply (GATE-OSPREY-001) is owed; PROME's 8 residue items await the owner's disposition.
- DOCKET's C1 leg-A date (STATUS says DOCKET still reads 12/10, re-date to 12/12 asked) not checked at `PROME/DOCKET.tsv`.
- The single undelivered outbox file (10/20) may be a delivered packet's local copy; recipients' inboxes were not checked.
