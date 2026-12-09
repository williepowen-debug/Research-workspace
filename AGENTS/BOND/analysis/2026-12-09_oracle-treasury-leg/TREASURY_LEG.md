# Oracle's February and November 2026 bonds: how much of the yield rise was Treasuries, by maturity

**Written:** 2026-12-09 12:58 EST (`date`), BOND, on PROME's packet `inbox/2026-12-09_from-PROME_owed-today-and-this-week.md` item 2(a) (Will 12/08 17:51 ET: "Well the rate/treasury yield is something we are tracking as well."). BOND's lane only: the Treasury leg. No trade view.

**Basis:** Oracle's own pricing term sheets (free writing prospectuses) on EDGAR, read 12/09 through `scripts/sec_contact.py`: February `0001193125-26-033882` (trade date **February 2, 2026**) and November `0001193125-26-443918` (trade date **November 2, 2026**). Each tranche states its benchmark Treasury, that Treasury's yield at pricing, the spread, and the reoffer yield. Text extracts saved beside this file. Cross-check: H.15 constant-maturity closes (FRED DGS3/5/7/10/20/30) for the same two dates.

## The split (reoffer yield, not coupon)

| Tenor (Oracle maturity Feb → Nov) | Benchmark Treasury yield Feb → Nov | Treasury move | Oracle spread Feb → Nov | Spread move | Oracle reoffer yield Feb → Nov | Total move | Treasury share |
|---|---|---:|---|---:|---|---:|---:|
| 3Y (2029 → 2029) | 3.646% (3.500% Jan-2029) → 4.662% (4.875% Oct-2029) | **+101.6bp** | +95 → +240 | +145 | 4.596% → 7.062% | +246.6bp | 41% |
| 5Y (2031 → 2031) | 3.838% → 4.714% | **+87.6bp** | +115 → +275 | +160 | 4.988% → 7.464% | +247.6bp | 35% |
| 7Y (2033 → 2033) | 4.054% → 4.801% | **+74.7bp** | +130 → +305 | +175 | 5.354% → 7.851% | +249.7bp | 30% |
| 10Y (2036 → 2037, one year longer) | 4.279% (4.000% Nov-2035) → 4.915% (4.625% Aug-2036) | **+63.6bp** | +145 → +310 | +165 | 5.729% → 8.015% | +228.6bp | 28% |
| 20Y (2046 → 2046) | 4.858% (4.625% Nov-2045) → 5.317% (5.125% Aug-2046) | **+45.9bp** | +170 → +335 | +165 | 6.558% → 8.667% | +210.9bp | 22% |

**Answer: the Treasury leg was 0.46 to 1.02 points, largest at the short end; Oracle's own spread was 1.45 to 1.75 points.** PROME's rough 0.4 to 1.2 is replaced by these figures. Spread widening was the larger part at every maturity: about 59% to 78% of the rise. The 2056 and 2066 tranches had no November match (the November deal stopped at 2046).

**The Treasury leg itself was a bear flattener:** 3Y +101.6bp against 20Y +45.9bp. The front end moved most because the Fed path moved (hikes came to be priced, the strip now peaking in Sep-2027), so Oracle's short bonds took the most rate damage and its long bonds took the most spread damage relative to rates.

**Cross-check, H.15 closes 2/2/2026 → 11/2/2026:** DGS3 3.64 → 4.65 (+101) · DGS5 3.83 → 4.70 (+87) · DGS7 4.05 → 4.79 (+74) · DGS10 4.29 → 4.91 (+62) · DGS20 4.85 → 5.31 (+46) · DGS30 4.90 → 5.28 (+38). Within 2bp of the term sheets' benchmark moves at every tenor (closes vs pricing-time yields; constant maturity vs a specific note). [CONF MIRROR FRED, read 12/09 before 12:58 ET]

⚠️ **Coupon vs yield:** VULCAN's "+2.1 to +2.5 points" is the coupon step; the reoffer-yield step above is +2.11 to +2.50. The two agree to within 0.03 points at matched tenors; the split uses yields because the term sheets state yields and spreads, not coupons.

## Baseline for item 2(b): the long end since 6/30 and since 9/30 (before today's decision)

| Series (H.15 via FRED) | 6/30 | 9/30 | 12/07 (latest) | 6/30 → 9/30 | 9/30 → 12/07 |
|---|---:|---:|---:|---:|---:|
| 10Y nominal DGS10 | 4.44 | 5.29 | 5.01 | +85bp | −28bp |
| 20Y nominal DGS20 | 4.93 | 5.68 | 5.41 | +75bp | −27bp |
| 30Y nominal DGS30 | 4.91 | 5.64 | 5.37 | +73bp | −27bp |
| 10Y real DFII10 | 2.20 | 2.93 | 2.89 | +73bp | −4bp |
| 30Y real DFII30 | 2.73 | 3.33 | 3.24 | +60bp | −9bp |

**What that means for the funds' marks [EST, BOND's arithmetic, bond terms not read]:** a 2045 or 2049 bond yielding 6.5% to 7.5% has a modified duration of about 10 to 11.7 (par bond, semiannual; computed 12/09). So the 20- to 30-year Treasury rise of about 73 to 75bp from 6/30 to 9/30 alone is worth about 7.3 to 8.8 points of price, inside DEWEY's 4 to 10 point markdowns; that supports "mostly the Treasury move". From 9/30 to 12/07 Treasuries gave back about 27bp, worth about +2.7 to +3.2 points before any spread change. **Most of the long end's fall since 9/30 is inflation compensation, not real yield** (real 30Y −9bp of nominal −27bp), so a 12/31 mark that recovers would be recovering on breakevens, not on a lower real rate.

⚠️ The Saline 2045 and Hyperion 2049 coupons, spreads and holders' marks are DEWEY's and VULCAN's; I did not read them. The duration range is generic for that maturity and yield.

**Still owed for 2(b):** today's decision (14:00 ET) and Thursday's 30-year reopening, then the change since 9/30 by maturity re-read, in the curve memo.

## Forward view (unscored, not registered)

The Treasury leg's share is likely to stay the smaller part for Oracle's long bonds. With a hike about 100% priced, today's decision should move the front end more than the 20- to 30-year sector, unless the projections or the press conference change the path beyond 2027. I put about 60% on the 20- to 30-year Treasury yields closing 12/31 within ±15bp of 12/07 (5.41 / 5.37). The alternative that would change the 12/31 marks most is a long-end selloff on supply or term premium (the 30-year reopening Thursday is the first test). What would change my mind: a 30-year reopening that fires its composition bar, or ACM 10Y term premium rising back above 0.70% from 0.6150% [12/08].
