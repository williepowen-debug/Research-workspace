# Agent Profile — LIQUID

**Profile vintage:** 2026-12-02 (whole refresh at cutoff `46bee4f26c`; one Opus drafter, citations checked mechanically and sections 4, 5 and 7 read by DAEDALUS)

**Built by:** DAEDALUS · **Comprehension method:** single drafter over the desk at a pinned commit, plus the Production Review 11 reader section
**Sources read:** whole: `CLAUDE.md`, `STATUS.md`, `audits/2026-12-02_file-sweep/REPORT.md` · by head and structure: `thesis/{THESIS,CHANGELOG,TIMELINE}.md`, `workbook/KILL_MEMO_HY_OAS_260.md` (letter and drill log), `workbook/PREDICTIONS.tsv`, `KB.tsv`, `CATALYSTS.tsv`, `FLOW.tsv`, `VX.tsv`, 10 workbook rails, `CLOSEOUT.md`, `MEMORY.md`, `CALENDAR.md`, `NEXUS_BRIEF.md`, `IDENTITY.md`, `STRATEGY.md`, `CREDIT_THRESHOLDS.md`, `CATCHUP_PUNCHLIST.md`, `kernel_staging/README.md`, docstrings of all 12 scripts, LIQUID rows of `PROME/GATES.tsv`, `AGENTS/_NETWORK.md`, `PROME/ROSTER.md` · listed only: `archive/`, `inbox/`, `outbox/`, `research/`, `domain/`, `analysis/`, `reports/`, `audits/` (other than the 12/02 sweep).
**Staleness:** refresh when ANY fires — (1) the charter's `## ` section list changes (today IDENTITY · SPAWN PROTOCOL · OUTPUT RULES · DOMAIN SCOPE · CROSS-AGENT SIGNALS · KEY THRESHOLDS · DASHBOARD STRUCTURE · FILES); (2) the STATUS `## ` section list changes (today 1 NOW · 2 GATES · 3 OWED · 4 CARRIED STATES · 5 CAVEATS · 6 POINTERS); (3) the set of `workbook/*.md` rails changes (a rail appears, disappears or is renamed — the kill memo above all); (4) the set of `PROME/GATES.tsv` rows owned by LIQUID changes (today HY-REKILL, 069, 072, 076, 079) · day clock: 60 days.
*Machine-evaluable:* `cd "$(git rev-parse --show-toplevel)" && grep '^## ' AGENTS/LIQUID/CLAUDE.md | cut -c4-30 | tr '\n' '|'; echo; grep '^## ' AGENTS/LIQUID/STATUS.md | cut -c4-20 | tr '\n' '|'; echo; ls AGENTS/LIQUID/workbook/*.md | xargs -n1 basename | tr '\n' ' '; echo; awk -F'\t' '$3=="LIQUID"{print $1}' PROME/GATES.tsv | tr '\n' ' '; echo`

---

## 1. Identity

| Field | Value | Evidence |
|---|---|---|
| Domain | Financial plumbing: repo, funding rates, credit spreads, foreign Treasury demand, dealer capacity, basis trade | `CLAUDE.md:3` |
| Class | Market (`FLEET_MAP.tsv` row; ROSTER domain-active table) | `PROME/ROSTER.md:64` |
| Question it answers | Does credit deterioration become a financing constraint, or is it absorbed through repricing and refinancing? | `CLAUDE.md:10`; STATUS "Main research question" `STATUS.md:16` |
| Inbound edges | FLG, GIBBS, ISHM, CREED, SHADE, BRENT, MIDAS (and BROCK, SAM, HAWK, VULCAN per charter) | `AGENTS/_NETWORK.md:77-154`; `CLAUDE.md:136-140` |
| Outbound edges | REGINALD (funding amplification), HENRY (plumbing regime), NEXUS, TERRY | `AGENTS/_NETWORK.md:175-214` |
| Spawned by | PROME due-row wakes and Will's own windows (MEMORY session headers) | `MEMORY.md:5-12` |
| Book | None. The desk feeds TERRY reads; the kill side's "cut-list is empty" | `KILL_MEMO…:76` |

Owns HY breadth as a named lane, terminal-gated (`CLAUDE.md:98`). Cedes banks → REGINALD, AI-capex fundamentals → VULCAN (keeps AI-credit spread tells), BDC fundamentals → BROCK, BOJ → SAM, equity structure → HENRY, oil → HAWK (`CLAUDE.md:112-118`). Startup framing re-written 10/14 on Will's instruction (`CLAUDE.md:14`).

## 2. File anatomy

Tracked at cutoff: **1,941 files**. Per top-level folder (files / bytes): `research/` 502 / 30,706,202 · `inbox/` 1,128 / 3,079,065 (803 under `WALTER/`) · `archive/` 115 / 1,457,768 · `workbook/` 23 / 749,523 · `audits/` 53 / 354,774 · `domain/` 26 / 311,063 · `scripts/` 12 / 307,352 · `analysis/` 25 / 242,820 · `outbox/` 25 / 130,994 · `reports/` 9 / 91,717 · `thesis/` 3 / 56,155 · `kernel_staging/` 5 / 22,696 · `registry/` 1 / 16,119 · root files 13 (incl. `board_log.tsv` 341,169).

| File | Holds | Bytes |
|---|---|---|
| `CLAUDE.md` | charter, 197 lines; SPAWN 0→6 with 2a corrections check; MAIL; domain; signals table; basis canon; FILES table | 20,929 |
| `STATUS.md` | six sections, 92 lines; §2 is the current-state home of the five gates; §3 the only owed list | 22,554 |
| `MEMORY.md` | dated session blocks (CURRENT 12/02 back to 11/11) | 30,915 |
| `thesis/THESIS.md` | v2.0 baseline, §1–§9; conviction RETIRED 12/02 (WQ-817) | 20,591 |
| `thesis/CHANGELOG.md` | DORMANT-BY-DESIGN banner; running revision table; re-mark instructions withdrawn 12/02 | 32,932 |
| `thesis/TIMELINE.md` | navigation to existing decision windows, reconciled 10/19 | 2,632 |
| `workbook/KILL_MEMO_HY_OAS_260.md` | two-sided ladder; canonical GATE-HY-REKILL letter (registry definition surface); drill log, 239 lines | 43,262 |
| `workbook/KB.tsv` | KB-LIQ-001..170, 13 columns | 401,514 |
| `workbook/PREDICTIONS.tsv` | LIQ-01..11 | 22,334 |
| `workbook/CATALYSTS.tsv` | 8-column forward docket read by `boot.py`; twin of `CALENDAR.md` | 57,109 |
| `workbook/` rails | FUNDING_SEIZURE (079), DEALER_POSITIONING (076), ORCL map (069 L5), EXPECTED_SIGNALS, DECOUPLING + T3 files, HY_HORMUZ, DEMAND_HOLE, BDC card, TIC, AUCTION, OPEN_MONITORS, REFERENCE_TABLES | see `ls` |
| `workbook/GATE079_CALENDAR_EXCLUDED.tsv` | 079 calendar-day exclusions | 2,786 |
| `scripts/boot.py` | live 3-dashboard sweep + catalyst countdown + predictions scan | 92,576 |
| `scripts/hy_oas_watch.py` | systemd-timed HY watcher with delivery leg | 29,942 |
| `scripts/gate069_legs.py`, `crwv_cds_grade.py` | 069 L1/L4 grader; 069 L2 CDS grader | 44,522 · 19,911 |
| `NEXUS_BRIEF.md` | cross-agent brief, pinned to a STATUS commit | 24,236 |
| `CLOSEOUT.md` | four tiers, five chunks | 13,545 |
| `board_log.tsv` | WALTER lane ledger, grep-only | 341,169 |

## 3. Per-dimension local representation

| Dimension | Where it lives | Local form |
|---|---|---|
| Thesis structure | `thesis/THESIS.md` §3 three failure legs (A Fed-control, B foreign bid, C basis leverage) | dated v2.0 baseline; live judgement is STATUS §1 "Read" line and main research question |
| Convergence / scoring | no matrix. Conjunctions: X1 (HY>280 sustained AND BROCK's wrapper-leads half), 076 any 2 of 3, 069 any 1 of 5 | gate STATE tokens in STATUS §2; numeric conviction retired 12/02 |
| Invalidation / exit | THESIS §7 channel-kill table; KILL_MEMO two-sided ladder + canonical letter | channel-kill vs full-thesis-kill (`THESIS.md:101`) |
| Thresholds | STATUS §6 load-bearing line; `workbook/REFERENCE_TABLES.md`; charter basis canon | charter carries no live levels (`CLAUDE.md:146`) |
| Predictions | `workbook/PREDICTIONS.tsv`: 3 ACHIEVED, 1 MISS, 1 VOID, 1 RESOLVED-S2, 5 OPEN | LIQ-08..11 resolve on named prints 12/29–12/31; LIQ-04 after mid-January |
| Cross-agent routing | charter Outbox Protocol: signals via WALTER, analysis direct (carve-out ①), PROME at root `PROME/inbox/` | `CLAUDE.md:72` |

## 3b. Invalidation-surface inventory

| Surface (file) | Kills / flips what | Stamp (in-content) | Fired-state form |
|---|---|---|---|
| `workbook/KILL_MEMO_HY_OAS_260.md` | credit axis: GATE-HY-REKILL (<260.0 bp strict, two consecutive first-published observations, TERMINAL) and the >280 / >320 confirm ladder | `:7` "Drill log current through the November 30 observation (graded 2026-12-01)" | row in `## Drill log (when fired)` (`:221`) |
| `thesis/THESIS.md` §7 (`:88`) | six channel-kill conditions (credit, duration, legs A/B, stagflation, yen) | `:6` "Last Updated: 2026-06-25 \| Conviction: RETIRED 2026-12-02"; coverage note `:3` dated 2026-10-14 | no in-file form; a fired channel is recorded as a KB row and STATUS §1 (CHANGELOG `:3`) |
| `thesis/CHANGELOG.md` | revision bridge, DORMANT-BY-DESIGN; v3.0 only when a structural leg is added, retired or inverted | `:3` "TWO-STATED 2026-08-28" | pointer row in the running table (`:7`) |
| `PROME/GATES.tsv` rows 3–7 | HY-REKILL, 069, 072, 076, 079 | each row's own state and review_by cells; mirrored in STATUS §2 | `state` cell; owner's graded line in STATUS §2 |
| `workbook/FUNDING_SEIZURE_GATE_SCOPED.md` | GATE-LIQ-079, a separate root from X1 | `:3` "Current-state navigation 2026-10-14…" | STATUS §2 079 row |
| `workbook/DEALER_POSITIONING_NEXUS_WATCH.md` | GATE-LIQ-076, 2 of 3 within 14 days ⇒ one write-up | `:2` "Available-observation follow-through November 4, 2026" | STATUS §2 076 row |
| `workbook/ORCL_FALLEN_ANGEL_MAP.md` | GATE-LIQ-069 leg 5 | `:3` "Current-state navigation 2026-10-14…" | STATUS §2 069 row |
| `workbook/EXPECTED_SIGNALS_TRACKER.md` | absence-is-data ES-LIQ-01..05 | `:3` "Review 2026-10-19, Will-directed sweep" | resolved/fired log inside the file |
| `workbook/DECOUPLING_TESTS_VIX_HY_2026-08-10.md` (+ `T3*` files) | VIX-vs-HY independence; T3 v2 token | `:3` "Navigation reconciliation October19"; `:5` Test B graded 2026-11-29 | STATUS §4 token (`INSTRUMENT-FAULT`) |
| `workbook/PREDICTIONS.tsv` | LIQ-04, LIQ-08..11 (OPEN) | per-row `Date_Made` and `Timeframe` | `Status` / `Date_Resolved` / `Outcome` cells |
| `workbook/HY_HORMUZ_LAGGING_TELL_WATCH.md`, `BDC_MARK_CONVERGENCE_MONITOR.md` | oil→HY tell (energy leg CANNOT-FIRE); BDC Q3 card | `:3` navigation October19; BDC `:5` "State November 5" | in-file card lines |

## 4. Deviations from standard (+ why)

| # | Deviation | Verdict |
|---|---|---|
| 1 | One series carries both the kill (<260) and the confirm (>280 / >320) under one Will-ruled letter with counting, vintage, publication and terminality rules | better |
| 2 | Numeric conviction retired 12/02 (WQ-817); live judgement is the STATUS §1 "Read" sentence with stated shares | equivalent; graders must not look for a % |
| 3 | No convergence matrix; conjunction gates instead | equivalent; PR11 reader left L3 convergence NOT-ADJUDICATED |
| 4 | THESIS stays a dated v2.0 baseline; change recorded in KB rows (CHANGELOG `:3`) | equivalent, declared in both files |
| 5 | MAIL rule "do not process inbox on normal spawns" (`CLAUDE.md:45`) sits beside SPAWN step 2, which drains the WALTER lane every boot | equivalent in practice (different lanes); wording invites misreading |
| 6 | Charter says STATUS "under 250 lines" (`CLAUDE.md:88`); root read cap is bytes | debt only in wording; byte cap governs |
| 7 | No `READS.tsv` declaration for LIQUID (0 rows) | debt (FLEET_MAP gap) |
| 8 | Charter FILES table omits NEXUS_BRIEF, most scripts, several live rails (sweep A29, C12) | debt |
| 9 | Desk TSVs have no two-clock header; stamping waits on DOCKET L869 (STATUS §3 `:64`) | debt, owner-declared and parked |
| 10 | `kernel_staging/README.md:3` says commands "NOT submitted"; four commands sit at `outbox/kernel/submissions/` and the Gate C activation record names one (sweep D2) | debt (stale prose) |

## 5. Load-bearing context / DO NOT TOUCH

1. **Kill memo filename is locked** (`KILL_MEMO…:3`): it is the registry `definition_surface` for GATE-HY-REKILL (`:35`). Never rename.
2. **The canonical letter** (`KILL_MEMO…:37`): strictly <260.0 bp, two consecutive first-published observations, TERMINAL on fire (`:47`); a pending print is `UNGRADEABLE-PENDING-PUBLICATION`, never NOT-FIRED (`:45`). `STRATEGY.md:11` now matches the letter.
3. **H-2:** GATE-HY-REKILL and HENRY's <260-sustained-5 leg are ONE kill on one series (`KILL_MEMO…:18`).
4. **X1 is conjunctive** and CLOSED / DON'T-SIZE: price half met, BROCK's half not (`STATUS.md:22`). >320 persistence is not sizing permission.
5. **079 is a separate root** from X1; FIRE not graded while unarmed (`STATUS.md:32`).
6. **No private-credit gate count here**; read BROCK's GATE-BRK-R2 (`CLAUDE.md:133`, `STATUS.md:36`).
7. **Belgium-as-China-proxy is FALSIFIED**; >$500B is a bare level (`CLAUDE.md:100`). Belgium crossed at $507.9B (`STATUS.md:12`). Rule Zero: holdings level ≠ flow (`CLAUDE.md:101`).
8. **Basis canon binds every count** (`CLAUDE.md:148`).
9. **`board_log.tsv` is grep-only**, never read whole, never rotated (`CLAUDE.md:31-32`).
10. **`boot.py` exit code is fetch health only** (`boot.py:24`); parse stdout.
11. **`hy_oas_watch.py` imports `config.py`** (`:168`) and delivers to root `PROME/inbox/` (`:313`) and `AGENTS/SIGNALS.md`; `alerts/` is gitignored by design (`.gitignore:1-2`).
12. **FLOW.tsv / VX.tsv FROZEN 2026-07-11** (line 1 of each); `CREDIT_THRESHOLDS.md` HISTORICAL; `CATCHUP_PUNCHLIST.md` frozen with a 10/14 navigation note.
13. **`fp_backtest_079.py` carries no pin banner** (no "pin"/"frozen" in its file); re-running on a moved window would change the published 079 false-positive census. Still an owner ask.
14. **HY-Energy OAS is CANNOT-FIRE** since 9/26 (WQ-300); never read as "no energy dislocation" (`STATUS.md:77`).
15. **`usd_swapline.py` is SHELVED (WQ-534 B)**; no reading to cite (`usd_swapline.py:2`).

Old items now dead: old §5 item 2's "STRATEGY.md:29 disagrees" (fixed, `STRATEGY.md:11`); old item 15's "kernel commands inactive" (they exist at `outbox/kernel/submissions/`); old §4 (d) IDENTITY 6/24 level (IDENTITY rewritten, no level); old §4 (i) unreceipted correction (not re-checked; receipts file now 92 lines).

## 6. Maturity snapshot

Grade lives in `FLEET_MAP.tsv` (LIQUID row: L4 / H, last scored 2026-12-02). Where a grader reads each leg:

| Leg | Read here |
|---|---|
| L0 charter | `CLAUDE.md` (20,929 B) |
| L1 current judgement | `STATUS.md:2` "Read" sentence; `:16` main research question |
| L2 structured record | `workbook/KB.tsv` (KB-LIQ-001..170); `STATUS.md:92` |
| L3 exit rules | `KILL_MEMO…:35-51`; `THESIS.md:88-101` |
| L3 predictions | `workbook/PREDICTIONS.tsv` Status column |
| L3 dated falsification | `STATUS.md:30-34` review_by cells vs `PROME/GATES.tsv` rows 3–7 |
| L3 convergence | no matrix; X1 and gate conjunctions (`STATUS.md:22`, §2) — undecided |
| L4 trade leg / signals | `AGENTS/TERRY/SETUPS.tsv` LIQUID-sourced rows; STATUS §3 TERRY rows (`:52`, `:55`) |
| L5 clean closeouts | STATUS size at each closeout commit (`git log -- AGENTS/LIQUID/STATUS.md`); `MEMORY.md` CURRENT block |

## 7. Open questions / comprehension gaps

- The 12/02 file sweep exists at the cutoff (committed `9406f0e195`, 13:3x ET) but was written before the 14:37–15:00 ET WQ-817 commits; which of its items those commits closed I checked only for the thesis conviction, CHANGELOG withdrawals and STATUS size. Its items 2, 5–10 and §§3–5 are unverified at the cutoff.
- I did not read `MEMORY.md`, `CALENDAR.md`, `NEXUS_BRIEF.md`, `CLOSEOUT.md` or the rails beyond heads; the T3 token change to VOID (sweep B1) is not reflected in STATUS §4 at the cutoff.
- I did not verify that the Kernel accepted the LIQ-04 commands (only that the activation record names one id).
- I did not run any script; self-test results quoted in the sweep are its claim.
- L3 convergence: whether the conjunction gates count as the convergence surface is a grading call, not a fact.
- `archive/`, `research/`, `domain/`, `inbox/`, `outbox/` were listed only.
