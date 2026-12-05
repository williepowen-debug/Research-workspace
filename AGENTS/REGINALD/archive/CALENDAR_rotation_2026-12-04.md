# CALENDAR rotation 2026-12-04 (verbatim, crc-stamped; reginald-579b, PROME wake on D:L1442, READ_CAP rule 5 rotation to under 70%). C34 THIS WEEK rows done 11/30 to 12/02; C35 the 12/03 16:30 ET row (done); C36 Monday's transmission tests T1 to T4 and the 11/27 reference closes (leg 8 closed 12/02, T2 NOT MET); C37 the Last Updated stamp chain 12/04 10:07 ET and earlier; C38 FFIEC short-list row (done 11/05); C39 FL bank-rail FINAL row; C40 WQ-313 Q3 checks row; C41 the two 12/04 morning rows (SOFR/HY, H.8); C42 the REG-31 to REG-37 instrument row; C43 the SBCF flood row; C44 the PREDICTION CHECKPOINTS blockquote. No date, level or consequence changed.

<!-- BLOCK C36 begin crc32 42edbbf0 -->
**Monday's transmission tests (letter from report 11/29 §4, unchanged):**

| # | Test, at Monday's settled close | Consequence |
|---|---|---|
| T1 | KRE's 11/27 → 11/30 return more than 3 percentage points below SPY's, **and** deposits or funding named as the cause (issuer, regulator or reported news) | opens the plan's spread branch; logging, no gate |
| T2 | the 10-name bank preferred basket (ZIONP, WAL-PA, OZKAP, VLYPO, VLYPP, CFG-PE, HBANL, HBANM, KEY-PI, TFC-PR) down 2% or more over a 3-session window while HY is still wide | BANK-ABSENT flips to bank credit participating; window completes Wed 12/02 |
| T3 | KRE closes under $60 (−14.7% from $70.35 [11/27]) | `REG-T-01`, 🔴 to all desks |
| T4 | a second failure; an FDIC, OCC or Fed action on another bank; a listed bank naming exposure to Pedcor or Birge & Held; or a small bank disclosing deposit outflows | read and route; no gate |

Reference closes, Fri 11/27 half session: KRE $70.35, SPY $728.32, IWM $273.79, WAL $71.38, OZK $49.37, FLG $10.75 (Yahoo via `market.py`, single witness).
<!-- BLOCK C36 end -->

<!-- BLOCK C35 begin crc32 94caea5a -->
| ✅ Thu 12/03, after 16:30 ET (DOCKET L1424) | **DONE 2026-12-03 16:32 ET (wake prome-58): no invalidator met.** Primary credit $9.125B [Wed 12/02] vs $8.886B [11/25] (+$0.239B); KRE $67.02 settled (`REG-T-01` UN-FIRED; under KREW's $68.32); WAL $66.29, REG-T-02 log row, run 0; basket 11/30 → 12/03 +0.42% (+0.60% with dividends); 8-K check clear; addendum memo to PROME | BANK-ABSENT stands; TERRY packet 0387a72895 | `PROME/inbox/2026-12-03_from-REGINALD_1630-reads-addendum.md` |
<!-- BLOCK C35 end -->

<!-- BLOCK C34 begin crc32 89208ea0 -->
| ✅ Mon 11/30, 08:00 | **DONE: SOFR 3.98 − IORB 3.90 = +8bp [11/27], run stays 0, NOT FIRED.** SOFR for Fri 11/27, `REG-T-08` (SOFR−IORB above +15bp on 3 consecutive prints) | Above +15: run 1 of 3. Otherwise the run stays 0 (last +5 [11/25]) | NY Fed via FRED; STATUS § THRESHOLD STATUS |
| ✅ Mon 11/30, morning | **LOGGED: HY 368 [11/27] (BB 219, B 404, CCC 1,409), not graded.** FRED high-yield cell for 11/27 | Logged. It is graded for the `REG-T-04` exit in my **12/01 row**, not on Monday (Will 11/29). The exit needs 5 consecutive sessions at or under 330; the run is 0 now (372 [11/24], 377 [11/25] both above). 11/27 at or under 330 would make the run 1; above keeps it 0. Before any non-zero count: check CSC's grace period (~12/16) and the 11/30 month-end index rebalance | FRED `BAMLH0A0HYM2`; `registry/NOTES.md` |
| ✅ Mon 11/30 | **DONE: NONE for 10/31 to 11/30 (`registry/NOTES.md` §REG-06); final scan Tue 2027-01-05.** `REG-06` EDGAR scan for a WAL or EGBN capital raise (424B, S-1/S-3/S-4, 8-K 3.02) | An equity raise counts; sub-debt is flagged to Will | § PREDICTION INSTRUMENT DATES; `registry/NOTES.md` §REG-06 |
| ✅ Mon 11/30 | **LOGGED: no Fed final rule or extension in the Fed press feed (newest 11/25, read 16:12 ET); stays PENDING until a final rule.** GENIUS Act: Fed comment period closes (D:L799; FR 2026-19860, Docket R-1899) | Logging only. Whether the Fed keeps the affiliate presumption is known only at a final rule (date unknown). Interim Q3 deposit-mix check done 11/29: flat | KB ML-REG-348 |
| Mon 11/30 | EGBN loans mature: $88.5M + $53.0M | Not visible until the Q4 release (~late Jan 2027) | § LATER, EGBN maturity-wall row |
| ✅ **Mon 11/30, 16:00 settled close** | **DONE day 1 (Yahoo bars, static 16:16 to 16:18 ET): no transmission on T1 (gap −1.78 pts on the 11/30 vintage; −1.95 on the revised SPY bar read 12/02, KB ML-REG-364; no deposit cause), T3 (KRE $69.42), T4; T2 day 1 +0.18%, verdict Wed 12/02 (KB ML-REG-350).** **United Fidelity leg 8, the first market test.** Tests T1 to T4 below | Any of T1 to T4 = transmission, each with its own consequence in the test table below. Packet to TERRY only if T1 or T2 fires or is within reach (as told to TERRY 11/29); T3 is a 🔴 alert to all desks; T4 is read and routed. Every result goes in my PROME packet. A KRE gap over 3 points with no deposit cause = UNATTRIBUTED, re-read Tuesday. Anything else = none (my projection about 80% none) | `reports/2026-11-29_preopen-UF-legs/REPORT.md` §4 |
| ✅ Mon 11/30, 16:00 settled close | `REG-T-02` WAL exit count (≥$81.90 on 3 consecutive closes) | **DONE: $70.23, NO, run 0 of 3 (log row 63).** Next: every settled close | `registry/REG_T02_EXIT_LOG.tsv` |
| Tue 12/01, morning | **11/27 GRADED 12/01: 368 > 330, run 0 (11/26 Thanksgiving fill excluded, bridged). ✅ 11/30 cell 360 (first-published, read 12/01 11:31 ET): above 330, run 0 through 11/30. ✅ 12/01 cell 351 (first vintage, read 12/02 ~16:03 ET): above 330, run 0 through 12/01.** FRED high-yield cell for 11/30; next the 12/02 cell (~12/03) | The next session for the same run: at or under 330 starts a run of 1 (then read CSC's status and the rebalance before counting it), above keeps it 0 | FRED |
| ✅ Wed 12/02, ~08:00 | **DONE: SOFR 4.02 − IORB 3.90 = +12bp [12/01] (FRED, read 12/02 ~16:04 ET), run stays 0, NOT FIRED.** SOFR for Tue 12/01 (`REG-T-08`) | Above +15 over IORB 3.90 (SOFR above 4.05) = run 1 of 3; otherwise run stays 0 (last +13 [11/30]) | NY Fed via FRED |
| ✅ Wed 12/02, close | **DONE (settled bars static 16:18 to 16:21 ET): T2 NOT MET, basket +1.61% on price, +1.94% with ex-dividends (KEY-PI 11/30, ZIONP 12/01), HY 351 [12/01] still wide; BANK-ABSENT stands; leg 8 ends with no transmission (KB ML-REG-364).** T2 window (3 sessions from Monday) ends | Basket down 2% or more = bank credit participating | report 11/29 §4; `reports/2026-12-02_leg8-T2-verdict/REPORT.md` |
<!-- BLOCK C34 end -->

<!-- BLOCK C37 begin crc32 9997be9e -->
**Last Updated:** 2026-12-04 10:07 ET: D:L1394 wake (prome-8d): SOFR 12/03 done (+3, run 0); HY 12/03 cell and the H.8 armed; the 12/03 call's final legs named. Prior: 2026-12-03 16:32 ET: D:L1424 row DONE (no invalidator met); REG-38 window rows added. Prior: 2026-12-03 12:27 ET: Will window: the owed 16:30 ET row (DOCKET L1424) and Friday's HY and SOFR cells added; 12/02 HY 348 and SOFR +9 were graded run 0 in STATUS. Prior: 2026-12-02 16:25 ET: D:L1339 rows done (T2 NOT MET, SOFR +12 [12/01], HY 351 [12/01] run 0). Prior: 2026-12-01 10:37 ET: D:L1301 rows worked (HY 11/27 graded, run 0; 11/30 cell armed; REG-T-08 +13 [11/30]); CSC grace dates and the 12/31 rebalance added. Prior: 2026-11-30 16:20 ET: Monday's rows done (✅ marks, results in place; leg 1 8-K posted); T2, HY 11/30 and the bid summary stay armed. Prior: 2026-11-30 00:22 ET: organisation pass (Will 00:20 ET). New § THIS WEEK is the single home for this week's dated items; past and done rows moved verbatim to `archive/CALENDAR_rotation_2026-11-30.md` BLOCKS C26 to C33. No date, level or consequence changed.
<!-- BLOCK C37 end -->

<!-- BLOCK C40 begin crc32 5dd1799f -->
| **✅ QBP published Tue 11/24, read 11/25** | 🟠 **WQ-313 Q3 checks (DOCKET L35 · L180 · L521 · L514)** | Done: L35 and L521 read at the Q3 releases and 10-Qs; L180 graded 11/07 (BROADER on the letter). **L514 read 11/25: $10–250B foreclosed nonfarm-nonres $915.3M → $1,085.6M, second rise YES on the letter, ~3/4 Bank OZK (KB ML-REG-324); CREED-T-03 inputs sent to CREED (direction falling, industry coverage down), CREED grades** | Full row (L180 restatement, missing-bank rule) → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C23, crc32 `03a841bf` | REGINALD; RED · CREED |
<!-- BLOCK C40 end -->

<!-- BLOCK C39 begin crc32 885c1b78 -->
| ✅ **FINAL 11/06** | FL BANK-RAIL Q3 RE-TEST (frozen frame 9/24) | NO TRANSMISSION FINAL → `reports/2026-11-06_BKU_10Q_FL-frame-final.md` | Full row → `archive/CALENDAR_rotation_2026-11-17.md` BLOCK C21, crc32 `845acfc4` | REGINALD; CORAL |
<!-- BLOCK C39 end -->

<!-- BLOCK C38 begin crc32 35f9a6d3 -->
| **✅ FFIEC short list COMPLETE Thu 11/05 10:36 ET: 138 of 138 live charters, 6 flags unchanged, none routed → `reports/2026-11-05_boot/REPORT.md` §2 (10/31 read → `reports/2026-10-31_L857/REPORT.md`)** · ~mid/late Nov (ESTIMATE: FDIC posted Q2 ~50 days after quarter-end) | 🟡 **PER-BANK BORROWING SCREEN, Q3 (Will 10/28)** — who borrowed the H.8 small-bank rise | `.venv/bin/python3 AGENTS/REGINALD/scripts/borrowing_screen.py --prior 20260630 --current 20260930 --out …`; exit 2 until FDIC fully posts | FROZEN rule `reports/2026-10-28_borrowing-screen_FROZEN_rule.md` (sha256 `90e0a4a2…948a`, verify first): top-10 ≥50% CONCENTRATED, <25% BROAD; flag = borrowings +≥$100M and +≥25% with deposits down. A flag is a lead, not a signal | REGINALD; LIQUID info; TERRY if a listed name flags |
<!-- BLOCK C38 end -->

<!-- BLOCK C41 begin crc32 691a3957 -->
| Fri 12/04, morning | **SOFR DONE: 3.93 − 3.90 = +3bp [12/03] (FRED, read 12/04 ~09:59 ET), `REG-T-08` run 0, NOT FIRED. HY 12/03 cell NOT POSTED at 10:06 ET: armed for the next session (348 [12/02] unchanged, run 0).** HY cell for 12/03 (FRED, first vintage; 348 [12/02] graded, run 0) and SOFR for 12/03 (+9 [12/02], run 0) | HY at or under 330 starts the `REG-T-04` exit run (then read CSC status and the 12/31 rebalance); SOFR above 4.05 = `REG-T-08` run 1 | FRED |
| Fri 12/04, about 16:15 ET (not posted at the 12/04 morning wake) | Fed H.8 (small-bank borrowings, deposits) | Descriptive; levels → STATUS. Also the last leg of my unscored 12/03 call (75%): a jump in small-bank borrowings against $301.1B SA [w/e 11/18] would be invalidator (b). Grade the call at the 12/04 settled close plus this H.8 | Fed H.8 |
<!-- BLOCK C41 end -->

<!-- BLOCK C43 begin crc32 3e1667ce -->
| **Q4 release ~late Jan 2027 (ESTIMATE) · 12/31 Call Report** | 🟡 **SBCF (Seacoast) after the November floods** (CORAL's five counties: Brevard, Indian River, St. Lucie, Martin, Palm Beach) | County loans NOT DISCLOSED; HMDA 2025 31.3% of residential originations and SOD 35.68% of deposits in the five; Brevard smallest. Check: any storm or flood provision named, residential or CRE 30–89 past dues at 12/31, a federal flood declaration naming Martin, Palm Beach or St. Lucie. **✅ MET 11/24: DR-4956 declared 11/24 (OpenFEMA read 11/25 09:08 ET): Martin and Palm Beach individual + public aid, St. Lucie individual aid; also Brevard, Indian River, Okeechobee, Hardee (KB ML-REG-326). Live checks now: storm provision named at the Q4 release, 12/31 past dues.** (11/19 and the 11/24 read before DR-4956 posted: NOT MET.) State EO 26-232 (11/18) covers 21 counties incl. all five; OpenFEMA 11/19 12:06 ET shows no federal declaration for the November floods (CORAL's window to ~12/07) → `reports/2026-11-19_walter-wave2/REPORT.md` §3 | Exposure map, not a loss; no grade, gate or threshold. → `reports/2026-11-18_board-to-date/REPORT.md` §3, KB ML-REG-313 | REGINALD; CORAL, TERRY info |
<!-- BLOCK C43 end -->

<!-- BLOCK C42 begin crc32 ecb2e02c -->
| **PFBC 10-Q ✅ 11/09 · BKU 10-Q by 11/9 · window to 12/29** | `REG-31` PFBC aging 40% (✅ RESOLVED TRUE 11/11) · `REG-32` BKU cells 72% (✅ RESOLVED FALSE 11/06) · `REG-33` WAL ≥$81.90 ×3 30% · `REG-34` HY >350 ×3 25% (WQ-596); `REG-36` HY >350 ×3 by Fri 12/11, 30% (registered 11/19; superseded 11/19 13:39 ET; **VOID 11/20, Will WQ-722, encoded 11/23, no grade**) → **`REG-37`, same call and 30%, the scored version, resolve-by Mon 12/14**; **✅ RESOLVED 11/24: HY 352, 376, 363 [11/19, 11/20, 11/23] fired REG-T-04; REG-37 and REG-34 TRUE** (REG-34's near-miss exception not engaged); REG-T-04 exit ≤330 ×5 counts from HY [11/24]: run 0 through 11/25 (372, 377; graded 11/27); `REG-35` VLY K161+K162 ≥ $95.0M at 12/31 70%, Resolve_By 2027-03-01 | Letters → `workbook/PREDICTIONS.tsv`; dates → `registry/PREDICTION_RESOLVE_BY.tsv` |
<!-- BLOCK C42 end -->

<!-- BLOCK C44 begin crc32 8ef35a7d -->
> **Single source of truth: `workbook/PREDICTIONS.tsv`** (REG-01 through **REG-37**, **31 rows**, counted 2026-11-29; REG-24/25 extracted to WAL at promotion).
> Display copy removed 2026-06-26 — read the TSV for confidence and resolve dates.
> Active Q2-Q3 2026: **WAL-01/02 (formerly REG-24/25) now graded at the WAL agent** → `../WAL/workbook/PREDICTIONS.tsv` (25%/50% post-Stage-2; both RESOLVED-INVALIDATED at the WAL desk, final at the Q3 10-Q 10/30) | **REG-26** RESOLVED-DISCONFIRMED 7/21 (history, this ledger).
<!-- BLOCK C44 end -->
