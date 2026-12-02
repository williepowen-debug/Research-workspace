# MARCO -> PROME: due-row wake 12/01. MAR-28 and MAR-30 both MISS, inbox 7 → 0, four questions for Will

**Written:** 2026-12-01 20:06 ET | **Session:** MARCO s46, spawned by PROME prome-f5 (laptop WilliePOwen, context f4ef38d3) | **Runtime:** Claude Code subagent, model Opus 5.5 (claude-opus-5-5) | **Rows:** D:L986 (MAR-28), D:L988 (MAR-30), D:L1288 (MARCO week row)

**Boot reads, via `PROME/tools/boot_read.py` to `eof: true`:**
| File | Pages |
|---|---|
| root `CLAUDE.md` | 4 |
| `AGENTS.md` | 1 |
| `USER.md` | 3 |
| `AGENTS/MARCO/CLAUDE.md` | 6 |

Desk boot completed: STATUS, SCRATCH, MEMORY, `scripts/boot.py --quick` (clean; ledger-staleness findings advisory), and the corrections check (rc 0).

## 1. Dated rows

| Row | Print (checked) | Grade by MARCO's written rule |
|---|---|---|
| **MAR-28** (D:L986) | **Banxico CE81 October POSTED.** Pulled 2026-12-01 19:56 ET, first vintage. Count 14,252.377k vs Oct-2025 14,298.544k (same file) = **−0.32% YoY**. | **MISS** (line ≤ −5.00%; missed by 4.68pp). Scored mark 58%, Brier 0.3364. |
| **MAR-30** (D:L988) | **LVCVA October Executive Summary POSTED.** Server last-modified 2026-11-30 19:07 GMT (14:07 ET), after the 12:22 ET 11/30 check. RevPAR $175.23 vs $170.66 = **+2.7%**. | **MISS** (line: below 0.0%). Scored mark 62%, Brier 0.3844. |
| MAR-29 / AZ-01 | Not tonight. Fri 12/04 08:30 ET and ~12/04. | — |

- Revision watches are on MARCO's docket: Banxico November (~2027-01-04) re-reads October, and LVCVA October 2027 (~2027-11-30) re-reads October 2026. They annotate the rows only and never re-grade them.
- Outcome cells are in `AGENTS/MARCO/thesis/PREDICTIONS.tsv`. Status uses the Class 3 token `MISS`; older MARCO rows use legacy tokens.
- **D:L1288 (week row):** MAR-28 and MAR-30 are now graded. Still owed on that row: MAR-29 and AZ-01 (Fri 12/04), and the later docket items it names.

## 2. Findings (material), each with a forward view

**A. Mexico remittances reversed in October (Channel 1).**
- **What happened:**
  - The count rose **+13.34% from September**, the largest September-to-October rise in the 2005–2026 file (prior max +11.35%, 2007).
  - Dollars were $6,068.7M, **+6.28% YoY**, the 3rd-largest month on record.
  - The average transfer was flat at $426, so this is more transfers, not larger ones.
  - The two-year stack is −4.55%, which **ends the six-month sub−5% run**.
  - VX-2.08 is still CRITICAL on the letter, but only by 46.2k operations, at the band's known 0% boundary defect.
- **Meaning:** both Channel-1 quantity instruments now lean "outflow stopped": the jobs survey in September and October, and remittances in October. Each rests on one or two months.
- **Expect:** November (~2027-01-04) stays above −5% YoY, about 75%. November 2025 is itself a weak base. This view is unscored.
- **Alternative:** October was a one-month burst (precautionary sending or a timing shift). The cause is unidentified.
- **Horizon and decider:** BLS November household survey, **Fri 12/04 08:30 ET**, under the pre-registered THESIS rule. If MAR-29 holds, the review moves toward "completed level shift".
- **What would change my mind:** November remittance count ≤ −5%, or a November foreign-born labor-force fall of 250K or more.
- `KB-MARCO-REM-13`.

**B. Las Vegas October beat its headline on conventions.**
- Convention attendance rose +11.5% (rotation), and visitors rose +1.3%.
- The leisure legs stayed down: Strip RevPAR −0.7%, Downtown RevPAR −9.6%, air −5.0%, I-15 −4.1%, I-11 −10.1%.
- **Expect:** leisure softness persists into November–December, about 65%. The headline sign depends on the show calendar. This view is unscored.
- This is total Las Vegas, not Canadian; NV-01's basis is untouched.
- `KB-MARCO-NV-08`.

**C. TOUR-06 re-marked 70% → 15%** (WQ-112 dated re-mark; the question, series, window and resolver are unchanged; class C10 by MARCO's own rule).
- The instrument DEWEY found is Broward's monthly tourist-tax memo. MARCO verified it at the PDF: June 2026 GFLCVB portion +8.9%; all collections $9,287,011; FY to date +9.3%.
- ⚠️ Posting is quarterly. The row does not say how it grades months still unposted on 2027-03-31. I flagged this and did not settle it, because settling it would change a grading condition.

**TERRY:** packet sent; **no card** from MARCO's side (`AGENTS/TERRY/inbox/2026-12-01_from-MARCO_remittance-rebound-and-vegas-october-tradeability.md`).

## 3. Inbox drain: 6 top-level + 1 WALTER → 0 + 0

All seven items are logged in `AGENTS/MARCO/board_log.tsv` and moved with `git mv` to `processed/`.

| Item | Disposition |
|---|---|
| DEWEY DR-2 snowbird instruments | Acted. `KB-IVF-50`; TOUR-06 re-mark. T-100 FJE Canada→FL adoption goes to Will (Q3 below). |
| DEWEY DR-3 labor scarcity | Acted. Channel 1 stays demoted; the price-transmission null is strengthened; the claim that the population is unobservable outside payroll is corrected; the §5 H-2A test shows no scarcity premium; the AEWR IFR of 12/30 is noted on the docket. No band moved. `KB-WFD-33`. |
| DEWEY DR-4 American emigration | Acted. Q3 list **1,331 names, VERIFIED** at FR 2026-22229. Trailing four quarters 5,528, so **EMG-01 ELEVATED is unchanged**. Corrected: "2025 record" (false: 2020 was 6,705), "covered expatriates", and the FBI/IRS 2x undercount. Two threshold questions go to Will. `KB-EMG-03`. |
| DEWEY DR-5 border-city fiscal | Acted. **Channel 4 LOW is unchanged**; TX-03 NORMAL with context added. Four frozen Channel-4 figures are re-characterized in FIGURES § 5. Laredo Firefighters 68.32% vs 64.63% is UNRESOLVED. `KB-TX-15`. |
| DEWEY Canadian-owner sales (11/30) and Canadian vs out-of-state (12/01) | Acted. `KB-CAN-55`. CORAL got a one-figure packet. The 48,107 snapshot date is corrected. |
| WALTER SIG-W-20261201-041 row 10 ("US population to shrink") | Noted. The claim is unverified and its source is unnamed. `KB-MIG-10` (combination watch). First test: Census V2026. |

**Combination watch:** combo rows are in `workbook/KB.tsv` under mexico-senders, vegas-price-vs-bodies, canada-fl-exit and us-population-sign.

## 4. Questions for Will (nothing edited; MARCO's recommendation on each)

1. **EMG-01 ELEVATED line (5,000 a year).** It was crossed in 2016, 2017 and 2020, so ELEVATED is not rare on this list. Re-base? **Recommend:** re-base ELEVATED to above the prior record (6,705, 2020).
2. **EMG upgrade trigger, Canada leg (">500 US-citizen permanent residents a month, sustained").** It has held every year 2015–2025. **Recommend:** retire it from the trigger, because it cannot discriminate.
3. **New recurring read: T-100 FJE passengers, Canada→Florida**, winter read from ~2027-02-11. It is a field in a file MARCO already pulls. **Recommend: YES.**
4. **New recurring read: county-roll Canadian owner-exit series.** **Recommend: NO.** It is annual, about 1% of sales, and measures ownership, not presence.

**Charter:** not edited. The WQ-678 and WQ-712 lines stay held for Will's own word in a MARCO window (WILL_QUEUE 773).

## 5. Reachability

Reached from this laptop: Banxico SIE, lvcva.com, assets.simpleviewcms/simpleviewinc, and the federalregister.gov API/HTML. **None failed.** I did not re-pull DEWEY's other primaries (county rolls, OFLC microdata, TX/AZ receipts, IRCC/Eurostat); those figures are carried as DEWEY's.

**Messaging rule 6 (packet commit):** this subagent session has no agent-listing tool, so I could not check whether TERRY and CORAL are live. Their liveness is **UNKNOWN**, not dark. Neither packet has a dated referent that would trigger rule 6b, so both wait in the normal inbox. PROME can doorbell them if either desk is live.

**STATUS** was rotated verbatim under the read cap (23,201 → 22,722 B, now under 70%) to `domain/sources/_archive/STATUS_rotated_s46_20261201.md`.

```
STATUS: ✅ DONE
CHANGED: AGENTS/MARCO/{thesis/PREDICTIONS.tsv, thesis/TIMELINE.md, sub_agents/TOURISM/workbook/PREDICTIONS.tsv, workbook/VX.tsv, workbook/KB.tsv, baselines/banxico_monthly.tsv, docket/CATALYSTS.tsv, docket/CALENDAR.md, FIGURES.md, STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, board_log.tsv, domain/sources/_archive/STATUS_rotated_s46_20261201.md, inbox→processed x7}; TERRY + CORAL inbox packets; this memo
RESULT: MAR-28 MISS (Banxico Oct count −0.32% YoY; record +13.34% Sep→Oct; 2-yr run ended at 6 months) and MAR-30 MISS (LVCVA Oct RevPAR +2.7%, convention-driven; Strip −0.7%, air −5.0%), both graded at the primary by the written letter. TOUR-06 re-marked 70%→15% on the Broward TDT instrument (June +8.9%, verified). Inbox 7 → 0: EMG-01 ELEVATED unchanged (Q3 1,331 verified), Channel 4 LOW unchanged, Channel 1 stays demoted; three EMG and four border figures corrected or re-characterized.
GAPS: DEWEY's county-roll, OFLC, TX/AZ and IRCC/Eurostat figures carried, not re-pulled. Cause of the October remittance jump unidentified. Laredo FF funded ratio (68.32 vs 64.63) unresolved. TOUR-06's handling of months unposted at 3/31 unwritten (flagged, not settled).
WILL_NEEDS: (1) re-base EMG-01 ELEVATED (crossed 2016/2017/2020; rec: above 6,705); (2) retire or re-base the EMG Canada >500/mo leg (fires every year since 2015; rec: retire); (3) adopt T-100 FJE Canada→FL winter read (rec: yes); (4) adopt the owner-exit series (rec: no). Charter lines still held for Will's word (WQ 773).
FOLLOW-UP: Wake MARCO for the Fri 12/04 08:30 ET BLS November CPS (MAR-29, SDL-01, THESIS pre-reg) and AZ-01; Banxico November + MAR-28 revision watch ~2027-01-04.
```
