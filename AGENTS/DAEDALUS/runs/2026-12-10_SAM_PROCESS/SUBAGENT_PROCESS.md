# SAM sub-agents (KOYOMI, KURA, METSUKE): process read, 2026-12-10

Reader: independent, read-only. Clock from `date`: start 11:31:13 EST; evidence gathered by 11:35 EST, then this file was written. Rollers were run in report-only mode only; `git status --short AGENTS/SAM` was identical before and after the runs.

**The whole picture.**
1. The propose-then-apply loop works. In the last two batches (11/30 and 12/10) SAM applied nearly everything KOYOMI and KURA proposed within the same session. Declines are on the record, and no sub-agent wrote outside its write-set in any receipt I read.
2. Nothing makes the sub-agents run. No script checks when each one last ran, and KURA is missing from SAM's closeout list entirely. The last three batches (10/20, 11/30, 12/10) were all started because Will asked. The 10/20 to 11/30 dark stretch is real: 41 days, all three sub-agents.
3. The roll rule has not made spawns lighter. Since it was installed on 8/20, the bytes read per spawn grew for KOYOMI (136K to 176K) and KURA (334K to 391K) and stayed flat for METSUKE (390K to 392K). No roll has been applied since 9/29. SAM's MEMORY parks the rolls as report-only until a tooling session that has not happened.
4. The state files' own bookkeeping is wrong in several places. Two KURA PENDING headings say "awaiting SAM disposition" and METSUKE's says "OPEN", but SAM applied all three; nothing records that here. KURA's roll-rule heading was deleted on 9/2 and was never noticed.
5. On quality, the sub-agents catch more than they break. I found about 14 dated catches of real defects in SAM's files and tools, against about 9 errors that a sub-agent, its tooling or the apply step introduced. Most introduced errors were caught before harm, and one class of edit error (matching a heading as a bare substring) has recurred at least three times.
6. METSUKE is the weakest case for cost against value. It spends about 392 KB per spawn watching two documents that have been frozen as history since 8/7. Its last run (11/30) found 0 flags under its own categories and 1 optional wording item.

---

## Q1. Purpose, write rights, triggers, run counts, dark stretch

| Sub-agent | What it is for | What it may write | What triggers a run | Evidence |
|---|---|---|---|---|
| KOYOMI | Keeps the docket current: removes past events, adds upcoming ones, keeps CALENDAR.md and CATALYSTS.tsv in agreement, runs a monthly baseline audit against official sources | `docket/CALENDAR.md`, `docket/CATALYSTS.tsv`, `docket/RELEASES.md` (append to the Confirmed dates table only), `docket/KOYOMI_MEMORY.md` | "Spawned only by SAM, on command". SAM's closeout step 10: "Spawn KOYOMI for a sizeable refresh" (SAM's own judgment). The audit fires on the first run of each month, but only if a run happens | OBSERVED `docket/KOYOMI.md:4,44-50,98-100`; `CLAUDE.md:81` |
| KURA | Workbook librarian: harvests durable facts as proposed KB rows, flags stale or conflicting rows, archives rows SAM has already marked SUPERSEDED | `KB.tsv` (archive-moves of rows SAM marked SUPERSEDED, full mode only), `KB_ARCHIVE.tsv`, `KURA.md` § PROPOSED ADDS only, `KURA_MEMORY.md` (not § CALIBRATION) | Its spec says "on command or at closeout", but **no step in SAM's closeout list names KURA**. SAM's CLAUDE.md mentions it only at :19 (directory), :90 (roller after a KURA run) and :209 | OBSERVED `workbook/KURA.md:4,108-115`; `grep -n -i kura AGENTS/SAM/CLAUDE.md` returns lines 19, 90, 209 |
| METSUKE | Diff tool: checks TRADE.md and STRATEGY.md against STATUS, THESIS and PREDICTIONS and reports drift (propose-only) | `METSUKE_MEMORY.md` only | Closeout step 12a: "consider spawning METSUKE" if THESIS, STATUS or PREDICTIONS moved (SAM's judgment). `closeout_check.py:65` lists it as a MANUAL step | OBSERVED `METSUKE.md:5,102-106`; `CLAUDE.md:84`; `scripts/closeout_check.py:65` |

**Runs and dates since September** (OBSERVED from the run headings in each MEMORY file and from git):

| Sub-agent | Runs and dates | Gaps between runs |
|---|---|---|
| KOYOMI (Run 26 total) | R19 9/2 · R20 9/8 · R21 and R22 9/11 · R23 9/29 · R24 10/20 · R25 11/30 · R26 12/10 | 18 d · 21 d · **41 d** · 10 d |
| KURA (Run 20 total) | R14 9/2 · R15 9/8 · R16 9/11 · R17 9/29 · R18 10/20 · R19 11/30 · R20 12/10 | 18 d · 21 d · **41 d** · 10 d |
| METSUKE (Run 26 total) | R18 9/2 · R19 9/8 · R20 and R21 9/11 · R22 9/21 · R23 9/24 · R24 9/29 · R25 10/20 · R26 11/30 (none on 12/10) | 21 d · **41 d** · 10 d so far |

- **Dark stretch: CONFIRMED.** No sub-agent ran between 10/20 and 11/30. The 11/30 commit `ef33056bf3` says so itself: "Sub-agents (Will's ask, all dark since 10/20)". OBSERVED.
- **Who started the last three batches: Will, each time.** `d9db5bf311` (10/20): "Will requested all three internal helpers". `ef33056bf3` (11/30): "Will's ask". MEMORY.md:36 (12/10): "Will asked: audit SAM files… then spawn the sub-agents". OBSERVED.
- **Would anything in SAM's process catch a dark stretch? No.** `grep -i 'koyomi|kura|metsuke'` over `scripts/*.py` and `scripts/lib/*.py` (rollers excluded) finds only provenance comments plus `closeout_check.py:65`, which is a MANUAL "consider" line. No script reads a last-run date. OBSERVED.
- During the gap, SAM kept the docket and the KB up by hand: CATALYSTS.tsv appears in 8 SAM commits between 12/02 and 12/10, and KB.tsv in 8. So the forward docket did not rot. The KB correction backlog did grow: KURA Run 19 found 8 A1-graded rows still stating the intervention record from before November, after SAM had read the corrected MOF Q3 and FRBNY Q3 figures on 11/9 and 11/18, and KB-259's re-run trigger had fired on 11/9 without action (`KURA_MEMORY.md` Run 19 Judgment). OBSERVED that these were found; INFERRED that the gap caused them.
- Small correction to the 12/10 MEMORY note: METSUKE did **not** run on 12/10 (MEMORY.md:36 names only KOYOMI Run 26 and KURA Run 20). OBSERVED.

## Q2. The propose-then-apply loop (last 5 runs)

**KURA** (OBSERVED from KURA.md run sections, KURA_MEMORY LAST RUN and the commit messages; item counts come from the disposition text):

| Run | Proposed | Applied | Left open, and for how long |
|---|---|---|---|
| 16 (9/11) | 3 new rows (246 to 248), 1 escalation, 5 flags | 3 of 3 rows | Flags ③ (KB-051 dead Brent figures) and ⑤ (archive convention) carried. KB-051 still holds `87.30` (4 times) beside `89.70` (5 times) in KB.tsv as of today: **open 99 days** since Run 14 (9/2) first raised it. Collapse status not verified |
| 17 (9/29) | 2 rows (258, 259), 3 Notes appends, 6 flags | 259 on 9/29; 258 on 10/1, after its gate cleared. Run-15 P1 to P6 applied 9/29, **21 days after they were proposed** | KB-169 Notes collapse deferred; still carried in Run 20 (`kura_pending.txt:13`) |
| 18 (10/20) | 1 row (260), 3 corrections | All, same day | Run-15 KB-233 **declined** ("NO NEW ROW"), **42 days** after it was proposed on 9/8 |
| 19 (11/30) | 2 rows, 8+1 C-INT corrections, E1 to E4, F1 to F4, 2 escalations | 267/268, C-INT, E1 to E4, F1 and both escalations in the same session (00:2x ET) | F2 and F3 still carried; F4 applied 12/10 (10 days later) |
| 20 (12/10) | 2 rows, 4 C-SPR corrections, K1, K2, N1 to N3, H1 to H5, 3 checkpoints, a LEDGER table, 2 escalations (about 22 items) | About 18 in the same session (10:5x ET): 269, 270, S1 to S4, K1, K2, N1 to N3, H1 to H3, the GPIF pointer, the table, escalation 1 | H4, H5, the KB-225 pointer and the KB-259 re-run carried. Escalation 2 (the roller false alarm) logged as owed tool work (MEMORY.md:65 ④) |

**KOYOMI:**

| Run | Proposed | Applied |
|---|---|---|
| 22 (9/11) | A self-audit, not a sync | n/a |
| 23 (9/29) | 3 defaults it applied itself (escalation log), 7 decisions for SAM, 1 delta | Block heading reads "CLOSED 2026-09-29 by SAM" |
| 24 (10/20) | Baseline: 17 events, 0 gaps; 1 supplemental (BOJ minutes 11/5) | Accepted, same day |
| 25 (11/30) | 5 gaps plus the 2027 holiday table | "4 docket rows accepted, **1 declined**" (`ef33056bf3`); holidays applied **12/10, 10 days later** |
| 26 (12/10) | 12 January gaps plus 3 supplementals | All accepted; 28 forward rows (`3c24a0969b`; CATALYSTS.tsv has 29 lines, one of them the header) |

**Backlog size (OBSERVED):**
- **KURA.md § PROPOSED ADDS: 131K** of KURA.md's 138K (`kura_proposal_roll.py` output). It holds only **11 lines that are full `KB-SAM-` rows**, which means most of the section is flag, correction and disposition prose, not queued rows.
  - Run 15 (17K) is pinned permanently by the KB-233 collision, even though that row was ruled out on 10/20.
  - Run 17 (19K) is pinned by a false alarm (see Q3).
  - Runs 16, 18 and 19 (44K) are eligible to roll but have not been rolled.
- **PENDING sections, all three state files: 137K in total.** KURA 82K, KOYOMI 47K, METSUKE 8K (section extract, `wc -c`). KURA's PENDING includes the entire 9/11 self-audit (about 143 lines) and blocks going back to Run 10 (8/4).
- **Declines are recorded:** KURA-233 (10/20), KOYOMI Run 25 (1 row), KURA Run 9's Tankan add. Lines containing "declin": KURA_MEMORY 48, KOYOMI_MEMORY 23, METSUKE_MEMORY 43 (this count includes the sub-agents' own declines of candidates).
- **The PENDING headings disagree with what happened** (OBSERVED):
  - `KURA_MEMORY.md:414` "Opened Run 20 — awaiting SAM disposition" and `:426` "Opened Run 19 — awaiting SAM disposition". Both were dispositioned (KURA.md:508; KURA_MEMORY.md:64).
  - `METSUKE_MEMORY.md:472` "Pending from Run 26 - 2026-11-30 - OPEN". F1 was applied on 11/30 in `ef33056bf3`: `TRADE.md` no longer contains "watch-for-entry" at :57 or :228.
  - The memory roller only treats a PENDING block as closed when its heading says so, so these blocks will never roll.

## Q3. Errors caught compared with errors introduced

**Caught by a sub-agent** (OBSERVED in the files cited; a sample of about 14, not exhaustive):

| Date | Sub-agent | What it caught |
|---|---|---|
| 6/4 | KOYOMI R6 | A Sato start date that SAM had spread to 4 documents was wrong (Jun 16; correct Jun 30) (MEMORY.md:18) |
| 6/9 | KURA R5 | KB-187 factual error (KURA.md:22) |
| 8/20 | KURA R12 | `jgb_auctions.py` broke out of its loop after the first auction, so boot captured at most one auction per run. Fixed (`jgb_auctions.py:413`) |
| 8/20 | KOYOMI R17 | SAM's inline dedup deleted the wrong twin (archive heading :185) |
| 9/11 | KURA R16 | Run-15 queue left orphaned by an ID collision; the roller would have archived P1 to P6 |
| 9/11 | KOYOMI R21/R22 | Memory roller would have archived a LIVE PENDING block; predicted, then confirmed (`85d79711b1`) |
| 9/11 | METSUKE R20/R21 | Spec lacked the compressed-history mode practice had used for six weeks (`480b938909`); a closure word in prose fooled the roller's closure test |
| 9/11 | KURA self-audit | Both rollers stamped their build date instead of today's (8 of 9 stubs wrong) (`subagent_memory_roll.py` `_today` docstring); a split table in KURA.md |
| 9/29 | KURA R17 | KB-253 to 256 had 7 fields instead of 9, unnoticed for 11 days while the checker passed; KB-051's not-applied note was wrong |
| 9/29 | KOYOMI R23 / METSUKE R24 | METI date fix; TRADE splice (commit subjects `c78f2d17e2`, `77f9bbfb91`) |
| 11/30 | KURA R19 | 8 A1 rows still carried the intervention record from before November (C-INT) |
| 12/10 | KURA R20 | Spring operation figures in 4 rows (C-SPR); HANDS-OFF list 5 files short |

**Introduced by a sub-agent, its tooling or the apply step** (about 9):

| Date | Source | Error | Status now |
|---|---|---|---|
| 8/20 | Memory roller | Picked the runs to keep by file order, so it proposed archiving that day's KURA Run 12 | Fixed (keeps runs by run number); caught because it is report-only |
| 8/20 to 9/11 | Both rollers | Hard-coded build date written into stubs | Fixed 9/11 |
| **9/2** | **KURA R14's insertion, committed by SAM's apply (`42a083d8f4`)** | **Deleted the heading `## 📏 STATE-FILE CAP AND ROLL-OFF` from KURA.md** (the diff shows `-## 📏 …` replaced by `+### Run 14 …`). Since then the roll rule's text (KURA.md:597-620) sits under PROPOSED ADDS, at the end of the newest Run block | **Still broken, 99 days.** INFERRED from `kura_proposal_roll.py`'s block-boundary rule: when Run 20 rolls, its block ends at `### Why this exists`, so lines 597-599 ("Your closeout has always had a WRITE step…") would go to the archive with it |
| 9/8 to 9/11 | Hand-copied "next free ID" in KURA.md, then SAM's apply | **ID collision:** Run 15 proposed KB-SAM-233 (a Totan row); SAM spent 233 on the Masu speech row | Roller fixed on 9/11 to match Topic as well as ID; the next ID is now derived by command (KURA.md:141-145). The row was ruled out 10/20, but the roller still marks the block 🔴 collision today, so **Run 15 (17K) can never roll** |
| 11/30 to 12/10 | `kura_proposal_roll.py` | **Rename false alarm:** SAM retitled KB-259's Topic under the Run-12 convention, and the roller (which matches by Topic, `kura_proposal_roll.py:128-131`) now reports "ID COLLISION KB-SAM-259" for Run 17 | **Open at the code.** It reproduced in today's report-only run (see Q4). Logged as owed in MEMORY.md:65 ④. It fails safe (keeps the block). Expected to fire again on 170, 210 and 256 |
| 10/20 to 11/30 | KOYOMI R25, KURA R19 | Bare-substring anchor on a `## ` heading: KOYOMI deleted about 28K, KURA duplicated 532 lines. Both self-caught and restored before return. KOYOMI R25 calls it "the documented trap, third time" | Caught; the class recurs |
| 12/10 | KOYOMI R26 | Prune removed the last `## …RESOLVED` heading, which `closeout_check.py` B2 uses as a boundary | SAM restored it the same session (MEMORY.md:36) |

## Q4. Cost and weight per spawn

Both specs tell the spawn to read its spec and then its state file (OBSERVED: KOYOMI.md:15, KURA.md:18, METSUKE.md:17). Sizes from `wc -c`:

| Sub-agent | Spec | State | Spec + state | Approx tokens (bytes/4) | 8/20 figure (spec table) | Main read-set beyond that |
|---|---|---|---|---|---|---|
| KOYOMI | 24,032 | 151,977 | **176,009** | ~44K | 136K | CALENDAR 32K, RELEASES 38K, CATALYSTS 7K, STATUS |
| KURA | 143,275 | 247,581 | **390,856** | ~98K | 334K | KB.tsv 287K and KB_ARCHIVE 35K (step 3 says load them) |
| METSUKE | 24,972 | 366,647 | **391,619** | ~98K | 390K | TRADE 55K, STRATEGY 74K |

- In practice KOYOMI Runs 24, 25 and 26 say they read their memory "by mapped sections, not whole-read". Actual reads are therefore smaller than the table shows, and the spec does not say so. OBSERVED (`KOYOMI_MEMORY.md:21,35,49`).

**Report-only roller output** (both scripts read first: nothing is written unless `--apply` is passed, `subagent_memory_roll.py` under `if not a.apply: continue` and `kura_proposal_roll.py` returning before any write; every run below exited with rc=0):

| File | Now | Would roll | After |
|---|---|---|---|
| KOYOMI_MEMORY | 738 lines / 146K | Runs 23, 22, 21, 20 plus closed PENDING-R23 | 560 lines / 104K (**−42K, −29%**) |
| KURA_MEMORY | 1,020 lines / 238K | Runs 16, 15, 14 | 928 lines / 212K (**−26K, −11%**) |
| METSUKE_MEMORY | 1,673 lines / 353K | Closed PENDING-R25 only | 1,666 lines / 352K (**−1K, 0%**) |
| KURA.md proposals | 138K (132K in the section) | Runs 16, 18, 19 | **−44K** (~11K tokens). Keeps 🔴 Run 15 (KB-233 collision) and 🔴 Run 17 (KB-259 false alarm) |

**What blocks applying the rolls** (OBSERVED unless marked otherwise):

1. **SAM's own hold.** MEMORY.md:59: "Until then rolls stay report-only for KOYOMI/KURA". It waits on a roller change, deferred since 10/29 to "its own session WITH tests". The last applied roll stubs are dated 9/29 (METSUKE) and 9/11 (KOYOMI, KURA).
2. **The proposal roller proves rows, not flags.** KURA Runs 18 to 20 each warn that Runs 16 to 19 still hold unresolved flag text that PENDING points to. A roll would leave those pointers aimed at the archive.
3. **The rename false alarm and the permanent KB-233 pin** (Q3).
4. **METSUKE's state file cannot shrink under the current rules:**
   - `## NEXT RUN HINTS` is **126K** and is protected from rolling (`NEVER_ROLL`). It holds "After Run N" blocks going back to Run 19.
   - The top-level `## Run 14` to `## Run 18` blocks (**82K**) carry no closure marker, so they stay.
   - Run 26 is written with ASCII hyphens (`### Run 26 - 2026-11-30`, METSUKE_MEMORY.md:11). The roller's pattern requires an em dash, so it cannot see the newest run (INFERRED from the `RUN_BLOCK` regex). The keep-3 window therefore keeps Runs 25, 24 and 23 instead.

## Q5. Conflicts, missing references, hard-coded values

| # | Where | Finding | Label |
|---|---|---|---|
| 1 | KURA.md:182 (DONE) vs :119-121 (HANDS-OFF) | DONE says "10 as of 2026-08-04"; the list has 15 since 12/10 | OBSERVED |
| 2 | KURA.md:22 | "there have been 16 runs since". The ratification was at Run 9 (7/2) and the latest is Run 20, so 11. The figure is a running count transcribed into the very sentence that forbids transcribing one | OBSERVED text; arithmetic INFERRED |
| 3 | KURA.md:597-620 | Roll rule has had no `##` heading since 9/2 and now sits inside the newest proposal block (Q3) | OBSERVED |
| 4 | KURA.md:4 vs SAM CLAUDE.md:75-90 | Spec says "on command or at closeout"; SAM's closeout list has no KURA step | OBSERVED |
| 5 | METSUKE.md:27 vs :43-47 | "full-sweep is the default when unstated", but the docs are frozen history and compressed-history is the mode actually used since Run 15. A spawn with no mode named would sweep the frozen interiors, which is the failure its own text describes | OBSERVED |
| 6 | METSUKE_MEMORY.md:7-11 | METSUKE Run 26 put its LAST RUN and hint blocks in the preamble, above `## CHANGES SINCE LAST RUN`, with hyphen headings. Its write-back contract (METSUKE.md:104) says append to `## LAST RUN` | OBSERVED |
| 7 | All three specs, cap section | The 8/20 size table (20K/370K, 158K/176K, 17K/119K) is kept as a fixed measurement. The proposal roller's docstring already records it being misread as a limit once | OBSERVED |
| 8 | KOYOMI.md:55-84 | Two rulings dated 8/27 with dates now past (INFRA_AGENDA retiring ~9/18; MOF monthly 8/28) are still in the spec. The first is marked CLOSED, the second is not | OBSERVED |
| 9 | KOYOMI.md BASELINE AUDIT table | Lists BLS as the source of truth. The root blocked-sites rule (WQ-847 B) is not cited. KOYOMI handled it correctly in practice: R25 "BLS HTTP 403 (not evaded)", R26 "BLS not tried" | OBSERVED |
| 10 | Run runtimes | Model varies by spawn: KOYOMI R24 and KURA R18 on OpenAI Codex; KOYOMI R25 and METSUKE R26 on Sonnet 5.5; others on Opus. No conflict with the specs, which name no model; noted as a source of run-to-run variation | OBSERVED |

No conflict found between the three specs' write-sets: they do not overlap. KURA.md marks the docket off-limits as KOYOMI's, and METSUKE reads CALENDAR without writing it.

## Q6. Does each output have a consumer?

| Product | Who uses it | Evidence of use in the last 30 days | Label |
|---|---|---|---|
| KOYOMI → CATALYSTS.tsv / CALENDAR.md | `boot.py:76` runs `catalyst_countdown.py`, which reads CATALYSTS; `jgb_auctions.py` filters on the event names; METSUKE reads CALENDAR | 12 January rows plus 3 supplementals accepted 12/10; 2027 holidays applied to `catalyst_countdown.py` 12/10; SAM edited the docket in 8 commits from 12/02 to 12/10; 32 added lines in research, thesis and STATUS diffs since 11/10 mention CALENDAR, CATALYSTS or the countdown | OBSERVED |
| KURA → KB rows and corrections | SAM (applies them); readers who search KB.tsv as needed. **Boot does not read KB.tsv** (no KB.tsv reference in `boot.py` or `lib/`) | Applied: 267 to 270 and corrections to about 13 rows (11/30, 12/10). Use downstream is thin: across SAM's research, thesis, STATUS and NEXUS diffs since 11/10, KB IDs are cited about 12 times, mostly combo rows SAM files itself (262, 265). KB-268: 0 citations outside KURA and KB files; 267: MEMORY_ARCHIVE only; 269: MEMORY and today's READ.md. Outside SAM, the 30-day citations are combo rows 261 to 266 | OBSERVED counts; "thin" is INFERRED |
| METSUKE → drift report on TRADE/STRATEGY | SAM (applies it). Both documents are banner-frozen as history since 8/7 (SAM CLAUDE.md:214). Outside SAM, only DAEDALUS's profile, one auto-memory file and old archives name TRADE.md | Run 26 (11/30): 0 flags under its categories, 1 LOW wording item, applied the same day. Run 25 (10/20): F1 and F2 applied. Nothing since 11/30, and TRADE and STRATEGY have not changed since 11/30 | OBSERVED |

## Strengths (with evidence)

- **The write-set discipline holds.** KURA Runs 18, 19 and 20 each record SHA-256 hashes of KB, KB_ARCHIVE, FLOW and VX unchanged from the read baseline, and a CALIBRATION section byte-identical before and after (`KURA_MEMORY.md` validation receipts). KOYOMI receipts list only docket paths. OBSERVED.
- **Applied quickly.** KURA Run 19 started 00:11 and was dispositioned 00:2x ET; Run 20 started 10:47 and was dispositioned 10:5x ET. KOYOMI Run 26 was accepted in full the same session. OBSERVED.
- **Report-only rollers prevented loss three times:** the 8/20 file-order error, the 9/11 P1-P6 archive and the 9/11 live PENDING block. Both rollers check conservation before writing (`Counter(original) != Counter(stay+roll)`; a span check). OBSERVED.
- **The watermark and propose-only rules work as designed.** The KURA watermark is set only by SAM and carries a commit range (e.g. "through dd8381918c"). The 9/11 pointer fix ended a "Last harvest" line that had drifted four times. OBSERVED.
- **KOYOMI's baseline audits are thorough and stay within the site rules:** R24 17 events, 0 gaps; R25 5 gaps; R26 12 gaps, every source fetched raw, 404s and the BLS 403 recorded rather than evaded. OBSERVED.
- **Real defects found that nothing else caught:** the `jgb_auctions.py` single-auction bug, the 7-field KB rows that passed the checker, the C-INT and C-SPR A1 corrections. OBSERVED.
- **The sub-agents audit themselves well:** they predicted the roller defects and confirmed them with a test (9/11), and recorded their own anchor errors in their receipts. OBSERVED.

## Not read / not tested

- Not read whole: KURA_MEMORY § STANDING MONITORS (59K) and § CALIBRATION (14K); METSUKE § NEXT RUN HINTS (126K), § CHANGES SINCE (49K) and Runs 14 to 25; KOYOMI Runs 1 to 19; KURA.md Runs 15 to 19 (read by structure and by sampling). The three *_ARCHIVE files were read by heading list only, not the newest three runs whole.
- Not checked: CALENDAR against CATALYSTS row by row; every Run-20 applied item inside KB.tsv (relied on the commit message and KURA.md:508); whether KB-051's `87.30` occurrences are history or the dead figure.
- Not run: `catalyst_countdown.py` (outside my allowed tools), SAM's tests, `--all`.
- SAM's boot, session and closeout beyond the lines that call the sub-agents (the other reader's slice).

## Recommendations (one line each)

1. Restore `## 📏 STATE-FILE CAP AND ROLL-OFF` above KURA.md:597 so the roll rule stops riding inside the newest proposal block.
2. Add a last-run age line per sub-agent to boot or `closeout_check.py`, and add KURA to SAM's closeout list; today only Will's asks start runs.
3. At apply time, mark the PENDING heading CLOSED (KURA R19 and R20 and METSUKE R26 are applied but still read as open).
4. Fix `kura_proposal_roll.py` so a row counts as landed by ID plus Date and a ruled decline releases its block (Runs 15 and 17), then run the tests-first session MEMORY.md:59 has deferred since 10/29 and apply the rolls (~113K).
5. Re-decide METSUKE: at ~392 KB per spawn to watch two frozen documents, either retire it or make compressed-history the stated default with roller-visible headings and a rollable hints section.
6. Correct KURA.md:22 ("16 runs since") and :182 ("10 as of 2026-08-04").
