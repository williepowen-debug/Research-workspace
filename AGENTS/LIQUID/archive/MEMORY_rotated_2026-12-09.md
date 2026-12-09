# MEMORY rotation 2026-12-09 (LIQUID, Will's window, housekeeping)

Moved verbatim from `AGENTS/LIQUID/MEMORY.md` at 2026-12-09 12:58 ET; crc32 of each block as UTF-8 (the block's lines joined by newline, no trailing newline).

## Session block (crc32 826a405b)

### EARLIER SESSION — 2026-11-30T09:41 ET, closed 2026-11-30T15:39 ET on PROME's closeout ask (PROME prome-62 Monday wake, two parts; desktop, Claude Code / Opus 5.5; session liquid-2026-11-30-51110cc6)

- **Context:** brief `PROME/reports/2026-11-30_overnight/monday/BRIEFS.md` §1; D:L1257 note, D:L1302, D:L1282. No pull, no push (PROME pushes). Inbox 2 + 1 → 1 + 0 (the 12/02 gate069 packet left on purpose); 6 WALTER cards and 3 PROME packets filed in all.
- **Delivered:** SOFR 3.98 / 99th 4.08 [11/27] = PLUMBING; SRF 11/30 $24.75B + $16.92B = $41.67B (80% MBS; 3rd-largest day since 2021; MBS-heavy draws normal in the facility's own series since 10/2025). ICE 11/27 first-published HY 368, CCC 1,409, BB 219 (posted 10:21 to 10:26 ET); decoupling NOT MET. CoreWeave 5Y **1,235 clean / 1,281 dirty 09:59 ET 11/30** (PROVISIONAL; −91 vs 11/24), the loan ($4.3B, SPV DDTL IV-V, commitments 12/3) launched. `crwv_cds_grade.py`: finality repair DEFECT at read 2 → FINAL label dropped (388533a6cd), read 3 ACCEPT WITH RESIDUE, episode closed. Seven TERRY packets. My 11/29 memo had GATE-LIQ-069 L1 backwards ("BB at or below 220"); letter is BB ABOVE 220 while CCC flat; corrected. Memo `PROME/inbox/2026-11-30_from-LIQUID_monday-sofr-srf-freeze-crwv.md`.
- **Open:** 11/30 full DTCC file (~20:15 ET) and 12/01 file for a late 5Y or a cancel of the 09:59 trade; 12/02 reviews + gate069 `--since` repair (9 findings); loan pricing 12/3; SOFR 12/03 = 079's first countable date.

## Session block (crc32 0262de99)

### EARLIER SESSION — 2026-11-29T13:31 ET, closed 2026-11-29T13:39 ET (PROME prome-9b fix-now wave, Will's 13:29 ET "go"; desktop, Claude Code / Opus 5.5)

- **Context:** reader-sweep list of 8 rows (A1, B2, C5). No pull and no push today (PROME pushes after the wave). Freeze test (L1257) and the 069/076 reviews (12/02) left to their own sessions.
- **Delivered:** LIQ-04 coverage reconciled (BSL new-issue CLO AAA July 124, Aug 124, Sep 122, Oct 121 bp, Trepp via CRE Daily, all below 150; Nov/Dec outstanding; not graded). DECOUPLING Test B graded DECOUPLING-TOWARD-VOL by its written rule (97 days late; act-on-none). §3 rows repaired (HY issuance closed UNMEASURED; DAEDALUS and CATO rows dated 12/31; Brazil source HTTP 500). §5 dealer date and ICI line refreshed. Inbox: 4 moved, 2 new WALTER 11/29 corrections logged but left in place (uncommitted by WALTER at my move). → `research/2026-11-29_fix-now/REPORT.md`.
- **Open:** Test C (look-back for PROME to decide); Brazil settlement retry on a weekday; move SIG-W-20261129-001/-002 to processed once WALTER has committed them.

## Session block (crc32 9eaf6ff1)

### EARLIER SESSION — 2026-11-27T20:22 ET, closed 2026-11-27T20:4x ET (PROME prome-80 evening wake, D:L1302 part, launched about 20:25 ET; laptop, Claude Code / Opus 5.5)

- **Context:** two reads waiting on publications from the midday memo: the DTCC 11/27 full file for TERRY's WQ-745, and the H.4.1 as-of 11/25. No pull (PROME's dirty ORCH files at start). `gate069_legs.py` was held byte-stable for PROME's reader.
- **Delivered:** DTCC 11/27 full file (755 rows) has **0 CoreWeave trades**; latest valid 5Y **revised to 1,371 dirty / 1,326 clean at 16:07 ET 11/24**. The two $3M prints at 1,359 are EROR'd in the 11/25 and 11/27 files, and the 16:07 prints are named only by ISIN, which my grader missed (KB-LIQ-168). H.4.1 11/25: reserves Wed $2,928.7B (−$73.1B, TGA and currency), SRF/FIMA nil, primary credit $8.9B, secondary credit $50M from 0, custody Treasuries flat; assessment unchanged. Inbox 10 → 0; COR-02 APPLIED (SoftBank DTCC = yen contract), COR-03/04 NO-OP. PROME's independent read of `--since` = STILL UNRESOLVED, encoded in STATUS §3. TERRY packet; memo `PROME/inbox/2026-11-27_from-LIQUID_crwv-5y-1127-file-h41-1125.md`.
- **Method note:** CoreWeave DTCC rows can carry the bond ISIN US21873SAC26 or RED 239FAVAA8 in both name fields, and cancels for a trade date arrive in LATER days' files; read with `research/2026-11-27_crwv-5y-1127-file/crwv_xfile.py` until the grader is fixed.
- **Open:** `--since` repair (findings 1-3) and the grader fix, each to an independent read; 11/30 DTCC for a fresh 5Y; SoftBank 3.5Y 576 vs 555 recompute unreconciled.

## Session block (crc32 f7133e34)

### EARLIER SESSION — 2026-11-27T12:33 ET, closed 2026-11-27T13:0x ET (PROME prome-80 due-row wake D:L1279, launched about 12:36 ET; laptop, Claude Code / Opus 5.5)

- **Context:** GATE-LIQ-069 review_by 11/27; HY 11/25 cell posted mid-session (12:35 ET); RED's breadth challenge (ML-RED-337); no pull (PROME's dirty ORCH files; origin 0 ahead).
- **Delivered:** 069 on the 11/25 cell (HY 377, 2026 high; BB 228): L1, L4 NOT FIRED, legs fired 3; BROADENS; safety net not met. **Composition: BB widening BROAD** (HYG bonds in HYBB 11/25: +31.4 bp since 10/21, ex-tech/AI +28.9, 89% wider; tech + SoftBank about 25% at 13% weight) → KB-LIQ-167. HYG flows −$0.99B (week of 11/16) then +$0.31B. Decoupling test 11/25 NOT MET. No CoreWeave 5Y in 11/25 or 11/26 files. H.4.1 not out (expected 11/27 16:30, INFERRED). `gate069_legs.py --since` fix IMPLEMENTED/TESTED (KB-LIQ-164). Inbox drained (6). TERRY packet. Memo `PROME/inbox/2026-11-27_from-LIQUID_gate069-1125-breadth-crwv.md`.
- **Method note:** the iShares fund-document API (blackrock.com varnish path, portfolioId) serves Holdings AND a Historical sheet (daily shares outstanding): HYG 239565, SHYG 258100, HYBB 305259. The ishares.com ajax holdings asOfDate path served HTML, not data.
- **Open:** DTCC 11/27 full file (WQ-745); H.4.1 as-of 11/25; independent read of `--since`; 11/27 and 11/30 cells at the 12/02 review.

## Session block (crc32 6a73c8ab)

### EARLIER SESSION — 2026-11-25T15:34 ET, closed 2026-11-25T20:06 ET (Will's boot task 15:34 ET; D:L1290 A and B for PROME prome-77 at Will's 16:11 ET request; Will's 18:46 ET word to run B early; laptop, Claude Code / Opus 5.5, session liquid-bd)

- **Context:** third LIQUID session of 11/25 (earlier: FLASH read, then the SoftBank CDS and 11/24 HY grade at 11:5x ET). Boot intake: 9 WALTER cards and 4 corrections (78915a16aa); WALTER 039/040 in the evening.
- **Delivered:** **Part A** (servicer bonds, b2d692e862): Freedom 10.00% Jan-2032 at 99.69 [11/24], reoffer NOT FOUND; Freedom +95 bp median since 10/21 vs control +26; peers not following; no trade. **Part B** (11e8d4d9c2): all 631 DTCC intraday slices for 11/25; **no valid CoreWeave 5Y on 11/25**; 4Y Dec-2030 1,366–1,379 clean, about +130 bp on the day; last 5Y 1,314 clean [11/24] for TERRY's card. SoftBank 3.5Y 548/555, no 5Y; Oracle 5Y 362–372; Alphabet 5Y cancelled; SpaceX 293/298. **`crwv_cds_grade.py` fixed:** 90 of 114 cancel rows had no name (KB-LIQ-166). STATUS rotated to 69.8% of cap (`archive/status_snapshots/STATUS_rotated_2026-11-25.md`).
- **Own error caught:** an 18:16 ET chat line read 11/25's 4Y over 11/24's 5Y as curve inversion; withdrawn in the Part B packet (on 11/24 the curve sloped up).
- **Open:** (11/25 cumulative DTCC file diffed at close: matches the slices, no figure moves.) H.4.1 of 11/25 unread; 069 review 11/27 (11/25 cell); `gate069_legs.py` and `dtcc_cds_probe.py` repairs.

## Session block (crc32 2b11a1d6)

### EARLIER SESSION — 2026-11-24T23:20 ET, closed 23:3x ET on PROME's closeout ask in the brief (PROME prome-77, D:L1252, Will's word 23:19 ET "wake LIQUID and HENRY now", laptop, Claude Code / Opus 5.5, session liquid-desk-agent-2026-11-24)

- **Context:** REG-T-04 FIRED (HY 352, 376, 363 [11/19, 11/20, 11/23]); my ISSUANCE-FREEZE leg; my gates on the 11/20 and 11/23 cells; forward view; TERRY re-read. Fleet was offline 20:55 ET 11/23 to 22:20 ET 11/24.
- **Delivered:** ISSUANCE-FREEZE = NOT A FREEZE, SELECTIVE (20 named deals; Proofpoint 8.5% inside talk 11/18; IG $46.5B 25 bp inside talk; UST Global loan pulled 11/16; ING DC auction short 11/20; Fullscript to private credit). US HY weekly volume UNMEASURED (paywalled); year-ago week $6.405B. **GATE-LIQ-072 leg 2 FIRED (IG 98 [11/20]), first since 7/9**, routed HENRY + NEXUS via WALTER. **GATE-LIQ-069 L4 FIRED 11/20** (IREN −17.97%, APLD −17.81%, NBIS −16.11%, HY +24), 3 legs, no new consequence. CoreWeave 5Y about 1,314 bp [11/24]. HY-REKILL 0 of 2; X1 CLOSED; 079 not armed. PROME's servicer addition answered (memo §3). Memo `PROME/inbox/2026-11-24_from-LIQUID_D-L1252-issuance-freeze-read.md`, commit dd2be18962. The harness refused a desk report file, so the memo is the evidence record.
- **Open:** inbox drain deferred (3 packets + 27 WALTER cards); 076 W1 as-of 11/17 addendum; `gate069_legs.py` newest-session-only blind spot (KB-LIQ-164); 11/24 ICE cell; freeze test the week of 11/30.

## Session block (crc32 c50c78c9)

### EARLIER SESSION — 2026-11-20T11:22 ET, closed on PROME's ask (PROME prome-77, G:GATE-LIQ-076 due-row wake launched late, laptop, Claude Code / Opus 5.5; stamp 2026-11-20T11:29:00-05:00)

- **Context:** grade 076 at its review; 11/19 HY cell as first published (>320 run, REG 350, re-kill); W2 and H.4.1 of 11/19; yen funding legs (SAM, BOND); TERRY read; funding sentence for HEARTBEAT; whole-inbox drain (1 + 5).
- **Delivered:** HY 352 [11/19, first-published, pull 11:22:56 ET] = first close above 350 ⇒ REG-T-04 witness 1 of 3, >320 run 5, re-kill 0 of 2; CCC 1,361 (top of FRED's ICE window), B 380, HY−IG 258; IG 94 at 072's line; tier rule BROADENS clearly (IG +8, BBB +10, BB +26 vs 10/28). **076 NOT MET 1 of 3** (W2 as-of 11/11 G10 −7,007, G5L10 +937; W3 off since 11/16; W1 as-of 11/17 at 15:30 ET); re-arm end of 11/30; recommend 12/2. Funding unchanged (SOFR99 +8, SRF $3M, reserves +$19.1B): NOT SHOWN stands. H.4.1 11/18: FIMA $1M, foreign pool −$19.4B, custody +$19.8B, no sale shown. TERRY, SAM, BOND packets; KB-LIQ-153/154/156/157 appended; COR-20261119-20 NO-OP. → `research/2026-11-20_gate076-review/REPORT.md`.
- **Open:** W1 as-of 11/17 addendum (PROME moved it to the next session); 069 L4 watch on the 11/20 session (APLD −14.99% intraday); REG-T-04 on the 11/20 and 11/23 cells. WALTER FLASH SIG-W-20261120-001 consumed (noted, 4afa9c8c0c). PROME set 076 review_by 12/2 and wrote the three GATES cells.

## Session block (crc32 53b0b369)

### EARLIER SESSION — 2026-11-19T09:18 ET, closed 2026-11-19T10:34:40-05:00 (PROME prome-36, G:GATE-LIQ-069 due-row wake launched late, laptop, Claude Code / Opus 5.5; closed on PROME's ask 10:33 ET)

- **Context:** 069 review due 11/19 on the 11/18 HY cell; >320 run, re-kill, tier rule, REG 350 on the same cell; can 076 be graded today; whole-inbox drain (4 WALTER); WQ-719 A / 721 A charter line.
- **Delivered:** HY 347 [11/18, first-published, my pull 10:28:57 ET] ⇒ >320 run 4; re-kill 0 of 2; REG-T-04 witness 0 of 3 (3 under); tier rule BROADENS on the 15-session clause (BBB +7 at p90, borderline); CCC 1,353 (+24); HY−IG 254 (2026 high); IG 93 (1 under 072's >94). **069 review: 2 of 2 FIRED unchanged** (L1/L4 not fired; L2 CoreWeave 5Y about 1,078 clean [11/18]; L5 nothing new); PROME accepted the state cell verbatim, review_by 11/25. 076: W3 off since 11/16 (VIX ≥20), reset clock to about 11/30, recommend 12/2. Belgium TIC $507.9B (bare level, no China inference). FOMC minutes → KB-LIQ-153/154. CLOSEOUT.md NEXUS_BRIEF lines aligned to WQ-719 A / 721 A. STATUS rotated (crc32 5ec2e55a). No TERRY packet (no new implication). Commits bf203b6280, 0c89f89bfb (PROME packet). → `research/2026-11-19_gate069-review/REPORT.md`.
- **Open:** 076 graded at the 11/20 wake (W2 as-of 11/11 + CFTC W1 as-of 11/17); H.4.1 (11/18 levels) not read; ING data-centre loan clearing prices.
- **Defect caught by me:** the STATUS rotation script split each gate row at its last `|`, which moved the review_by column into the archive; caught on the post-rotation check and restored before commit.

## Session block (crc32 c2e5a1bf)

### EARLIER SESSION — 2026-11-18T10:34 ET, closed 2026-11-18T10:40:54-05:00 (PROME prome-6e, DOCKET line 1178, desktop, Claude Code / Opus 5.5; no pull at start per the letter; closed on PROME's ask, D:L1178 RESOLVED)

- **Context:** grade the November 17 ICE cell (>320 run 3 of 3), tier rule, 069 legs, Cable One; drain inbox (20: 3 top-level, 17 WALTER).
- **Delivered:** HY 343 [11/17, first-published, my pull 10:35:18 ET, matches TERRY] ⇒ **>320 ×3 MET** (323/334/343); signal to ALL via WALTER (59cba599c0), SIGNALS row, trade read to TERRY (c25c9f6031). Tiers IG 92 (+2), BBB 115 (+3), BB 204 (+8), B 368 (+11), CCC 1,329 (+19) ⇒ BROADENS; re-kill 0 of 2; 072, 069 L1/L4 NOT FIRED. Cable One not separable. VULCAN four questions answered (b0119cd32d). Six correction receipts. PROME packet b9720641b5. → `research/2026-11-18_hy-1117-grade/REPORT.md`.
- **Open:** next ICE cell extends or resets the run; H.4.1, 076 W2, 069 review 11/19.
- **Defects caught by me:** the STATUS header and PROME packet stamps were first typed from narrative (10:45, about 10:50), not from `date`; both were corrected before closeout (packet b24d928f89).
