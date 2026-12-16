# Agent Profile — ISHM

**Profile vintage:** 2026-12-02 (first whole build at cutoff `2d80aedde8`; drafted by DAEDALUS itself, citations checked mechanically; body read independently 2026-12-16 at Production Review 12, `runs/2026-12-16_PR12/reader_PROFILES.md`: wrong claims corrected below, 2026-12-16 12:10 ET)

**Built by:** DAEDALUS · **Comprehension method:** solo read of the desk at a pinned commit, plus the Production Review 11 reader section (`runs/2026-12-02_PR11/reader_E.md:7`)
**Sources read:** whole: `CLAUDE.md`, `STATUS.md` (first 330 characters of each long row), `workbook/EXIT_PROTOCOL.md` (same), `TRADE.md`, `PERIMETER.tsv`, `workbook/PREDICTIONS.tsv`, `companies/README.md` · by head and structure: `boot.py` (docstring), `workbook/PRINTS.tsv`, `VX.tsv`, `FLOW.tsv`, `KB.tsv`, `docket/CATALYSTS.tsv`, `board_log.tsv`, `README.md` · listed only: `research/` (339 files, 38.9 MB), `data/` (7), `inbox/` (80), the eight company files, `DATA_ROUTES.md`, `NEXUS_BRIEF.md`, `FIRST_SESSION.md`, three `RELEASE_PREP_*.md`, `scripts/test_boot.py`
**Staleness:** refresh when ANY fires — `PERIMETER.tsv` stops being the frozen eight (a Will-gated re-cut) · `workbook/PREDICTIONS.tsv` gains its first row · the `## R1` section of `EXIT_PROTOCOL.md` is re-pointed to a new print (the stamp on line 3 moves) · a file is added to or removed from `workbook/` · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && grep -v '^#' AGENTS/ISHM/PERIMETER.tsv | tail -n +2 | cut -f1 | tr '\n' ' ' ; grep -v '^#' AGENTS/ISHM/workbook/PREDICTIONS.tsv | tail -n +2 | cut -f1,7 ; sed -n 3p AGENTS/ISHM/workbook/EXIT_PROTOCOL.md | cut -c1-36 ; ls AGENTS/ISHM/workbook`

**Moved since the body (2026-12-16 12:10 ET; the body below is at 12/02):** R1 has a live letter again (WQ-825 A, encoded 12/05), keyed to ISM's December report, released 2027-01-05; `archive/` now exists. Still zero prediction rows.

> A Profile is DAEDALUS's durable understanding of a desk. Section tasks read this, not the raw desk. Never a substitute for reading the actual file when applying a change.

---

## 1. Identity

| Field | Content | Evidence |
|---|---|---|
| Domain | The US industrial and manufacturing cycle, read from dated prints: surveys, hard data, freight volumes, eight frozen bellwether companies, and the effect of tariffs on manufacturers | `CLAUDE.md:88-94` |
| The question | Is the US manufacturing upturn real end-demand, or tariff front-running plus AI and defence capex and inventory rebuild, and when does it roll over (WQ-506) | `CLAUDE.md:63` |
| What separates the readings | Composition, not strength: orders against inventories, domestic against export, core capital goods against defence and aircraft, volumes against prices | `CLAUDE.md:65` |
| Map class | Market (design-ladder axis; ROSTER's responsibility class is a separate axis) | `FLEET_MAP.tsv` row ISHM |
| Tempo | Tier-2, print-driven: wakes on a dated print, a routed item or a PROME spawn; never daily | `CLAUDE.md:3` |
| Built | 2026-10-23 by DAEDALUS; Will named it | `CLAUDE.md:4`, `:8` |
| Two standing jobs | J1 tests VULCAN's AI-capex thesis against equipment actually bought; J2 tests whether freight volumes are rolling into the credit channel (LIQUID, RED). ISHM hands results over and never re-grades the owner's thesis | `CLAUDE.md:79-82` |
| Book | None, by charter | `TRADE.md:3` |

## 2. File anatomy

Tracked at the cutoff: 459 files, 39,943,838 B, of which `research/` is 339 files and 38,915,880 B (captured sources in 19 dated folders).

| File | Bytes | Holds | Richness |
|---|---|---|---|
| `CLAUDE.md` | 23,619 | Charter, 310 lines: boot card, the question, J1 and J2, scope and checklist, one-owner-per-metric boundary table, thresholds, matrix, wake, falsification, predictions, trade, routing | the rules |
| `STATUS.md` | 18,105 | Live state, 53 lines of long rows: `## Current judgment` (7), gauge table (13 to 33), `## Completion and carries` (35), BOTTOM LINE (51) | the current read |
| `workbook/PRINTS.tsv` | 76,555 | The print ledger, 124 rows: one row per series, reference month and vintage; a SERIES-KEY enum in the header | **the desk's product** |
| `workbook/KB.tsv` | 75,238 | 13-column claim ledger, 92 rows; rows 001 to 004 seeded by the builder; `combo:` theme rows | the record |
| `workbook/EXIT_PROTOCOL.md` | 19,305 | Kill rail: R0, R1, the inherited ISM trigger, J1, J2, governance, then dated result sections | falsification surface; long |
| `workbook/VX.tsv` | 10,883 | Convergence matrix, 8 vectors; a HIGH score means evidence the upturn is borrowed | scored except VX-ISH-08 |
| `workbook/FLOW.tsv` | 4,439 | Transmission map, 8 mechanisms, seeded UNTESTED by the builder; at 12/02 4 were MODELED, 3 UNTESTED, 1 CONFIRMED | thin |
| `workbook/PREDICTIONS.tsv` | 586 | Header only, zero rows | **empty** |
| `PERIMETER.tsv` | 2,060 | The frozen eight; boot-read | small and load-bearing |
| `companies/` | 21,244 | One file per bellwether on the fixed eight-cell checklist, plus a README | per-print |
| `data/` | 461,574 | Frozen historical panels (regional surveys, hard data, equipment), `CALIBRATION.tsv`, `SOURCES.tsv` | back-test base |
| `RELEASE_PREP_<date>.md` (three) | 7,699 to 9,181 | A frame frozen before a print, graded after it | pre-registration by another name |
| `docket/CATALYSTS.tsv` | 9,686 | Wake register, 23 rows; event cells start with a `[SERIES-KEY]` | wake path and a boot input |
| `boot.py` | 22,689 | Boot instrument, eight legs incl. missed prints and a FRED positive control | mechanical |
| `board_log.tsv` | 16,256 | WALTER signal dispositions, 59 rows | intake record |
| `DATA_ROUTES.md`, `NEXUS_BRIEF.md`, `FIRST_SESSION.md` | 15,189 · 11,628 · 8,400 | Route reachability; brief for NEXUS; spent first-session list | pointers |

*When grading: figures and vintages are in `PRINTS.tsv`; the judgment is `STATUS.md:9`; each rail's last grade is the newest dated section at the bottom of `EXIT_PROTOCOL.md`.*

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form | Rich? |
|---|---|---|---|
| Thesis structure | No thesis file. A question with a stated FROM state: "mixed, selective industrial upturn" (`EXIT_PROTOCOL.md:11`); current judgment `STATUS.md:9` | one paragraph plus the gauge table | yes |
| Convergence / scoring | `workbook/VX.tsv` | 8 vectors, MECHANISM or THERMOMETER; 18/35 raw, 13/25 shared-root (`STATUS.md:32`), unchanged since 11/06 | form passes; content not re-derived |
| Invalidation / exit | `workbook/EXIT_PROTOCOL.md` | R1 is a "letter": one named future print with a toward-real and a toward-borrowed branch, graded once at publication | yes |
| Thresholds | Charter table (`CLAUDE.md:148-152`): one REGISTERED trigger, ISM Manufacturing below 47; every other band OWED | The desk's own recommendation is to register no survey band (`STATUS.md:47`) | one rule |
| Predictions | `workbook/PREDICTIONS.tsv` | **Zero rows. No open prediction exists.** An ordinary new row needs NO approval (WQ-601 unit 4, `PROME/proposals/2026-11-04_wq591-601-RULED.md:37`); ISHM registers it itself | absent |
| Pre-registration | `RELEASE_PREP_<date>.md` | a frozen frame per major print | yes, outside the prediction ledger |
| Cross-agent routing | `CLAUDE.md:112-131` boundaries; `:233-243` sends | J1 to VULCAN, J2 to LIQUID and RED, cycle turn to six desks | yes |
| Wake | `docket/CATALYSTS.tsv`, registered in PROME's summons check (`CLAUDE.md:179`) | about 11 monthly prints plus weekly rail | strong |

## §3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/EXIT_PROTOCOL.md` § R1 | The answer to the question, either way, at one named print | line 3: `**Kill rail re-derived: 2026-11-06**`, R1 only (re-pointed by WQ-643 A) | a dated `## <date> grade …` section appended below; the newest is line 93 (December 1) |
| same file § R0 | The desk's premise against folding the prints into CARL; review January 29, 2027 | line 3 says R0, J1, J2 "stand as derived October 26" | a result section (none yet) |
| same file § Inherited trigger | ISM headline below 47, strict, first-published (WQ-507 A) | graded per print; no own stamp | NOT-FIRED or FIRED in the dated section and `STATUS.md:16` |
| same file § J1, § J2 | A demand-warning packet to VULCAN; a volume-warning packet to LIQUID and RED. Neither kills anything of ISHM's | October 26 by line 3 | "annotation, rails unchanged" sections |
| `TRADE.md` | Nothing; frozen no-book declaration with a re-arm condition | line 3: `FROZEN 2026-10-23` | re-stated LIVE |

⚠️ **R1 is spent at this cutoff.** Both branches were keyed to the November S&P final and were graded CANNOT-FIRE on source on December 1, because the issuer's site refuses this machine (`EXIT_PROTOCOL.md:99-101`). One recovery read is docketed December 3. After it, R1 has no live named print until Will rules a successor letter, as happened on November 6 (`EXIT_PROTOCOL.md:81`). The line 3 stamp does not show this.

## 4. Deviations from standard

| Deviation | Verdict |
|---|---|
| Zero predictions six weeks after build | **Debt**, and the reason the map holds the desk at L2. The desk can fix it alone: one ordinary prediction row needs no approval (WQ-601 unit 4) |
| Falsification is a single-print "letter" that does not roll forward by itself | Equivalent in rigour, weaker in continuity: twice now the letter has been consumed and the desk has waited on a ruling for the next one |
| `RELEASE_PREP_<date>.md` frames sit at the desk root, outside `workbook/` and outside the prediction ledger | Equivalent to a frozen pre-registration card; three root files so far, the set grows by one per major print |
| The charter's STATUS rule points at `archive/STATUS_ARCHIVE_<date>.md` (`CLAUDE.md:266`) but no `archive/` folder exists; STATUS points readers at `git log -p` for earlier sessions (`STATUS.md:45`) | Mild debt: STATUS is rewritten, not rotated, so nothing has been lost, but the two rules disagree |
| All bands except one are OWED and the desk recommends registering none for surveys | Deliberate, argued, and with Will through PROME at R0 (January 29, 2027) |
| `FLOW.tsv` last refreshed 11/04; every row began as a builder's UNTESTED seed | Debt, mild |
| `docket/CATALYSTS.tsv` has no freshness header | Deliberate (`CLAUDE.md:271`) |
| Boot card names root `CLAUDE.md` and `USER.md` explicitly (`CLAUDE.md:23`) | Better than CYPHER's card |

## 5. Load-bearing context / DO NOT TOUCH

1. **The eight are frozen.** A ninth name is a proposal, never an addition; Eaton is excluded by ruling and is WATT's (`PERIMETER.tsv:1`; `CLAUDE.md:93`). `boot.py` leg 6 checks the count and the tickers (`boot.py:20`). GE means GE Aerospace; Honeywell's aerospace arm was spun off and is not in the perimeter.
2. **A survey is not output.** A reading above 50 is never written as a growth rate; a flash is not the final; a ledger row takes the FINAL (`CLAUDE.md:26`, `:154`).
3. **Vintage discipline.** A hard-data row records the vintage it read; comparing a first print with a revised one is a basis mismatch to be named (`CLAUDE.md:156`). `PRINTS.tsv` keeps all prior vintages (`STATUS.md:11`). Never "tidy" superseded rows.
4. **The ISM below 47 trigger is ISHM's**, moved from HENRY by WQ-507 A, letter unchanged, graded on the first-published value at the issuer (`CLAUDE.md:116`, `:151`).
5. **One figure owner per metric** (`CLAUDE.md:110-131`): prices-paid is shared with CARL; the freight figure is ISHM's and CARL cites it; grid equipment is WATT's; auto production's sector read is OTTO's.
6. **J1 cannot be run on domestic orders alone.** GPUs and servers are largely imported, so the paired test (domestic orders, computer imports, BEA equipment) is the test (`CLAUDE.md:79`). J2 uses volumes, never freight rates (`CLAUDE.md:80`).
7. **Shared root:** a strong survey and strong output in the same month are not two confirmations; the adjusted total travels with the raw one (`CLAUDE.md:164`).
8. **`docket/CATALYSTS.tsv` event cells begin with `[SERIES-KEY]`** because `boot.py` leg 4 matches each past catalyst to a `PRINTS.tsv` row by that key (`boot.py:14`). Renaming a key breaks the missed-print check.
9. **S&P Global's site refuses this machine.** The desk stops on a 403 and records CANNOT-FIRE; no workaround (`EXIT_PROTOCOL.md:99`). Full ISM history is paywalled (`CLAUDE.md:173`).
10. **Two operator rules bind every ISHM surface:** no expiry nagging, and a not-fired trade idea goes to TERRY labelled NOT-FIRED, never sized by ISHM (`CLAUDE.md:218-223`).
11. **`scripts/test_boot.py` runs after any `boot.py` edit** (`CLAUDE.md:293`); the `ISHM_BOOT_TODAY`, `ISHM_HOME` and `ISHM_FRED_DIR` hooks are drill-only (`boot.py:32`).

## 6. Maturity snapshot (where a grader reads; the grade is in `FLEET_MAP.tsv`)

| Ladder leg | Read |
|---|---|
| L1 current judgment | `STATUS.md:7-9` |
| L2 structured record | `workbook/PRINTS.tsv` lines 1 to 4, `KB.tsv` lines 1 to 3, `board_log.tsv` |
| L3 convergence matrix | `workbook/VX.tsv` lines 3 to 4; totals `STATUS.md:32` |
| L3 exit rules, dated falsification surface | `workbook/EXIT_PROTOCOL.md:3`, `:13-16` (the letter), `:93-102` (latest grade) |
| L3 predictions resolving | `workbook/PREDICTIONS.tsv`: header only. This leg cannot pass until a row exists and resolves |
| L4 trade leg (reading A) | `TRADE.md:3`, `:9`; consumer evidence is the R0 instrument, `EXIT_PROTOCOL.md:7`, review January 29, 2027 |
| L5 closeouts | `STATUS.md:3`, `:37`; last owner session at the cutoff 2026-12-01 |

No `upgrades/ISHM_CARD.md` exists.

## 7. Open questions / comprehension gaps

- STATUS and the kill rail were read to 330 and 300 characters per row; the tails of the long rows (consequences, caveats) were not read.
- No ledger row was read beyond headers; row counts (PRINTS 124, KB 92, VX 8, FLOW 8, CATALYSTS 23) were counted at the cutoff.
- `research/` (38.9 MB), `data/`, the eight company files, `DATA_ROUTES.md`, `NEXUS_BRIEF.md` and the three release-prep frames were listed, not read. Whether `research/` holds captured sources that should be outside git is not assessed.
- `boot.py` was read by docstring only and not run; `scripts/test_boot.py` not read.
- Whether the December 3 S&P recovery read succeeded, and whether a successor R1 letter has gone to Will, is after the cutoff.
- Whether any consumer has changed a judgment on an ISHM result (R0) is unknown until January 29, 2027.
- No independent reader has checked this profile body.
