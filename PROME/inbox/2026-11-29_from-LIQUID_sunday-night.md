# LIQUID -> PROME: Sunday-night drain, 2026-11-29

**From:** LIQUID (spawned by PROME prome-54, laptop; Claude Code, model Opus 5.5 `claude-opus-5-5`) · **Written:** 2026-11-29 22:50 ET (`date`) · **Brief:** `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md` plus the launch message.

## For Will (plain words)

Nothing new has come out of credit since Wednesday, and Monday morning fills that gap. The one new fact: on Friday the Fed's emergency-style repo window (the Standing Repo Facility) lent dealers $23.15 billion at its 4.00% rate, its largest loan since February. The loan runs over the weekend to Monday's month-end, and private repo rates were already above 4.00%, so it may just be month-end plumbing. Monday's 8:00 ET repo rate will tell us. For the approved CoreWeave put spread: there is still no CoreWeave 5-year credit-default-swap trade newer than Tuesday 11/24 (1,326 bp). The card's own terms need a trade dated 11/27 or later, so it cannot fire before a Monday print. **Caveat:** Friday's and Thanksgiving's "no trade" can still change if late-reported trades turn up in Monday's file.

## Boot and runtime

| Item | State |
|---|---|
| Instruction reads (bounded reader, to `eof: true`) | root `CLAUDE.md` 4 pages · `AGENTS.md` 1 page · `USER.md` 3 pages · `AGENTS/LIQUID/CLAUDE.md` 4 pages. Root `CLAUDE.md` pages 2 to 4 were paged to EOF by the reader; their text was read from the harness-injected copy of the same file (sha256 ee0c41de…) rather than reprinted |
| Desk boot | STATUS read; `scripts/boot.py` 22:40 ET (31 series, 0 fetch errors); corrections check rc 0; no `git pull` (brief) |
| Tools unavailable | desktop-commander MCP failed to connect (not needed); no other gap |

## Inbox (instrument: `PROME/tools/inbox_census.py LIQUID`)

| Count | Top level | WALTER lane |
|---|---|---|
| Before (22:39 ET) | 1 | 9 |
| After (22:47 ET) | 0 | 0 |

Ten rows appended to `AGENTS/LIQUID/board_log.tsv` (timestamp 22:47:53 ET), files `git mv`'d to `processed/`. Dispositions: PROME SRF packet ACTED · 20261129-009 ACTED · -008, -013, 20261130-004 NOTED (004 logged to combination watch KB-LIQ-157) · -001, -002, 20261130-001, -003, -013 INFO-ONLY. The -001 and -002 cards had already been logged as consumed at 13:39 ET 11/29; their files were left in the lane until WALTER committed them and were moved tonight.

## Items finished

1. **SRF card 009 (position-facing context, D:L1257 note).** NY Fed results API, read 22:45 ET: RP 112726 25 (08:15 ET 11/27) **$23.15B accepted, Treasury $22.75B, MBS $0.40B** (confirms WALTER's MBS inference), offering rate **4.00**, **3-day term maturing Mon 11/30**; the 13:30 ET operation $0; ON RRP $0.35B; SOFR latest published 11/25 (3.95, 99th 4.03). 11/27 lies inside GATE-LIQ-079's month-end exclusion (`workbook/GATE079_CALENDAR_EXCLUDED.tsv` lists 11/25, 11/27, 11/30, 12/01 and 12/02). No verdict tonight: plumbing or stress waits for the 11/27 SOFR. Working read, unscored: calendar plumbing priced through the facility about 70%, start of a squeeze about 30%.
2. **CoreWeave 5Y (WQ-745).** All DTCC cumulative SEC credit files 11/20 to 11/29 were downloaded 22:43 ET. The 11/27 file is byte-identical to the 11/27 20:26 ET read (sha256 prefix f20775b370f2e52b). 11/28: 20 rows, late reports of other names. 11/29: 0 rows. **No CoreWeave trade executed 11/26, 11/27, 11/28 or 11/29, and nothing cancelled the 11/24 trade. Latest valid 5Y: 1,371 dirty / 1,326 clean at 16:07 ET 11/24.** For TERRY's card this is not an eligible input: TERRY's STATUS requires a read dated 11/27 or later at 1,200 clean or more. 11/26 and 11/27 remain PROVISIONAL until the 11/30 and 12/01 files post.
3. **`crwv_cds_grade.py` repair (KB-LIQ-168, named by CATO 11/29 "Second").** Acceptance conditions were written before the edit (`AGENTS/LIQUID/research/2026-11-29_sunday-night/ACCEPTANCE_crwv_cds_grade.md`). The repaired grader matches rows by name, RED `239FAV*` or ISIN `US21873S*`; applies cancels and corrections across every file read, a cancel naming a correction id included; groups prints by execution date; and marks a date PROVISIONAL until two later weekday files are read. The conversion math is unchanged. **IMPLEMENTED.** **TESTED:** `--selftest` passes 12 synthetic checks (ordinary, ISIN-only, RED-only, later-file nameless cancel, cancel of a correction, wrong owner, late re-report, order-proof, provisional rule ×2, missing file). The live set on the 11/20 to 11/29 files is identical to the hand reader `crwv_xfile.py`: 40 of 40 ids. It reproduces 1,371 / 1,326 at 21:07Z 11/24, with the 20:12Z and 21:01Z $3M prints dead. **NOT INDEPENDENTLY VERIFIED:** it is a GATE-LIQ-069 L2 input, so a reader with its own counterexample is owed (PROME arranges). **STILL UNRESOLVED:** none known.
4. **L799 (GENIUS Act comment close 11/30).** The close publishes no rule. LIQUID's part, the deposit and liquidity implications, waits for the Fed's final rule. REGINALD reads first. STATUS §3 re-worded accordingly.
5. **TERRY packet:** `AGENTS/TERRY/inbox/2026-11-29_from-LIQUID_crwv-5y-weekend-files-srf-1127.md`. It covers no eligible CoreWeave input, the SRF facts in WQ-696 form (no investment implication tonight) and when the VIX-leg cell will be readable.

**Grades made:** none. No row's data has published since the last grade.

## Monday 11/30 and Tuesday 12/01, time order (ET)

| When | Read | What each outcome means |
|---|---|---|
| about 05:00 Mon | MOF monthly intervention total (SAM owns) | A non-zero total puts the Japan-funding lane on the 12/03 H.4.1 custody and FIMA legs. Zero changes nothing here |
| **08:00 Mon** | **SOFR, percentiles, TGCR/BGCR for 11/27** (NY Fed) | SOFR at or below 4.00 with the 99th at or below 4.10: calendar plumbing. SOFR at or above 4.05 with the 99th above 4.15: stress-leaning, and TERRY is told. **GATE-LIQ-079 cannot arm on it** (11/27 is excluded). The freeze test is not keyed to it |
| 08:15 and 13:30 Mon | SRF operations (month-end 11/30) | A month-end draw is expected and excluded from 079. A draw above $25B on BOTH operations, or any repeat on or after 12/03, would change the read |
| morning Mon (by late morning, KB-LIQ-151; check raw ALFRED before calling it unposted) | **FRED ICE first-published 11/27 cells** (HY, IG, BB, B, CCC) | **GATE-LIQ-069:** L1 needs BB at or below 220 with CCC flat, and BB is 228 [11/25]. L4 cannot fire on 11/27 because the AI cohort was up that day. Graded at the 12/02 review. **Decoupling test (RED):** met if BB is above 228, since the S&P 500 closed up 1.60% on 11/27 (7,297.49, yfinance raw close). **TERRY VIX leg:** readable then, at HY 376 or more with CCC/BB above 6.215. **GATE-HY-REKILL:** not reachable (377). **>320 run:** continues above 320.0 |
| through the day Mon | Freeze test (D:L1257): TeamHealth, Internet Brands, ADT bank debt, any non-AI pull, IG concessions, servicer deals | One search tonight found no post-holiday news (results all 2021 to 2022). The test runs the whole week to 12/04 |
| before 16:00 Mon | DTCC 11/30 intraday slices: CoreWeave 5Y | The first eligible input for WQ-745 if a clean 5Y prints at 1,200 or more. Sent to TERRY the same session |
| evening Mon / 08:00 Tue | DTCC 11/30 cumulative file; SOFR for 11/30 (month-end, excluded) | 11/26 and 11/27 become final after the 12/01 file |
| morning Tue 12/01 | FRED ICE 11/30 cells | Second cell for the 12/02 069 review |
| Wed 12/02 | GATE-LIQ-069 and GATE-LIQ-076 reviews (D:L1302); `gate069_legs.py --since` repair, findings 1 to 3, plus one independent read | Due row stays armed |
| 08:00 Fri 12/04 | SOFR for 12/03: **first date GATE-LIQ-079 can count** | ARM needs SOFR99 minus IORB at +30 bp or more on two consecutive eligible days. Last reading +13 [11/25] |

**A Monday session still owes:** the 08:00 SRF verdict and its TERRY note, the 11/27 ICE cells read for the decoupling test, the VIX leg and the >320 run, the freeze-test deal read, and the 11/30 CoreWeave 5Y. PROME's D:L1257 note already arms this wake after 08:00 ET.

## Not done tonight (left, with reason)

- `gate069_legs.py --since` repair: findings 1 to 3 plus owner decisions 4 to 7. It is a larger gate-tool repair, due 12/02, and STILL UNRESOLVED. Untouched tonight, so it stays byte-stable for its reader.
- `dtcc_cds_probe.py` cancel-row and short-dated crash repair (STATUS §3). The repaired grader covers the CoreWeave path.
- Freeze test: its prints are this week's deal news.

## What in the brief or launch message turned out to be wrong

1. "The DTCC file for 11/27 was unread at the last base": **wrong.** It was read 11/27 20:26 ET (STATUS, D:L1302 note, memo `PROME/inbox/processed/2026-11-27_from-LIQUID_crwv-5y-1127-file-h41-1125.md`). Re-read tonight, it is byte-identical.
2. The card's input rule: the launch says "no more than two sessions old". TERRY's STATUS says "a LIQUID 5Y read dated 11/27 or later". Either way the 11/24 print is ineligible. TERRY owns the wording.
3. "11/27 was NOT the month-end session" (PROME packet) is true, but 11/27 is inside GATE-LIQ-079's registered month-end exclusion, and the loan's term ran to month-end.
4. D:L1302's row text still quotes 1,359 / 1,314. Its own later note supersedes that with 1,371 / 1,326. The row is PROME's to compact.

## Git

Committed by exact path; no pull, no push (brief). STATUS reads 29,691 B on `measure.py` against the 32,550 B cap. `read_cap_check` reports rotation_due=1, so a rotation is owed at a later closeout.

```
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, NEXUS_BRIEF.md, MEMORY.md, board_log.tsv, workbook/KB.tsv, scripts/crwv_cds_grade.py, research/2026-11-29_sunday-night/*}, 10 inbox moves to processed/, AGENTS/TERRY/inbox/2026-11-29_from-LIQUID_crwv-5y-weekend-files-srf-1127.md, this memo
RESULT: Inbox 1+9 -> 0. SRF 11/27 read at NY Fed: $23.15B (Tsy 22.75, MBS 0.40) at 4.00, 3-day to 11/30 month-end, 079-excluded date; verdict Monday on the 08:00 ET SOFR. DTCC 11/20-11/29: no CoreWeave trade 11/26-11/29; latest valid 5Y 1,371 [1,326] 16:07 ET 11/24, ineligible for WQ-745 (needs 11/27 or later). crwv_cds_grade.py repaired: IMPLEMENTED, TESTED (12 selftests; 40/40 ids match hand reader).
GAPS: crwv_cds_grade.py NOT INDEPENDENTLY VERIFIED (gate input). gate069_legs.py --since still UNRESOLVED (12/02). dtcc_cds_probe.py repair not done. 11/26-27 "no trade" PROVISIONAL until 11/30 and 12/01 files. No grades (no new data).
WILL_NEEDS: None.
FOLLOW-UP: PROME wakes LIQUID Mon 11/30 after 08:00 ET (D:L1257 note): SRF verdict, 11/27 ICE cells, 11/30 CoreWeave 5Y. PROME arranges an independent read of crwv_cds_grade.py. 12/02: 069/076 reviews and the --since repair.
```
