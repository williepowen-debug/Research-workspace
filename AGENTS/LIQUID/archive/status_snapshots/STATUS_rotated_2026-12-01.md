# STATUS rotation 2026-12-01 (LIQUID, Will's own window)

Moved verbatim from `AGENTS/LIQUID/STATUS.md` (pre-rotation commit 93c75ff9cb); crc32 of each block as UTF-8. Rotated 2026-12-01 18:25 ET: STATUS reached 33,315 B, over the 32,550 B read budget. Blocks with an empty replacement were closed rows or superseded notes removed from STATUS.

## Header line as of 12/01 14:1x ET (crc32 023178b0)

**Last Updated:** 2026-12-01 14:1x ET (LIQUID, Will's own window opened about 14:13 ET; desktop, Claude Code / Opus 5.5: 13:30 ET facility GRADED, $1M, read HELD; WALTER 025 to 029 drained; COR-20261201-03 NO-OP). Prior: 09:5x ET (liquid-2026-12-01-285aad5a, PROME prome-9a wake on D:L1257; STOPPED 13:4x ET on Will's word; United Fidelity link tested in addendum B, coincidence about 90%). Last real data refresh: 2026-12-01 (NY Fed rates and repo APIs 09:31 ET; DTCC PPD 11/24 to 11/30 full files and 12/01 slices 1 to 255, 09:32 ET; FRED 09:38 ET; Tesouro 09:37 ET). **Read: SOFR 4.03 / 99th 4.10 [11/30] sits BETWEEN my plumbing line (at or under 4.00 and 4.10) and my stress-leaning line (4.05 and above 4.15): neither met, no verdict by the rule; the facility did NOT fall back after month-end (12/01 08:15 ET $34.009B, 66% Treasury, second-largest single operation since 2021). Unscored: calendar plumbing about 60%, squeeze start about 40%, through 12/04. CoreWeave 5Y 09:59 ET 11/30 1,235 clean STANDS (no cancel through 12/01 slices); 12/01 08:28 ET 4Y 1,153 clean (TERRY 099af3d024).** Evidence of record: `PROME/inbox/2026-12-01_from-LIQUID_freeze-test-sofr-srf-crwv.md`. Prior: `PROME/inbox/processed/2026-11-30_from-LIQUID_monday-sofr-srf-freeze-crwv.md`.

## §1 Credit: 11/27, 11/25, 11/24 cells, composition, flows, fetch lag note, issuance-freeze pointer (crc32 2283ef28)

**Credit [first-published, raw ALFRED, posted 10:21 to 10:26 ET 11/30]: November 27 (half-day): HY **368** (−9), IG **97** (−2), BB **219** (−9), B **404** (−9), CCC **1,409** (−8) bp: every tier tighter; decoupling test (RED) NOT MET (BB not above 228 on an S&P +1.60% close); TERRY told (9bdaf978ca).** [first-published, my pull 12:38 ET 11/27] November 25: HY **377** (+5, **2026 high**, 376 [11/20]), IG **99** (+1), BBB 124 (+2), BB **228** (+3; high 229 [11/20]), B **413** (+8, 2026 high), CCC **1,417** (+12) bp. **Tier rule 11/25: BROADENS** (BBB +2 at its daily p95; BB 15-session +25, IG +6, BBB +8 at or past their p90). November 24: HY 372, BB 225, B 405, CCC 1,405 (BROADENS). **Composition (RED ask, 11/27):** HYG's BB-rated bonds (in HYBB 11/25) +31.4 bp 10/21→11/25; technology plus SoftBank about 25% of it at about 13% of weight; ex-tech/AI +28.9 bp, 89% of bonds wider → **broad** (KB-LIQ-167; vendor marks, not OAS). HY ETF flows: HYG −$0.99B week of 11/16 (7.6th pct since 2016), +$0.31B 11/23→11/25; mutual funds UNMEASURED. ⚠️ `fetch.py --first-published` lagged the raw ALFRED call by under 18 minutes after posting (11/24 still latest at 12:37:50 ET, caught up by 12:55:43); check the raw call before calling a cell UNPOSTED; its 11/26 row is the holiday carry, not a session. November 23 and 20 cells rotated → `STATUS_rotated_2026-11-25.md` (crc32 63d93f37). ISSUANCE-FREEZE read 11/24: **NOT A FREEZE, SELECTIVE**; freeze test the week of 11/30 to 12/4 (DOCKET L1257); detail rotated → `STATUS_rotated_2026-11-25.md` (crc32 a26f44ba). 

## §1 CDS tail: SoftBank equity, deal search 11/25, tier rule 11/20-11/23, servicers pointer (crc32 dd246c2d)

9984.T −14.83% 11/25 (vendor). No AI-infrastructure or weak-credit deal pulled or repriced found by search through 11:50 ET 11/25. Tier rule 11/20 BROADENS, 11/23 REVERSES (graded 11/25). Mortgage servicers [11/24] rotated verbatim → `STATUS_rotated_2026-11-30.md` (crc32 f6a6ad4a).

## §1 Funding: 11/25 SOFR, H.4.1 as-of 11/25 detail, 11/27 SRF, 11/30 PLUMBING verdict (crc32 97b053da)

**Funding [November 25, latest-revised, date-matched to IORB 3.90]:** SOFR 3.95, SOFR−IORB **+5** (above 0 five sessions), SOFR75−IORB +11, SOFR99−IORB **+13**, TGCR−IORB +3, SRF $0.000B, RRP $0.30B (11/24: +4 / +9 / +12); **SRF 11/25 08:15 ET op $0 submitted** (NY Fed API); A2/P2−AA nonfinancial 30-day CP 20 bp [11/23] (17 to 21 since 11/16). **H.4.1 as-of Wed 11/25 (released Fri 11/27):** reserves week average $2,963.7B (−$16.0B), Wednesday level $2,928.7B (−$73.1B vs 11/18: TGA +$31.3B, currency +$14.6B, foreign RRP pool +$10.1B, securities −$8.0B); repo "Others" (SRF) avg $1M, Wed $0; ON RRP others Wed $0.30B; primary credit avg $8.81B (−$0.56B), Wed $8.89B; **secondary credit Wed $50M (avg $11M), from $0** (United Fidelity Bank, fsb failed Fri 11/27, SIG-W-20261127-020; a link to this draw is INFERRED only, the Fed names borrowers about two years later); other credit $0; swap lines $145M. Above the $2.8T line by $129B (Wednesday basis). **Financing constraint NOT SHOWN** through the 11/25 week (§5 limits). **Fri 11/27 [NY Fed results API, read 22:45 ET 11/29]: SRF RP 112726 25 (08:15 ET) $23.15B accepted (Treasury $22.75B, MBS $0.40B), offering rate 4.00, 3-day term maturing Mon 11/30 (month-end); the 13:30 ET operation $0; ON RRP $0.35B.** First day at or above $5B since 2/17 (PROME's FRED history, `inbox/processed/2026-11-29_from-PROME_srf-history-for-card-009.md`). 11/27 is GATE-LIQ-079 calendar-EXCLUDED (month-end window, `workbook/GATE079_CALENDAR_EXCLUDED.tsv`). Mechanism to test Monday: SOFR99 was 4.03 on 11/25, above the 4.00 facility rate, so a draw is what price alone predicts; SOFR for 11/27 not published (Mon 08:00 ET). **Verdict 11/30 09:47 ET: PLUMBING** (NY Fed APIs 09:44 ET): SOFR **3.98 [11/27]** (1st 3.92, 25th 3.95, 75th 4.03, **99th 4.08**, $3,110B), TGCR 3.95, BGCR 3.95, EFFR 3.88; SOFR−IORB **+8**, SOFR99−IORB **+18** (11/27, 079-excluded). **SRF Mon 11/30 08:15 ET (RP 113026 25): $24.75B (Treasury $4.75B, MBS $20.00B), overnight to 12/01**; collateral flipped from 98% Treasury (11/27) to 81% mortgage bonds, borrowers UNKNOWN (KB-LIQ-169). 13:30 ET op $16.918B (79.5% MBS); day $41.67B (80.3% MBS), third-largest day since 2021 (NY Fed series, `research/2026-11-30_monday/`); both-ops >$25B NOT met, read stays PLUMBING. 

## §2 GATE-LIQ-069: review 11/27 on the 11/25 cell (crc32 eef98c5a)

**Review 11/27 (owner, `gate069_legs.py --since 2026-11-19`, 12:51 ET): 11/25 cell L1 NOT FIRED (BB 228 > 220, CCC +64 vs 11/18, not flat); L4 NOT FIRED (HY +5 meets the credit half; worst NBIS −2.66%, raw close); legs fired still 3 (L2, L5, L4), no new consequence.** 11/20 L4 FIRED (IREN −17.97%, HY +24) re-confirmed by the multi-session run; 11/23 and 11/24 NOT FIRED. 

## §2 GATE-LIQ-069: packet pointers (crc32 2ef631e3)

→ `PROME/inbox/2026-11-27_from-LIQUID_gate069-1125-breadth-crwv.md` §1. Prior 11/24-cell grade → `PROME/inbox/processed/2026-11-25_from-LIQUID_softbank-cds-and-hy-1124-grade.md` §3.

## §2 GATE-HY-REKILL: 11/25 grade (crc32 3ae8b528)

**NOT FIRED 0 of 2 through November 25** (HY 377, first-published, graded 12:5x ET 11/27), 117 above 260; November 24 372; November 23 363. One-session +25 bp safety net not met 11/25 (+5) or 11/24 (+9). 

## §3 069 row: 11/27 DTCC full-file note (crc32 b5fb3b94)

The 11/27 DTCC full file was READ 11/27 20:26 ET: no CoreWeave trade 11/27; TERRY's WQ-745 has the latest valid 5Y 1,371 [1,326] from 16:07 ET 11/24 (packet `AGENTS/TERRY/inbox/2026-11-27_from-LIQUID_crwv-5y-1127-full-file.md`; TERRY counts sessions); a 11/30 print needs the 11/30 slices or full file. 

## §3 gate069 --since row: findings detail (reads 1 and 2) (crc32 ef9baa87)

independent read 11/27 evening = **STILL UNRESOLVED** (IMPLEMENTED · TESTED · STILL UNRESOLVED). Repair findings 1 to 3: sessions from the NYSE calendar, not from dates that carry data; a missing HY, BB or CCC cell returns INSTRUMENT-FAULT, never `None` or a dash; a `since` older than the fetched window faults every unfetched session. Decide 4 to 7 as owner (6 = five-session CCC lookback over own observations; 7 = `--since` input validation). Repaired version owes one more independent read (second of the episode). Not edited 11/27 (PROME: byte-stable for the reader). → `inbox/processed/2026-11-27_from-PROME_gate069-since-independent-read-UNRESOLVED.md`. **Read 2 (11/30 01:14 ET, code byte-identical to 60a6b6b83c): all seven open, plus two new: an empty window prints a header and zero rows with no fault line; the header says "as they stood at that date" while `ser()` reads latest-revised FRED (11/20 cell FIRED at +5 first-published, NOT FIRED at +4 revised). Include both at 12/02; tell PROME when the code changes (one read left, for the repaired version).**

## §3 crwv_cds_grade residue detail (crc32 33a9ebe8)

IMPLEMENTED · TESTED 11/29 (selftest 12 PASS; 40 of 40 live ids identical to `crwv_xfile.py` on the 11/20 to 11/29 files) · independent read 11/30 00:55 ET = DEFECT FOUND in the finality label only (no value wrong); **FINAL label DROPPED 11/30 (388533a6cd); read 3 = ACCEPT WITH RESIDUE, episode CLOSED (any change = new episode). Declared residue, 7 minor (ledger `PROME/reports/2026-11-30_overnight/reads/LIQUID_crwv_cds_grade_labeldrop_read3.md`): early-end WARN fires only before 21:00Z (files run to ~23:30Z; a partial cached copy is never re-fetched: say when a cached full-day copy was downloaded); an empty trade-date file warns only at the top; plus five more in the ledger, and read 2's ⚠️3/⚠️6. Every read PROVISIONAL by construction.**

## §3 row: October 27 publications and Brazil (CLOSED 12/01) (crc32 e2085f6f)

| **October27 publications / auction** | Read 10/29: SOFR/percentiles, first-published ICE and H.15 for 10/27 recorded (§1, §2). Brazil: Tesouro file READ 12/01 09:37 ET (HTTP 200): 10/26 buyback R$14.807B, settlement recorded 10/27; 10/27 buyback R$16.790B (10/28); no LFT auction 10/20 to 11/03 in the official file (the retained LFT: SEARCH-NOT-FOUND at the primary). CATALYSTS row 58 closable. | LIQUID; REGINALD owns REG-T-04 |

## §3 row: October HY issuance subtotal (closed 11/29) (crc32 19db24f6)

| **closed 11/29, UNMEASURED** | October HY issuance subtotal: no published October total found (SIFMA all-corporate YTD only, 11/4; HY workbook behind a contact form, an external send; 11/29 search of Octus and White & Case found none). The freeze test (L1257) reads issuance deal by deal and does not need it. Aggregate issuance is never a substitute for HY October volume. | LIQUID (closed) |

## §6 KB prose index 138-168 (crc32 a4db4fad)

(KB-LIQ-001..168; 168 = crwv_cds_grade misses ISIN-named CoreWeave rows and later-file cancels; 167 = BB widening 10/21 to 11/25 broad, HYG bonds in HYBB; 166 = DTCC cancel rows often carry no name, match cancels by ID across all rows; 165 = HYG two-date bond read with matched-start control; 164 = gate069 legs script row; 163 = DTCC UFRO dirty column matches disseminated spreads, slice prints can be cancelled; 162 = OFR repo volumes reachable free, volume not capacity; 161 = no tech-sector IG index reachable, State Street marks give one date; 160 = DTCC intraday slices give same-day CDS rows; 159 = Hertz Class B refusal; 153–157 = combination themes (WQ-622); 152 = XCCC page refusal is client-specific; 151 = ICE rows reach FRED by T+1 morning, not ~16:15; 150 = DTCC batch rows / unsigned upfronts (probe batch filter added 10/29); 147–149 = Brazil source/cash/price limits;146 = H.8 `current/h8.htm` served a 2015 release (read the dated path); 145 = NY Fed C-suffix change-versus-gross trap; 144 = ICE tier baskets fixed intramonth; 138 = the float-tie class; 139/141/142 = FRED access traps; 143 = a fail-closed check that returns before grading hides the healthy leg's ALERT).

## §2 GATE-LIQ-072: 11/24 consequence and legs note (crc32 0339946f)

Consequence taken 11/24: assessment re-opened (AI credit repricing inside an open IG market, not a seizure); HENRY + NEXUS routed via WALTER (`AGENTS/WALTER/inbox/2026-11-24_from-LIQUID_ROUTE-072-IG-fire-069-L4.md`). Legs (1)/(4) UNGRADED (SpaceX A- notes at T+345 are a relay). Superseded 11/20 grade text → `archive/status_snapshots/STATUS_rotated_2026-11-24.md` (crc32 e144579a).

## §1 Japan: H.4.1 as-of 11/25 custody and FIMA detail (crc32 05e424eb)

still no Treasury sale or FIMA borrowing visible: custody marketable Treasuries avg $2,539.9B (+$2.6B), Wednesday $2,543.5B (−$0.5B vs 11/18); FIMA repo avg $3M, Wednesday $1M (11/18 Wednesday $1M); custody is all foreign official accounts, not Japan alone (BOND); MOF monthly about 11/30 (§3). Full paragraph rotated verbatim → `archive/status_snapshots/STATUS_rotated_2026-11-24.md` (crc32 00f2dba3); evidence REPORT 2026-11-20 §4.

## §5 Funding coverage: OFR and ICI readings (limits kept in STATUS) (crc32 b625015e)

(OFR Short-term Funding Monitor API, free, Preliminary vintage; tri-party $2.301T [11/12], GCF $252.6B [11/13], DVP $2.969T [11/13]; KB-LIQ-162); a coverage read only, in no gate. Haircuts and sponsored repo remain unmeasured, and volume is not capacity. ICI money-fund assets measured through the week ended Tue 11/24 (release 11/25, read 11/29: total $7,978.9B, government $6,593.4B (+$5.0B), prime $1,224.1B (−$2.3B); fetch-summary read, sums check, verbatim UNVERIFIED)

## §3 DAEDALUS 10/8 asks row: detail (row kept) (crc32 9e838eed)

① L546 normalization implemented/tested; targeted SRF path independently verified (READ2 below), no observed260bp misgrade established. ② LIQ-072 letter precision rule for `>94` and the derived `basis <180`; LIQ-069 L2 discount curve named. ④ stranger-read items on 072 legs 1/4, 069 L2 conversion, 079 wording. Reason for deferral: this wake's scope was WQ-398 + W1 reads + drain; none is time-critical (DAEDALUS: no deadline).

## §3 CATO MEDIUM row: detail (row kept) (crc32 b0ba4e84)

targeted SRF cross-date repair independently verified October 15. Still open, as named in `inbox/processed/2026-09-18_from-PROME_cato-liquid-review-three-HIGH-findings-hy-watcher-first.md` and `reports/2026-09-22_session.md`: Euro−US composite wiring, the boot classifier against the declared HY ladder, the OBDC-vs-BIZD reversal in KB-LIQ-129 and the BROCK packet, analytical overclaims. Code repairs owe an independent read; not started 11/29. Resume text/absolute-SOFR display repairs already completed.

## §3 workbook audit row: detail (row kept) (crc32 8294987a)

ES01 FHLB percentage lacks a recoverable denominator; ES05 negative-basis sign interpretation unresolved, no operator changed. Test B GRADED 11/29 by its written rule: DECOUPLING-TOWARD-VOL (no consequence; act-on-none). Test C still ungraded and overdue: NO-DATA versus a graded read needs a look-back over 8/11 to 8/26, new work for PROME to decide (DOCKET L19). Recover existing definition authority before any re-grade or new proposal. ES02/03/04 source/read gaps retained. → `audits/2026-11-04_workbook-sweep/REPORT.md`.

## §3 Paramount row: latest read and covenant note (row and triggers kept) (crc32 388c47fe)

If crossed, say so in the PROME packet. Latest: 529 [11/9], not crossed. Covenant leverage is not a usable stress gauge (uncapped synergy add-backs, `PROME/themes/ellison/reports/2026-11-11_skydance-credit-agreement-addbacks.md`).

## §3 10/26 source follow-up row: JetBlue 10/29 detail (row kept) (crc32 b5b3d7db)

10/29: JetBlue Q3 primary (SIG-W-20261027-040) adds issuer liquidity $2.2B including a $600M undrawn facility and $250M aircraft financing EXPECTED in Q4 (not received); adviser identity and bond marks still missing; no current credit grade.

## §3 12/01 full-file row as written 16:2x ET (re-cut compactly) (crc32 db3269de)

11/30 full file READ 12/01: the 09:59 ET 5Y 1,235 clean stands (WQ-784 A exit not triggered; TERRY 099af3d024). Still PROVISIONAL: read the 12/01 file and the next two for a late cancel, and any 12/01 or 12/02 5Y (a 12/01 4Y printed 1,153 clean). **12/01 slices 1 to 590 (last event 16:22 ET, read 16:25 ET): two 12/01 5Y prints, 1,152 clean / 1,196 dirty (10:05 ET, $2M) and 1,196 / 1,241 (15:34 ET, $5M+ capped), both under TERRY's 1,200 clean; the 11/30 1,235 stands. TERRY told (bccd9c7daf; WQ-745 leg (b) condition 1 met PROVISIONALLY, letter TERRY's). Full file still owed (watcher in Will's window).** **TERRY graded 16:27 ET (1e525c3519): leg (b) FAILS on 1,196 clean, T1 did NOT fire on the 12/01 close. Follow-up to TERRY only if the full file cancels BOTH 12/01 5Y prints or shows a 12/01 5Y at or above 1,200 clean; the full-file commit gets one line to PROME either way.**

## §2 069: 11/29 memo correction note (crc32 b89c5b03)

; my 11/29 memo quoted it backwards as 'at or below 220', corrected 11/30)

## §6 swap-line file pointers (§5 owns state) (crc32 a7cb40ba)

**Swap-line tool/letter SHELVED — WITHHELD (WQ-534 B); §5 owns state:** `analysis/2026-10-08_usd-swapline-LETTER.md`, `analysis/2026-10-09_usd-swapline-WQ398-fix.md`. 

## §1 earlier-rotations pointer paragraph (crc32 a6edcfba)

**Earlier rotations (verbatim, crc32 per block):** `archive/status_snapshots/STATUS_rotated_2026-11-16.md`, `-11-17.md`, `-11-19.md`, `-11-24.md`, `-11-25.md`; the November 19/17/16 pointer paragraphs themselves → `STATUS_rotated_2026-11-24.md` (crc32 4c279790).
