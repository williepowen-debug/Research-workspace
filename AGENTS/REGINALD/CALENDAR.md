# REGINALD CALENDAR

**Last Updated:** 2026-11-30 00:22 ET: organisation pass (Will 00:20 ET). New § THIS WEEK is the single home for this week's dated items; past and done rows moved verbatim to `archive/CALENDAR_rotation_2026-11-30.md` BLOCKS C26 to C33. No date, level or consequence changed.

---

## THIS WEEK (Mon 11/30 to Fri 12/04, Eastern time): the only home for these dates

| When | What | What each outcome means | Source / rule |
|---|---|---|---|
| Mon 11/30, 08:00 | SOFR for Fri 11/27, `REG-T-08` (SOFR−IORB above +15bp on 3 consecutive prints) | Above +15: run 1 of 3. Otherwise the run stays 0 (last +5 [11/25]) | NY Fed via FRED; STATUS § THRESHOLD STATUS |
| Mon 11/30, morning | FRED high-yield cell for 11/27 | Logged. It is graded for the `REG-T-04` exit in my **12/01 row**, not on Monday (Will 11/29). The exit needs 5 consecutive sessions at or under 330; the run is 0 now (372 [11/24], 377 [11/25] both above). 11/27 at or under 330 would make the run 1; above keeps it 0. Before any non-zero count: check CSC's grace period (~12/16) and the 11/30 month-end index rebalance | FRED `BAMLH0A0HYM2`; `registry/NOTES.md` |
| Mon 11/30 | `REG-06` EDGAR scan for a WAL or EGBN capital raise (424B, S-1/S-3/S-4, 8-K 3.02) | An equity raise counts; sub-debt is flagged to Will | § PREDICTION INSTRUMENT DATES; `registry/NOTES.md` §REG-06 |
| Mon 11/30 | GENIUS Act: Fed comment period closes (D:L799; FR 2026-19860, Docket R-1899) | Logging only. Whether the Fed keeps the affiliate presumption is known only at a final rule (date unknown). Interim Q3 deposit-mix check done 11/29: flat | KB ML-REG-348 |
| Mon 11/30 | EGBN loans mature: $88.5M + $53.0M | Not visible until the Q4 release (~late Jan 2027) | § LATER, EGBN maturity-wall row |
| **Mon 11/30, 16:00 settled close** | **United Fidelity leg 8, the first market test.** Tests T1 to T4 below | Any of T1 to T4 = transmission, each with its own consequence in the test table below. Packet to TERRY only if T1 or T2 fires or is within reach (as told to TERRY 11/29); T3 is a 🔴 alert to all desks; T4 is read and routed. Every result goes in my PROME packet. A KRE gap over 3 points with no deposit cause = UNATTRIBUTED, re-read Tuesday. Anything else = none (my projection about 80% none) | `reports/2026-11-29_preopen-UF-legs/REPORT.md` §4 |
| Mon 11/30, 16:00 settled close | `REG-T-02` WAL exit count (≥$81.90 on 3 consecutive closes) | Count goes in the log; WAL was $71.38 [11/27] | `registry/REG_T02_EXIT_LOG.tsv` |
| Tue 12/01, morning | FRED high-yield cell for 11/30 | The next session for the same run, graded in the same 12/01 row: at or under 330 extends a run, above resets it to 0 | FRED |
| Wed 12/02, close | T2 window (3 sessions from Monday) ends | Basket down 2% or more = bank credit participating | report 11/29 §4 |
| ~Thu 12/03 (not confirmed), or whenever posted | Leg 1: FDIC purchase agreement, bid summary, First Citizens 8-K | Should explain ~$2.2B of the ~$2.6B asset discount not covered by Q3 charge-offs | FDIC failed-bank page; SEC CIK 798941 |
| Fri 12/04 | Fed H.8 (small-bank borrowings, deposits) | Descriptive; levels → STATUS | Fed H.8 |

**Monday's transmission tests (letter from report 11/29 §4, unchanged):**

| # | Test, at Monday's settled close | Consequence |
|---|---|---|
| T1 | KRE's 11/27 → 11/30 return more than 3 percentage points below SPY's, **and** deposits or funding named as the cause (issuer, regulator or reported news) | opens the plan's spread branch; logging, no gate |
| T2 | the 10-name bank preferred basket (ZIONP, WAL-PA, OZKAP, VLYPO, VLYPP, CFG-PE, HBANL, HBANM, KEY-PI, TFC-PR) down 2% or more over a 3-session window while HY is still wide | BANK-ABSENT flips to bank credit participating; window completes Wed 12/02 |
| T3 | KRE closes under $60 (−14.7% from $70.35 [11/27]) | `REG-T-01`, 🔴 to all desks |
| T4 | a second failure; an FDIC, OCC or Fed action on another bank; a listed bank naming exposure to Pedcor or Birge & Held; or a small bank disclosing deposit outflows | read and route; no gate |

Reference closes, Fri 11/27 half session: KRE $70.35, SPY $728.32, IWM $273.79, WAL $71.38, OZK $49.37, FLG $10.75 (Yahoo via `market.py`, single witness).

---

## RECURRING

| Frequency | Event | What to Check | Threshold / Signal |
|-----------|-------|---------------|-------------------|
| Weekly (Thu) | Initial claims | LABOR-owned weekly print | >300K = all ORANGE banks → RED. **Levels live in `STATUS.md` §THRESHOLD STATUS only** (not restated here; the 11/29 reader sweep found this cell two prints stale). Prior level history rotated verbatim → `archive/CALENDAR_rotation_2026-10-22.md` BLOCK C7, crc32 `9f26c933`. |

## ⛔ JULY 2026 — ALL ROWS FIRED AND GRADED; ROTATED 2026-09-02

*9,804 B, verbatim + contiguous, crc32 `213aa875` → `archive/CALENDAR_july_2026-09-02.md`.* CPI 7/14 · CFG 7/16 · ZION 7/20 · WAL 7/21-22 · OZK 7/21 · EGBN 7/22 · monoline · HBAN 7/23 · the 4-name FL small-tier watch-card · the ~Aug 10-Q legs. **Grades are canon in `reports/`, never here.**

*Historical notes rotated 2026-10-22 → `archive/CALENDAR_rotation_2026-10-22.md` BLOCKS C11 `90b0d5d7` · C12 `b6c2ab65`. Permanent facts kept: CMA is no longer a standalone KRE constituent (re-point to FITB; merger closed 2026-02-01); the CRMT 9/7 and CMA cutover outcomes were never asserted. *

---

## Q3-2026 BANK EARNINGS DATES — canonical date list (read by `scripts/earnings_countdown.py`)

*Added 2026-10-09 (Will's bounded repair pass: the countdown had a hand-typed April list). **A date moves HERE first.** The §LATER rows below record how each date was verified on 10/7 and are not re-edited. `CONFIRMED` = issuer-announced; `NOT-ANNOUNCED` = the date shown is an ESTIMATE and is printed as one. The script checks each Day against its Date and refuses the table (rc 2) on any malformed row. Question = Will's 10/9 priority: Q1 funding × nonbank draws · Q2 CRE recognition · Q3 AMTB non-CRE credit · FL = frozen FL-rail frame · ctx = context.*

<!-- reginald:earnings-dates:begin -->
| Ticker | Date | Day | Timing | Status | Question | Source |
|---|---|---|---|---|---|---|
| CFG | 2026-10-16 | Fri | pre-open (time inferred); call 09:00 ET | CONFIRMED | Q1 | CFG IR 9/10; BROCK at issuer 10/9 (SIG-W-20261009-010) · ✅ PRINTED 10/16 (8-K acc 0000759944-26-000206); WQ-318 graded INCONCLUSIVE → `reports/2026-10-16_due-rows_CFG-Q3-grade_Nano_REG-T-03.md` |
| MTB | 2026-10-16 | Fri | pre-open | CONFIRMED | ctx | BROCK at issuer 10/9 (SIG-W-20261009-010) · ✅ RELEASE READ10/20 → `reports/2026-10-20_reported-bank-earnings-catchup.md` |
| ZION | 2026-10-19 | Mon | release dated 10/19 (exact timing not verified) | CONFIRMED | ctx | ✅ PRINTED (8-K acc 0000109380-26-000125); NCO 0.02%, classified 3.40%; rank 1 unchanged → reports/2026-10-22_catchup/REPORT.md §5 |
| WAL | 2026-10-19 | Mon | after close; call Tue 10/20 12:00 ET | CONFIRMED | Q1 Q2 | Business Wire 10/6 (issuer text) · ✅ RELEASE READ10/20; WQ-318 INCONCLUSIVE; call SECONDARY read10/20;filing F3/N pending → reports/2026-10-20_backlog-followthrough.md |
| OZK | 2026-10-20 | Tue | after close; call Wed 10/21 08:30 ET | CONFIRMED | Q1 Q2 | PRIMARY Q3 READ10/20; Boston failed sale/foreclosure;WQ318 INCONCLUSIVE;call/10-Q pending → reports/2026-10-20_backlog-followthrough.md |
| EGBN | 2026-10-21 | Wed | after close; call Thu 10/22 10:00 ET | CONFIRMED | Q1 Q2 | EagleBank IR 10/7 · ✅ PRINTED (8-K acc 0001050441-26-000110); deck read10/22, Prince George's→nonaccrual → reports/2026-10-22_catchup/REPORT.md §4 · ✅ 10-Q READ 11/06 → reports/2026-11-06_VLY-EGBN_10Q_reads.md §2 |
| BKU | 2026-10-21 | Wed | before open; call 09:00 ET | CONFIRMED | FL | Business Wire 9/22 (repost) · ✅ PRINTED (acc 0001504008-26-000088); FL 8-K cell HOLDS → catchup §2b · ✅ 10-Q READ 11/06: **MIXED FINAL** (primary TRANSMITS alone) → reports/2026-11-06_BKU_10Q_FL-frame-final.md |
| SSB | 2026-10-21 | Wed | after close; call Thu 10/22 09:00 ET | CONFIRMED | FL | 8-K 7.01 acc 0001193125-26-411326 · ✅ PRINTED (acc 0001193125-26-427824); REG-27 0.57% not met, OPEN; FL HOLDS provisional → catchup §2 |
| VLY | 2026-10-22 | Thu | before open; call 08:30 ET | CONFIRMED | ctx | GlobeNewswire issuer notice10/7, rechecked10/13 · ✅ PRINTED (acc 0000714310-26-000045); L521 checkpoint: early flag strengthens → catchup §3 · ✅ 10-Q READ 11/06 → reports/2026-11-06_VLY-EGBN_10Q_reads.md §1 |
| HBAN | 2026-10-22 | Thu | before open (8-K accepted 06:19 ET) | CONFIRMED | ctx | ✅ PRINTED (8-K acc 0000049196-26-000084); NAL +6.8%, NCO 0.31% → reports/2026-10-22_catchup/REPORT.md §1d |
| AMTB | 2026-10-22 | Thu | after close; call Fri 10/23 09:00 ET | CONFIRMED | Q3 FL | AMTB IR 9/30 · ✅ PRINTED (8-K acc 0001734342-26-000084); FL frame AMTB **HOLDS final** (CRE-NOO NAL $4.7M; classified −22%) → reports/2026-10-23_boot/REPORT.md §2b |
| CUBI | 2026-10-22 | Thu | after close; call Fri10/23 09:00 ET | CONFIRMED | Q1 | Customers issuer 10/13 notice · ✅ PRINTED (8-K acc 0001488813-26-000100); WQ-318 INCONCLUSIVE; ✅ N MET 11/07, Memo 10b+10c $3,595.6M → $4,037.5M (+12.3%), row stays INCONCLUSIVE, no F leg → reports/2026-11-07_call-report-run/REPORT.md §5 |
| FLG | 2026-10-23 | Fri | approximately06:00 ET; call08:00 ET | CONFIRMED | Q2 | Flagstar issuer 10/9 notice · ✅ PRINTED (8-K acc 0000910073-26-000080); CRE top-3 lines: 0 of 4 readable met, 2 at 10-Q → reports/2026-10-23_boot/REPORT.md §2a |
| SBCF | 2026-10-27 | Tue | after close; call Wed 10/28 10:00 ET | CONFIRMED | FL | SBCF IR 10/5 · ✅ PRINTED 10/27 (8-K acc 0001628280-26-067572); FL 8-K cell HOLDS (2.90% vs ≥3.20%), HOLDS-PENDING-P → reports/2026-10-28_boot/REPORT.md §2 |
| CCB | 2026-10-29 | Thu | pre-market (per CARL 10/28; issuer notice not checked) | NOT-ANNOUNCED | ctx | CARL `AGENTS/CARL/research/2026-10-28_sweep/WQ228_Q3_sources.md` · BaaS: Bluevine deposits (~$447M [9/25]) and partner concentration |
<!-- reginald:earnings-dates:end -->

## PREDICTION INSTRUMENT DATES (named 2026-10-10; canonical text → `workbook/PREDICTIONS.tsv` Notes + `registry/NOTES.md`)

| Date | Row | Read |
|---|---|---|
| **Wed10/21 after close; quarterly throughQ2-2027** | **REG-27 (SSB),15%, WQ-454.REG27 APPROVED10/21** | EX-99.1 NPL/period-end loans **≥0.70%** at any print; FALSE if none throughQ2-2027. Thin base0/5, prior0.54%. Grade release,confirm10-Q. REG-07 stays VOID/unscored |
| **Q4-2026 releases (~late Jan 2027) → 10-K deadlines Mon 2027-03-01 (VLY) · Tue 2027-03-16 (EGBN)** | **REG-28 (EGBN, 65%) · REG-29 (cohort NCO, 45%) · REG-30 (VLY, 60%)**, Will-approved 10/22 | REG-28: ≥3 of 4 Q4 criticized maturities still held at 12/31 · REG-29: ≥4 of 6 banks' Q4 NCO above Q3 · REG-30: VLY non-accrual ≥ $511.4M. Letters + MECE bands → `workbook/PREDICTIONS.tsv`; dates → `registry/PREDICTION_RESOLVE_BY.tsv`. First live checkpoint: EGBN 10/27 maturities (REG-28) |
| **~~Sat 10/31~~ ✅ · Mon 11/30 · Tue 2027-01-05 (final)** | `REG-06` (WAL / EGBN capital raise) | EDGAR submissions scan: 424B, S-1/S-3/S-4, 8-K 3.02. Equity counts; sub-debt is flagged to Will. Scan 10/10 (7/1–10/9) = none · **Scan 10/31 (10/9–10/31) = none** (`registry/NOTES.md` §REG-06) |
| **PFBC 10-Q ✅ 11/09 · BKU 10-Q by 11/9 · window to 12/29** | `REG-31` PFBC aging 40% (✅ RESOLVED TRUE 11/11) · `REG-32` BKU cells 72% (✅ RESOLVED FALSE 11/06) · `REG-33` WAL ≥$81.90 ×3 30% · `REG-34` HY >350 ×3 25% (WQ-596); `REG-36` HY >350 ×3 by Fri 12/11, 30% (registered 11/19; superseded 11/19 13:39 ET; **VOID 11/20, Will WQ-722, encoded 11/23, no grade**) → **`REG-37`, same call and 30%, the scored version, resolve-by Mon 12/14**; **✅ RESOLVED 11/24: HY 352, 376, 363 [11/19, 11/20, 11/23] fired REG-T-04; REG-37 and REG-34 TRUE** (REG-34's near-miss exception not engaged); REG-T-04 exit ≤330 ×5 counts from HY [11/24]: run 0 through 11/25 (372, 377; graded 11/27); `REG-35` VLY K161+K162 ≥ $95.0M at 12/31 70%, Resolve_By 2027-03-01 | Letters → `workbook/PREDICTIONS.tsv`; dates → `registry/PREDICTION_RESOLVE_BY.tsv` |
| **~~Q3 QBP~~ ✅ read 11/25 (pub 11/24) · ~late Feb 2027 (Q4 QBP)** | `REG-03` (recognition wave) | FDIC QBP industry CRE NCO rate Q3 or Q4 ≥ 1.5× Q2, as printed; via CREED (L514). FALSE if not met by the Q4 QBP. **Q3: 0.1406% → 0.1992% = 1.417×, NOT MET; United Fidelity carries most of the rise (ex 1.08×, INFERRED). Open to Q4** (PREDICTIONS Notes) |

## LATER (forward catalysts — OZK-primary, REGINALD info)

*Six resolved / past rows (WAL Barclays chat 9/16 · FOMC 9/16 · KRE $60P Sep-30 sold-and-rolled · CRMT 9/9 · WAL Sep-18 expiry · WAL Q3 date announcement 10/6) → `archive/CALENDAR_rotation_2026-10-10.md` BLOCKS C1 `0b269ca9`, C2 `124e9854`, C3 `ee8298e4`, C4 `6a2c00cf`, C5 `f3dee7be`, C6 `57f797b9`.*

| Date | Event | What to Check | Threshold / Signal | Who Cares |
|------|-------|---------------|-------------------|-----------|
| **Weekly: H.4.1 Thu, H.8 Fri** (next H.8 Fri 12/04) | WEEKLY FUNDING | Small-bank borrowings, deposits, discount-window primary credit: current levels in `STATUS.md` § THRESHOLD STATUS only | Descriptive, no registered line. Prior row with its 10/28 and 11/04 cells → `archive/CALENDAR_rotation_2026-11-30.md` BLOCK C28 | REGINALD; LIQUID via WALTER |
| **Wed 12/16 23:59 ET** (extended Fri 11/13 from 11/16; Fed bcreg20261113a, OCC nr-ia-2026-100) → read from Thu 12/17 | **Third-party risk guidance comments close (OP-1881 interagency; OP-1880 Fed community-bank guide); D:L798** | Full comment file: Fed and FDIC pages (read through 11/17: 67 + 24 letters); the ABA/BPI/CBA/ICBA substantive letter; any bank naming a core vendor or a dependence figure; any agency word on agentic-AI access. regulations.gov attachments are blocked to automation, do not work around | Logging, not scoring (`bank-vendor-breaches`, KB ML-REG-305). regulations.gov and the FDIC table showed the old date on 11/17: check an agency release before dating a close | REGINALD; GIBBS own leg |
| **Q4 release ~late Jan 2027 (ESTIMATE) · 12/31 Call Report** | 🟡 **SBCF (Seacoast) after the November floods** (CORAL's five counties: Brevard, Indian River, St. Lucie, Martin, Palm Beach) | County loans NOT DISCLOSED; HMDA 2025 31.3% of residential originations and SOD 35.68% of deposits in the five; Brevard smallest. Check: any storm or flood provision named, residential or CRE 30–89 past dues at 12/31, a federal flood declaration naming Martin, Palm Beach or St. Lucie. **✅ MET 11/24: DR-4956 declared 11/24 (OpenFEMA read 11/25 09:08 ET): Martin and Palm Beach individual + public aid, St. Lucie individual aid; also Brevard, Indian River, Okeechobee, Hardee (KB ML-REG-326). Live checks now: storm provision named at the Q4 release, 12/31 past dues.** (11/19 and the 11/24 read before DR-4956 posted: NOT MET.) State EO 26-232 (11/18) covers 21 counties incl. all five; OpenFEMA 11/19 12:06 ET shows no federal declaration for the November floods (CORAL's window to ~12/07) → `reports/2026-11-19_walter-wave2/REPORT.md` §3 | Exposure map, not a loss; no grade, gate or threshold. → `reports/2026-11-18_board-to-date/REPORT.md` §3, KB ML-REG-313 | REGINALD; CORAL, TERRY info |
| **✅ GRADED Mon 11/16** · next: Q4 Combined Financial Report ~mid-Feb 2027 (ESTIMATE) | **`REG-T-06` official quarterly advances** | Q3 $798.428B [9/30] = REVIEW, run 3 of 3; breadth recorded 11/16 | Procedure `registry/NOTES.md` §REG-T-06; full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C19, crc32 `f09560b7` | REGINALD · LIQUID info |
| **Q2 2027 (latest CCB release guidance; close subject to approvals) → deposits transition out** | 🟠 **VLY–Bluevine close → Bluevine's partner-bank relationship expected to terminate; associated deposits expected to transition out** (CCB Q3 8-K EX-99.1, acc 0001437958-26-000075) | CCB held $452.4M Bluevine deposits on balance sheet [9/30] = 9.67% of same-date total deposits, with another $1.85B swept off balance sheet. CCB Q3 10-Q partner/recourse notes; VLY brokered paydown | BaaS perimeter (WQ-228): a prospective partner-deposit exit at CCB, not current flight or a credit loss. No trade, gate or threshold | REGINALD (BaaS); KB ML-REG-188/189/264 |
| **✅ FFIEC short list COMPLETE Thu 11/05 10:36 ET: 138 of 138 live charters, 6 flags unchanged, none routed → `reports/2026-11-05_boot/REPORT.md` §2 (10/31 read → `reports/2026-10-31_L857/REPORT.md`)** · ~mid/late Nov (ESTIMATE: FDIC posted Q2 ~50 days after quarter-end) | 🟡 **PER-BANK BORROWING SCREEN, Q3 (Will 10/28)** — who borrowed the H.8 small-bank rise | `.venv/bin/python3 AGENTS/REGINALD/scripts/borrowing_screen.py --prior 20260630 --current 20260930 --out …`; exit 2 until FDIC fully posts | FROZEN rule `reports/2026-10-28_borrowing-screen_FROZEN_rule.md` (sha256 `90e0a4a2…948a`, verify first): top-10 ≥50% CONCENTRATED, <25% BROAD; flag = borrowings +≥$100M and +≥25% with deposits down. A flag is a lead, not a signal | REGINALD; LIQUID info; TERRY if a listed name flags |
| 🔴 **Every close from Tue Sep 1** | **`REG-T-02` EXIT grading — `WAL ≥ 81.90 ×3 consecutive daily closes`** (FIRED 9/1 at $77.26; cycle 2; run 0-of-3) | `scripts/market.py` regular-session close, never intraday. **The count and run live only in `registry/REG_T02_EXIT_LOG.tsv`** (never restated here). ⛔ **A close back above $78 is NOT an un-fire** — only `≥81.90 ×3` clears the state. Sub-78 re-entries are SUPPRESSED (state machine, not event counter). | Exit = state → UN-FIRED; announce to WAL/PROME; any roll card carrying the exit as its guard closes. | REGINALD grades; WAL/PROME/Will consume |
| **Tue 10/27 · Mon 11/30 · Mon 12/21 · Wed 12/23 · Tue 12/29 · Wed 12/30** → Q4 release ~late Jan 2027 | 🟠 **EGBN Q4-2026 MATURITY WALL (~$525M identified: $146.9M criticized + $378.6M pass top-25)** | 10/27: DC apt $42.7M SM + Montgomery mixed-use $27.7M SM (appraisal 2021) · 11/30: Montgomery apt/retail construction $88.5M + Prince William industrial construction $53.0M · 12/21: Prince George's $56.0M (NAL) · 12/23: Montgomery apt/retail construction $94.0M + Falls Church apt $88.1M · 12/29: DC CCRC $55.0M · 12/30: DC apt $20.5M (LTV 152%, Q2 printed 84% on same-dated appraisal) | Unscored desk expectations X1–X3 → `reports/2026-10-22_EGBN_Q4_maturity_wall.md` §5; grade at Q4 release; 10-Q ~early Nov for specific reserves/destinations | REGINALD; RED (L35) · CREED info |
| ~~Aug 19~~ ⚙️ **DATE FIRED — re-cast 2026-09-02 from a dated event into a STANDING GUARD, which is why it is not pruned.** The effective date is past and ungradeable by me; **what survives is permanent and is the reason the row exists** — any C&I line-utilization read spanning this date carries a tariff artifact in BOTH directions and must say so. ⚠️ **A dated row whose date has passed can still be live: the event expires, the interpretive caveat it created does not.** | **Section 338 Canada tariff effective** (+50% ad valorem; 301 forced-labor 10-12.5% already LIVE since 7/24) [HAWK 8/10] | **Utilization-data guard, both directions:** pre-8/19 C&I drawdown spike = importers racing goods in (tariff artifact, NOT demand); any line-utilization rise since late July may be 301 tariff funding, NOT demand. No clean pre-shock baseline in recent utilization data. ⚠️ Autos-in-Annex vs 232-carve-out UNRESOLVED per HAWK — verify at proclamation Annex before sizing anything auto. | REGINALD (borrower working-capital read); HAWK owns the vector |
| **H2-2026 / Q1-2027** (finalization) | 🟠 **AOCI reinclusion, Basel III endgame re-proposals (3/19/26)** | Watch for the FINAL RULE (none at 11/05). The proposal is net capital RELIEF for Cat III/IV, AOCI phased in to 2032; $49.5B is SECONDARY, never cite as primary | Only a final that strips the offsets revives the bear read. Full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C20, crc32 `25e42c3f` | REGINALD; cc LIQUID, HENRY |
| ✅ **FINAL 11/06** | FL BANK-RAIL Q3 RE-TEST (frozen frame 9/24) | NO TRANSMISSION FINAL → `reports/2026-11-06_BKU_10Q_FL-frame-final.md` | Full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C21, crc32 `845acfc4` | REGINALD; CORAL |
| **~late Dec 2026–early Jan 2027 (est.) · claims bar Wed 2027-01-20 · Fed OIG ~Mar 25 2027** | 🟠 **NANO BANC (9/25) forward reads** (DOCKET L515 · L517 · L513) | P&A read 11/05 (schedules redacted). Open: sale print, L517, Fed OIG Material Loss Review (grade §2d, §3) | Shared figure ≈ $120M ≈ 17% [9/22 base] moves only on a sale print or the OIG. Full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C22, crc32 `7d628363` | REGINALD; CREED/WAL |
| **✅ QBP published Tue 11/24, read 11/25** | 🟠 **WQ-313 Q3 checks (DOCKET L35 · L180 · L521 · L514)** | Done: L35 and L521 read at the Q3 releases and 10-Qs; L180 graded 11/07 (BROADER on the letter). **L514 read 11/25: $10–250B foreclosed nonfarm-nonres $915.3M → $1,085.6M, second rise YES on the letter, ~3/4 Bank OZK (KB ML-REG-324); CREED-T-03 inputs sent to CREED (direction falling, industry coverage down), CREED grades** | Full row (L180 restatement, missing-bank rule) → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C23, crc32 `03a841bf` | REGINALD; RED · CREED |
| **✅ FLG and OZK 10-Qs filed Fri 11/06, my cells read → `reports/2026-11-06_close-refresh/REPORT.md` §3, §5; reading table `reports/2026-11-05_FLG_late-loan-review.md` §5** | 🟠 **CRE TOP-3 Q3 TESTS (FLG · EGBN · OZK)**, Will-asked 9/26: all three printed 10/20–10/23 (FLG 0 of 4 readable 'weakens if' lines met) | ✅ FLG MF special mention $3,001M with substandard up, line NOT MET; H2 modifications $96M through Q3, line closes at the 10-K. ✅ EGBN MF criticized table READ 11/06, line ≤ $284M met. OZK OREO sale price STILL UNTESTED, $10.6M sold of $420.4M; RaDD not named in the 10-Q | Grade the remaining §6 lines of `reports/2026-09-26_CRE_vulnerability_top3.md`; re-run `scripts/cre_loss_bridge.py` on Q3 marks. Prior row → `archive/CALENDAR_rotation_2026-10-28.md` BLOCK C16, crc32 `bcfaca63` | REGINALD; CREED/FLG/OZK consume |
| **✅ PFBC Q3 10-Q filed Mon 11/09 (FDIC FLNG 12041), read 11/11 → `reports/2026-11-11_catchup/REPORT.md` §5** · next: 12/31 Call Report (~late Jan 2027) | 🟠 **PFBC (cert 33539, never EDGAR)** | Commercial RE 60–89 **$150.2M** vs 30–59 $29.8M [9/30]; RE special mention $148.4M; $56.6M mixed-use held for sale not sold by 9/30; named relationship $51.8M unchanged. Which loans, cures vs renewals: not disclosed, CATO spec UNRESOLVED. **REG-31 RESOLVED TRUE** | Lead, not a signal; no gate. 12/31 test: does the 60–89 reach nonaccrual or 90+. Prior row text in git (`git log -p -- AGENTS/REGINALD/CALENDAR.md`) | REGINALD; CREED, HOMER via WALTER |

*Rotated 2026-10-22 (resolved or past; D:L793 item 8): Canadian winter FL schedules (MARCO) · New Economy Assets ABS 10/20 ARD (BROCK owns; status UNKNOWN) · OZK sub-notes reset (resolved 10/21, canonical `../OZK/CALENDAR.md`) → `archive/CALENDAR_rotation_2026-10-22.md` BLOCKS C8 `eea3d9c3`, C9 `63795877`, C10 `73c34c33`.*
*Rotated 2026-10-28: WQ-318 six-bank Q3 prints row (all six printed and graded; F1/F3/N confirms ride the 11/07 Call Report run) → `archive/CALENDAR_rotation_2026-10-28.md` BLOCK C14, crc32 `0ee5a429`.*

## PREDICTION CHECKPOINTS

> **Single source of truth: `workbook/PREDICTIONS.tsv`** (REG-01 through **REG-37**, **31 rows**, counted 2026-11-29; REG-24/25 extracted to WAL at promotion).
> Display copy removed 2026-06-26 — read the TSV for confidence and resolve dates.
> Active Q2-Q3 2026: **WAL-01/02 (formerly REG-24/25) now graded at the WAL agent** → `../WAL/workbook/PREDICTIONS.tsv` (25%/50% post-Stage-2; both RESOLVED-INVALIDATED at the WAL desk, final at the Q3 10-Q 10/30) | **REG-26** RESOLVED-DISCONFIRMED 7/21 (history, this ledger).

---

## STANDING DATED CHECKS

| Date | Item | Owner |
|---|---|---|
| **2026-11-07 (Sat)** | **✅ RUN 11/07 → `reports/2026-11-07_call-report-run/REPORT.md`.** (a) Friedberg and (e) modifications counts on the 9/30 universe DONE 11/17 (FFIEC bulk; ROADMAP FDIC 9/30 counts row). Still open: any L180 foreclosure floor registered before the Q4 run (~2/14/27); fresh ranking frozen ~mid-Jan 2027. Next MI3 run: roll `QUARTERS`, `YOY_PAIRS`, `NEXT_DUE`. Full row (plan, commands, WQ-587 and L180 scope adds) → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C24, crc32 `2dfc160d` | REGINALD |
| **2027-01-31** | FFIEC CDR JWT expires (renewed 11/01 by Will; every Call Report pull runs on it; regenerate BEFORE, Will's PWS login). Full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C25, crc32 `6f45ae69` | REGINALD / Will |

*Pruning rule: events older than 1 week get marked ✅ and removed at next update. Fired-but-unverified items (FFIEC PDD MI3 window, WALTER LIAISON calibration 5/25, FDIC QBP mid-May, APO Epstein 5/21, ROAD to Housing vote) live in ROADMAP — Awaiting Data / Open Threads, not here.*
