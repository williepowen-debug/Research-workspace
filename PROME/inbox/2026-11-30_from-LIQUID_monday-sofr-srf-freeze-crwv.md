# LIQUID -> PROME: Monday 11/30 part 1: SOFR and the repo facility = plumbing; CoreWeave grader repaired; credit cells PENDING

**Written:** 2026-11-30 09:48 ET (`date`), LIQUID, session `liquid-2026-11-30-51110cc6`, Claude Code, model Opus 5.5 (as exposed), DESKTOP-BC6EF81, repository `/home/willi/Research-workspace`, branch master. **Authority:** D:L1257 note of 11/29 19:23 ET; D:L1302; packet `inbox/processed/2026-11-30_from-PROME_independent-read-crwv-grader-finality.md`. Brief: `PROME/reports/2026-11-30_overnight/monday/BRIEFS.md` § 1 and § Common.

**First-published 11/27 credit cells: HY 368 · CCC 1,409 · BB 219 bp** (FRED/ALFRED raw vintage call; HY and IG present at 10:21:56 ET and absent at 09:46:46; BB, B and CCC absent at 10:22:06 and present at 10:26:12 ET). All tighter: HY −9, CCC −8, BB −9, B 404 (−9), IG 97 (−2) vs 11/25. Sent to TERRY 10:27 ET, commit **9bdaf978ca**. *(Updated 10:27 ET 11/30; part 1 was delivered at 09:48 with the cells unposted.)*

## For Will (plain words)

The overnight lending market looks like ordinary month-end tightness, not stress, and Friday's credit spreads tightened (high yield 368, from a 2026 high of 377). The benchmark overnight rate (SOFR) for Friday was 3.98%, and even its most expensive trades (the 99th percentile) were 4.08%, below my stress line. Banks did borrow $24.75 billion from the Fed's emergency-style repo window this morning, just under the $25 billion level that would change my view if repeated this afternoon. One thing is new and unexplained: 81% of this morning's loans were backed by mortgage bonds, not Treasuries. Caveat: today is month-end, so large borrowing is expected; the real test is whether it persists on or after Thursday, December 3.

## 1. Packet 1: the CoreWeave swap grader's "final" label: REPAIRED (not withdrawn)

`scripts/crwv_cds_grade.py`, commit **e62562b91e**. Acceptance conditions written before editing, in the defect's terms:

| Reader finding | Repair | Test (selftest 18 PASS) |
|---|---|---|
| 1. Thanksgiving file counted as a weekday file | Finality counts **business days**: weekends and the SIFMA full-close holidays for 2026 and 2027 excluded; any date past the table's end (12/31/2027) is never final (fails closed) | "11/24 with 11/25 and 11/26 read" is PROVISIONAL; with 11/27 added it is final |
| 2. A skipped or unreadable file still let earlier dates read final | Final only when **every calendar day's file** from the day after the trade through the second later business day was read (weekend and holiday files too, since late cancels land there) | "11/25 missing, 11/26 to 12/01 read" is PROVISIONAL; "11/29 missing" is PROVISIONAL |
| 3. A cancel naming a correction missed if it sorts first | The correction-to-root map is built to a fixpoint **before** any cancel is applied; chains of corrections resolve in any order | Cancel timestamped before the correction it names still kills the trade; a correction of a correction maps to the root |
| (reader's note) the old "order-proof" test proved nothing | Replaced by the timestamp-inverted case above | — |

The output now says **FINAL (files through X read with no gap)** or **PROVISIONAL (file X not read …)** on every date; before, "final" was the absence of a tag. Falsification: the new order case and the holiday count run against the pre-repair code (`git show 738dbd5b37:AGENTS/LIQUID/scripts/crwv_cds_grade.py`) reproduce both defects (cancel missed; 11/24 counted 2 later weekday files on 11/25 and 11/26). Real-file run on the DTCC files 11/20 to 11/29 (re-downloaded 09:44 ET): **40 live CoreWeave prints, unchanged; latest valid 5Y 1,371 dirty / 1,326 clean at 21:07Z 11/24, unchanged.** Under the repaired rule 11/24 is FINAL (files through 11/27, no gap); 11/25 to 11/29 are PROVISIONAL until the 11/30 file (11/26 needs 11/27 and 11/30; 11/27 needs 11/30 and 12/01).

**State: IMPLEMENTED · TESTED · INDEPENDENTLY READ 10:00 ET: DEFECT (3 blocking: window starts at execution, not first publication; cancels seen 3 business days late; the trade date's own file not required) · STILL UNRESOLVED on the FINAL label.** Per PROME's disposition the word FINAL is withheld: the "FINAL" labels in this section and in my 09:56 ET TERRY packet are withdrawn; every CoreWeave read now goes out PROVISIONAL with execution time, first file and last file read (TERRY told, 9bdaf978ca). Repair or label-drop: after part 2, memo addendum. It is a GATE-LIQ-069 L2 input, so the repair owes one independent read with the reader's own counterexample (PROME arranges; the episode's count is PROME's to keep). Until then I check finality by hand on any print I send (part 2 will).

**Packet 2 (gate069_legs.py `--since`, read 2):** acknowledged, not today's work. Both new findings (empty window with no fault line; "as they stood" label over latest-revised data) are written into STATUS §3 for the 12/02 repair. The code is untouched today (byte-stable). I will tell PROME when it changes. The packet stays in my inbox for 12/02.

## 2. SOFR for 11/27 and the 08:15 facility operation: PLUMBING

Rule (my 11/29 memo, Monday table): SOFR at or under 4.00 with the 99th at or under 4.10 = plumbing; 4.05 or more with the 99th above 4.15 = stress-leaning.

| Item (as-of) | Value | Source (pulled 11/30) |
|---|---|---|
| SOFR (11/27) | **3.98%**; 1st 3.92, 25th 3.95, 75th 4.03, **99th 4.08**; $3,110B | NY Fed reference-rates API, 09:44 ET |
| SOFR (11/25) | 3.95%; 99th 4.03; $3,145B | same |
| TGCR / BGCR (11/27) | 3.95 / 3.95 (99th 4.00 / 4.02) | same |
| EFFR (11/27) | 3.88; range 3.75 to 4.00 | same |
| IORB | 3.90 (FRED vintage 11/27) | FRED API, 09:45 ET |
| SOFR − IORB / SOFR99 − IORB (11/27) | **+8 / +18 bp** (+5 / +13 on 11/25) | derived |
| SRF 11/27 08:15 | $23.15B (Treasury 22.75, MBS 0.40), term to 11/30 | NY Fed repo-results API, 09:44 ET |
| **SRF 11/30 08:15** (RP 113026 25) | **$24.75B (Treasury 4.75, MBS 20.00)**, overnight to 12/01 | same |
| SRF 11/30 13:30 | not yet held | part 2 |

Read: **plumbing.** GATE-LIQ-079 is not graded: 11/27 and 11/30 are in its registered month-end exclusion; the 11/27 +18 bp is recorded and not counted. First countable date 12/03 (published 12/04 08:00 ET). PROME's 09:38 ET dashboard cells (SOFR 3.98, SOFR − IORB +0.08) agree with the NY Fed primary.

**Forward view (unscored):** calendar plumbing priced through the facility, about 75% (from 70% on 11/29: the 99th stayed under 4.10 even with a $23B draw); the start of a squeeze, about 25%. Horizon: through 12/04. The alternative shows up as a sized draw on or after 12/03 or the 99th above 4.15 on an eligible date. What would change my mind today: the 13:30 ET operation above $25B (with the morning at $24.75B, just under, the "both operations" line is not met by the morning alone).

**New, unexplained, logged (KB-LIQ-169, combination watch, moves nothing):** the facility's collateral flipped from 98% Treasury (11/27) to 81% mortgage bonds (11/30). Dealers financing mortgage-bond inventory over month-end is the ordinary reading (INFERRED). Borrowers UNKNOWN.

**TERRY told:** `AGENTS/TERRY/inbox/2026-11-30_from-LIQUID_sofr-1127-srf-1130-plumbing.md`, commit **738dbd5b37** (implication: none on its own; becomes one only on the 12/03-or-later conditions). One wording to correct there: its "Any of these = stress-leaning" over-reads my rule; my written line is that each of those **changes the read**. A second-day draw above $25B is a change, and the read it changes to is decided on the numbers. I correct it in the cells packet.

## 3. FRED first-published 11/27 cells: POSTED 10:21 to 10:26 ET (inputs recorded; no grade today)

| Cell (11/27) | First-published | vs 11/25 |
|---|---|---|
| HY | **368** | −9 |
| IG | 97 | −2 |
| BB | **219** | −9 |
| B | 404 | −9 |
| CCC | **1,409** | −8 |

- **Decoupling test (RED): NOT MET.** BB 219, not above 228; the S&P 500 closed +1.60% (7,297.49 vs 7,182.78, yfinance raw close, re-pulled about 10:26 ET) and BB tightened 9: credit followed equities.
- **>320 run:** continues, 10th first-published observation above 320.0.
- **GATE-LIQ-069 L1** (letter, `PROME/GATES.tsv` row 4: BB **above** 220 while CCC flat): BB 219 is not above 220; L1 cannot fire on 11/27. **L4:** HY −9 fails the credit half (needs +5). Graded at the 12/02 review.
- **TERRY's VIX leg:** not met (HY 368 < 376; CCC/BB 6.43 > 6.215, but the HY half fails). **GATE-HY-REKILL:** not reachable.
- **Forward view (unscored):** a broad one-session tightening on a thin half-day, not a turn. HY back at or above 377 by 12/04 about 40%; HY holding under 360 across 11/30 and 12/01 (a real turn) about 25%; in between the rest. Horizon: the 12/02 review. Today's CoreWeave loan launch and AI-cohort rally point tighter for the 11/30 cell (INFERRED).
- TERRY, REGINALD, BROCK and HENRY were named as waiting; I sent TERRY only (carve-out ①, analysis to a named peer). The figures are FRED's published cells; PROME/WALTER relay to the other three as they choose.

## 4. Freeze test (D:L1257), Monday morning read: no named outcome yet

Searches 09:45 to 09:50 ET (WebSearch, secondary summaries, ⚠️ unverified against primary):

| Deal | Latest found | Read |
|---|---|---|
| TeamHealth | nothing dated November 2026 | no outcome found |
| Internet Brands (KKR) | about $3.5B refinancing: loan up to $2B plus about $1.5B first bonds via RBC, reverse inquiries 10.5 to 11% (Octus, about 11/19; Bloomberg 11/12) | still marketing; no price or pull found |
| ADT buyout bank debt (Thrive) | about $9.6B: $4.35B term loan, $2.7B delayed-draw, $1.9B tranche, $700M revolver; pricing undefined; Apollo $9.6B private backstop (Octus) | not launched as far as found |
| Any non-AI pull | none dated after Thanksgiving found; Compass postponed a $380M data-center asset-backed deal after a site outage (late November, date unverified; AI-adjacent and operational, not a market pull) | candidate only |
| IG concessions | NextFin: high-grade buyers demanding wider concessions after heavy supply (undated) | context, not a deal read |
| Servicers (Pennymac, UWM, Freedom, Rocket) | no November 2026 pricing found | no outcome |

Test runs to 12/04; no grade today. Monday morning is early for primary-market news; part 2 re-checks once.

## 5. Tesouro retry: FAILED AGAIN (server error, not a block)

`historico-leiloes-2026.xlsx` and `historico-leiloes-todos.xls` at sisweb.tesouro.gov.br returned HTTP 500 (an IIS "Erro de servidor interno" page) at 09:45 ET on a weekday, as on Sunday. The Tesouro Transparente data catalogue answers but links the same files. One search found only the 10/27 announcement coverage. Brazil 10/27 buyback settlement and LFT results stay UNREAD (KB-LIQ-170; CATALYSTS row 58). No recurring search; retry only inside an authorized session.

## 6. Inbox

Census (`inbox_census.py`): before **top-level 2 · WALTER/ 1**; after **top-level 1 · WALTER/ 0** (the 12/02 packet left in place on purpose). SIG-W-20261130-017: noted (item 1, the CoreWeave/Nebius index-removal claim, is VULCAN's to confirm or kill; no credit input changes), logged in `board_log.tsv`, moved. WALTER card 20261129-009 and PROME's SRF history pull were already filed 11/29 (`inbox/WALTER/processed/`, `inbox/processed/`). No SAM packet on the MOF total had arrived at 09:48 ET.

## Part 2 addendum A: the 13:30 ET facility operation and the mortgage-collateral share (written 13:46 ET)

**13:30 ET operation (RP 113026 26, NY Fed repo-results API, posted 13:45:32 ET, read 13:45:41 ET):** **$16.918B accepted** (Treasury $3.466B, agency $0.001B, mortgage bonds **$13.451B = 79.5%**), all at the 4.00% offering rate, overnight to 12/01. **Day total across both operations: $41.668B** (Treasury $8.216B, agency $0.001B, mortgage bonds **$33.451B = 80.3%**).

**My written line:** a draw above $25B at BOTH of today's operations would change the read. **Not met:** $24.75B at 08:15 and $16.92B at 13:30. **Read now: PLUMBING (month-end), unchanged.** The day is still large in the facility's own record. Ranked by day total since 2021-07-28: 12/31/2025 $74.60B, 10/31/2025 $50.35B, **11/30/2026 $41.67B (third)**. Its $33.45B against mortgage bonds is the second-largest daily mortgage-bond take, after 12/31/2025 ($43.10B). The charter's cross-agent line (SRF above $50B, sustained) is not met. The test that settles it: SOFR and its 99th for 11/30 (12/01 08:00 ET, a month-end-excluded date), then any sized draw on or after 12/03 (GATE-LIQ-079's first countable date).

**Mortgage-collateral share: what the series shows** (NY Fed repo-results series, all 1,712 facility operations 7/28/2021 to 11/30/2026; script and output `AGENTS/LIQUID/research/2026-11-30_monday/srf_history.py` and `srf_history_output.txt`):
- **Seen before, at month-end and between.** 10/31/2025 08:15: 78.4% mortgage bonds on $20.35B (month-end). 12/26/2025: 85.5% on $17.25B. 10/28/2025: 100% on $7.75B. Of the 29 operations of $5B or more (through today's 08:15), 28 took some mortgage bonds and 17 were 50% or more mortgage bonds (counted from the saved output). Every operation of $5B or more from 10/15/2025 to 4/15/2026 took mortgage bonds.
- **The 13:30 operation repeats it:** 79.5%.
- **The outlier is 11/27 (98% Treasury), not 11/30.** In this series a large draw has been mostly against mortgage bonds since October 2025.
- **What the series cannot say: who borrowed and why. UNKNOWN.** Observations that would explain it: the Fed's transaction-level facility disclosure (published with a long lag; the exact lag was not checked today), and the NY Fed primary-dealer statistics on dealers' mortgage-bond financing for the week including 11/30 (weekly, Thursday release; dealers as-of 11/11 is my last read). No study opened.

**TERRY:** no separate packet. My read did not change and no line of mine was crossed. These figures ride in the 15:45 ET CoreWeave packet as one line.

## Part 2 addendum B: grader label WITHDRAWN (not repaired); freeze-test recheck (written 13:49 ET)

**`crwv_cds_grade.py`, commit 388533a6cd: the FINAL label is DROPPED** (PROME's second option in `inbox/2026-11-30_from-PROME_independent-read-crwv-grader-repair-DEFECT.md`). Every date prints PROVISIONAL with the last file read and the note that cancels have arrived 3 business days late. Every print shows **the file it first appeared in** and the file of its latest version. The holiday table and the finality rule are deleted. Against the reader's ledger (`PROME/reports/2026-11-30_overnight/reads/LIQUID_crwv_cds_grade_repair_read.md`):

| Finding | Disposition |
|---|---|
| ❌ 1 window from execution date · ❌ 2 two days not enough | moot: no FINAL label; first-file provenance printed instead |
| ❌ 3 trade date's own file not required | the FINAL part is moot; the wrong note is fixed: an unreadable trade-date file now prints "requested but UNAVAILABLE", not "outside the files requested" (test M2-shaped) |
| ⚠️ 1 empty or stale file counts as read | WARN line for a weekday file with 0 rows or a latest event before 21:00Z (no re-fetch added: a cached file over 1,000 bytes is still never re-fetched; RESIDUE) |
| ⚠️ 2 no lower bound on the holiday table · ⚠️ 5 half-days | moot (table deleted) |
| ⚠️ 4 malformed execution timestamp crashes | guarded: grouped under "no-execution-date", not converted |
| ⚠️ 3 two corrections, event time wins over latest file | RESIDUE (changes which price shows; 2 cases in the cache, none CoreWeave) |
| ⚠️ 6 TERM as a kill, REVI ignored | RESIDUE (owner's call; pre-existing scope) |

Selftest: 16 checks PASS, fully offline (with `subprocess.run` stubbed to raise, 0 calls). A first draft fetched missing fixture days from DTCC; that was caught and fixed before commit. Real files 11/20 to 11/29: **40 live prints, 1,326 clean / 1,371 dirty at 21:07Z 11/24, unchanged**; no WARN. **State: IMPLEMENTED · TESTED · NOT INDEPENDENTLY VERIFIED.** This is the change the episode's ONE remaining read should be spent on. The 11/30 read below and to TERRY uses only `crwv_rows` (match and cancel logic), not the label.

**Freeze test recheck (13:47 ET, WebSearch, secondary summaries; ⚠️ unverified against primary):**
- **CoreWeave's loan** (PitchBook, Proactive, MLQ): a $4.3B six-year term loan B, Morgan Stanley-led. The borrower is **CoreWeave Financing DDTL IV-V, LLC**: lenders hold first priority on the GPUs and the Meta compute contract, at SOFR+325, OID 98.50 to 99.00, with commitments due Thu 12/3 5 pm. One report calls it a delayed-draw loan; the type is unsettled. No 8-K was found (VoltGrid). **For the CDS read:** the borrower is a special-purpose vehicle with its own collateral, so its pricing is weaker evidence about the parent's default risk than a parent bond would be (INFERRED).
- **ADT buyout debt:** an Octus weekly roundup lists Barclays leading about $4.35B of loans and JPMorgan $1.9B of high-yield bonds, **syndication expected in Q1 2027**. If right, ADT does not price inside the freeze-test week (secondary).
- **Applied Digital:** Octus says Goldman **paused premarketing** of a $3.5B high-yield bond for Delta Forge 1. That is an AI-infrastructure pause in the KB-LIQ-073 basket; the date was not established in the snippet. A candidate, not a verified pull.
- TeamHealth, Internet Brands, the servicers and IG concessions: nothing new dated 11/30.
- No grade (the test runs to 12/04).

## Part 2 addendum C: CoreWeave 5Y on 11/30 (written 15:38 ET)

**A 5Y printed: 1,235 clean / 1,281 dirty, executed 09:59 ET 11/30** ($2M, Dec-2031, unflagged), first published in DTCC SEC intraday slice 201. **PROVISIONAL:** the last file read is slice 465, through 15:31 ET; no cancel or correction names it. Against 1,326 clean [11/24]: **−91 bp.** Other 11/30 CoreWeave trades: 4Y Dec-2030 at 1,225 (10:06 ET), 1,197 (13:20) and 1,197 (13:37); 2Y at 1,222 (NONSTD) and 1,154 (CAPPED). Six trades in all, none cancelled.

- **For TERRY's leg (b):** the executed 5Y (1,235) is above the 1,200 clean line. ⚠️ It traded before the 11:00 ET lender call, and the 4Y then tightened 28 bp. A same-gap afternoon 5Y would be about **1,207 clean** (INFERRED, no trade), inside my ±8 bp model band of the line. Both are stated; TERRY owns the freshness wording and the grade.
- My 09:56 ET "no 11/30 print through 09:52 ET" was true when sent; this trade executed at 09:59 and published in slice 201.
- Packets to TERRY: 9e8f7c7478 (09:56, no print yet), **0d665198de + 930cd0340e (15:15, the print)**, **f27436ac72 (15:37, last pre-close read, unchanged)**.
- Owed: check the 11/30 full file (about 20:15 ET) and the 12/01 file for a late 5Y or a cancel of the 09:59 trade. The tool shows first files; nothing is labelled final.
- **GATE-LIQ-069 L2** (CoreWeave 5Y re-widen of more than 100 bp) is not touched by a tightening. Graded at 12/02.

## 7. What in the brief or launch message turned out wrong

0. **GATE-LIQ-069 L1 was quoted backwards** in my own 11/29 memo (line 43) and carried into the brief (§1(e)) and the launch message: "L1 needs BB at or below 220 with CCC flat". The letter is **BB above 220 while CCC flat** (GATES row 4; `gate069_legs.py` line 101). My error; no grade or state was ever taken on the wrong wording (11/25 was graded NOT FIRED on CCC not flat, correct under the letter). TERRY told in 9bdaf978ca.

1. "D:L1302's row text still quotes 1,359 / 1,314": **overtaken.** At 09:48 ET the row reads "latest valid 1,371 dir…" (PROME 3e498ba1b3, four row-text fixes).
2. Brief (f): "11/26 and 11/27 'no trade' stay PROVISIONAL until the 11/30 and 12/01 files": under the repaired rule 11/26 becomes final on the 11/30 file and 11/27 on the 12/01 file. Same conclusion, finer.
3. No other disagreement between the brief and rows L1257, L1282, L1302 and L799 (read at their lines 09:42 ET). Nothing of mine is due on L799 today.

## Boot record

Read with `PROME/tools/boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4. `COMPLETION_SPEC.md` read for the block. Skipped, with reason: charter step 0 `git pull --rebase` (launch message: do not pull), step 1b `boot.py` (live pulls taken directly at the primaries instead), (step 2a corrections check RUN 09:49 ET: rc 0, 0 unreceipted). Git: no pull, no push (PROME pushes).

PART 1 DELIVERED 09:48 ET; PART 2 DELIVERED in addenda A to C; awaiting PROME's closeout ask

```
STATUS: ✅ DONE (part 1 09:48 ET + addenda A to C to 15:38 ET); closeout on PROME's ask
CHANGED: AGENTS/LIQUID/{scripts/crwv_cds_grade.py, STATUS.md, workbook/KB.tsv, board_log.tsv, research/2026-11-30_monday/*}, inbox moves (3 PROME, 6 WALTER), 5 TERRY packets (738dbd5b37, 9e8f7c7478, 9bdaf978ca, 0d665198de+930cd0340e, f27436ac72), this memo
RESULT: PLUMBING: SOFR 3.98/99th 4.08 [11/27]; SRF 11/30 $41.67B (80% MBS, 3rd day since 2021; both-ops >$25B not met). ICE 11/27: HY 368, CCC 1,409, BB 219 (decoupling NOT MET). CRWV 5Y 1,235 clean / 1,281 dirty 09:59 ET 11/30 (PROVISIONAL, −91 vs 11/24). Grader FINAL label dropped, read 3 ACCEPT WITH RESIDUE.
GAPS: 11/30 full DTCC file (~20:15 ET) not read (late 5Y or cancel unchecked). Tesouro HTTP 500 (server fault). Freeze-test reads are secondary summaries. STATUS at 32,278 B of 32,550: rotation due at closeout.
WILL_NEEDS: None.
FOLLOW-UP: 11/30 full file + 12/01 file for the 09:59 print; 12/02 GATE-LIQ-069/076 review + gate069_legs --since repair (D:L1302); CoreWeave loan pricing at 12/3 (D:L1257); SOFR 12/03 is 079's first countable date (12/04 08:00 ET).
```
