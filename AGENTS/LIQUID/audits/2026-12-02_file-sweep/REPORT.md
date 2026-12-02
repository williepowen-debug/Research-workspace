# LIQUID file sweep: stale, broken, incomplete, unstarted, missing

**Written:** 2026-12-02 13:3x ET, LIQUID (Will's own window, desktop, Claude Code / Opus 5.5), on Will's ask 13:22 ET: *"sweep LIQUID's files for anything stale, broken, incomplete, unstarted, missing, etc. Generate a report for us to review"*.
**Method:** four read-only reviewers in parallel (Opus), each on one area, each writing a five-field ledger with file:line evidence; plus LIQUID's own fleet checks (read cap, ledger staleness, orphan check, uncommitted files). Nothing was fixed during the sweep. **Ledgers (the evidence):** `LEDGER_A_core-docs.md` (34), `LEDGER_B_workbook.md` (22), `LEDGER_C_scripts.md` (25), `LEDGER_D_research-outputs.md` (14) = 95 raw, about 88 after merging duplicates.
**Verified by LIQUID at the file (not only the reviewer's word):** A1, A3, A5, B1, B2, B5, C1 (reproduced 13:3x ET), D1. Every other row is VERIFIED by its reviewer with a quote, not re-checked by me.
**Not covered:** `archive/` (114 files) was not swept; B3 searched only LIQUID's tree (not FORUM or PROME); the scripts reviewer did not run `hy_oas_watch.py` live (it writes state).

## Bottom line

LIQUID's machinery works: every script's self-test passes, the HY watcher ran on time today, no ledger is silently rotting, there are no uncommitted files, and no prediction is overdue. The problems are of three kinds: **(1)** a handful of surfaces that a booting session or another desk reads first say something wrong today; **(2)** the boot sweep's labels carry months-old judgments as if current, and one prints a gate leg as MET from an unfinished trading day; **(3)** a long tail of past-dated rows, unfinished owed items and old files that no one closed or archived.

## 1. Fix first: could mislead a grade, a boot or a trade read

| # | Finding | Evidence | Fix | Who |
|---|---|---|---|---|
| 1 | **Boot sweep marks GATE-LIQ-076 W3 MET from today's unfinished session** (C1) | `boot.py:781-785` keeps the intraday bar; reproduced 13:3x ET: "🔴 076 W3 MOVE/VIX 90.74 / 18.38 MET … (obs 2026-12-02)" and the gate line "W3 met 2026-12-02 · W3 EDGE (ungraded) 2026-12-01" (12/01 was graded MET this morning) | Drop bars after the last completed session; read the graded state | LIQUID code change (see Decision 1) |
| 2 | **A standing STATUS line Will ordered is gone** (D1): WQ-516 I1, rated-CCC composition (XCCC holdings by sector) | Rotated out 11/06 (`a098ef787c`), never restored; last data 11/04 (NEXUS_BRIEF has 10/29 sector shares); PROME `DOCKET.tsv:829` says "I1 CURRENT" | Refresh at source and restore to STATUS §1 Credit; mark it never-rotate | LIQUID; flag DOCKET L829 to PROME |
| 3 | **STATUS headline still shows yesterday's 60/40 funding read** and says two finished reads are pending (A1) | `STATUS.md:2` bold "Read" sentence | Replace with the 12/02 read (85/15) | LIQUID |
| 4 | **The 12/01 credit cell is out and ungraded in STATUS** (A3): HY 351 [12/01, first-published, watcher 13:00 ET] | STATUS still shows HY 360 [11/30] | Grade the 12/01 cell (>320 run, re-kill count, 069 L1/L4, RED BB test) | LIQUID, due 12/04 anyway |
| 5 | **Test C still OPEN, OVERDUE in the calendar twins and NEXUS_BRIEF** (A5, B12); the 12/04 rows still ask for work done this morning (A6) | `CALENDAR.md:17`, `CATALYSTS.tsv:10`, `NEXUS_BRIEF.md:64`; `CALENDAR.md:41-42`, `CATALYSTS.tsv:34-35` | Mark closed; update the 12/04 rows (W3 MET 12/01; full file read) | LIQUID (my miss at 11:57 ET) |
| 6 | **NEXUS_BRIEF tells NEXUS not to trust `--since`** and misses the overnight 12/02 session (A17) | `NEXUS_BRIEF.md:68`, pin still 12/01 | Fold 12/02 results, re-pin | LIQUID |
| 7 | **MEMORY.md has no 12/02 session and its NEXT SESSION list is all done work** (A10) | `MEMORY.md:5`, `:138-140` | Write the 12/02 block and a true next list at closeout | LIQUID |
| 8 | **Month-turn base-rate re-check (KB-LIQ-144) fell due 12/01, not done** (B5); it is the check that separates a month-turn index move from signal, and the 11/30 and 12/01 cells feed gate 069 now | KB-LIQ-144 Stale_By 2026-12-01 | Run it on the 11/30 to 12/01 cells before grading 069 on 12/04 | LIQUID |
| 9 | **The CDS probe repair has been "next session" for about 26 days** (A11, C2, C3, D3): it still counts cancelled trades and crashes on short-dated contracts (reproduced: ZeroDivisionError, rc 1) | `dtcc_cds_probe.py:72`, `:30-38`; `STATUS.md:56` | Date it or fix it (CoreWeave reads meanwhile come from the raw file by hand, which is working) | LIQUID (Decision 1) |
| 10 | **Decoupling T3 token should now be VOID**, not INSTRUMENT-FAULT (B1): the missing 9/22 dollar-index bar is back (100.60) | STATUS §4, two file banners | Re-pull with a stamp, change the token per its own letter (still "no reading"; no grade moves); tell PROME (DOCKET L238) | LIQUID |

## 2. Boot-sweep labels that print old judgments as current (`scripts/boot.py`)

| # | Label today | What is true | Ref |
|---|---|---|---|
| 11 | IG 95: "2026-HIGH BREAK (>94)" | 2026 high is 99 [11/25]; IG is falling (99 → 95) | C4 |
| 12 | HY−IG basis "2026 high 253" beside a 256 reading | 2026 high 278, low 181 | C5 |
| 13 | APO: "BROKE <$130 — alts-crack DEEPENING" | a June 25 judgment; on one intraday price | C6 |
| 14 | BIZD $12.30 green ("below $12.50"), above the line yellow | colours look inverted against the desk's own use of the line (direction INFERRED; confirm with BROCK) | C7 |
| 15 | Reserves $2.964T "as-of Wed" | that series (WRESBAL) is the week average; the Wednesday level is $2,928.7B, which STATUS quotes; $35B apart on the $2.8T line | C8 |
| 16 | SOFR−IORB "ABOVE ceiling (>0) — re-open KB-LIQ-051" | met on 20 of the last 30 sessions; a resolved April episode; dead-loud like the SOFR75 band retired 8/27 | C11 |
| 17 | 30Y "need ≥5 closes" | five closes above 5.00 already printed | C16 |
| 18 | Facility total = Treasury + MBS legs | agency leg omitted (immaterial today, $0.003B) | C17 |
| 19 | CFTC history file hard-coded to 2026 | from about 1/15/2027, gate 076 W1 goes UNKNOWN at every boot (fails closed) | C9 |
| 20 | `cftc_tff_rates.py` default "SOFR-3M" | matches the wrong exchange (prints FMX); boot.py itself unaffected | C10 |

Smaller code items: two scripts crash when run from outside the repo root (C13), stale docstrings (C14), "tightening +0.0bp/yr" (C15), holiday-blind countdown (C25), no time zone in watcher logs (C24), `transmission_check --asof` partial (C18), `t3_decoupling` counts bond-holiday carry days (C23), `crwv_cds_grade` has no short-dated guard (C22, no current impact).

## 3. Stale documents (mislead a reader, change no grade)

- **Belgium:** `TIC_FRAMEWORK.md` says $482.5B to $490.5B, "near" the $500B line; it crossed at $507.9B on 11/18 (B2). `domain/sources/.../RP-LIQUID-CHINA_BELGIUM.md` still headlines "CRITICAL — Stealth Exit Pattern Confirmed" with no falsified banner (D6): the inference Will ruled dead.
- **Thesis:** THESIS shows conviction 61%, CHANGELOG 56%; CHANGELOG's own re-mark trigger has been met and not acted on (A21; Decision 2). THESIS §8 still lists a private-credit send retired 9/12 (A20). The framework said >320 means "systemic credit stress" and 350 "issuance freeze begins"; November showed neither (selective, not frozen) and nothing records that (A22). TIMELINE.md, called "forward-only", holds only past October and November rows (A19).
- **STRATEGY.md:** two escalation lines are met almost every day with no escalation (SOFR−IORB positive; 10Y >4.50) (A23); a dead pointer to HEARTBEAT line 80 (A24); an old BDC card reference (A25).
- **USER.md** lists "next tests" from October 21 to 22 (A18).
- **kernel_staging/README.md** says the LIQ-04 Kernel commands are "NOT submitted"; the corrected pair was submitted and accepted 8/27 (D2). This is the only prose for a prediction still to be graded.
- **Dealer watch** says no write-up can be owed; STATUS now says one can (B7). **OPEN_MONITORS.md** has no owner, last-read or exit columns; three monitors unread 30+ days; one resolved monitor still listed (B8).
- **Unclosed pre-registered tests:** the HY Hormuz successor test (CCC−BB above 850 through mid-September) never graded (B3); KB-LIQ-089 still WATCH on a gate that fired 7/31 (B4).
- **Settlement-fails signal (ES-LIQ-04)** has a working source but was last read 10/19, weekly cadence, through the November selloff (B6).
- **About 30 calendar rows dated 7/25 to 11/04 carry no outcome** (A7, B13), including swap-line rows that contradict the 10/29 SHELVED ruling and an 8/03 row whose own note says to close it UNRESOLVED-PERMANENT.
- Closed repairs that still read "NOT INDEPENDENTLY VERIFIED" in their own folders (D7, D8).

## 4. The owed list (STATUS §3) needs a pass

- Rows sitting weeks with no movement or no date (A14): 10/19 equity-financing PARTIAL (44 days, undated, glued text hiding a commit hash, D4), BIZD total-return note for BROCK (55 days), CATO MEDIUM (71 days), the 9/29 staleness-selftest deferral (no repo record of Will's word).
- JetBlue/AI-CDS deferral waits on TRACE, which the charter says this box cannot reach: it can never close as written (D10).
- **Your pending word on adding the facility's last two operations and the EFFR 99th to boot.py lives only in MEMORY, not on the owed list (A13).**
- A SoftBank recompute item dropped with no closure (A12).
- Glued words break the fleet writing rule on boot-read lines (A15, D13).

## 5. Tidiness and retirement

- **31 files are due for the archive** under the fleet's 60-day rule (20 old outbox copies, 4 reports, 3 analysis, 3 domain sources, 1 research); 19 more are cited only by KB/TSV/scripts (my call). Lists: `LEDGER_D` appendices A and B. Also `LAST_COMPLETION.md` and `CREDIT_THRESHOLDS.md` (A26, A27).
- **17 KB rows** marked live with lapsed review dates (B9; ID list in LEDGER_B appendix A); blank or non-standard status cells (B18); superseded KB-LIQ-074 still WATCH (B10).
- **Size:** STATUS 27,089 B (83% of the read budget, rotation due); MEMORY 28,868 B (89%) (A4, A34).
- **Charter FILES table** misses NEXUS_BRIEF, nine scripts including two gate graders and the watcher, and six live workbook letters (A29, C12); its "latest audit" and LIQ-07 lines are stale (A32, C19); two section names in CLOSEOUT do not exist in MEMORY (A30, A31).
- Moved-mail pointers (cited packets later moved to `processed/`) across STATUS, MEMORY, NEXUS_BRIEF, KB and CATALYSTS (A33, B16); a 2026-05 HEARTBEAT pointer (B17); FROZEN ledgers with a second "restamp on touch" line (B20); off-repo systemd doc link dead (C21).
- New today, normal: two WALTER cards (017, 020) arrived after 10:05 ET (D12). The 12/02 13:30 ET facility operation had not posted at 13:34 ET.

## Checked and clean

Every script self-test passes (rc 0; 13 runs, LEDGER_C). HY watcher timer alive, last run 13:00 ET today. Holiday calendars run through 2027-12-31. KB.tsv 170 well-formed rows, no duplicates, LF only. No prediction overdue; four fall due 12/29 to 12/31 with named prints. CATALYSTS and CALENDAR event sets match (74 = 74). Gate 079 exclusion calendar correct through 2027-06-30. LIQ-04 companion JSON valid and consistent. FLOW/VX frozen banners present. No uncommitted files, no orphans, no stashes. Corrections check rc 0.

## Proposed order of work

1. **Now, state fixes (LIQUID's own files, no code):** items 2 to 8 and 10, the Belgium banners, kernel README, Test C and 12/04 calendar rows, owed-list pass, A13 onto the owed list. One session.
2. **One batched `boot.py` / script repair** (items 1, 9, 11 to 20, plus your pending facility/EFFR addition), one acceptance file, one independent read: Decision 1.
3. **Closeout housekeeping:** archive the 31 files, rotate STATUS and MEMORY, charter FILES table, KB status pass, calendar past-row pass.
4. **Thesis:** Decision 2.

## Decisions for Will

- **Decision 1: script repairs.** Recommend ONE batched repair of `boot.py`, `dtcc_cds_probe.py` and `cftc_tff_rates.py` (items 1, 9, 11 to 20, and your pending facility/EFFR addition), with one acceptance file and one independent read, instead of separate episodes. If you approve, LIQUID proceeds through the read without coming back to you. Without it, I fix only item 1 (the false MET) and carry the rest.
- **Decision 2: the thesis conviction number.** Recommend retiring the numeric conviction (the 10/14 note already calls it historical) and striking CHANGELOG's two re-mark instructions as superseded, rather than re-marking a number nobody reads. One live instruction instead of two.
