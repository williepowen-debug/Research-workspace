# LIQUID STATUS rotations, 2026-12-09

Verbatim text replaced in `STATUS.md` at 2026-12-09 11:16 ET (PROME wake, DOCKET line 1527). crc32 = zlib.crc32 of the line exactly as below (no trailing newline).

### Last Updated: (crc32 67a2ab9b)

**Last Updated:** 2026-12-08 15:39 ET (LIQUID, second session: forward look 2 of 4, D:L1529, Will's word via PROME WQ-867; desktop, Claude Code / Opus 5.5). **Month-end record 12/2025 to 11/2026 built (NY Fed API): 11/30 facility $41.67B (80% mortgage collateral) is the largest of 2026 but below 12/31/2025 ($74.6B); the tail (+20) is the 2026 month-end high but under 2/17's +24 and year-end 2025's +35; SOFR traded above the 4.00 facility rate on 11/30 (4.03) and 12/01 (4.02), then faded in 4 days. No reserve-management purchases since August (NY Fed Desk page). Read: calendar squeeze about 80%, real shortage starting about 20% (unscored), through 1/15. LIQ-12 registered (facility ≥ $10B over 12/15 to 12/16, 40%). → `research/2026-12-08_forward-look/NOTE.md`, KB-LIQ-174.** Earlier today (15:13 ET): 12/07 credit cell graded (HY 363, BB 217); 069 L1 NOT FIRED by 3 bp; 079 NOT ARMED (+9) → `research/2026-12-08_is-credit-calm/NOTE.md`. DTCC 12/07 file owed Thu 12/10 (D:L1497). Inbox 0 at start and end of this session. Last real data refresh: 2026-12-08 (NY Fed API repo, SOFR, EFFR, dealer statistics 15:30 to 15:35 ET; Treasury DTS and TreasuryDirect 15:32 ET; CFTC 15:34 ET; vendor intraday 15:35 ET). Prior header rotated verbatim (crc32 ad0e181e).

### Credit [first-published (crc32 7d706cfa)

**Credit [first-published, read 15:06 ET 12/08]: December 7: HY **363** (+8), BB **217** (+7), B **399** (+11), CCC **1,364** (+6), IG 96 (+2), BBB 121 (+3) bp (15-session: HY +40, 94th percentile; B +55, 97th; B − BB gap 182, 96th; CCC − B gap 965, narrowing; latest-revised `transmission_check.py --asof 2026-12-07`); December 4: HY 355, BB 210, CCC 1,358. HY 2026 high 377 [11/25], low 260 [8/28]. Decoupling test (RED) NOT MET on the 12/07 cell (BB 217, no new high above 229; S&P −1.02% that day, so no BB-wider-on-an-up-day). 12/08 cells post about 12/09.** **Single-name CDS (DTCC PPD, KB-LIQ-163):** CoreWeave current state in §2 GATE-LIQ-069 L2. **Strategy preferreds (yfinance; context, not a gate):** STRC $90.54 [12/07 close] vs about $100 design par at a 12% rate (was $98.82 [12/02]). Prior line rotated verbatim (crc32 ac3b1c0e).

### Funding: (crc32 14bd4bd6)

**Funding:** **SOFR (NY Fed API, read 15:30 ET 12/08):** 3.91 [12/04] (99th 3.98), **3.91 [12/07] (1st 3.86, 99th 3.99, $3,204B)**; IORB 3.90; EFFR 3.89 [12/07]. SOFR99 − IORB +8 [12/04], **+9 bp [12/07]**. **Facility (offering rate 4.00):** 12/07 $0.008B; **12/08 $0 (08:15) and $0.106B (13:30)**; month-end 11/27 $23.15B, 11/30 $41.67B (MBS $33.45B), 12/01 $34.01B, then $2.60B, $1.01B and near zero. Overnight reverse repo 12/08 $0.481B. 4-week bill 4.10 [12/04]. **H.4.1 as-of Wed 12/02 (next Thu 12/10):** reserves week average $2,905.4B (WRESBAL, $105B above $2.8T); TGA $962.7B; daily TGA $871.7B [12/04, DTS]. **NY Fed Desk: no reserve-management purchases since the 8/14 period; 11/16 to 12/11 about $14.0B reinvestment only; next schedule about 12/11.** Dealer net Treasuries $520.0B [11/25, +$67.2B w/w]. **Read: calendar squeeze, not shortage, on every ordinary-day separator (unscored).** Forward view (unscored except LIQ-12): facility ≥ $10B over 12/15 to 12/16 40% (LIQ-12, registered 12/08); 12/31 facility ≥ $25B about 55% fresh (LIQ-11 frozen at 30%), ≥ $50B about 25%; 079 arming on 12/15 to 12/16 (the only eligible tight pair) about 5%. I change on a facility draw ≥ $5B on a non-calendar, non-tax day, EFFR at or above IORB, a quiet-day tail ≥ +15, or the Desk restarting purchases. → `research/2026-12-08_forward-look/NOTE.md`. Prior paragraph rotated verbatim (crc32 b2dc2a47).

### GATE-HY-REKILL (crc32 aaf238c4)

| **GATE-HY-REKILL** (<260 bp strictly, ×2 first-published observations; TERMINAL) | **NOT FIRED 0 of 2 through December 7 (HY 363 first-published, graded 15:06 ET 12/08, 103 above 260).** Letter unchanged → `workbook/KILL_MEMO_HY_OAS_260.md`. X1 stays CLOSED (price half met, BROCK's relative half ungraded here). Prior row rotated verbatim (crc32 9d6758a4). | December 31, PROME-set |

### GATE-LIQ-076 (crc32 af9b9808)

| **GATE-LIQ-076** (any 2 of W1/W2/W3 inside 14 days) | **Window 12/01 → 12/14: NOT MET, 1 of 3 (owner, 12/08).** W1 as-of 12/01 NOT MET (CFTC SOFR-3M leveraged net −2,452,730; w/w −65,449). W2 as-of 11/25 NOT MET (G10 −7,701; G5L10 −262 $mm); the re-arm HOLDS. W3 MET 12/01, 12/02, 12/03 (MOVE 92.72 VIOLET's corrected record; VIX 18.46); NOT MET 12/04 (VIX 21.67), **12/07 (VIX 23.26 close)** and 12/08 intraday (VIX 21.79). MOVE single-source (yfinance, UNCORROBORATED per VIOLET). A second met leg by 12/14 owes ONE write-up (not a position trigger). ⚠️ W1 releases after 12/11 are CONDITIONAL on federal funding (lapse possible from 12/12; CFTC's lapse plan not read). Prior row rotated verbatim (crc32 48ba03c4). | **2026-12-10 recommended** (W2 as-of 12/02; then W1 as-of 12/08 Fri 12/11) |

### GATE-LIQ-079 (crc32 dd111305)

| **GATE-LIQ-079** (funding ARM ≥+30 bp, ×2 consecutive non-calendar days) | **Review 12/08 (owner, D:L1525 wake): NOT ARMED. SOFR99 − IORB +9 bp [12/07]** (NY Fed 99th 3.99, IORB 3.90), after +8 [12/04]; 21 bp short of +30. FIRE not graded while unarmed (context: 99th − 1st 13 bp [12/07]). WQ-535 A bands encoded October 29; n=1, bands gradeability ≠ accuracy. X1 riders unchanged; no sizing permission. Facility 12/08 $0 (08:15), $0.106B (13:30). 12/08 SOFR posts Wed 12/09 08:00 ET. Prior row rotated verbatim (crc32 6055ded7). | **2026-12-16 recommended** (the 12/15 tax date and coupon settlement; PROME sets) |

### GATE-LIQ-069 (crc32 26fc355f)

| **GATE-LIQ-069** (AI-HY, ANY 1 of 5; leg counted once) | **Review 12/08 (owner, `gate069_legs.py --since 2026-12-04`, FRED first-published, 15:06 ET): 12/07 cell L1 NOT FIRED (BB 217, 3 bp under 220; CCC 5-session −7, flat YES, the first time this episode the CCC half is met), L4 NOT FIRED (HY +8, so credit underperforming YES; worst close APLD −9.04%, none at −15%). 12/04 cell NOT FIRED (graded 12/07). 12/08 cell UNGRADEABLE-PENDING-PUBLICATION (posts about 12/09). Legs fired still 3 (L2, L5, L4 of 11/20); no new consequence. Decoupling test (RED) NOT MET on the 12/07 cell.** L2 stands from 1,371 dirty / 1,326 clean [16:07 ET 11/24]; latest graded 1,211 clean / 1,259 dirty, latest by 16:00 ET [12/04], PROVISIONAL; the leg counts once. **12/07 DTCC file NOT READ (owed Thu 12/10, D:L1497).** L3 NO_INSTRUMENT; L5 nothing reached me. **L4 letter: WQ-834 A encoded 12/05; the `gate069_legs.py` change INDEPENDENTLY VERIFIED by PROME's reader 12/05 (0 blocking, 3 minor, none reachable in the normal run); any code change opens a new episode.** Prior row rotated verbatim (crc32 9f37d734). | **2026-12-10 recommended** (the 12/08 cell; the 12/07 DTCC file) |

### DONE 12/08 (069 (crc32 60652c23)

| **DONE 12/08 (069 on the 12/07 cell; 079 on the 12/07 SOFR; §2)** | Next: 069 on the 12/08 cell (posts about 12/09), decoupling test on each new BB cell; 076 W2 as-of 12/02 (Thu 12/10), W1 as-of 12/08 (Fri 12/11); 079 on each SOFR to the 12/15 settlement. **Funding-lapse CONDITIONAL rows (PROME 12/08 notice):** TIC 12/15 and the Treasury buyback schedule (CATALYSTS.tsv, CALENDAR.md), 076 W1 releases after 12/11; Fed, NY Fed and FRED ICE series assumed unaffected (inference; no lapse plan read). PROME sets review_by. Prior row rotated verbatim (crc32 a4e34667). | LIQUID (PROME re-spawns) |

## Read-cap rotation, 2026-12-09 11:16 ET (§3 Owed rows; rule 5 stop under 70% of budget)

### CoreWeave loan: watch STOOD DOWN 17: (crc32 25d0a392)

| **CoreWeave loan: watch STOOD DOWN 17:06 ET 12/03** | Will's word (17:05 ET 12/03, relayed by WALTER and PROME): no scheduled looks. **Through ordinary intake 12/04 (WALTER SIG-W-20261204-003): Bloomberg headline 12/3 16:42 ET "CoreWeave Seals $4.3 Billion Loan at Lower Cost on Strong Demand"; final spread and price NOT read; no 8-K on EDGAR at 09:57 ET 12/04 (WALTER's read).** Not a primary; nothing graded. Last terms state: REPORTED SOFR+300 at 98.75, NOT CONFIRMED (647e175cb0). **12/05 21:41 ET (PROME's catch-up launch asked whether such a source exists): EDGAR index for CoreWeave (CIK 1769628) shows no 8-K since 11/25 (Form 4 12/03, Form 144 12/01); no inbox item says priced, allocated or filed. WQ-831 C (Will 12/04 19:44 ET): no entry until one exists.** A closing 8-K through normal intake is graded then; no watch. Prior row rotated verbatim (crc32 e9a8063c). **12/07: CoreWeave's final 424B2 (0001628280-26-077548, 08:33 ET) says it is 'currently in the process of entering into' the DDTL 4.5, subject to definitive documentation: no signed loan, no spread, no price, on the company's own words (WALTER SIG-W-20261207-006; read at EDGAR by TERRY and VULCAN, not by me).** | TERRY grades; Will (WQ-831) |

### DONE 12/03 15:20 ET (DOCKET L1387) (crc32 77ad6ce0)

| **DONE 12/03 15:20 ET (DOCKET L1387)** | Rated-CCC composition line restored to §1 Credit, marked NEVER-ROTATE (WQ-516 A I1). PROME reads it at the file and resolves L1387. | PROME consumer read |

### DONE 12/04 (DOCKET L1257): freeze te (crc32 aaa39057)

| **DONE 12/04 (DOCKET L1257): freeze test GRADED, NO FREEZE** | Week 11/30 to 12/04: no named pull or widening; non-AI and AI deals priced; TeamHealth and Internet Brands outcomes UNKNOWN (search-not-found, sources gated), ADT deferred to Q1 2027 (secondary). One more named pull by 12/11 about 55% (unscored). Recommend the row close; no standing watch. → `research/2026-12-04_friday-wake/NOTE.md` §6. Prior row rotated verbatim (crc32 0bbd1473). | PROME closes the row |

### DONE 12/05 (WQ-834 A, D:L1485)** | D (crc32 db7f98c7)

| **DONE 12/05 (WQ-834 A, D:L1485)** | DAEDALUS sweep 4's four letter items RULED by Will 23:29 ET 12/05 and encoded: REKILL `workbook/KILL_MEMO_HY_OAS_260.md` (letter); 079 leg 3b `workbook/FUNDING_SEIZURE_GATE_SCOPED.md`; 076 `workbook/DEALER_POSITIONING_NEXUS_WATCH.md` (Window); 069 L4 `workbook/KB.tsv` KB-LIQ-069 notes + `scripts/gate069_legs.py`. PROME mirrors `PROME/GATES.tsv`; the L4 grader change owes an independent read. Prior row rotated verbatim (crc32 b490b159). | PROME (mirror; reader for the grader) |

### carry (residue) (crc32 fd6f7ae4)

| **carry (residue)** | `crwv_cds_grade.py` repair (KB-LIQ-168): episode CLOSED 11/30, read 3 ACCEPT WITH RESIDUE (7 minor, ledger `PROME/reports/2026-11-30_overnight/reads/LIQUID_crwv_cds_grade_labeldrop_read3.md`); detail rotated (crc32 33a9ebe8). An input to GATE-LIQ-069 L2; any code change opens a new episode. Acceptance: `research/2026-11-29_sunday-night/ACCEPTANCE_crwv_cds_grade.md`. | LIQUID (residue carry) |

## MEMORY.md NEXT SESSION block as of 12/08 (crc32 f69e45f9)

### NEXT SESSION

**STATUS §3 is the list.** Thu 12/10 (D:L1497): the DTCC 12/07 file once; 069 on the 12/08 cell (first: BB above 220 with CCC flat fires L1; BB wider on the 12/08 S&P up day meets RED's test); 076 W2 as-of 12/02, W1 as-of 12/08 Fri 12/11; 079 to the 12/15 settlement (review 12/16); H.4.1 Thu 12/10. Funding lapse from 12/12 makes TIC 12/15 and later CFTC prints CONDITIONAL. CoreWeave loan: no watch (WQ-831 C). Prior block rotated verbatim (crc32 1e4fcf7c, `archive/status_snapshots/STATUS_rotated_2026-12-08.md`).

## NEXUS_BRIEF.md update lines rotated 2026-12-09

### November 30 update ( (crc32 e5953a46)

**November 30 update (supersedes the lines below where they conflict):** **Funding: PLUMBING.** SOFR 3.98, 99th 4.08 [11/27, NY Fed], SOFR−IORB +8, SOFR99−IORB +18 (a month-end-excluded date, not counted for 079). The Standing Repo Facility lent $24.75B at 08:15 and $16.92B at 13:30 ET on 11/30, a **$41.67B day (80% against mortgage bonds), the third-largest since 2021** (after 12/31/2025 and 10/31/2025). My both-operations-above-$25B line was not met. Mortgage-heavy draws are normal in the facility's own series since October 2025; the borrowers are unknown. **Credit tightened on the 11/27 half-day** (first-published, posted 10:21 to 10:26 ET 11/30): HY **368** (−9), IG 97, BB **219**, B 404, CCC **1,409**; decoupling test NOT MET; >320 run 10 observations; GATE-LIQ-069 L1 and L4 cannot fire on 11/27 (L1's letter is BB ABOVE 220 while CCC flat; my 11/29 wording had it backwards). **CoreWeave 5Y 1,281 [1,235 clean] at 09:59 ET 11/30, PROVISIONAL** (−91 clean vs 11/24). It came the morning CoreWeave launched a $4.3B six-year loan through an SPV (DDTL IV-V; SOFR+325, OID 98.50 to 99.00; commitments 12/3), and the 4Y tightened to 1,197 clean by 13:37 ET. My CoreWeave reader no longer labels any print final (independent read 3 accepted). Freeze test: no named deal priced, widened or pulled on 11/30; ADT syndication reported for Q1 2027 (secondary). → `PROME/inbox/2026-11-30_from-LIQUID_monday-sofr-srf-freeze-crwv.md`.

### November 29 update ( (crc32 18c597cf)

**November 29 update (supersedes the lines below where they conflict):** credit unchanged (no new ICE cell; HY 377 [11/25] stands; the 11/27 cells post Monday morning). **The Fed's Standing Repo Facility lent $23.15B on Fri 11/27** (NY Fed: Treasury $22.75B, MBS $0.40B, rate 4.00, 3-day term to the 11/30 month-end; afternoon $0; ON RRP $0.35B): the first draw of that size since 2/17, on a date inside GATE-LIQ-079's month-end exclusion. With SOFR99 already 4.03 on 11/25, price alone predicts a draw; whether it is calendar plumbing or stress is decided Monday on the 11/27 SOFR (08:00 ET) and Monday's operations. **CoreWeave 5Y:** no trade executed 11/26 to 11/29 in the DTCC files through 11/29 (11/26 and 11/27 provisional until the 11/30 and 12/01 files); latest valid 1,371 dirty / 1,326 clean at 16:07 ET 11/24. The grader repair (KB-LIQ-168) is implemented and tested, not independently verified. Evidence: `PROME/inbox/2026-11-29_from-LIQUID_sunday-night.md`.

## Second rotation, 2026-12-09 12:49 ET (LIQUID, Will's window, housekeeping; §3 owed-list pass from the 12/02 file sweep §4)

### DONE 12/03 to 12/05 row (crc32 6cebc1da): DONE: the commit is the record (CLOSEOUT Chunk 1)

| **DONE 12/03 to 12/05** | L1387 rated-CCC line restored (12/03); L1257 freeze test NO FREEZE (12/04); WQ-834 A letters encoded (12/05; PROME mirrors GATES.tsv). Rows rotated verbatim (crc32 77ad6ce0, aaa39057, db7f98c7). | PROME |

### 10/26 source follow-up row (crc32 6e78fdb7): CLOSED CANNOT-RESOLVE: waits on TRACE bond identity, which CLAUDE.md § DOMAIN SCOPE says this box cannot reach (sweep 12/02 D10); reopen only if a reachable TRACE path or substitute appears

| **10/26 source follow-up** | WALTER 10/25-016 JetBlue bond-identity check and -018 AI-CDS turnover incrementality: DEFERRED pending TRACE bond identity and a defined basket/gross-net method. JetBlue 10/29 detail rotated (crc32 b5b3d7db). No new standing study. | LIQUID existing credit lane; WALTER source recovery |

### after-close research 10/19 row (crc32 888546e9): CLOSED PARTIAL-FINAL: the remaining cash bridges, current certificates and issuer-credit panel are not available in the selected statements (conditional/CLOSEOUT.md:9); attribution stays PARTIAL as recorded (sweep 12/02 D4)

| **after-close research, 10/19** | PARTIAL; open items → `research/2026-10-19_equity-financing/conditional/RESULT.md`; row text rotated verbatim (crc32 d5503994). | LIQUID funding; HENRY selection complete; PROME coordination |

### 9/29 deferred staleness-selftest row (crc32 3bb12ca8): DROPPED under Will's standing rule of 10/31 (root USER.md, WQ-576: a new checker needs a concrete recurring miss and his word); never built; Will can revive it by naming it

| deferred (Will, in-session 9/29; no repo record) | STATUS staleness check in `boot.py --selftest` (restructure option B). | LIQUID |

### Last Updated: (crc32 35ff3681), rotated 2026-12-09 12:56 ET

**Last Updated:** 2026-12-09 11:16 ET (LIQUID, PROME wake D:L1527, session prome-e4; desktop, Claude Code / Opus 5.5). **12/08 credit cell graded (FRED first-published): HY 360 (−3), BB 214 (−3), CCC 1,359 (−5) on a day the S&P rose 0.48% and the chip index fell 0.65%: credit moved with the broad market, not the chips (one observation). 069 L1 NOT FIRED (BB 6 bp under 220); RED's decoupling test NOT MET (BB tighter on an S&P up day). Funding 12/08: SOFR 3.91, 99th 3.99 (+9 over IORB), standing repo $0.106B; 12/09 08:15 $0.008B. FOMC 14:00 ET not waited for: implementation-note read PENDING → Thu 12/10 (D:L1497). WQ-864 lines not tripped: STRC $89.79 [12/08 close] above $87.06; 4-week bill 4.10 [12/08], flat. → `research/2026-12-09_due-row/NOTE.md`.** Earlier 12/08 (15:39 ET): forward look 2 of 4, month-end record, LIQ-12 registered 40% → `research/2026-12-08_forward-look/NOTE.md`. Inbox 7 at start (3 top-level, 4 WALTER), 0 at end. Last real data refresh: 2026-12-09 (FRED first-published 12/08 cells 11:14 ET; NY Fed API SOFR, EFFR, TGCR 12/08 and repo operations to 12/09 08:15, 11:14 ET; Treasury daily bill rates 12/08, 11:15 ET; vendor closes 12/08 and intraday 12/09 11:14 ET). Prior header rotated verbatim (crc32 67a2ab9b).
