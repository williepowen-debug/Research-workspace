# Production Review #11 — reader D1 (VIOLET, BRENT, SAM, BOND, ZHAO)

**Reader:** D1, read-only. **Cutoff:** `46bee4f26c` (2026-12-02 15:59:32 -0500). **Period start:** `208bd704ea` (2026-11-17 22:41:18 -0500). Every file read with `git show 46bee4f26c:<path>`; no repository script run; no test run. Byte figures are `git ls-tree -l` / `wc -c` at the cutoff. Percent of read cap = bytes / 32,550.

Period commit counts (`git log --oneline 208bd704ea..46bee4f26c -- AGENTS/<NAME>/ | wc -l`): VIOLET 74 · BRENT 177 · SAM 110 · BOND 74 · ZHAO 70. Counts include other desks' packets landing in the desk's inbox (WALTER cards, PROME letters).

---

## VIOLET (Market, map L4 / M, last scored 2026-11-18)

### (a) Commits in period: 74

| Date | Event | Evidence |
|---|---|---|
| 11-18 | D:L1182 write-back; WQ-678 charter trims; stale-KB sweep; WQ-715 column; inbox drained | `fafe8c670c` |
| 11-21 | READS declaration filed (15 rows); PRED-08 and PRED-09 CONFIRMED; VIO-PRED-11 registered | `6fc8a7c3a6`; `PROME/registry/READS.tsv` VIOLET rows |
| 11-25 | Housekeeping on Will's word: MEMORY.md 25,741 B to 22,449 B (rotation to `archive/MEMORY_DATA_CAVEATS_COLD.md`), 9 overdue KB rows reviewed, 2 files retired | `8d87afd111` |
| 11-27 / 11-29 | Prediction 2' armed on Cboe History, then FAILED on close 1 (graded on History) | `51205c34a3`, `991105cb56` |
| 11-29, 12-01 | Typed-ahead clock stamps found and corrected in the same session, twice | `2d9cef6150`, `f19c81a1ce` |
| 12-01 | Refused sources (Cboe delayed-quote endpoint, investing.com) disabled in scripts per PROME 11/29 and 11/30 | `be65df4e6e`; STATUS.md:97 |
| 12-02 | WQ-719 exemption check renamed off `test_` (PROME packet); LOW_VOL confirmed on History; thesis v4.1.13; closeout before the close with the close read reported SKIPPED | `c08b4361c8`, `f314a25e2d`, `0af5356615` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | KB.tsv opens on its column header with no two-clock vintage line; git-time fallback | STILL-TRUE | `git show 46bee4f26c:AGENTS/VIOLET/workbook/KB.tsv` line 1 is `ID\tDate\tGroup...`; `workbook/README.md` has no vintage/two-clock/Last real line (grep empty). `workbook/LEDGER_GLOB` is declared (3 globs). |
| 2 | MEMORY.md 25,741 B, 79%, rotation_due=1 | RESOLVED | 22,584 B at cutoff = 69.4%; rotated 11/25 `8d87afd111`. |
| 3 | Thesis v4.1.9 | OVERTAKEN | v4.1.13 (STATUS.md:7). |
| 4 | Inbox holds WQ-678, 47 stale KB rows, WQ-715 packet | RESOLVED | Inbox at cutoff has no file outside `processed/` (`git ls-tree -r` filtered). WQ-678/WQ-715/stale-KB done 11/18 `fafe8c670c`. |
| 5 | CANARY_MAP carries 1 dark ledger | RESOLVED (desk claim) | STATUS.md "Done this session" says the dark ledger cleared on 12/02 (cheap-tail row on History). Not checked at `canary_staleness.py` output (no script run). |
| 6 | Profile body September 4, file anatomy wrong | STILL-TRUE | profile `VIOLET.md:20` (see (e)). |
| 7 | Next: MEMORY under 70% | RESOLVED | 69.4% (margin 202 B under the 70% line; it grew 135 B since the rotation). |
| 8 | Next: KB.tsv two-clock header or owner statement | STILL-TRUE, reachable in own tree | as #1. |
| 9 | Next: independently read clean closeout | PARTIAL | 12/02 closeout `0af5356615` read (message + stat): close read reported SKIPPED, guard rc 0 claimed, not re-run. Two stamp-correction commits in the period (#a). |
| 10 | Conf gate: DAEDALUS whole profile refresh | STILL-TRUE, DAEDALUS-owned | profile Δ 11-18 line 1 says "Body NOT refreshed". |

New facts not in the row: open tool defect, `implied_corr.py` and `vix_options.py` stamp wall-clock dates on weekend boots and `implied_corr.py` stamps SETTLE by the clock (STATUS.md:96); MOVE is single-source yfinance UNCORROBORATED until Will's 12/07 replacement-source list (STATUS.md:97).

### (c) Proposed replacement cells

- **Gaps:** `KB.tsv opens on its column header with no two-clock vintage line, so ledger_staleness reads it on the git-time fallback. implied_corr.py and vix_options.py stamp wall-clock dates on weekend boots and implied_corr.py stamps SETTLE by the clock (STATUS queue item 4). MOVE is single-source (yfinance) until Will's December 7 replacement-source list. The profile body is September 4 and its file anatomy, predictions-registry and convergence-matrix descriptions are wrong.`
- **Next_upgrade:** `L5 requires the KB.tsv two-clock header or an owner statement that the git-time fallback is its declared vintage, the session-date guard on implied_corr.py and vix_options.py observed on a weekend case, and an independently read clean closeout with no same-session stamp correction. Conf M to H requires DAEDALUS's whole profile refresh.`

### (d) Grade verdict: RETAIN L4 / M

| Leg | Verdict | Basis |
|---|---|---|
| L0 skeleton | PASS | `AGENTS/VIOLET/CLAUDE.md` 22,142 B |
| L1 live + current judgment | PASS | STATUS.md BOTTOM LINE, dated 12/02 (STATUS.md:3, :9 onward) |
| L2 logging | PASS | KB.tsv 844,259 B accruing (last KB-VIO-418, STATUS.md:7); schema validity not script-checked |
| L3 convergence matrix | PASS | 10-vector / 50 matrix, dated basis per cell (STATUS.md:61 onward) |
| L3 exit rules | PASS | GATE STATUS table with named lines and owners (STATUS.md ~40-58) |
| L3 predictions resolving | PASS | `workbook/PREDICTIONS.tsv`: VIO-PRED-07 to -10 CONFIRMED with grade files, -11 OPEN to 12/16 |
| L3 dated falsification surface | PASS | "What would change my mind" with dated levels, BOTTOM LINE |
| L4 trade leg (reading A) | PASS | TERRY STATUS.md:5 HYG card carries a "VIX leg NOT MET" leg graded on the HY line; VIOLET packets to TERRY `34c0e3eb66`, `a278790fd8` |
| L4 signals flowing | PASS | NEXUS_BRIEF maintained (`1eed0488a0` etc.); packets to TERRY, HENRY, RED, LIQUID |
| L5 clean closeouts, current | NOT MET | KB two-clock leg open; stamp corrections 11/29 and 12/01 in-session; closeout clean-read is message-level only |
| L5 mechanical-QC | N/A | WQ-181 ② |

Conf M retained: its gate (profile refresh) has not fired.

### (e) Profile

Date-age: body 2026-09-04, 89 days; content trigger FIRED (PR10 Δ line and PR8 banner already say so). Whole refresh owed; a bounded delta cannot carry it, because the three wrong statements below are structural.

1. `VIOLET.md:20` "File anatomy ... `STATUS.md` **32,546** ... `NEXUS_BRIEF.md` 30,826 ... `CANARY_MAP.md` 31,301 ... `TRADE.md` 37,386 · `MAINTENANCE.md` 49,179". True now: STATUS 10,129 · NEXUS_BRIEF 2,654 · CANARY_MAP 17,393 · TRADE 34,347 · MAINTENANCE 41,043 (`git ls-tree -l` at cutoff).
2. `VIOLET.md:32` "Predictions registry | **SPLIT, no `PREDICTIONS.tsv`**". True now: `workbook/PREDICTIONS.tsv` exists with 11 rows including VIO-PRED-07 to -11 with probabilities and grade files.
3. `VIOLET.md:29` "Convergence | 11-vector / 55-pt matrix". True now: 10 vectors × 5 = 50 (STATUS.md:61).

### (f) Cross-agent observations

- PROME/Will: VIOLET's MOVE vector (scored 5, the matrix's joint highest) rests on a single UNCORROBORATED source until Will's 12/07 list (STATUS.md:97, the dashboard MOVE row). The caveat sits in STATUS; any Will-facing brief citing VIOLET's matrix should carry it.
- DAEDALUS: VIOLET's READS declaration (`PROME/registry/READS.tsv` VIOLET rows) still records MEMORY.md at 25,741 B "79.1%"; that is the declaration vintage, true then, not now. No action unless the re-attest pass needs current bytes.

---
## BRENT (Market, map L5 / M, last scored 2026-11-18)

### (a) Commits in period: 177 (structural commits and closeouts read; routine cards and packets not read)

| Date | Event | Evidence |
|---|---|---|
| 11-20 | STATUS rotation; diesel commission table; inbox drained (16) | `d135ad7354` |
| 11-26 / 11-27 | BRT-32 graded (Jazan, BG-02 NOT MET); BRT-33 FAILED (NO), 12 valid sessions; WQ-754 B and WQ-755 A encoded | `a070f53725`, `e385c3cb91` |
| 11-29 | D:L913 OPEC+ January graded OUTCOME (3), ministerial read at primary | `a1bb550433`, `9e2f7f7a62` |
| 11-30 | Key-file sweep; orientation fixes after a cold-boot test (NOW box, one next-steps list) | `0356b8d092`, `ec8b45fac6` |
| 12-01 | Three independent read-only reviewers audit the key files on Will's request: 10 "wrong/broken" and 32 "stale/misleading" items (A 4+13, B 2+10, C 4+9, counted by section with awk); fix pass same day | `research/2026-12-01_key-file-audit/audit_{A,B,C}.md`; `863bad2313` |
| 12-01 | PROME read the fix pass and found it incomplete (JMMC row wrongly closed, COT header describing vintage #15 under the #16 date); repaired | `fa3b83f16e` |
| 12-01 | WQ-795 A and WQ-796 A encoded (R-CURVE-VETO base per event, daily-close basis) | `0e38a805df`, `2365eae7f0` |
| 12-02 | WPSR week 11/27 graded; BRT-31 closed NO-VERDICT; WQ-781 encoded; STATUS rotation (crc32 5f32cd19) | `144c6d5aee`; STATUS.md:20 |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | STATUS.md 26,433 B, 81%, rotation_due=1 | STALE FORM, still over 75% | 32,279 B at cutoff = 99.2%. Over the 35 STATUS commits in the period the largest was 32,386 B (99.5%); none exceeded 32,550 (loop over `git log -- AGENTS/BRENT/STATUS.md`). Rotation runs (`d135ad7354`, 12/02 block) but holds the file at the cap edge, never under 70%. |
| 2 | NEXUS_BRIEF 78% | STALE FORM | 27,816 B = 85.5%. |
| 3 | boot.py has no version-consistency stage | STILL-TRUE | a case-insensitive grep of boot.py at cutoff for "version" or "consisten" returns nothing. |
| 4 | Every November session SCOPED-PARTIAL | STILL-TRUE | both 12/02 blocks are SCOPED-PARTIAL (STATUS.md:16, :18). |
| 5 | CME IP block since October 28; unmeasured Gulf throughput retained | STILL-TRUE | STATUS.md:22, :24 |
| 6 | LESSONS_INDEX.tsv reads STALE at 39 days | OVERTAKEN | last committed 12/01 `863bad2313` (L25 text changed after audit C finding 1). Its header says last_verified is text reconciliation, not data freshness. New defect: L25's text changed on 12/01 but its last_verified cell still reads 2026-10-09 (awk on the file at cutoff). |
| 7 | Profile body September 7 with the 38,591 B charter | STILL-TRUE | charter 23,335 B at cutoff; profile `BRENT.md:10`. |
| 8 | Next: version-consistency check in boot.py, seen on a capable and a clean case | STILL-TRUE, reachable in own tree | as #3 |
| 9 | Next: STATUS and NEXUS_BRIEF under 70% at an independently read clean closeout | NOT MET | 99.2% and 85.5% |
| 10 | Next: LESSONS_INDEX refreshed or frozen | RESOLVED in form | as #6; the L25 last_verified cell is the residue |

No BRENT boot-read declaration exists in `PROME/registry/READS.tsv` (grep count 0 at cutoff) and BRENT has no `registry/READS_DECLARATION.tsv` (registry holds only `corrections_receipts.tsv`).

### (c) Proposed replacement cells

- **Gaps:** `STATUS.md is 32,279 B, 99.2% of the read-cap budget, and NEXUS_BRIEF.md (read whole by NEXUS) 85.5%; rotation keeps STATUS just under the cap but never below 70%. scripts/boot.py has no version-consistency stage. The December 1 independent three-reader audit found key surfaces showing stale values as current (TRACKER alert lines, thesis position pointer), and the same-day fix pass needed a second repair after PROME's read. Every session is SCOPED-PARTIAL; CME IP block since October 28 and unmeasured Gulf throughput are retained explicitly. BRENT has no boot-read declaration in PROME/registry/READS.tsv. The profile body is September 7.`
- **Next_upgrade:** `Conf M to H after a version-consistency check is wired into boot.py and observed on a capable and a clean case, STATUS and NEXUS_BRIEF are under 70% of budget, and a closeout after the December 1 audit fixes is re-read clean by an independent reader.`

### (d) Grade verdict: RETAIN L5 / M (the L5 leg is the weakest it has been; DAEDALUS adjudicates)

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | CLAUDE.md 23,335 B |
| L1 | PASS | STATUS NOW box with stance WAIT v5.13 (STATUS.md:7) |
| L2 | PASS | board_log.tsv 535,014 B; CATALYSTS/REGISTRY written in period (`863bad2313`) |
| L3 convergence matrix | NOT-ADJUDICATED | not located in the sections read (STATUS head, NOW box); confirm-read owed |
| L3 exit rules | PASS | BG-02, WQ-192, R-CURVE-VETO stated in the NOW box (STATUS.md:7 onward); WQ-795/796 encoded |
| L3 predictions resolving | PASS | BRT-33 FAILED 11/27 (`e385c3cb91`), BRT-31 NO-VERDICT 12/02 (`144c6d5aee`), BRT-32 graded (`a070f53725`) |
| L3 dated falsification surface | PASS (desk claim, not opened) | THESIS current assessment re-dated 12/02 (`9b7d21c491`); not read |
| L4 trade leg | PASS | frozen with explicit re-arm: BG-02 met + WQ-192 lifted in Will's words + Will's [Approve] (STATUS.md:8) |
| L4 signals flowing | PASS | NEXUS_BRIEF maintained (re-pins 12/01); packets to PROME, TERRY, FALCON (`555fb40613`, `8d8e935e4f`) |
| L5 clean closeouts, current | PARTIAL | closeouts on Will's word with SCOPED-PARTIAL declared; but the 12/01 audit shows closeouts had certified stale surfaces (audit_A ❌1: TRACKER lines carry week-11/13 values under a 12/01 stamp) and the fix pass itself needed repair (`fa3b83f16e`) |
| L5 mechanical-QC | N/A | WQ-181 ② |

### (e) Profile

Date-age: body 2026-09-07, 86 days; its own clock (`BRENT.md:11`, 45 d to 2026-10-22, THESIS major version, TRADE split) FIRED (THESIS now v5.13; TRADE 156 lines). Whole refresh owed.

1. `BRENT.md:24` "`TRADE.md` (897 ln) ... POSITIONS (USO 35 sh · USO Oct-16 135C ×2 ...)". True now: TRADE.md is 156 lines, 22,599 B; its POSITIONS table is FROZEN history and "BRENT carries no legs" (STATUS.md, NOW box Positions row).
2. `BRENT.md:26` "`RULINGS.md` ... **dead sink** (no closeout step writes it) | 28,637 B". True now: 78,278 B, written in 4 period commits (`git log 208bd704ea..46bee4f26c -- AGENTS/BRENT/RULINGS.md`).
3. `BRENT.md:29` "`LESSONS.md` ... 48,705 B = 90% of cap, boot-read whole". True now: LESSONS.md 15,694 B (48%).

### (f) Cross-agent observations

- PROME/DAEDALUS: BRENT (and SAM, ZHAO below) have no rows in `PROME/registry/READS.tsv` at cutoff (READ-row counts by desk: BOND 13, VIOLET 12, BRENT 0, SAM 0, ZHAO 0). If READS declaration is a fleet expectation, these desks are undeclared; if it is opt-in, no action.
- NEXUS: BRENT's NEXUS_BRIEF.md is 85.5% of the read cap and NEXUS reads it whole; it has grown about 7 points since the November 18 map.

---
## SAM (Market, map L4 / H, last scored 2026-11-18)

### (a) Commits in period: 110 (SAM-authored and PROME/DAEDALUS commits read by message; WALTER cards not read)

| Date | Event | Evidence |
|---|---|---|
| 11-18 | First session since 11/12: domain update through 11/17; PROME's 11/16 SoftBank reader finding F1 accepted ("SoftBank 25% crossing corrected to Arm $146-150"); BIS_GLI refreshed to 2026-Q2 | `4b62fcb116` message lines 9-10 |
| 11-25 | WQ-712 A (closeout check F re-keyed), WQ-735 A honest client name in 11 scripts; SoftBank LTV re-roll at live Arm | `38870c3271`, `1fc70ac864`, `547a7c6691` |
| 11-29 | Catch-up through 11/27, inbox 31 drained; CALENDAR one row per event matching CATALYSTS (closeout_check C/C2 fail fixed); Ueda Nagoya pre-read committed before the speech, then graded | `c587e29aea`, `2310e8cfa5`, `94571f45d6`, `34ecbfdd34` |
| 11-30 | Ueda press conference graded; sub-agents METSUKE, KOYOMI, KURA run for the first time since 10/20 on Will's ask; clock-stamp corrections | `ef33056bf3`, `30721a230f` |
| 12-01 | USD/JPY completed close above 160 graded and signalled; STATUS rotation 24,966 to 22,774 B | `e5740dcfa7`, `f67a2d7ca0`, `acaa31f4ef` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | No SAM session since November 12; five packets wait | RESOLVED | sessions 11/18, 11/25, 11/29, 11/30, 12/01 (#a). Inbox at cutoff: 1 ORACLE packet (11/30) and 9 WALTER cards (12/01-12/02), all after or during the last session. |
| 2 | PROME's 11/16 SoftBank finding blocking, ungraded | RESOLVED | accepted 11/18 (`4b62fcb116`); packet in `inbox/processed/`; current figure "25% at Arm $142.9 / $146.3 / $150.2" (STATUS.md:15). |
| 3 | STATUS 91%, MEMORY 89%, rotation_due=2 | RESOLVED | STATUS 22,774 B = 70.0%; MEMORY 23,465 B = 72.1%. Neither at the 75% line. |
| 4 | BIS_GLI.tsv STALE at 59 days | RESOLVED | 2026-Q2 rows; last commit 11/25 `1fc70ac864`. |
| 5 | Only SAM-33 OPEN; no prediction since SAM-42 | STILL-TRUE | STATUS.md:92 "16 CONFIRMED / 16 FAILED / 1 special / 1 qualified / 1 OPEN [SAM-33]". The live BOJ December view (about 80%) is explicitly unscored (STATUS.md, VIEW table BOJ row). |
| 6 | RECONCILIATION.md (June 16) has no two-direction check and routes to KOYOMI and METSUKE, neither on ROSTER | STALE FORM | KOYOMI and METSUKE are SAM's own sub-agent staff, "spawned on command, not network peers" (RECONCILIATION.md:45); they are not ROSTER desks by design and ran on 11/30 (`ef33056bf3`). The file is still June 16 (`40c839d17a`). The two-direction claim was not re-checked by me. |
| 7 | Next: STATUS and MEMORY under 70% | NEAR | STATUS at 70.0% (22,774 / 32,550), MEMORY 72.1%. |
| 8 | Next: SoftBank finding graded | RESOLVED | as #2 |
| 9 | Next: scheduled-catalyst write-back with grep sweep and CALENDAR/CATALYSTS lockstep read clean | NOT-ADJUDICATED | lockstep fix `2310e8cfa5` exists; I did not read CALENDAR against CATALYSTS. |
| 10 | Next: RECONCILIATION routing re-pointed to live owners | RE-CUT | the owners are live sub-agents; the real gap is the sub-agents' 41-day dark spell (10/20 to 11/30, `ef33056bf3` message) with no boot check to catch it. |

### (c) Proposed replacement cells

- **Gaps:** `Only SAM-33 is OPEN (to December 31) and no prediction has been registered since SAM-42; the live BOJ December view (about 80% hike) is carried unscored. MEMORY.md is 72.1% and STATUS.md 70.0% of the read-cap budget. The sub-agent staff (METSUKE, KOYOMI, KURA) went dark from October 20 to November 30 with nothing in boot to detect it. RECONCILIATION.md is dated June 16.`
- **Next_upgrade:** `L5 requires one registered prediction on the live BOJ or USD/JPY question with a dated resolver, STATUS and MEMORY under 70% at a closeout, and a scheduled-catalyst write-back whose CALENDAR to CATALYSTS lockstep an independent reader confirms clean.`

### (d) Grade verdict: RETAIN L4 / H

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | CLAUDE.md 20,129 B |
| L1 | PASS | STATUS.md § VIEW (current), dated 12/01 (STATUS.md:3, :9) |
| L2 | PASS | board_log.tsv 155,586 B; KB rows KB-SAM-262 to -268 added in period (`547a7c6691`, `ef33056bf3`) |
| L3 convergence matrix | NOT-ADJUDICATED | not located in the STATUS head read; confirm-read owed |
| L3 exit rules | PASS | threshold table with live grades, e.g. USD/JPY 160 / <155 / <147 (STATUS.md:60), JGB 10Y/30Y (STATUS.md:62) |
| L3 predictions resolving | PASS, thin | 35 validated rows in `thesis/PREDICTIONS.tsv`; SAM-33 audited through November (STATUS.md:94); no new registration |
| L3 dated falsification surface | PASS | "What would change the view" row with dated legs (STATUS.md, VIEW table) |
| L4 trade leg | PASS | TRADE.md is HISTORICAL with an explicit re-entry condition: separately argued thesis, review and Will approval (STATUS.md:88) |
| L4 signals flowing | PASS | USD/JPY 160 signal to WALTER, TERRY, HENRY, PROME (`e5740dcfa7`); BOJ view to TERRY (`3d92cd0d3a`); NEXUS_BRIEF folds (`2619b98b9d`). TERRY filed all four SAM packets of 11/30 and 12/01 to `AGENTS/TERRY/inbox/processed/` (receipt at filing level); TERRY STATUS cites no SAM, JPY or BOJ line. |
| L5 | NOT MET | no prediction pipeline beyond SAM-33; same-session clock-stamp corrections 11/30 (`30721a230f`) |
| L5 mechanical-QC | N/A | WQ-181 ② |

### (e) Profile

Date-age: body 2026-09-17, 76 days; 45-day clock FIRED (`SAM.md:14`). Content trigger (a), thesis line 1 no longer v1.7: NOT fired (`# SAM THESIS — v1.7` at cutoff). Whole refresh owed on date alone.

1. `SAM.md:24` "currently answering **no live frame, book FLAT, no successor declared**". True now: the view names a live risk state, "the intervention leg is LIVE" at USD/JPY 160 after the 12/01 completed close above it (STATUS.md:9); book still flat.
2. `SAM.md:52` "All three live; latest runs KOYOMI 21, METSUKE 20, KURA 16 (all 2026-09-11". True now: the three were dark from 10/20 and last ran 11/30 as METSUKE Run 26, KOYOMI Run 25, KURA Run 19 (`ef33056bf3`).
3. `SAM.md:26` "the fleet's densest prediction-resolution machinery (34 scored rows ...)". True now: 35 validated rows, but the pipeline is idle: one OPEN row and none registered since SAM-42 (STATUS.md:92).

### (f) Cross-agent observations

- DAEDALUS: the November 18 Gaps cell misread KOYOMI/METSUKE as off-roster desks; they are SAM-internal sub-agents (RECONCILIATION.md:45). Do not carry that leg.
- TERRY: SAM's 12/01 USD/JPY completed close above 160 ("intervention leg LIVE as a risk state", STATUS.md:9) was filed to `AGENTS/TERRY/inbox/processed/2026-12-01_from-SAM_usdjpy-160-close-graded.md`, but TERRY's STATUS at cutoff carries no SAM, JPY, yen or BOJ line (grep), so whether a NO TRADE was decided is not visible at TERRY's current-state surface. Under WQ-803 A a NO TRADE that names the SAM read would be the evidence.

---
## BOND (Market, map L4 / H, last scored 2026-11-18)

### (a) Commits in period: 74 (BOND, PROME and DAEDALUS commits read by message)

| Date | Event | Evidence |
|---|---|---|
| 11-18 | 20Y auction registered clean; WQ-699 A matched mortgage-spread basis applied; inbox drained | `c878aa75a2` |
| 11-25 | Month-end auction grades (2Y, 5Y I′ fires); BND-34 resolved TRUE (HY 352 first reached 11/19); WQ-750 A scores stand | `230948aacc`; `thesis/PREDICTIONS.tsv` BND-34 row |
| 11-29 | Catch-up; WQ-761 A encoded (VX-13, VX-02); WQ-291 5Y kill window armed; closeout_run v4 | `a9410bc58a`, `7f2e59aee0`, `8fb485afb7` |
| 12-01 | Close-read script moved to Treasury's new CSV endpoints (old URLs 404); official 12/1 curve read; STATUS rotation | `ba73f21967`, `62e3366494` |
| 12-02 | Closeout with BOND -> TERRY "no card stands"; WQ-814 A encoded on VX-BND-07 (replaced, not annotated); while encoding it BOND found the band trough had been written on 7/1 off a 263 level (2026 low 260), routed it to Will, and encoded WQ-818 A (band 335-360) the same afternoon with a stop check over every 2026 session (only 11/23 differs, qualifies under neither) | `10d618a71a`, `d90a94f313`, `2e58a9686e` |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | THESIS v1.2.13, FLAT since October 30, composite 17/35 | STALE FORM | v1.2.13 and FLAT still true (STATUS.md:27); composite now **18/35** (STATUS.md:101, unchanged since 11/25). |
| 2 | KB, VX, FLOW and PREDICTIONS open on their column header with no two-clock line | STILL-TRUE | line 1 of `workbook/KB.tsv`, `workbook/VX.tsv`, `workbook/FLOW.tsv`, `thesis/PREDICTIONS.tsv` at cutoff is the column header. |
| 3 | workbook/LEDGER_GLOB absent | STILL-TRUE | `git show 46bee4f26c:AGENTS/BOND/workbook/LEDGER_GLOB` fails: path does not exist. |
| 4 | Read cap rc 0, rotation_due=0 (MEMORY 74%) | STALE FORM, at the line | STATUS 24,403 B = 74.97%, MEMORY 24,348 B = 74.80%; both within 150 B of the 75% rotation line. Not script-checked. |
| 5 | STATUS carries the withdrawn 201bp basis; WQ-699 RULED A waits | RESOLVED | WQ-699 A applied 11/18 (`c878aa75a2`); "201bp" count 0 in STATUS and NEXUS_BRIEF; STATUS.md:47 matched basis 230bp. Inbox at cutoff has no unprocessed file. |
| 6 | BND-34 to BND-37 OPEN | OVERTAKEN | BND-34 resolved TRUE 2026-11-25; BND-35, -36, -37 OPEN. |
| 7 | Profile body September 17; monitors 18, not 12 | STILL-TRUE | 18 `.py` in `monitors/` at cutoff; profile `BOND.md:45`, `:55` say 12. |
| 8 | Next: LEDGER_GLOB declared, two-clock headers on core ledgers | STILL-TRUE, reachable in own tree | as #2, #3 |
| 9 | Next: STATUS and NEXUS_BRIEF carry the matched basis after WQ-699 | RESOLVED | as #5 |
| 10 | Next: independently read clean closeout | NOT-ADJUDICATED | the 12/02 closeouts were read at message level only: runner rc 0 with `--superseded` and FREEZE MATCH claimed (`d90a94f313`, `105a73c1ec`, `2e58a9686e`), not re-run. The VX-BND-07 band defect was BOND's own find (dated 7/1), routed to Will and encoded with a stop check: evidence for, not against, closeout discipline. |

New residue: `TRADE.md:8` still reads "**Registered predictions:** OPEN 4 ... BND-34 to BND-37", although BND-34 resolved TRUE on 11/25, while TRADE.md's line 3 stamp says 2026-12-02 (a fresh header over a stale line).

### (c) Proposed replacement cells

- **Gaps:** `THESIS v1.2.13, FLAT since October 30, composite 18/35. KB, VX, FLOW and PREDICTIONS open on their column header with no two-clock line and workbook/LEDGER_GLOB is absent, so ledger_staleness uses the default glob. STATUS.md (74.97%) and MEMORY.md (74.80%) sit at the 75% rotation line. TRADE.md line 8 still counts BND-34 as OPEN; it resolved TRUE on November 25 (BND-35 to BND-37 OPEN). The profile body is September 17.`
- **Next_upgrade:** `L5 requires workbook/LEDGER_GLOB declared, two-clock headers on the declared core ledgers, TRADE.md's prediction line matching the ledger, and an independently read clean closeout.`

### (d) Grade verdict: RETAIN L4 / H

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | CLAUDE.md 34,905 B |
| L1 | PASS | STATUS.md § Current judgment, 12/02 (STATUS.md:3 onward) |
| L2 | PASS | KB-BND-611 to -629 written in period (STATUS cites); board_log.tsv 34,454 B |
| L3 convergence matrix | PASS | composite 18/35, 7 rows with VX roll-ups (STATUS.md:101) |
| L3 exit rules | PASS | thesis falsifier 10Y<4.15 AND 30Y<5.00 for 3 sessions (STATUS.md:105); WQ-291 5Y kill window with MET line $54.531B |
| L3 predictions resolving | PASS | BND-34 resolved TRUE 11/25 with a dated FRED basis; three OPEN to year-end |
| L3 dated falsification surface | PASS | STATUS.md:105 |
| L4 trade leg (reading A) | PASS | FLAT with "any new expression is a new TERRY card on Will's word" (STATUS.md:27); BOND -> TERRY "no card stands" filed at `AGENTS/TERRY/inbox/processed/2026-12-02_from-BOND_acm-credit-follow-up-no-card-stands.md` |
| L4 signals flowing | PASS | packets to PROME, TERRY, RED (`9039d5130d`); NEXUS_BRIEF 5,716 B |
| L5 | NOT MET | ledger vintage legs open; TRADE.md:8 stale prediction count under a 12/02 stamp |
| L5 mechanical-QC | N/A | WQ-181 ② |

### (e) Profile

Date-age: body 2026-09-17, 76 days. Content triggers (`BOND.md:14`): (1) thesis version leaves 1.2.7 — FIRED (v1.2.13); (2) TRADE.md line 3 leaves 2026-09-09 — FIRED (12/02). Whole refresh owed.

1. `BOND.md:45` "`monitors/` — **6 `.md` + 12 `.py`** ..." and `:55` "(12 scripts — grade this as a dimension in its own right)". True now: 18 `.py` in `monitors/` (`git ls-tree` count).
2. `BOND.md:13` "`CLAUDE.md` (250 ln / 36,493 B, whole) · `STATUS.md` (146 ln / 23,401 B, whole)". True now: CLAUDE.md 34,905 B; STATUS.md 24,403 B at the 75% rotation line.
3. `BOND.md:42` "`workbook/VX.tsv` (**20 vectors**) ... `-15/-17/-18/-19/-20` are explicitly ..." — not re-checked row by row; VX-BND-07's band and upgrade rule were changed twice on 12/02 (WQ-814 A, WQ-818 A), so any band text in the profile is stale. Confirm-read owed.

### (f) Cross-agent observations

- None requiring action. BOND's 12/02 band-trough find (VX-BND-07 band written 7/1 off a 263 level) was routed to Will through PROME as WQ-818 and closed the same day (`424c24a3f5`, `2e58a9686e`); five dated BOND analysis records were bannered FROZEN 2026-12-02 by BOND's own consumer scan.

---
## ZHAO (Market, map L4 / H, last scored 2026-11-18)

### (a) Commits in period: 70 (15 are ZHAO or PROME commits; the rest are WALTER cards, not read)

| Date | Event | Evidence |
|---|---|---|
| 11-18 | ZHA-22 graded YES on September TIC; stale KB pass; MOFCOM/SAMR sources replaced after HTTP 403; VX.tsv CRLF endings flipped by that commit and restored in the next | `840e69003e`, `99c3f66e5e` |
| 11-25 | Section 301 China read; inbox 32 drained | `9c862f7a44` |
| 11-29 | Catch-up, inbox 16 drained; ZHA-23 reading plan committed before the NBS PMI print, then graded YES (PMI 49.4) | `509314c560`, `633e09e257`, `af6b59e2f1` |
| 11-30 | MOFCOM 62/63 read at primary; s.301 watch NOT FIRED | `c5732889a5` |
| 12-02 | Catch-up on Will's word; ChinaBond primary credit spreads (new VX-ZHAO-6.16, provisional bands); CFETS fix read at the chinamoney primary; ZHA-27 (Vanke declared default by 12/31, 12%) registered with a branch pre-registration; October TIC Vector 1 letter written; STATUS rotation #16 | `9948b44760`, `348606387c`; STATUS.md:3-4 |

### (b) Current Gaps / Next_upgrade claims

| # | Claim | Verdict | Evidence |
|---|---|---|---|
| 1 | Matrix 29/60 (V5 4 to 5 on November 6) | STILL-TRUE | STATUS.md:6 "29/60 (+1 on 11/06, V5)"; `348606387c` "Score 29/60 unchanged". |
| 2 | September TIC resolves ZHA-22 and carries the Vector 1 rescore question | OVERTAKEN | ZHA-22 RESOLVED YES 11/18 (`workbook/PREDICTIONS.tsv`); Vector 1 question now keyed to the October TIC (about 12/17, CATALYSTS per `348606387c`) with a written letter. STATUS.md:19 "Vector 1 waits October TIC". |
| 3 | GACC October tables not read (carrier nominal only) | STILL-TRUE | STATUS.md:66 "nominal, carriers not GACC tables". |
| 4 | August China and Belgium residuals unexplained | STILL-TRUE | STATUS.md:159 item 9-bis "explain the Aug −$12.25B China / +$19.85B Belgium holdings residuals". |
| 5 | No chinamoney.com.cn fixing series | PARTIAL | a single CFETS fix read at the chinamoney primary on 12/02 (STATUS.md:49); the series is still owed (STATUS.md:158). |
| 6 | PBOC anchor change caught four days late; boot.py checks the PBOC notice | STILL-TRUE (history) | STATUS.md:68 still carries "desk 4 days late". History, not a current gap: drop from the cell. |
| 7 | TRADE frozen with a re-arm rule | STILL-TRUE | TRADE.md:1 re-arm rule (TERRY card citing a ZHAO vector, or ZHAO proposes one). |
| 8 | Read cap rc 0, perimeter undeclared | STALE FORM | STATUS.md is 26,334 B = 80.9% after rotation #16 on 12/02 (over the 75% rotation line, under the cap); ZHAO has no rows in `PROME/registry/READS.tsv` (grep count 0). Not script-checked. |
| 9 | Profile body October 14 | STILL-TRUE; date trigger FIRED | profile `ZHAO.md:11` checkpoint 2026-11-28 passed. |
| 10 | Next: GACC tables or declared substitute; August residuals explained or closed as unknown | STILL-TRUE, reachable in own tree | as #3, #4. Both have sat in the cell since at least 11/18. |
| 11 | Next: clean closeout after the September TIC session | RE-CUT | the September TIC session is past (11/18); re-key to the October TIC session (about 12/17). |

### (c) Proposed replacement cells

- **Gaps:** `Matrix 29/60. Source debt open: GACC October tables (carrier nominal figures only), the August China and Belgium holdings residuals unexplained, and no CFETS fixing series (one primary read on December 2). STATUS.md is 80.9% of the read-cap budget after rotation 16, and ZHAO has no boot-read declaration in PROME/registry/READS.tsv. TRADE frozen with a stated re-arm rule. ZHA-25 to ZHA-27 OPEN to January 4. Profile body October 14, past its November 28 checkpoint.`
- **Next_upgrade:** `L5 requires the GACC tables read or a declared substitute, the August residuals explained or closed as unknown, STATUS under 70% of budget, and an independently read clean closeout after the October TIC session (about December 17).`

### (d) Grade verdict: RETAIN L4 / H

| Leg | Verdict | Basis |
|---|---|---|
| L0 | PASS | CLAUDE.md 32,796 B |
| L1 | PASS | STATUS.md:3 dated 12/02 judgment ("China's onshore credit is widening FAST") and Overall Status (STATUS.md:6) |
| L2 | PASS | KB-ZHAO-316 to -332 written in period (`c5732889a5`, `348606387c`) |
| L3 convergence matrix | PASS | 12-vector /60 matrix, vector table with As-Of cells (STATUS.md:85 is vector 6) |
| L3 exit rules | PASS | thesis kill re-specified 10/29 with flow leg F (STATUS.md:6); Vanke branch letter with V4 2 to 3 consequence (STATUS.md:4) |
| L3 predictions resolving | PASS | ZHA-20 to -23 resolved with branch letters; ZHA-23 plan committed before the print (`633e09e257`); ZHA-27 registered 12/02 |
| L3 dated falsification surface | PASS | Belgium proxy kept FALSIFIED at rho +0.048 n=44 (STATUS.md:37) |
| L4 trade leg | PASS | frozen with explicit re-arm (TRADE.md:1) |
| L4 signals flowing | PASS (desk claim on the 12/02 packet) | "Outbox packet to TERRY via PROME" (`348606387c`); NEXUS_BRIEF 20,163 B. TERRY receipt not checked. |
| L5 | NOT MET | source-debt legs open; STATUS 80.9% |
| L5 mechanical-QC | N/A | WQ-181 ② |

### (e) Profile

Date-age: body 2026-10-14, 49 days; date trigger (`ZHAO.md:11`, checkpoint 2026-11-28) FIRED. Content trigger ("next post-TIC session that changes the matrix") NOT fired: the 11/18 September TIC session left the score at 29. A bounded delta could carry it if DAEDALUS prefers, since the frame (Belgium method, flow leg F, frozen TRADE) is unchanged; the ledger and matrix facts below are wrong.

1. `ZHAO.md:35` "12-vector matrix, **28/60** computed from rows". True now: 29/60 since 11/06 (STATUS.md:6).
2. `ZHAO.md:27` "Ledgers | PREDICTIONS 18 (6 open)". True now: 27 rows in `workbook/PREDICTIONS.tsv` (28 lines with header), 3 OPEN (ZHA-25, -26, -27).
3. `ZHAO.md:30` "Archive | 5 STATUS_COLD splits (0902 · 0917 · 0918 · 0918b · 0925)". True now: rotation #16 on 12/02, cold files through `archive/STATUS_COLD_20261202.md` (STATUS.md:5).

### (f) Cross-agent observations

- TERRY/PROME: ZHAO's Vanke vote on 12/08 has a pre-registered branch C that routes to PROME and TERRY (STATUS.md:4); the 12/02 packet went "to TERRY via PROME" (`348606387c`). PROME should confirm it relayed it.
- BRENT, HAWK: ZHAO still owes V10/V11 Gulf inputs from them (STATUS.md:19, "by 12/07"); a request may be needed if not already sent.

---

## Not read / limits

| Item | Why / effect |
|---|---|
| WALTER cards and PROME broadcast packets in each desk's inbox | Not read; counted in commit totals only |
| BRENT: 177 commits, read by message only for the ~70 BRENT-authored; convergence matrix, THESIS v5.13, TRACKER not opened | BRENT L3 convergence leg NOT-ADJUDICATED; falsification leg rests on commit message |
| SAM: convergence matrix not located; CALENDAR vs CATALYSTS lockstep not read; RECONCILIATION.md two-direction claim not re-checked | SAM L3 convergence leg and Next_upgrade lockstep leg NOT-ADJUDICATED |
| BOND: VX.tsv rows not read; profile `BOND.md:42` statement not checked row by row | confirm-read owed |
| ZHAO: TERRY receipt of the 12/02 packet not checked | L4 signals leg rests on ZHAO's commit message |
| No script run (read_cap_check, ledger_staleness, canary_staleness, maturity_scan) | Every byte percentage is bytes / 32,550 from `git ls-tree -l`; rotation_due values are not script output |
| Closeout-runner receipts | Closeout cleanliness read from commit messages and stats, not by re-running any gate |
| THESIS files for all five desks | Not opened beyond version strings |

END OF REPORT
