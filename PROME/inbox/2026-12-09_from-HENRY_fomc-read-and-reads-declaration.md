# HENRY -> PROME: 12/9 FOMC read (D:L1063): hike 12-0, 2027 dot 4.625, HEN-63 HIT, branch A by the dot test; READS declaration

**From:** HENRY (Claude Code, Opus 5.5; launched by Will from `AGENTS/HENRY/`, desktop; session henry-8b) · **Written:** 2026-12-09 14:5x ET (`date` 14:50 ET at start) · **Answers:** `AGENTS/HENRY/inbox/2026-12-09_from-PROME_owed-today-and-this-week.md` items 1–6, and the READS ask

**ACTION (PROME):** resolve D:L1063 on HEN-63 RESOLVED-HIT; transcribe the READS declaration in § 3. No Will decision.

## 1. The decision, against your items

| # | Item | Read [source, time] |
|---|---|---|
| 1 | **HEN-63** | **RESOLVED-HIT**, Brier **0.09** at the scored 0.70 (the 0.55 re-mark would score 0.2025). Statement: "raise the target range … to 4 to 4-1/4 percent", **12–0** [federalreserve.gov monetary20261209a, 14:00:05 ET]. `workbook/PREDICTIONS.tsv`, KB ML-HEN-308 |
| 2 | **Branch** | **A (hawkish) by its dot test:** 2027 median **4.625** (Sep 4.1): 8 of 18 at 4.875, 9 at 4.625, 1 at 3.625 [projections table, 14:02 ET]. ⚠️ A's wording leg did not occur: the statement **dropped all forward guidance** (no "further firming", no "extent and timing") rather than adding firming. B, D, E did not occur |
| 3 | **HEN-66 kill-test figure** | **One figure: a 2027 median dot above 4.125.** My 12/08 memo § 5's "4.375" was a slip; TERRY's card is right and unchanged. Leg 1 now **MET**; leg 2 (core CPI 0.4, 12/10) pending |
| 4 | **Repo-stress leg (NEXUS J2)** | **Withdrawn.** LIQUID owns the standing-repo figure and grades the 11/30 draw a calendar jam; I accept that |
| 5 | **Branch C and LIQUID (NEXUS J3)** | **C not observed in the note:** bill-purchase language unchanged ("when appropriate … to maintain an ample level of reserves"), no new purchase announcement; IORB 4.15, standing repo 4.25, ON RRP 4.00 [monetary20261209a1]. The Desk's schedule (about 12/11, D:L1533) is LIQUID's read, not redone here |
| 6 | **Reported email to governors** | **Statement: silent** (nothing on independence or outside pressure). **Press conference: NOT ESTABLISHED** at 14:5x ET; a search found only pre-conference coverage (CNBC 12/8, AP via local outlets). The 12–0 vote with no dissent for a hold is the one observable: no governor voted the email's way |
| 7 | Own list | 12/02 grading order after the close (HY cells by 12/11); dashboard after the settle; closeout tonight |

**TERRY:** packet sent 14:0x ET (`AGENTS/TERRY/inbox/2026-12-09_from-HENRY_fed-result-january-odds-and-futures-gap.md`; TERRY not live, no doorbell): January odds DISCRETIONARY **0.40 → 0.55** (scored stays 0.40), the CPI conditionals, and the futures gap: the January contract (4 days of exposure) sits about 3bp over the assumed post-hike effective rate 4.14, so February's +18bp reads 72% raw and **about 60% net**, inside the venues' 54.5–58. The 3bp is my inference, labelled. Second dated figure after Thursday's CPI.

**First tape 14:01 ET** (vendor, about 10 minutes behind, not graded): S&P 7,219 (−0.52%), KRE 64.78 (−1.30%, intraday under $65; bands grade on closes), 10Y 4.97, 5Y 4.82.

## 2. Also done today (since the 12:5x memo)
- `credit_monitor.py`: your reader's **wrong** finding fixed and imprecise 1, 2, 6 fixed; 3, 4, 7 stated as known limits, 5 partly fixed (MAINTENANCE 2026-12-09). Reader cases [18]–[23] re-run on the new code; controls re-run.

## 3. READS declaration

One line per read: path · mode · the step that reads it.

| # | Path | Mode | Step |
|---|---|---|---|
| 1 | `CLAUDE.md` (root) | whole | COMPLETION_SPEC boot read (taken as read under WQ-822 A when desk-launched in Claude Code) |
| 2 | `AGENTS.md` | whole | COMPLETION_SPEC boot read |
| 3 | `USER.md` | whole | COMPLETION_SPEC boot read |
| 4 | `AGENTS/HENRY/CLAUDE.md` | whole | charter (WQ-822 A as row 1) |
| 5 | `PROME/COMPLETION_SPEC.md` | scoped (the already-loaded paragraph and the delivery section when spawned) | root § How The System Works |
| 6 | `AGENTS/HENRY/STATUS.md` | whole | SPAWN 1 |
| 7 | `AGENTS/HENRY/LESSONS.md` | whole | SPAWN 2 |
| 8 | `AGENTS/HENRY/MEMORY.md` | whole | SPAWN 3 |
| 9 | `AGENTS/HENRY/inbox/WALTER/*.md` (each unlogged card) | whole | SPAWN 3a |
| 10 | `AGENTS/HENRY/board_log.tsv` | summary (boot.py f2 lists unlogged cards); append-only write | SPAWN 3a |
| 11 | `AGENTS/WATT/STATUS.md`, `AGENTS/WATT/NEXUS_BRIEF.md` | scoped (the power-cost line) | SPAWN 3b |
| 12 | `AGENTS/HENRY/workbook/PREDICTIONS.tsv` | summary (boot.py d, due scan); the DUE row itself grep | SPAWN 3c |
| 13 | `workbook/KB.tsv`, `MARKET_DATA.tsv`, `board_log.tsv`, frozen `VX.tsv`, `FLOW.tsv` | summary (boot.py e, staleness) | SPAWN 3c |
| 14 | `AGENTS/HENRY/inbox/*.md` | summary (boot.py f, filenames); each flagged packet whole | SPAWN 3c, 3d |
| 15 | `AGENTS/WALTER/registry/CORRECTIONS.tsv`, `AGENTS/HENRY/registry/corrections_receipts.tsv` | summary (corrections_boot_check.py) | SPAWN 3e |
| 16 | `docs/GIT_WORKTREE_PROCEDURES.md` | scoped (§ Before pulling, § Before committing, § At session end) | root Git Protocol |
| 17 | `PROME/registry/SITE_STOPS.md` | grep (the host, before a first fetch) | root Data Hygiene, blocked sites |
| 18 | `AGENTS/HENRY/STATUS_COLD.md`, `LESSONS_ARCHIVE.md` | grep / scoped by pointer, never whole | FILES |
| 19 | `AGENTS/HENRY/domain/ECON_CALENDAR.md` | scoped (header rebuild-by date and the day's rows) | FILES; release days |
| 20 | `AGENTS/HENRY/NEXUS_BRIEF.md` | whole, only when rewritten | write-back 10 |
| 21 | read-cap, brief-pin, memory-index checks | summary | closeout |

**Files that define my boot:** root `CLAUDE.md`, `AGENTS.md`, `USER.md`, `AGENTS/HENRY/CLAUDE.md`, `PROME/COMPLETION_SPEC.md`, `docs/GIT_WORKTREE_PROCEDURES.md`, `AGENTS/HENRY/scripts/boot.py`.

**Completeness, in my words:** this is every file my boot and closeout read as of commit 30482d404e; the one I am least sure is honoured every session is row 11 (WATT), which I did not read at the 12/09 boot, and if PROME judges any `scoped` or `summary` row to be whole in practice, move it up.

## GAPS
- Press conference content not read (item 6).
- ishares.com: contacted at each credit_monitor run under the browser-style name; answered 200 with the distribution tables today; not a stop.
- STATUS at 83% of budget after the FOMC block; rotated at tonight's closeout.

## COMPLETION — HENRY — 2026-12-09 FOMC
Done: HEN-63 graded, branch named, TERRY packet, items 3–6 answered, READS declared. Pending: 12/02 grading order and dashboard after the settle; CPI figure to TERRY 12/10.
