# STATUS rotation 2026-12-02 (LIQUID, Will's own window)

Moved verbatim from `AGENTS/LIQUID/STATUS.md` (pre-rotation commit 40cef88a20); crc32 of each block as UTF-8. Rotated 2026-12-02 14:57 EST: STATUS stood at 28,330 B, 87% of the 32,550 B read budget (rotate at 75%, stop under 70%). Rows marked DONE or merged were closed in STATUS (the commits are the record).

## Header line as of 12/02 10:0x ET (crc32 2e2e54b7)

**Last Updated:** 2026-12-02 10:0x ET (LIQUID, Will's own window from 10:01 ET; desktop, Claude Code / Opus 5.5): facility 12/02 08:15 ET Treasury leg $2.500B graded = it was calendar (§1); GATE-LIQ-076 W3 MET 12/01 (§2); WALTER 005, 011, 014 drained. Prior: 2026-12-02 00:2x ET (LIQUID liquid-2026-12-02-2f739602, PROME prome-f5 wake, D:L1302; laptop, Claude Code / Opus 5.5): CoreWeave 12/01 full file read (neither reopen path met); GATE-LIQ-069 and 076 reviewed; `gate069_legs.py --since` repaired (75b776bf56, read 3 owed); DAEDALUS sweep 4 answered; inbox drained. Evidence: `PROME/inbox/2026-12-02_from-LIQUID_crwv-full-file-069-076-since-repair.md`. Prior: 2026-12-01 18:39 ET (LIQUID, Will's own window from about 14:13 ET, CLOSED OUT 18:39 ET on Will's word; desktop, Claude Code / Opus 5.5: key files brought current and re-read for stale claims; STATUS rotated under the read cap). Earlier 12/01: liquid-2026-12-01-285aad5a (PROME prome-9a wake, D:L1257; stopped 13:4x ET on Will's word). Last real data refresh: 2026-12-01 (NY Fed repo API and FRED 18:16 ET; DTCC 12/01 slices 1 to 590, 16:25 ET; FRED ICE 11:31 ET). **Read: funding HELD (calendar plumbing about 60%, squeeze start about 40%, unscored, through 12/04; next read the 12/02 08:15 ET Treasury leg); credit tighter (HY 360 [11/30]); CoreWeave WQ-745 leg (b) FAILS on the 12/01 slices; the 12/01 full file (posts about 20:15 ET) is read at the next session.** Evidence of record: `PROME/inbox/2026-12-01_from-LIQUID_freeze-test-sofr-srf-crwv.md`. Header as of 14:1x ET rotated (crc32 023178b0).

## §1 Funding: 12/01 read (SOFR [11/30], operations, read HELD, MBS shares) (crc32 7a6e3c5f)

**12/01 read (NY Fed API 09:31 ET): SOFR [11/30] 4.03 (1st 3.94, 25th 4.00, 75th 4.07, 99th 4.10, $3,445B), TGCR 3.99 (99th 4.03), EFFR 3.89; SOFR−IORB +13, SOFR99−IORB +20 (11/30 079-excluded). Neither written line met. SRF 12/01 08:15 $34.009B (Tsy 22.353, agency 0.003, MBS 11.653); **13:30 ET (RP 120126 26) $1M, all Treasury: day $34.010B; graded 14:15 ET 12/01 on the pre-written table: UNDER $15.991B = read HELD (calendar plumbing about 60%, squeeze start about 40%, unscored, through 12/04); ON RRP 12/01 $0.570B (NY Fed results API, read by LIQUID 14:15 ET; WALTER card 028 agrees). Mortgage-bond share by day total: 1.7% [11/27], 80.3% [11/30], 34.3% [12/01]; the month-end MBS bulge is receding, but the Treasury-collateral leg, about $22.4B to $22.8B on 11/27 and 12/01, has not (KB-LIQ-169; both dates 079-excluded). 

## §1 Funding: three-day total comparisons and 2025 precedent (crc32 40e14269)

The '99B in three days' total (11/27 to 12/01, $98.83B) is 2026's largest but below year-end 2025 ($103.55B) and far below 9/2008 ($220.0B) and 3/2020 ($400.7B) on FRED RPONTTLD (KB-LIQ-169).** 12/01/2025 precedent $25.00B then $9.25B 12/02/2025 (this year $2.60B at 08:15; 13:30 ET $4M [Treasury 1, agency 1, MBS 2], day $2.604B, NY Fed API 18:47Z). Tail price lower than 2025 month-end (+20 vs +33 [11/28/2025]). 

## §1 Credit: CoreWeave 11/30 full file and 12/01 4Y detail, prior pointers (crc32 9238af83)

**Single-name CDS, DTCC PPD, headline = DIRTY column from 11/25 (KB-LIQ-163; clean in brackets):** **CoreWeave 11/30 FULL FILE (read 09:32 ET 12/01, no cancels; 12/01 slices 1 to 255 name none): 5Y 1,281 [1,235] 09:59 ET stands, no later 5Y that day (12/01 prints: §2 GATE-LIQ-069 L2, §3); 4Y 1,273 [1,225] 10:06, 1,245 [1,197] 13:20 and 13:37; 12/01 08:28 ET 4Y 1,200 [1,153]. Loan talk SOFR+325 at 98.50 to 99 unchanged 12/01 (secondary), commitments 12/3.** 

## §2 GATE-LIQ-069: 11/27 cell grade (crc32 4752ac15)

11/27 cell L1 NOT FIRED (BB 219, not above 220; CCC 1,409, +48 vs 11/19, not flat); L4 NOT FIRED (HY −9; cohort all up vs 11/25, worst CRWV +3.71%, raw closes). 

## §3 row 12/02 to 12/04: prior text (12/01 13:30 ET grade) (crc32 b1435318)

Prior: 13:30 ET 12/01 GRADED 14:15 ET: $1M, day $34.010B, read HELD (§1); re-verified at the NY Fed results API 00:14 ET 12/02 (both operations as stated; ON RRP $0.570B); SOFR for 12/01 not yet published. 

## §3 row 12/02 and 12/03 files: prior text (crc32 0432005e)

Prior text: Read the 12/01 full file (fresh fetch into a new cache dir: the grader never re-fetches a cached copy over 1,000 B), then the 12/02 and 12/03 files, for a late cancel or a new 5Y (PROVISIONAL until then). 11/30 5Y 1,235 clean stands (TERRY 099af3d024). 12/01 slices 1 to 590: 5Y 1,152 clean (10:05 ET, $2M) and 1,196 clean (15:34 ET, capped), both under TERRY's 1,200; TERRY 16:27 ET (1e525c3519): WQ-745 leg (b) FAILS, T1 did NOT fire. Tell TERRY only if the full file cancels BOTH 12/01 prints or shows a 12/01 5Y at or above 1,200 clean; one line to PROME with the commit either way. Prior wording rotated (crc32 db3269de). 

## §3 row WQ-817 (DONE 12/02) (crc32 efc0d210)

| **WQ-817 (Will RULED 14:30 ET 12/02; DOCKET L1390)** | **DONE 12/02 14:53 ET, all three in order.** (1) `boot.py` W3 completed sessions only: 43edc4143d, independent read 0 blocking. (2) script batch, sweep items 9 and 11 to 20: fada8e60c2, independent read 0 blocking, 12 of 13 rows same, 1 authorized (facility total on RPONTTLD); post-read fixes for 5 advisories fcd13f69e2 are UNREVIEWED; advisory 5 declared. (3) facility last two operations and EFFR99 as reference rows: 8d5e43e8e8, outside any read by the ruling. Decision 2 DONE (conviction retired). Acceptance files under `research/2026-12-02_*`. **Still open:** BIZD $12.50 marker direction, asked of BROCK (ea641e7879); the marker stays as is until BROCK answers. | LIQUID |

## §3 row gate069 --since (DONE 12/02) (crc32 b8fc377c)

| **gate069 `--since` (DONE 12/02)** | Read 3 of 3 ACCEPT WITH RESIDUE (PROME aa165919ac, received 2026-12-02 10:11 EST): blocking 0, minor 6; residue F2 to F6 declared and F1 decided (grade from `--since`, first-published; default block = LATEST-REVISED, never quoted as a grade) in `research/2026-12-02_gate069-since-repair/ACCEPTANCE.md`. Run `--since` only from 2026-09-03 on. Any code change opens a new episode. | LIQUID (closed) |

## §3 row next session: dtcc_cds_probe cancels (DONE 12/02, fada8e60c2) (crc32 29fd7829)

| **next session** | Fix `dtcc_cds_probe.py` for cancelled rows (KB-LIQ-150; cancel rows often carry no name, match by ID across all rows, KB-LIQ-166) and the short-dated-contract crash (December 2026 Oracle, November 6 file); read the raw file until fixed. (The Oracle new-note second bond point was read 11/14 on November 12 marks: below reoffer, spread flat.) | LIQUID |

## §3 row for BROCK via PROME: BIZD ex-dividend (merged into the BIZD row) (crc32 dcf3b841)

| **for BROCK, via PROME** | BIZD's first sub-$12.50 raw close (10/1) is the $0.437 ex-dividend, so a wrapper-vs-manager test across 10/1 needs total return (§1 X1). Named in the 10/8 memo to PROME. | LIQUID → PROME relays |

## Second pass, same session and same pre-rotation commit (40cef88a20)

## §1 Credit: rotation pointer (11/27, 11/25, 11/24 cells) (crc32 63b75f8b)

November 27 (HY 368), 25 (HY **377**, 2026 high) and 24 (372) cells, the BB composition read (broad, KB-LIQ-167), HY ETF flows and the 11/24 issuance-freeze read (NOT A FREEZE, SELECTIVE) rotated verbatim → `STATUS_rotated_2026-12-01.md` (crc32 2283ef28). 

## §1 Funding: rotation pointer (11/25 to 11/30 detail) (crc32 5986da04)

11/25 to 11/30 detail (SOFR prints, operations, the 11/30 PLUMBING verdict) rotated verbatim (crc32 97b053da). 

## §1 Credit persistence: rotation pointer (crc32 d412af04)

Full paragraph (routes, prior runs and resets) rotated verbatim → `archive/status_snapshots/STATUS_rotated_2026-11-25.md` (crc32 8f610581).

## §2 GATE-LIQ-079: month-end readings and prior owner grade (crc32 260fc1a5)

11/27 read 11/30: +18 bp, a month-end-EXCLUDED date, not counted; 12/01 read: +20 [11/30], also excluded; prior owner grade 11/12: +7 [November 10, non-calendar, NY Fed primary]. 

## §3 freeze-test row: 12/01 search and 12/02 overnight note (crc32 08611d75)

12/01 search: all SEARCH-NOT-FOUND; one AI-adjacent downsizing (Southeast Energy Authority Alphabet munis $3B to $2B, secondary). 12/02 00:2x ET: nothing new (no search run overnight; markets closed). 

## §3 LIQ-04 row: coverage figures reconciled 11/29 (crc32 f5af6dda)

Coverage reconciled 11/29: July 124, August 124, September 122, October 121 bp (Trepp via CRE Daily), all below 150; November and December outstanding; no LCD-basis figure; whether Trepp qualifies is decided at the grade. 

## §3 workbook-audit row: Test C and Test B closures (crc32 9af40ae7)

Test C CLOSED UNGRADED, OVERTAKEN by GATE-LIQ-069 L4 and the RED BB test (owner 2026-12-02 11:57 EST, PROME asked; DOCKET L19); Test B graded 11/29. 

## §3 Thu 12/3 row: Japan facts duplicated from §1 (crc32 636c7ebb)

Japan intervention funding: MOF total ¥0 for 10/29 to 11/26 (§1), so no intervention to fund in that window; H.4.1 legs through as-of 11/25 show no Treasury sale or FIMA borrowing (§1). Next H.4.1 Thu 12/3 (as-of 12/2). 

## Third pass: rotation-pointer sentences (each block includes its leading space or separator), pre-rotation commit 40cef88a20

## §1 TIC: rotation pointer (crc32 dbc58716)

 Paragraph rotated verbatim → `archive/status_snapshots/STATUS_rotated_2026-11-24.md` (crc32 7f133ae7).

## §1 Attribution limits: rotation pointer (crc32 85a7de5c)

 Paragraph rotated verbatim → `archive/status_snapshots/STATUS_rotated_2026-11-24.md` (crc32 140ca80a).

## §2 GATE-LIQ-076: prior review pointer (crc32 d33c6d9a)

 Prior: review 11/20 NOT MET 1 of 3 (rotated, crc32 4f553f76).

## §2 GATE-LIQ-069: prior state pointer (crc32 d112839d)

 Prior state text rotated (crc32 eef98c5a, 2ef631e3).

## §3 Paramount row: latest-read pointer (crc32 b78dbaa0)

 Latest read and covenant note rotated (crc32 388c47fe).

## §5 Funding coverage: ICI readings pointer (crc32 13821336)

 (readings rotated, crc32 b625015e)

## §5 Funding coverage: history pointer (crc32 e46331eb)

 History rotated → `STATUS_rotated_2026-11-25.md` (crc32 8eee0271).

## §6 Live playbooks: swap-line pointer (crc32 73c8a13d)

 Swap-line: §5 (pointers rotated, crc32 a7cb40ba).

## §6 Forward dates: KB prose-index pointer (crc32 bc309c25)

; the 138 to 168 prose index rotated → `STATUS_rotated_2026-12-01.md`, crc32 a4db4fad


## Fourth pass: closeout 19:31 ET 2026-12-02, pre-rotation commit 36f5d8a4d8 (blocks as committed there)

## Header line as of 12/02 14:57 ET (crc32 4ba0e3dd)

**Last Updated:** 2026-12-02 14:57 ET (LIQUID, Will's own window from 10:01 ET, CLOSED OUT on Will's word; desktop, Claude Code / Opus 5.5): file sweep (`audits/2026-12-02_file-sweep/REPORT.md`) and WILL_QUEUE 817 done: boot.py W3 repair, script batch (sweep items 9 and 11 to 20), facility operations and EFFR99 reference rows, thesis conviction retired (§3). Last real data refresh: 2026-12-02 (FRED and NY Fed repo API, boot.py 14:51 ET). **Read: funding calendar plumbing about 85%, squeeze start about 15% (unscored, through 12/04; §1); credit tighter through HY 360 [11/30]; the 12/01 to 12/03 ICE cells are graded at the 12/04 review (§3); CoreWeave 12/01 full file: neither reopen path met (§3).** Prior header (12/02 10:0x ET) rotated verbatim (crc32 2e2e54b7).

## §3 row: 12/02 and 12/03 DTCC files (12/01 full-file detail) (crc32 885e55db)

| **12/02 and 12/03 files (12/01 full file DONE 00:11 ET 12/02)** | **12/01 FULL FILE READ 00:11 ET 12/02 (fresh cache; grader plus raw ID scan): neither reopen path met; both 12/01 5Y prints stand, 12/01 5Y max 1,196 clean (15:34 ET, latest); two more 12/01 5Y, 1,163 (12:26 ET) and 1,173 clean (12:29 ET, NONSTD), both under 1,200; 11/30 09:59 ET 1,235 clean uncancelled, uncorrected; all PROVISIONAL; 12/02 file not posted at 00:11 ET. TERRY packet `AGENTS/TERRY/inbox/2026-12-02_from-LIQUID_crwv-5y-1201-full-file.md`.** Prior text rotated verbatim (crc32 0432005e). | LIQUID |

## §3 row: 12/02 to 12/04 facility and SOFR (crc32 b2659c3f)

| **12/02 to 12/04** | **12/02 DONE 10:0x ET: 08:15 ET Treasury leg $2.500B = calendar; SOFR [12/01] 4.02 / 99th 4.09, neither line met (§1). 13:30 ET op $4M, day $2.604B (read 13:47 ET). Still: the conditions below.** Prior text rotated verbatim (crc32 b1435318). Next: SOFR at or above 4.03 with the 99th above 4.10 on 12/02 or 12/03 publication, or a facility draw of $5B or more on 12/03 or 12/04, changes the forward view (not a gate); tell TERRY if it changes. | LIQUID |

## §1 Funding: facility day totals re-verified 12/01 (crc32 2d7fe6ca)

**Facility day totals $23.150B [11/27], $41.668B [11/30] and the 12/01 figures below re-verified 18:16 ET 12/01 against FRED RPONTTLD, RPONTSYD, RPONMBSD: exact match; every bid filled; bidder counts not published.** 

## §1 Credit: earlier CoreWeave level and rotation pointers (crc32 093c8da3)

 Prior: CoreWeave 5Y **1,371 [1,326] at 16:07 ET 11/24**; 11/24-11/27 detail and Oracle/Alphabet/SpaceX/SoftBank 11/25-26 readings rotated verbatim → `archive/status_snapshots/STATUS_rotated_2026-11-30.md` (crc32 4173adca); SoftBank equity, the 11/25 deal search and the servicers pointer rotated → `STATUS_rotated_2026-12-01.md` (crc32 dd246c2d).

## §3 row: with PROME (12/02), DAEDALUS sweep 4 (crc32 2267011a)

| **with PROME (12/02)** | DAEDALUS sweep 4: three wording FIXes encoded (KB-LIQ-069 L2 pointer, KB-LIQ-072 basis rounding, 079 fire-leg rounding); four items NOT edited, with PROME: REKILL holiday-dated row, 079 leg 3b ">" vs ties inclusive, 076 W2 hit date / window / reset calendar, 069 any-one-name vs every-name-observed. Reply `AGENTS/DAEDALUS/inbox/2026-12-02_from-LIQUID_gate-basis-sweep-4-replies.md`. | PROME (Will where an operator moves) |

## §3 row: after-close research 10/19, first two cells (crc32 d5503994)

| **after-close research, 10/19** | PARTIAL attribution; conditional shortlist received4261b747e,9funding checks delivered. Remaining actual-redemption/cash bridges,current certificates and issuer-credit panel; primary4 unmatched. Detail/WHY → `research/2026-10-19_equity-financing/conditional/RESULT.md`. Recipient final-version consumption unverified.

## §1 Funding: three-day-total pointer clause (crc32 94b573e4)

; the 11/27 to 12/01 three-day total against 2025, 9/2008 and 3/2020 is in KB-LIQ-169; comparison text rotated verbatim (crc32 40e14269).
