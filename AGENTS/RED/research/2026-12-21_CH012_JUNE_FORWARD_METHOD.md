# CH-012 — exact June-forward 30Y: method, fixed BEFORE computing

**Written:** 2026-12-21 (RED S85-d), committed before any MOF curve row is fetched in this session. **Why now:** the pre-written final rule (SAM `red/CHALLENGES.md`, 2026-09-25 passage) grades CH-012 on the MOF 30Y close of 2026-12-30 against "the exact June-forward level (computed at the MOF primary before that date and written here first)". Only the ~3.80% par approximation exists. The review of 12/21 (Will, CATO run `AGENTS/CATO/runs/2026-12-21_red-scheduled-work.md`, NEXUS) asked for the method to be written first: method choice can move the answer by several basis points, which is now about the size of the gap.

**Disclosed before computing:** I have seen the MOF 30Y prints relayed in the review (3.939% on 12/17, 3.867% on 12/16, per SAM) and my own 9/25 approximation (~3.80%). The method below is fixed now and is not revised after the result is seen. Any later change is a dated revision beside this text, never a rewrite.

## Inputs
1. **Curve:** the MOF "Interest Rate (JGB)" row dated **2026-06-26** (`mof.go.jp/english/policy/jgbs/reference/interest_rate/jgbcme_all.csv`, or the current-year file if that row is there). **Check:** the row's 30Y must read 3.759 and 40Y 3.694, the anchor the letter names. If either differs, STOP: report the discrepancy, compute nothing.
2. **Comparison value (for the grade only, not for this computation):** the MOF 30Y on the row dated 2026-12-30.

## Basis
- MOF's published values are treated as **semi-annual-coupon par yields with semi-annual compounding** (MOF's stated basis). If MOF's notes on the file say otherwise, the notes govern and the difference is recorded here as a dated revision before the result is used.
- **The governing figure is the 30-year PAR forward**, because the value it is compared with (the MOF 30Y on 12/30) is a par-type constant-maturity yield. Comparing like with like is the reason for the choice, stated before the number exists. The zero-coupon forward is reported beside it for transparency only; it does not grade.

## Construction
1. **Grid:** semi-annual nodes, 0.5 to 40.5 years.
2. **Par yields at the nodes:** linear interpolation in maturity between the published tenors (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 20, 25, 30, 40). **Below 1 year:** the 1Y value is held flat to 0.5Y (MOF publishes nothing shorter). **The 30.5Y point:** linear between 30Y and 40Y.
3. **Bootstrap:** discount factors by the standard par recursion: for node n with par yield y_n and c = y_n / 2, DF_n = (1 − c × Σ_{i<n} DF_i) / (1 + c).
4. **Forward start:** 0.5 years after 6/26 (node 1). The calendar start, 6/26 to 12/30, is 187 days, about 0.512 years. Holding to the grid is a convention, stated here; the effect is recorded in the output as a sensitivity, and it does not grade.
5. **Forward par yield, 30 years starting at node 1:** F = 2 × (DF_1 − DF_61) / Σ_{i=2..61} DF_i.
6. **Rounding:** three decimals, as MOF publishes. The grade compares MOF's three-decimal 30Y on 12/30 with F rounded to three decimals. Equality counts as "≤" (CONFIRMED), as the rule says.

## Sensitivities reported, none of which grades
- (a) the zero-coupon forward (semi-annual compounding) for the same window;
- (b) interpolating zero rates instead of par yields between tenors;
- (c) a 0.512-year start instead of 0.5.

If (a) to (c) spread more than the eventual gap between F and the 12/30 MOF close, the grade still uses F. The spread is reported beside the grade, so a reader can see how near the margin it was.

## What the rule then says (unchanged, quoted from the 9/25 passage)
CONFIRMED if the MOF 30Y close on 2026-12-30 is ≤ F; DISMISSED only if it is above F AND a driver attribution registered by SAM before the grade date names an undiscounted demand shock; otherwise NO-VERDICT, written as such.

## Where it is written
Per the rule it goes "here first", that is, into SAM's `red/CHALLENGES.md`. Today's root rules and RED's charter allow writing in another desk's directory only through a self-authored inbox packet. So F is computed and kept in this RED file, and it goes to SAM by packet. Whether RED may write SAM's `red/` rail directly is a question for PROME; it is not assumed.

---

## RESULT — computed 2026-12-21 10:42 EST (`date`), after the method above was committed (c9afe86646)

**Source:** MOF `historical/jgbcme_all.csv` (the `jgbcme_all.csv` path at the folder root returned 404), fetched 12/21, HTTP 200. **Anchor check PASSED:** the 2026/6/26 row reads 30Y 3.759 and 40Y 3.694. Full row: 1Y 1.175 · 2Y 1.409 · 3Y 1.553 · 4Y 1.755 · 5Y 1.915 · 6Y 2.039 · 7Y 2.181 · 8Y 2.344 · 9Y 2.482 · 10Y 2.611 · 15Y 3.176 · 20Y 3.506 · 25Y 3.758 · 30Y 3.759 · 40Y 3.694.

| Figure | Value | Grades? |
|---|---|---|
| **F, 30Y par forward starting 0.5Y (governing)** | **3.826** (3.8257) | **yes** |
| (b) zero-rate interpolation, par forward | 3.828 | no |
| (c) start at 0.512Y, par forward | 3.827 | no |
| (a) zero-coupon forward 0.5 to 30.5Y | 4.118 | no: a different kind of yield (a zero rate on an upward-sloping curve), not comparable with MOF's par 30Y |

The par variants span 0.2bp. Interim point: 30.5Y par node 3.7557 (the 9/25 approximation used 3.756). DF at 0.5Y 0.994159.

**MOF's basis notes were not read.** The semi-annual par basis is the method's stated assumption and is not confirmed at the notes.

**Live context (does not grade):** MOF 30Y **3.953 on 2026/12/18**, the day of the Bank of Japan hike and after it (current-month file, fetched 12/21), and 3.939 on 12/17. That is 12.7bp above F. On today's level the 12/30 grade is NOT CONFIRMED. It is DISMISSED only if SAM has registered, before the grade date, an attribution naming an undiscounted demand shock; otherwise it is NO-VERDICT. CONFIRMED needs the 12/30 close at 3.826 or below.

Script: kept in the session scratchpad, not committed. It reads the CSV path as an argument; the bootstrap is the recursion in Construction step 3.

---

## MOF BASIS CHECK — 2026-12-21 11:38 EST (`date`), S85-e, on Will's 12/21 instruction. A dated revision to the Basis section; no number changes

**Source, read directly:** MOF "Interest Rate (Q & A)", `mof.go.jp/english/policy/jgbs/reference/interest_rate/qa.htm`, and the method PDF it links, "Calculation method of interest rate (Outline)" (`outline-e.pdf`). Both fetched 12/21, HTTP 200.

**What MOF says:**
- The published rate is "the semiannual compound interest rate on a constant maturity basis calculated on prevailing prices of fixed income JGBs in the secondary market at the market closing time (3pm)".
- The prices come from JSDA reference statistical prices (yields).
- The curve is formed by a **cubic spline through the yields to maturity of selected actual JGBs**. Grid points run at 1-year steps from 1 to 40 years. At each grid point MOF selects the on-the-run issue and the nearest-maturity issues on either side; for 21–30Y and 31–40Y these are 30Y and 40Y bonds.

**Conclusion:**
| Point | My method assumed | MOF | Consequence |
|---|---|---|---|
| Compounding | semi-annual | semi-annual | matches |
| Kind of yield | par yield | **constant-maturity yield to maturity of actual coupon bonds, not a par yield** | a label mismatch. Material only if the 30Y input sits far from a par yield, which is unlikely; see below |
| Between published tenors | linear | cubic spline (on 1Y grids MOF does not publish beyond 10Y) | measured: spline on the published points gives **3.824** (−0.2bp) |

**Is the yield-to-maturity versus par mismatch material? Measured, not argued.** F barely depends on the intermediate tenors. Lowering every 15–25Y input by 10bp, which is about the size of a coupon effect on old discount bonds, moves F by −0.06bp. F moves about one-for-one with the 30Y and 40Y inputs: −3bp there gives −3.1bp in F. So only the 30Y and 40Y points matter, and there MOF's selected bonds are recent 30Y and 40Y issues. Their coupons are set near prevailing yields at issue, so their yield to maturity sits close to a par yield. The comparison value on 12/30 is the same MOF 30Y series, built the same way. A coupon bias in the 30Y point would appear on both sides of the comparison and largely cancel.
**Limitation:** that cancellation is reasoning; it is not measured bond by bond (JSDA bond-level prices were not pulled). The size of the coupon effect at the 30Y point is UNKNOWN, believed small.

**Result:** no material mismatch found. **F = 3.826 stands as the governing level,** under the method as committed (c9afe86646). The labels are corrected: the inputs are MOF constant-maturity yields to maturity, used as proxies for par yields. Sensitivities now span 3.824 to 3.828. The near-margin zone on 12/30 is a 30Y close between about 3.82 and 3.83. Inside that zone the grade still uses F, and the spread is shown beside the grade.

**Dismissal condition, preserved in full (unchanged, from the 9/25 rule):**
- **CONFIRMED** if the MOF 30Y close on 2026-12-30 is at or below F.
- **DISMISSED only if** that close is above F **AND** SAM registered, **before the grade date**, a driver attribution that **names an undiscounted demand shock**. SAM merely identifying some cause does not qualify. An attribution registered on or after 12/30, or one that names a cause other than a demand shock not already discounted, does not qualify either.
- **Otherwise NO-VERDICT,** written as such.
