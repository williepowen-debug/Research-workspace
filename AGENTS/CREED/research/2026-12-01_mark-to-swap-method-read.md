# Mark to Swap: method read (CREED, 2026-12-01)

**Written:** 2026-11-30 23:12 ET (2026-12-01 04:12 UTC, from `date`). Session `creed-m2s-2026-11-30-70978bf5`, launched by PROME on Will's word (22:58 ET 11/30, verbatim "CREED yes."). **Scope:** a method read of "Mark to Swap: How the Market is Mispricing the AI Boom" (pseudonymous "Groundbreaker", dated 2026-11-20), as carded by WALTER in `BOARD/SIG-W-20261201-009-*`. **No CREED band, gate, score, vector or card moves.**
**Inputs read:** the card whole; the essay's text whole from Will's own file (`Mark to Swap_ How the Market is Mispricing the AI Boom.docx`, his Downloads folder; images not opened, so the campus table is WALTER's transcription of the appendix image). Arithmetic: `research/2026-12-01_mark-to-swap/recompute.py` (re-runnable; its output is quoted below).
**Limits that travel with every figure here:** the essay's numbers are a pseudonymous author's transcription that WALTER verified at no source and CREED did not verify either (CDS levels are LIQUID's to check). The campus marks are a model; no campus has traded at these values, and the essay says so. **Author-tested only:** no independent reader has checked this memo.

---

## 0. Verdict, in plain words

**Directionally right, overstated, and its own calibration points argue against its central step.**

- The formula is the standard way single-tenant, long-lease property is priced: a bond-like yield made of a Treasury rate, a charge for the tenant's credit and a charge for owning a building. Pricing that charge off the tenant's credit **rating** is ordinary practice. The essay's new step is to price it off the tenant's **credit default swap** (the market price of insuring the tenant's debt) and to assume the building's value follows the swap almost one-for-one (83%).
- The three "checks" are real (two confirmed at the company's own documents, one reported by secondaries only), but all three fit the formula **at the agency rating, not at the swap**. The cleanest one is a $5B November purchase of Amazon-leased buildings at a 7.0% cap rate; at Amazon's swap, the essay's own formula says 7.65%, i.e. the buyer paid about 8.5% more than "mark to swap" says the buildings are worth. The essay concedes the point ("the disagreement is which rating goes in") and argues the market is wrong. That is a forecast, not a measurement.
- Its arithmetic reproduces: 15 of 21 single-payer rows land within rounding; where it misses (6 rows), its equity mark is **milder** than its own formula, not harsher.
- The result is most sensitive to **how long the tenant's credit risk is assumed to last**, not to the 50% recovery assumption. The essay uses a perpetual cap rate, so a five-year swap is charged against every year of the building's life, including the years after the lease ends. Charging it only over a 15-year lease cuts the Abilene mark from -26% to about -8%. The recovery assumption, moved across S&P's own 35% to 55% range, moves Abilene only between -24% and -31%.
- Real transaction evidence splits by tenant. **Oracle- and CoreWeave-linked debt is repricing** (Project Jupiter loans quoted 89 to 91 cents, FT via Reuters, 2026-09-18). **Hyperscaler-leased assets are not** (the Amazon purchase at 7.0%, and Meta's Hyperion bond, whose spread over Treasuries narrowed from issue to 2026-09-22 while Meta's swap widened).
- **CREED's estimate of the 25-campus marks under defensible assumptions:** value about **-5%** (range -3% to -14%) against the essay's -16%; equity about **-12%** (range -7% to -33%) against the essay's -40%. The losses concentrate in the Oracle and CoreWeave campuses, which is where the essay's case is strongest. This is a model judgment on a model, using rough cost weights; it is not a price.

---

## 1. The arithmetic

### 1a. Is this how credit-tenant-lease and net-lease property is priced?

| Element | Essay | Practice | Departure |
|---|---|---|---|
| Structure | cap = 10Y + credit premium + building premium − rent growth | Credit-tenant-lease (CTL) loans are sized to the rent and rated on the tenant; CTL and long net-lease buildings are priced as a bond spread over a Treasury plus a real-estate premium. The essay quotes Clifford Chance ("The Data Center Lease Is the Bond", July 2026) and Moody's (Feb 2026) to the same effect; CREED did not open either. | None in form. |
| Credit input | 5Y CDS of the payer | The tenant's **rating** or its **bond spread at a matching maturity** | The swap is a five-year instrument; the leases run 12 to 20 years (Amazon shells 12; Digital Realty 15; Galaxy Helios 15). The essay applies a five-year rate as a permanent annual default rate. |
| Pass-through | CDS/(1−40%) × (1−50%) = 0.833 of the swap | No published market regularity found. CREED's search found one quarterly datum: Walgreens net-lease cap rates rose 15 bp in Q4 2023, the quarter Moody's cut Walgreens to junk (Boulder Group via GlobeSt 2024-01-16; **search summary only, article body not retrieved**). That is far below 83% of a junk-downgrade spread move. | The 83% is an assumption, not an observed coefficient. |
| Recovery | landlord recovers 50% (S&P data-center range 35% to 55%, per the essay; not opened by CREED) | A landlord of a bankrupt tenant keeps the building and has a capped lease-rejection claim; re-letting value for a **powered** campus depends on whether other AI tenants want power at that site, which is correlated with the same cycle. | Plausible as a level; the problem is the correlation, not the number. |
| Horizon | perpetuity (a cap rate) | CTL desks price the lease term and the residual ("dark value") separately; cap rates for net-lease assets rise as remaining term shortens (general market practice, INFERRED: not sourced in this session). | **The largest departure.** See 1c. |
| Building premium | 1.75 points, fitted to one Northern Virginia deal | Varies with location and escalator. Boulder Group's Q1 2026 tenant profiles put Chase (AA-) bank branches at 5.00% to 5.30% and Wells Fargo (BBB+) at 4.90% to 5.20% (via search summary, **report not retrieved**): a weaker tenant at a lower cap rate. Location dominates credit at that scale. | Holding 1.75 fixed across remote Texas, North Dakota and Virginia is the essay's own stated caveat. |
| CDS-bond basis | concedes hedging demand widens the swap | Banks hedging construction exposure buy protection; that widens the swap beyond default risk. | Biases the essay's marks toward loss. Size UNKNOWN. |

### 1b. The essay's own arithmetic reproduces (shown)

Model, per $1 of cost: cap at signing `cap0 = T0 + 0.833·s0 + 1.75`; after `cap1 = cap0 + 0.833·(s1 − s0)` (Treasury held); value `V = YoC / cap`; loan = loan-to-cost; equity = V − loan. The table does not give the signing ten-year `T0`, so it is backed out from the essay's own value mark, and the **equity column is the independent test**.

**Abilene (Oracle 50 → 316 bp, yield on cost 7.5%, loan-to-cost 63%), worked by hand:**
- Swap move 266 bp × 0.833 = **2.217 points** added to the cap rate.
- Value −26% ⇒ cap1/cap0 = 1/0.74 = 1.351 ⇒ 2.217/cap0 = 0.351 ⇒ **cap0 = 6.31%**, **cap1 = 8.53%**; implied T0 = 6.31 − 1.75 − 0.417 = **4.15%** (plausible for a 2024-25 signing).
- V0 = 7.5/6.31 = **1.188** per $1 cost (a 19% development profit at signing); equity0 = 1.188 − 0.63 = **0.558**.
- V1 = 1.188 × 0.74 = **0.879**; equity1 = 0.249 ⇒ equity **−55.4%**. Essay: **−55%**. ✓
- With the ten-year at 5.00%: cap = 8.53 + (5.00 − 4.15) = 9.38 ⇒ V = 0.800 ⇒ equity −69.5% (script range −68% to −71%). Essay: **−71%**. ✓

**Core Scientific (CoreWeave 380 → 1,145 bp, YoC 10.3%, LTC 60%):** move 765 × 0.833 = 6.375 points; value −42% ⇒ cap0 = 8.80%, implied T0 = 3.88%; V0 = 1.170, equity0 = 0.570; V1 = 0.679, equity1 = 0.079 ⇒ **−86%** (range −85% to −87%). Essay **−82%**: the essay is 3 to 5 points milder than its own formula.

**Hyperion (Meta 48 → 112 bp, YoC 8.7%, LTC 92%):** move 64 × 0.833 = 0.533 points; value −8% ⇒ cap0 = 6.13%, implied T0 = 3.98%; V0 = 1.419, equity0 = 0.499; V1 = 1.306, equity1 = 0.386 ⇒ **−23%** (range −22% to −25%). Essay **−18%**: milder than its own formula.

Script output (value mark taken as printed ±0.5 point for rounding; equity recomputed):

| Campus | T0 implied | Equity, essay | Equity, recomputed | 10Y 5.00%, essay | recomputed |
|---|---|---|---|---|---|
| Abilene | 3.98–4.31 | −55% | −55% .. −56% | −71% | −71% .. −68% |
| Frontier | 3.78–4.13 | −78% | −86% .. −97% | wiped | wiped |
| Lighthouse | 3.78–4.13 | −84% | −100% .. wiped | wiped | wiped |
| The Barn | 3.78–4.13 | −66% | −64% .. −68% | −88% | −90% .. −89% |
| Polaris Forge 2 | 3.78–4.13 | −57% | −55% .. −57% | −76% | −78% .. −74% |
| Jupiter | 3.81–4.30 | −99% | −88% .. wiped | wiped | wiped |
| Core Scientific | 3.71–4.07 | −82% | −85% .. −87% | −88% | −95% .. −94% |
| Helios I | 3.71–4.07 | −89% | −95% .. −98% | −97% | wiped |
| Helios II | 3.71–4.07 | wiped | wiped | wiped | wiped |
| Polaris Forge 1 | 3.71–4.07 | wiped | wiped | wiped | wiped |
| Elk Grove | 3.71–4.27 | wiped | wiped | wiped | wiped |
| Digital Drive | 3.84–4.49 | wiped | wiped | wiped | wiped |
| Sullivan County | 3.15–4.39 | −11% | −11% | −33% | −57% .. −31% |
| River Bend | 3.31–4.36 | −13% | −12% .. −13% | −39% | −53% .. −31% |
| Black Pearl | 3.69–4.65 | −12% | −12% | −32% | −39% .. −20% |
| Stingray | 3.53–4.87 | −10% | −10% | −26% | −42% .. −13% |
| El Paso | 3.61–5.41 | −9% | −10% .. −13% | −19% | −50% .. +6% |
| Hyperion | 3.59–4.43 | −18% | −22% .. −25% | −43% | −64% .. −47% |
| Sandersville | 3.61–5.41 | −11% | −10% .. −13% | −26% | −49% .. +6% |
| Beacon Point | 4.00–4.72 | −21% | −21% | −37% | −44% .. −29% |
| Storey County | 3.55–4.16 | −23% | −22% .. −23% | −46% | −54% .. −44% |

**Result:** 15 of 21 rows reproduce within rounding; 6 miss (Frontier, Lighthouse, Core Scientific, Helios I, El Paso by 1 point, Hyperion), each with the essay **milder** than its formula. The four blended-Google rows (Lake Mariner, Barber Lake, Abernathy, Hawesville) were left out: their payer is a mix and the table does not give the split. The essay's two calibration sums also reproduce: 4.40 + 0.58/0.6 × 0.5 + 1.75 = **6.63%**; 4.40 + 3.70/0.6 × 0.5 + 1.75 = **9.23%**. **So the arithmetic is not where the essay is weak.** Wide ranges in the 10Y-5.00% column for the small-move rows are a rounding artefact (a −4% value mark printed to the whole point cannot pin T0).

### 1c. Which assumption the result is most sensitive to

Abilene, same inputs, one assumption changed at a time (script):

| Assumption | Value | Equity |
|---|---|---|
| Essay: 50% building recovery (pass-through 0.833), perpetual cap rate | −26.0% | −55.3% |
| Building recovery 55% (top of S&P range per essay; 0.750) | −24.0% | −51.1% |
| Building recovery 35% (bottom of range; 1.083) | −31.4% | −66.7% |
| 0.833, credit charge applied over a **15-year lease** only, the building after the lease valued at the signing cap rate | **−7.8%** | **−16.6%** |
| 0.833, 10-year lease | −4.3% | −9.2% |
| Half pass-through (0.417), 15-year lease | −4.1% | −8.7% |

**The horizon dominates.** A perpetual cap rate at 6.31% puts about 39% of the value beyond year 15; the essay charges Oracle's current default rate against all of it. Two cautions against over-reading the correction: (1) re-letting value for a GPU campus is itself tied to the AI cycle, so the residual is not risk-free (a residual valued 2 points wider still gives only −8.6%); (2) for a distressed name the five-year swap overstates the default rate in later years (an inverted credit curve), which cuts the same way. CREED could not obtain Oracle's or CoreWeave's 10-year CDS at no cost: **UNKNOWN**.

---

## 2. The three calibration points

| Point (essay's claim) | Status | Source read, date | What the source actually says | Notes |
|---|---|---|---|---|
| Digital Realty bought Blackstone's interest in three Northern Virginia data centers at "over 6.5%", tenants about AA- | **CONFIRMED (VERIFIED)** | Digital Realty 8-K Exhibit 99.1, release dated 2026-06-29 (sec.gov, read 2026-12-01) | "$3.5 billion" for Blackstone's "blended 64% equity interest"; "gross value of $7.8 billion, reflecting an expected initial stabilized capitalization rate of over 6.5%"; "15-year leases with a blended average AA- customer credit rating and 3.6% annual rent escalators"; two buildings stabilize 1H 2027, the third 1H 2028 | A **forward, stabilized** yield on buildings not yet stabilized, not an in-place cap rate. It is the **fit** for the 1.75-point premium (4.38 ten-year on 6/29 + 0.34 + 1.75 = 6.47%), so it cannot also be a test. |
| KBW valued Core Scientific's AMD leases at 6.7% (single-A) and CoreWeave leases at 9.2% (single-B) | **REPORTED (secondary only; INFERRED)** | Search summaries of blockspace.media write-ups of KBW notes; **blockspace.media refused automated access (HTTP 403) on two pages; not retried, no route-around.** KBW's notes are not public. | Secondaries carry **6.6%** for AMD (single-A) and 9.2% for CoreWeave (single-B) in a later note; a July note carried **6.7%** on the new AMD leases and **8%** on the CoreWeave leases. KBW also reportedly said equity investors likely want **above 10%** on the CoreWeave leases, and that project debt backed by the CoreWeave leases is rated BB- and trades **tighter** than CoreWeave's unsecured bonds. | The essay's pair (6.7 and 9.2) appears to mix two notes; the same-note pair is 6.6 and 9.2, which fits the formula even better (implied pass-through (9.2 − 6.6)/(3.70 − 0.58) = 0.83). But these are an **analyst's chosen inputs**, built the same rating-based way, not market prices. |
| A Blackstone vehicle bought two AWS-leased shells "this month" at 7.0% | **CONFIRMED (VERIFIED), with a correction** | Blackstone Digital Infrastructure Trust (BXDC) press release, Business Wire, 2026-11-16, via Finviz repost (read 2026-12-01) | "a 75% majority interest in two joint ventures with Amazon Web Services"; "13 newly constructed powered shells across two AWS data center campuses"; "valued at approximately $5 billion"; "an initial capitalization rate of 7.0%"; AWS leases back "100% of the portfolio on a triple net basis", initial term 12 years, fully extended 32; close expected Q4 2026 | **13 shells on two campuses, not "two shells".** Announced, not yet closed. AWS keeps 25%. Escalator not in the release (2.75% per secondaries). **This point cuts against the thesis:** with the ten-year at 5.12% on 11/16 (FRED DGS10), the formula at Amazon's AA rating gives **7.15%**, at Amazon's 94 bp swap **7.65%**. The market paid 7.0%. |

**What the three points do and do not show.** They show that the CTL formula, fed **agency ratings**, reproduces where data-center leases have been priced in 2026. They do not test the essay's claim, which is about **changes over time in one tenant's swap** passing into value. On the one point where the swap and the rating diverge (Amazon, 94 bp swap vs about 34 bp for the AA median on the essay's grid), the market used the rating.

---

## 3. Transaction evidence on the other side (and on the essay's side)

| Asset / instrument | Tenant | Print | Date, source | Reading |
|---|---|---|---|---|
| BXDC 75% of two AWS JVs, 13 shells | Amazon | 7.0% initial cap, about $5B | 2026-11-16, BXDC release (VERIFIED) | **Against.** Priced at the rating, not the swap (section 2). |
| Beignet Investor LLC, $27.3B 6.581% senior secured notes due 2049 (Meta Hyperion) | Meta | **94.4** cents on 2026-09-22 (record low; about 110 soon after pricing; about 96 late July) | Protos (dated "Sep 23", ©2026), citing pricing data; PIMCO marks at 94.5; **secondary** | **Against.** CREED's arithmetic: yield about **7.08%** at 94.4 (assumes a bullet bond; the notes may amortize, which would shorten duration). Spread over the 20-year Treasury about **175 bp** (20Y 5.33% on 9/22) against about **202 bp** at issue (6.581% vs 20Y 4.56% on 2025-10-16). The price fall is all Treasuries (+77 bp); the credit spread **narrowed** about 27 bp while Meta's swap widened from about 45 bp at first trades (essay) toward 112 (Nov 17-19, essay). Meta's swap on 9/22 itself: UNKNOWN. No November price found. |
| Blue Owl Digital Infrastructure Trust: Project Crossing III, Gainesville VA, 54 MW | Amazon, lease to 2042 | bought for **$779.5M**; $513M single-asset CMBS (about 66% of price); AAA talk **+195 bp over the 10-year** | Commercial Observer 2026-11-19 (talk, not final) | **Neutral to against.** An Amazon-leased asset is still being bought and financed at a normal leverage level in November. Final pricing not found. |
| Sopaipilla Investor (Meta El Paso), $12B notes due 2048 | Meta | early talk "above 7%"; buyers wanted about 0.4 points over Hyperion; S&P A+, Fitch and KBRA AA- | PrimeXBT news, 2026-07-24 (secondary) | **Mildly for.** A second Meta-lease deal needed a concession, but at single-A pricing, nowhere near BBB- swap levels. |
| Related Digital Michigan ("The Barn"), $16B notes, 7.5% due 2045 | Oracle | priced at **98.75** | Bloomberg via The Star, 2026-04-27 | Context. CREED arithmetic: yield about 7.63% (bullet assumption), about 275 bp over the 20-year (4.88%). Lenders already charged a wide spread at signing. |
| Galaxy Helios Data Centers II, $3.507B senior secured notes, 9.875% due 2031 | CoreWeave | priced at a 9.875% coupon | Galaxy, 2026-07-23 (via secondaries) | **Mixed.** Lease-backed secured debt priced well inside CoreWeave's unsecured bonds (option-adjusted spreads 794 to 974 bp per a KBW-sourced secondary, date unclear): the structure and the building matter, which the pure swap mapping ignores. |
| Project Jupiter (Stack / Blue Owl, New Mexico), about $18B of loans | Oracle | quoted **89 to 91 cents** by syndicate banks including Santander and Jefferies | FT via Reuters, 2026-09-18 (The Star repost) | **For.** The essay's mechanism, visible in a real price: Oracle-linked construction debt below par. Jupiter also has an Oracle force-majeure notice (per the essay's sources, not read), so it is not a clean read of swap pass-through. |
| HSBC sold about $300M of a Jupiter loan "in the mid-80s" | Oracle | mid-80s | Bloomberg via secondaries (fourweekmba), November 2026; **essay's row-5 claim, still UNVERIFIED at a primary** | **For**, if confirmed. BROCK owns this verification. |
| $38B Vantage Texas/Wisconsin construction loans (Frontier and Lighthouse) | Oracle | syndication running over six months; some holders reportedly willing to sell at a discount | secondaries (aiweekly, Yahoo/FT relays), dates inconsistent | **For**, weakly. No price. |

**Net:** a **bifurcation**, not a uniform repricing. Where the payer's swap is still inside investment grade on the essay's own grid (Microsoft, Alphabet, Amazon, Meta, NVIDIA, all under 134.6 bp), the 2026 prints show buyers and bondholders pricing at the rating. Where it is not (Oracle 316, CoreWeave 1,145), debt prices have moved the essay's way. No 2026 appraisal or equity sale of any of the 25 campuses was found: SEARCH-NOT-FOUND (queries: "Oracle-leased data center campus loan sale refinancing 2026"; "data center ABS CMBS pricing November 2026"; "Beignet Investor Hyperion bonds 2026 price"; "Galaxy Helios II pricing").

**Listed data-center landlords (context only, not CREED's S8a vector, which was not recomputed):** DLR $189.28 (6/29) → $178.77 (11/16) → $162.46 (11/20) → $164.08 (11/30); EQIX $1,074.62 → $1,037.86 → $968.22 → $983.30; BXDC $21.71 → $16.74 → $15.41 → $15.47 (yfinance closes via `FORGE/tools/market-data/fetch.py`, pulled 2026-11-30 23:06 ET; price, not total return; no corporate-action check run). DLR fell 9.1% and EQIX 6.7% in the week of 11/16 to 11/20, the week the essay was published. **No cause is attributed here**; that week also carried other AI-credit news.

---

## 4. How much would the 25-campus marks change?

Method: each payer group gets a rough cost weight (Oracle $99B, Meta $46B, CoreWeave $25B, Google $20B, NVIDIA $10B, Amazon $6B; INFERRED from press-reported loan sizes divided by the table's loan-to-cost, e.g. Frontier $23.25B / 93%, Hyperion $27.3B / 92%), split equally within a group. These weights give **−18.0% value / −43.4% equity** under the essay's own assumptions against its printed −16% / −40%, so each scenario is reported both raw and **scaled to the essay's print** (ratio method; it carries the weight error only to second order).

| Scenario | Value (scaled) | Equity (scaled) |
|---|---|---|
| Essay | −16% | −40% |
| Building recovery 55% | −14.8% | −37.4% |
| Building recovery 35% | −19.4% | −45.6% |
| Perpetuity, but payers inside investment grade priced at their rating (zero pass-through; BXDC and Beignet evidence), Oracle/CoreWeave full | −13.9% | −32.9% |
| 15-year lease horizon, all payers at 0.833 | −5.6% | −14.0% |
| **CREED central: inside-IG payers at rating, Oracle/CoreWeave at 0.833 over a 15-year lease** | **−5.0%** | **−12.2%** |
| As central, Oracle/CoreWeave half pass-through | −2.7% | −6.7% |

**Reading:** defensible assumptions put the aggregate value mark between about **−3% and −14%** and the equity mark between about **−7% and −33%**, central **−5% / −12%**, against the essay's −16% / −40%. The direction survives every scenario; the size does not. The Oracle and CoreWeave rows carry nearly all of the loss in every scenario, and that is where the real loan prices (Jupiter) agree with the essay. Equity is floored at zero per campus (a "wiped" campus counts as −100%, the excess falls on the loan).

---

## 5. CREED's own book (no band, gate or grade moves)

None of this touches `CREED-T-04` (CMBS re-default after modification), the office lane, or the frozen bands. The 25 campuses are financed with bank construction loans, 144A project bonds and private placements, not in the conduit CMBS universe CREED's Trepp delinquency reads measure; data-center single-asset CMBS (such as Blue Owl's Crossing III) is a growing but separate corner, and the one print found (Amazon tenant, AAA talk +195 over the 10-year) shows no stress. The REIT tape (S8a, `VX-CREED-7.01`) includes data-center REITs; the 11/16 to 11/20 drop in DLR and EQIX is noted above without a vector recompute. Logged as a combination-watch item only (`KB-CREED-148`, `combo:single-tenant-moves`: single-tenant credit risk in a different property type); it scores nothing.

**Tradeability (one line):** CREED brings no card; if TERRY reads one, the evidence supports exposure to Oracle- and CoreWeave-dependent sponsors and lenders, not to hyperscaler-leased landlords, and the essay's campus marks are not prices.

**What the evidence implies, for a trade read (WQ-696 form):** Oracle- and CoreWeave-dependent data-center collateral is being repriced in debt markets now (Jupiter loans at 89 to 91, September); hyperscaler-leased collateral is not (BXDC 7.0%, November). Horizon: the next one to two quarters of loan, bond and NAV prints. Invalidation: Oracle-linked loans and notes return to par while Oracle's swap stays wide, or hyperscaler-leased assets start trading at the swap-implied yields. Unknown: Oracle's and CoreWeave's longer-dated CDS, the actual lease escape clauses, and whether any campus owner has had to sell or refinance.

---

## 6. Forward view (proportionate, unscored)

**Expect** the bifurcation to persist through Q1 2027: Oracle- and CoreWeave-linked debt marks stay below par and widen if Oracle is cut to high yield, while hyperscaler-leased deals keep clearing near their rating. **Meaningful alternative:** a broad hyperscaler swap widening (the essay's "migration" loop) reaches the Meta and NVIDIA-guaranteed bonds, so Beignet's spread over Treasuries widens with Meta's swap; that would move the central estimate toward the essay's. **What would change my mind, either way:**

| Observable (next quarter) | Shows the essay right | Shows it wrong |
|---|---|---|
| Beignet (Hyperion) spread over the 20-year vs Meta's 5Y swap | spread widens with the swap | spread flat or tighter while the swap is wide |
| BXDC close (Q4 2026) and Blue Owl Crossing III final AAA spread | repriced, delayed or widened past +195 | closes at 7.0%, AAA at or inside talk |
| Jupiter loan and $38B Vantage loan prices; Michigan 7.5% 2045 and Galaxy 9.875% 2031 note prices | further below par as Oracle/CoreWeave swaps stay wide | back toward par with swaps still wide |
| Oracle rating action (S&P BBB-; Moody's Baa2 negative, per the essay) | a cut to high yield, then index selling | affirmation and tighter swap |
| Any appraisal, NAV mark or sale of one of the 25 campuses | a mark near the essay's | a mark near cost |

Rough odds (unscored, CREED's judgment): about **60%** that by end-February 2027 the Oracle-linked loans still quote below 95 while hyperscaler-leased deals keep clearing at rating-level pricing (the bifurcation holds); about **25%** that hyperscaler-leased instruments also reprice with their swaps (the essay's full case); about **15%** that Oracle-linked debt recovers toward par. No registered prediction; nothing here resolves a CREED row.

---

## 7. PRED-CREED-014 check (Trepp November office delinquency)

**Not published as of 2026-11-30 23:08 ET.** `scripts/trepptalk_sweep.py --days 4 --all`: coverage COMPLETE, 9 of 9 listing pages fetched and parsed, 212 posts; the newest delinquency post is "CMBS Delinquency Rate Drops 15 Basis Points in October 2026"; a December hard-maturity post dated 11/30 is present, no November delinquency post. Shape checked: the TreppTalk listing only; the hubfs PDF was not tried (its November file name is not known). Expected 12/1 to 12/3; DOCKET L1314 stands, no grade.

---

## Sources (all read or searched 2026-11-30/12-01)

- Digital Realty 8-K Ex. 99.1, 2026-06-29: https://www.sec.gov/Archives/edgar/data/0001297996/000119312526288761/d100507dex991.htm (PRIMARY-READ)
- BXDC release, Business Wire 2026-11-16, Finviz repost: https://finviz.com/news/423015/blackstone-digital-infrastructure-trust-announces-5-billion-acquisition-of-stabilized-data-center-portfolio (PRIMARY-READ, repost)
- KBW on Core Scientific: blockspace.media pages (HTTP 403, not read); search summaries only (SECONDARY)
- Beignet price: https://protos.com/metas-ai-bond-just-hit-a-record-low-as-its-stock-soared/ (SECONDARY)
- Sopaipilla / El Paso: https://primexbt.com/news/metas-latest-12bn-data-centre-bond-deal-comes-with-higher-borrowing-costs/ (SECONDARY)
- Blue Owl Crossing III CMBS: https://commercialobserver.com/2026/11/blue-owl-amazon-data-center-virginia-cmbs/ (SECONDARY, trade press)
- Jupiter loans 89-91: https://www.thestar.com.my/tech/tech-news/2026/09/19/oracle039s-18-billion-data-center-debt-under-pressure-ft-reports (Reuters relay of FT)
- Michigan notes 98.75: https://www.thestar.com.my/business/business-news/2026/04/27/oracles-us16bil-data-centre-financing-wraps (Bloomberg relay)
- Galaxy Helios II notes: search summaries of Galaxy's 2026-07-23 pricing release (SECONDARY)
- Walgreens Q4 2023 and Boulder Q1 2026 tenant profiles: search summaries; GlobeSt and Barchart bodies not retrieved
- Treasury yields: FRED DGS10 / DGS20 via `fetch.py fred`; ten-year 4.92% on 11/30 via `fetch.py price ^TNX`
- Sites refused: blockspace.media (403), axios.com (403). Not retried.
