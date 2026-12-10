# ZHAO file review: what could be updated or improved

**Asked by:** Will, 2026-12-10 (in the live window). **Read:** 10:45–10:47 ET by `date`. **Scope:** STATUS.md, NEXUS_BRIEF.md, workbook (VX, PREDICTIONS, FLOW, KB), docket/CATALYSTS.tsv, outbox, sources/, reports/. Read-only review; **nothing below has been changed yet.**

## A. Could move a score or a forecast

| # | Item | What is stale | Fix |
|---|---|---|---|
| A1 | **V8 Asia energy shock, score 4** (`VX-ZHAO-8.02`, last 11/09) | Score rests on TTF €100.72 (10/28) and Brent ~$110.7 (10/29). Now: TTF F27 €80.20 (HANS, 12/04 bar), Brent `BZ=F` $90.38 (boot 12/10, intraday). STATUS frames the open question as 4→5; the inputs now point the other way. Qatar force majeure was "into Nov/early Dec"; HANS carries an extension decision ~end Dec. | Re-measure V8 against current HANS/BRENT reads; a 4→3 cut is plausible (total 29→28). Judgment row, no written letter: write the rule before scoring. |
| A2 | **ZHA-10 petro-yuan >$5B by 12/31** (40%) | No data pulled since the 7/09 backfill ("needs a live data check"). No named resolver. 21 days left. | Name a source now (INE crude-futures settlement, CIPS, Shanghai Petroleum Exchange or a counted deal list); record if none can resolve it. |
| A3 | **ZHA-06 >250 small banks** (72%) | Latest count 451 by 10/09 on a vendor basis (CLS), different from the 7/16 NFRA basis. | Name the resolving basis before 12/31 and refresh the count. |
| A4 | **ZHA-07 liquidity crunch forcing UST sales** (70%) | No measurable letter (already known). | Record that before 12/31 (owed). |
| A5 | **ZHA-01** | Timeframe cell says "pushed to 2026 H2+", Resolve_By 2026-12-31. USD/CNY 6.67; 7.30 is far away. | Tidy the cell; grade NO only after 12/31. |
| A6 | **V10 / V11 Gulf (2 + 2)** | Inputs from BRENT/HAWK dated 7/04, never refreshed. | Re-measure or freeze with a date; 4 points of the total rest on July data. |
| A7 | **V1 (score 5)** | "Held, not re-scored": rescore owed. | The October TIC letter (~12/17) settles it; ready. |

## B. Ledger behind STATUS (the permanent record lags the mirror)

| # | Row | Ledger | STATUS |
|---|---|---|---|
| B1 | `VX-2.10` fix gap, 20-fix | +0.667 (12/04) | +0.643 (12/10) |
| B2 | `VX-2.11` 60-fix change | −1.04% (11/11) | −1.06% (12/10) |
| B3 | `VX-2.09` China-US 10Y gap | ~335bp (11/29) | ~347bp (US leg 12/08) |
| B4 | `VX-2.01` / `2.05` USD/CNY, USD/KRW | 12/08 | 12/10 |
| B5 | `VX-2.04` HIBOR-SOFR | −40bp (HIBOR 3.53, 12/04) | HIBOR now 3.645 (12/10); spread needs a fresh SOFR leg |
| B6 | STATUS Brent row | $90.59 (11/29) | header has $90.38 (12/10) |

## C. Facts and pathways past their date

- **12 KB rows ACTIVE past Stale_By:** KB-233, 250, 251 (Oct reserves; superseded by 344), 259 (Oct CPI/PPI; by 348), 260 (Oct trade; by 344), 292, 308, 311, 312, 313, 318 (s.301/MOFCOM watch, graded), 319. Mark STALE or SUPERSEDED.
- **KB-233 theme question** (is real import demand weaker than nominal?): November imports +41.8% nominal is the next member; answer or close it.
- **FLOW Current_Position cells:** 03 HK peg (10/29: USD/HKD 7.846, HIBOR-SOFR −122.5bp; now 7.8325, −40bp) · 11 multi-anchor (August TIC; September is in) · 05 PBOC wall (g20 +0.56 at 10/29; now +0.643) · 10 bank consolidation (7/16) · 02 property (9/02) · 06 Taiwan ("US distracted by Iran", undated) · 07 soft landing · 01 (Feb) · 12 Gulf (7/09).
- **VX rows not refreshed or frozen** (the "six old rows" carry, owed 12/07, overdue): 6.08 debt swap (Jun), 3.03 land sales (7/04), 6.13 land revenue (H1; MoF Jan–Oct should be out), 6.01 LGFV debt (7/16), 2.06 KOSPI flows (7/04), 1.08 capital controls (8/03), 6.10 CIPS (9/18).

## D. NEXUS_BRIEF stale lines

- MIDAS row: September gold (+0.74 Moz ≈ 23 t); November is +0.64 Moz ≈ 19.9 t, 25th month (KB-344).
- LIQUID row: HK figures as of 12/04.
- ⚠️ BIS Entity-List binary (CXMT/YMTC/SMIC): "re-checked 11/2; next 11/9", so the check is a month overdue.
- Forward calendar: "Sat Nov 7" SAFE row not ticked; VULCAN ask (11/10) and LIQUID ask (re-pointed 9/19) may be closed.
- Old VIEW bullets 11/06 and 10/9 could rotate out.
- Copper −41% decomposition carried un-run since 10/16.

## E. Sourcing to strengthen

- November reserves and gold: secondaries only; the SAFE primary was not read.
- November trade: carriers only (GACC gave HTTP 412, not retried).
- LPR 11/20: secondary (KB-296); next LPR date ~12/21 unconfirmed.
- RatingDog PMI: one carrier.
- Unverified list: LGFV issuance "decade low"; trade-weighted yuan "strongest since April 2022".
- Overdue carries (owed 12/07): household-loan split, 70-city prices (November due ~12/15), MIDAS copper question, interbank deposit-rate cut primary, CFETS series.

## F. Housekeeping

- Outbox: today's two packets reached HENRY, TERRY and VULCAN (via PROME) but still sit in the top-level `outbox/`. The two 12/02 packets (TERRY Vanke forward view; TERRY-HANS-VULCAN catch-up) were not found by name in those inboxes; PROME's 12/02 memos are processed. Ask PROME whether they were routed.
- Retirement candidates (>60 days): `sources/LNG_CRISIS_CHINA_ANALYSIS_MAR2.md` (no live reference found); `reports/2026-08-03_P3_PREREGISTRATION.md` (no reference by filename, but `VX-1.08` cites "P3 tripwire B1"; check before moving).
