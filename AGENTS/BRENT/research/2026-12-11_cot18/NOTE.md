# COT #18 owner grade and stance read — 2026-12-11 (19:30–19:5x EST, live session, PROME wake prome-5ea, desktop; GATES row GATE-BRENT-COT-35B review_by 12/11)

## 1. Owner grade (COT-FUEL-35B, letter in `workbook/REGISTRY.tsv`)

| Item | Value | Basis |
|---|---|---|
| Vintage | **#18, report_date (as-of) Tue 2026-12-08** | CFTC disaggregated futures-only, `WTI-PHYSICAL - NEW YORK MERCANTILE EXCHANGE`, code 067651 |
| Resolving print | **FIRST print carrying 12/08:** read by the autonomous Friday Close routine at 2026-12-11 16:18:22 EST (ledger row `workbook/COT_VINTAGES.tsv`, recorded_at 21:18:22Z) | gate letter: resolving vintage = first print carrying the as-of date |
| Owner re-read | `cot_grade.py --expect 2026-12-08`, 19:30:37 EST, raw `f_disagg.txt` under the desk's own client string, rc 0; **re-issue watch clean: live row matches the first print to the digit** | |
| MM gross shorts | **146,308** (+14,355 from #17's 131,953) | field 15 |
| MM gross longs | 140,388 (−3,527) | |
| Open interest | 1,859,819 (+9,707) | field 8 |
| Leg A | 146,308 ≥ 118,326 ⇒ **NOT-SPENT** (27,982 above the floor; +32,563 / +3.55 median units from the 113,745 centre) | |
| Leg B (GATING, unrounded per WQ-834 A) | 146,308 × 100 ÷ 1,859,819 = **7.8667870368%** > 4.909 ⇒ **NOT-SPENT** (at this OI, SPENT on Leg B needs shorts ≤ 91,298) | exact ratio, computed from the two integers |
| **Joint** | **NOT-SPENT, 12th consecutive** — owner grade, matches the routine's | |

**Source limit, stated:** after the owner read, an independent cross-check with a plain `curl` to the same file got a Cloudflare bot challenge page ("Just a moment…", HTTP 403) at about 19:31 EST. Under root `CLAUDE.md` § Blocked sites that is a stop: cftc.gov was not contacted again this session (no retry, no varied client name). The grade rests on the 19:30 owner read plus the routine's first print, which agree to the digit. Reported to PROME for Will. The CFTC public reporting API cross-check was not attempted (same site).

## 2. What the week was (facts)

The COT week runs Wed 12/02 to Tue 12/08. Vendor daily closes [EST vendor, yfinance, read 19:3x EST 12/11, not settles]:

| Contract | Tue 12/01 | Tue 12/08 | Change | Then Fri 12/11 (after the as-of date) |
|---|---|---|---|---|
| Brent February BZG27 | 94.79 | 90.75 | −4.04 (−4.3%) | 84.49 (−6.3% on the day) |
| WTI February CLG27 | 85.23 | 81.42 | −3.81 (−4.5%) | 76.23 |

- Managed money **added 14,355 shorts and cut 3,527 longs** while the 12/01 mine-claim premium drained. Net managed-money position: **+11,962 (#17) to −5,920 (#18)**. This is the **first net-short reading in this ledger** (report dates 8/11 to 12/08). Shorts are the highest and longs the lowest in that span. The ledger does not reach back past 8/11, so this is no all-time claim.
- The build is the second this autumn of about +14k to +15k (#15 +15,419 on as-of 11/17). The #15 build was mostly given back over two weeks (−2,568, −3,276).
- ICE Brent sibling (06765T, informational, no band; routine read): managed money's net long roughly halved, from 3,475 to 1,794. It points the same way and is small.

## 3. What it means for the stance (assessment)

**Stance: WAIT, unchanged.** Nothing armed. The gate is a sizing modifier only, and NOT-SPENT keeps base-case sizing exactly as it was. BG-02 is not met and WQ-192 stands. This print forces no trade, score or threshold change.

What the print says is that speculators are leaning **against** the war premium. They sold the fade of the 12/01 spike and went net short WTI. That is the paper side of `combo:paper-physical-gap`. The physical side has not followed on any measured basis: Dated Brent was $101.36 on 12/08 [FRED, about three days behind], against a February future near $90. SPR is at its lowest weekly reading on record. Ghawar flaring is in its 13th unbroken night (the cause and any crude effect are unknown; it is not a measured loss).

So the paper market is pricing a surplus, and the positioning confirms it. Two readings follow, and they point in opposite directions:
- **Fuel reading:** a net-short speculative book has to buy back if a confirmed loss lands (a BG-02 event). That is exactly the short-covering fuel the band measures. The fuel is larger now than at any point in the ledger.
- **Information reading:** the speculators may simply be right. F-a crossed on 12/11 (first session) and the $85 sustained-premium line lapsed. These are Phase-2 (unwind) markers accumulating on the paper curve. On this reading the shorts describe the transition rather than set up a squeeze.

The band was built as a descriptor: no out-of-sample test, no price validation, and n=0 genuine physical reopenings. It cannot choose between these two readings. Price confirmation and physical evidence choose.

## 4. Forward view (unscored; no row registered — the gate already grades each print)

| Question (event, horizon) | My view | Why |
|---|---|---|
| #19 (as-of Tue 12/15, normally Fri 12/18 15:30 ET) still JOINT NOT-SPENT | **about 95%** | Leg A needs a fall of 27,982+ in one week to reach the deadband; the largest weekly fall in the ledger is 4,681 |
| #19 shorts higher than 146,308 | **about 60%** | The −6.3% day on 12/11 falls inside #19's week, and managed money has been trend-following. The alternative: the #15 pattern (a large build followed by partial covering) repeats |
| #19 prints on time | **conditional** | Federal funding ended 12/11; the Senate advanced a stopgap 85–14 on 12/11, final passage possibly Sat 12/12; a brief lapse is still possible. CFTC's own lapse plan was not read (site stopped this session) |

**Main alternative:** a fast reversal. A Saudi operator statement with a volume, or a measured fall in Gulf exports, would put a net-short book against a physical loss. On 12/01 a mine claim alone moved February about 4.4% in a day.

**What would change my mind:**
- Toward the fuel reading: a BG-02-class confirmation, or the Mon 12/14 OPEC MOMR showing Saudi November near EIA's 8.50 mb/d estimate with a stated cause.
- Toward the information reading: F-a confirmed on the 12/14 window, with Dated Brent converging down toward the future on the same dates. That would make the shorts read as correct and the Phase-2 transition as under way on both curves. It would be a THESIS matter for a full session, not a change made from this note.

## 5. Tradeability (standing rule: a material finding goes to TERRY)

**No card from BRENT.** The energy-long side stays shut under BG-02 and WQ-192, and NOT-SPENT changes no sizing branch. The net-short flip is logged to `combo:paper-physical-gap` (logging only) and sent to TERRY as context for any NOT-FIRED idea TERRY may want to construct; construction is TERRY's.
