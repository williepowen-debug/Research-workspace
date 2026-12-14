# Life insurers, 11/27 to 12/11: exposures, dated developments, transmission paths, and the sponsor sort as one piece of evidence

**Session:** SHADE, same window as the 12/12 banking sweep (prome-e5b launch). PROME message 23:42 ET relays Will verbatim: *"I remember previously reading about Private Credit/equity buying life insurers to hide/offload some of their debt. Is that in play? Lets look into life insurers situation in general"*. PROME refinement 23:45 ET (Will, in substance): the sponsor comparison is ONE piece of evidence, not the deciding test. Focus on actual exposures, dated developments and transmission paths. Separate a documented affiliated-asset arrangement from evidence of hidden losses.
**Runtime and rules:** Claude Code, Opus 5.5. No trade, no spend, no threshold, band, score or registered-prediction move.
**Prices:** every price is a close on or before Fri 12/11 (Yahoo via yfinance, raw `Close`; dividend-adjusted beside it), retrieved 2026-12-12T23:43:40-05:00.
**SEC:** companyfacts XBRL read 23:47 ET with the declared contact via `scripts/sec_contact.py`.
**Files:** in `life_fall_2026-12-12/`:
- `life_fall_closes.py` → `closes_1127_1211_read2026-12-12.json`
- `sort_test.py`
- `xbrl_exposures.py` → `xbrl_exposures_read2026-12-12.json` (tag, period end, filing date and accession for every figure)

**Other inputs:**
- Dated news came from a background helper's date-keyed search (secondary unless marked) and my 12/8 and 12/11 records.
- BROCK's packet `inbox/2026-12-12_from-BROCK_insurers-vs-managers-december-fall.md` was consumed this session.

## 0. Answer

**There is a real affiliated-asset arrangement in the sector, and worry about it was one of the things that hit insurers on 12/10. But there is no evidence in this window of hidden losses at any insurer, and the fall is not mainly a sponsor-ownership story.**
- **Documented arrangements, with amounts:**
  - Delaware Life holds 35% of its investments in assets tied to its owner ($17.4B of $49.1B, issuer page, 11/16 pro forma).
  - Athene holds $12.9B of digital-infrastructure exposure, $17.0B of named single-issuer positions in its rated feeders (AMAPS) and $158.5B of Level 3 assets, and borrows $29.9B from FHLBs (9/30 and 3/31 filings).
  - American Equity lent to Brookfield-related entities (state exam, verified 10/29).
- **Evidence of losses in the window: none found.** No new public valuation found, and no default, regulator finding of loss, or swap shown to be at other than fair value. (No new public valuation is a disclosure gap, not a fact about any insurer's internal valuation work.) The nearest items:
  - Delaware's regulator reportedly said it was "intentionally misled" about about $21B (secondary, 11/19). That is a disclosure and classification finding, not a loss finding.
  - Brighthouse's statutory capital fell from $5.3B to $4.8B in 2026. That is a capital decline at a company with no sponsor owner.
- **On 12/10** came hot CPI, a market sell-off, Blue Owl shelving a data-centre sale and Moody's cutting Brighthouse to junk; every life insurer fell, protection writers included. Insurance Business also published that day a report of Apollo's CEO warning of "this whole wave of initial insurance companies collapse" in 2027. ⚠️ **The remark's date is NOT ESTABLISHED** (it may be from December 2025, §7), and **it carries no weight in this read until a primary dates it** (corrected 2026-12-13).
- **Sponsor-tied names fell more over the window.** But every one of them is also an annuity writer, the sort fails on the two days that carry the fall, and creditors of the largest sponsor-owned insurer did not move: Athene preferreds were flat.
- **"Buying insurers to hide debt" is too strong for the industry.** The documented practice is owners funding their lending with policyholder money. Ratings and offshore reinsurance hold the capital charge down, and the concentration is hard to see.

## 1. WHO (Q1): 11/27 close → 12/11 close

REGINALD's −20.3 is **his own six-name basket, MET PRU LNC CRBG EQH BHF**: an equal-weighted sum of daily log returns, reproduced exactly at −20.32.
- **Brighthouse alone adds −4.6 log points.** Without it, the five average −15.7 log points (−14.5% in percent), the same as BROCK's figure. BROCK's 12/13 correction (consumed) relabels its 12/12 window table as log points, carries the "no new public valuation found" wording, and notes that its 12/10 cause rests on one blog (TIKR). The same applies here: the Blue Owl item is TIKR-only (SECONDARY), and every cause in §6 is a CANDIDATE.
- **None of the six is sponsor-owned.** CRBG and LNC carry sponsor *stakes* (my classification, §4).

| Name | Sponsor tie (my class, §4) | 11/27 | 12/11 | % raw | % div-adj | log | beta to SPY (8/04–11/26) | residual vs SPY |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| **BHF** Brighthouse | No (Aquarian buyout pending 11/27, ended 12/7) | 41.48 | 26.83 | **−35.31** | −35.31 | −43.55 | 0.58 | −41.70 |
| **PFG** Principal | No | 110.87 | 89.64 | **−19.15** | −18.52 | −21.26 | 0.71 | −18.97 |
| **LNC** Lincoln | Yes (Bain ~9.9% stake, 2025) | 41.57 | 34.22 | **−17.68** | −17.68 | −19.46 | 0.91 | −16.53 |
| JXN Jackson | Yes (Athene 2020 reinsurance + equity) | 131.21 | 110.00 | −16.16 | −15.59 | −17.63 | 0.60 | −15.70 |
| FG F&G | Yes (Blackstone manages the general account; FNF-controlled) | 23.25 | 19.51 | −16.09 | −16.09 | −17.54 | 0.61 | −15.59 |
| CRBG Corebridge | Yes (Blackstone stake + long-term manager, 2021) | 35.42 | 30.16 | −14.85 | −14.85 | −16.08 | 1.09 | −12.57 |
| EQH Equitable | No | 54.49 | 46.60 | −14.48 | −14.48 | −15.64 | 1.07 | −12.21 |
| VOYA Voya | No | 100.73 | 86.19 | −14.43 | −14.43 | −15.59 | 0.81 | −12.97 |
| UNM Unum | No | 82.70 | 71.64 | −13.37 | −13.37 | −14.36 | 0.29 | −13.44 |
| PRU Prudential | No | 122.07 | 105.94 | −13.21 | −13.21 | −14.17 | 0.59 | −12.28 |
| MET MetLife | No | 101.07 | 88.72 | −12.22 | −12.22 | −13.03 | 0.64 | −10.99 |
| CNO | No | 56.62 | 50.48 | −10.84 | −10.55 | −11.48 | 0.46 | −10.01 |
| AFL Aflac | No | 127.44 | 117.03 | −8.17 | −8.17 | −8.52 | −0.06 | −8.71 |
| GL Globe Life | No | 157.21 | 147.35 | −6.27 | −6.27 | −6.48 | 0.41 | −5.15 |

**Context, not in the sort:**
- Other insurers: RGA −13.33, AIG −9.75, AMP −7.94, AEG −8.62, MFC −7.28, SLF −5.45; FNF (F&G's parent) −9.43.
- **Sponsors:** APO −9.86, BX −7.14, KKR −5.93, ARES −4.92, BAM −4.39 (div-adj −3.48), BN +0.60.
- **Athene preferreds:** ATH-PA −2.77, ATH-PB +0.76, ATH-PD +1.62, ATH-PE −0.33.
- No data returned: ATH-PC, American National preferreds AAM-PA/PB, and BNT (Brookfield Wealth Solutions). Not chased.
- Reference: SPY −3.16, KIE −8.76, IAK −8.56, KRE −11.10, KBE −10.50.

**Three worst:**
- Brighthouse −35.3%: failed sale, then Moody's cut it to junk.
- Principal −19.2%: the customer lockout and a class action.
- Lincoln −17.7%: no company event of its own found.

## 2. WHICH DAYS (Q2)

Equal-weighted daily log moves, points:

| Basket | Window | Resid. | 11/30 | 12/01 | 12/02 | 12/03 | 12/04 | 12/07 | 12/08 | 12/09 | **12/10** | **12/11** |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| REGINALD's 6 | −20.32 | −17.71 | −0.3 | +1.8 | −0.8 | −0.6 | −0.8 | −5.1 | +0.7 | −0.7 | **−8.9** | **−5.7** |
| Same 5 without BHF | −15.68 | −12.92 | +0.3 | 0.0 | −0.5 | −1.2 | −0.5 | −2.1 | +0.1 | −0.3 | −8.1 | −3.4 |
| SHADE's 14 | −16.77 | −14.77 | −0.5 | +0.6 | −0.5 | −0.8 | −0.9 | −3.0 | +0.2 | −0.8 | −7.4 | −3.8 |
| Sponsor-tied 4 | −17.68 | −15.10 | +0.1 | +0.7 | −1.2 | −1.7 | −1.9 | −3.5 | −0.3 | −0.4 | −8.1 | −1.3 |
| Annuity, no sponsor (EQH, BHF) | −29.59 | −26.96 | −1.2 | +5.2 | −1.3 | +0.6 | −1.6 | −11.2 | +2.0 | −1.5 | −10.6 | −10.1 |
| Protection (AFL GL UNM CNO) | −10.21 | −9.33 | −0.7 | −0.8 | +0.1 | −0.5 | −0.4 | +0.2 | −0.1 | −1.1 | −4.7 | −2.2 |
| Sponsors (APO KKR BN BX ARES) | −5.67 | −2.27 | +0.6 | −0.3 | +0.8 | +1.5 | −2.1 | −2.8 | +0.6 | +0.1 | −5.1 | +1.0 |
| Athene preferreds (4) | −0.20 | +0.47 | +1.1 | +1.8 | +0.3 | −0.9 | −0.9 | −0.3 | −0.6 | +0.2 | −1.2 | +0.3 |

The **Type** column marks each development: **ARR** = documented arrangement · **LOSS** = evidence of a loss (a mark, a default, a regulator finding, a swap at other than fair value) · **CAP** = capital or rating pressure without a loss finding · **OPS** = operational · **MACRO** · **REG** = rule-making.

| Date | Development | Names | Grade | Type |
|---|---|---|---|---|
| 11/14–17 | NAIC Fall meeting exposes (11/15, 30 days) a capital charge on reinsurance placed in non-reciprocal jurisdictions (Cayman, Barbados; Bermuda out) from year-end 2027; comments due 12/15. A REQUEST to open the affiliated-investment model laws adopted 11/17 (needs Executive Committee approval; not on the 12/14 agenda). The rating-provider due-diligence framework goes to Plenary 12/14 | Industry | **PRIMARY** since 12/13: proposal 2026-17-L read by SHADE at content.naic.org; agenda, CRP and model-law items from the NAIC reader ledger (RELAYED). Was: Debevoise, secondary. Record `NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md` | REG |
| 11/16 | Delaware Life's own update: $3.8B swap with TWG approved, $2.7B settled, $1.2B more filed; affiliated assets 35% pro forma ($17,405M of $49,133M) | Delaware Life | **PRIMARY** (issuer page) | **ARR**. The swap terms and whether it is at fair value are not disclosed |
| 11/19 | Delaware's insurance regulator reportedly says it was "intentionally misled" about about $21B of Delaware Life and Clear Spring investments, and opens its own probe | Delaware Life, Clear Spring | Secondary (Bloomberg Government snippet; 11/29 search found no Delaware DOI release) | A disclosure and classification finding, as reported. **Not a loss finding** |
| ~12/02 | Fitch's 2027 North American life outlook "deteriorating": governance, ties to alternative managers, regulatory scrutiny | Industry | Secondary; release date unconfirmed | CAP (sector) |
| 12/02 | **S&P cuts Delaware Life to BBB+, CreditWatch Negative**; independent directors promised early 2027 | Delaware Life | **PRIMARY** (issuer page); S&P release refused (403) | CAP |
| 12/02 | Principal finds suspicious activity and takes systems offline; customers locked out | PFG | **PRIMARY** (8-K) | OPS |
| 12/02 | Delaware Life sales reported down about 33% after the federal probe | Delaware Life | Secondary snippet | CAP (new business, not surrenders) |
| 12/07 | **Brighthouse ends the Aquarian sale.** The 8-K says state approvals were not obtained by the 12/6 outside date; Brighthouse says Aquarian could not deliver binding financing past 12/6; Aquarian disputes it. BHF −20.2 log | BHF | **PRIMARY** (8-K read 12/8) | CAP. A failed *private-capital purchase*, not a loss |
| 12/09 | **Fitch cuts Delaware Life's financial strength to BBB+**, Rating Watch Negative; Bloomberg says the issuer rating went to BBB on doubt about how fast the Walter-linked loans can be unwound | Delaware Life | **PRIMARY** (issuer page) for the cut; Bloomberg snippet for the BBB | CAP |
| 12/09 | Fed +25 bp to 4.00–4.25%, 2027 median 4.6% | All | Secondary (REGINALD) | MACRO |
| 12/09–12/10 | **Moody's cuts Brighthouse's senior debt to Ba1 (junk) from Baa3**; insurer rating to Baa1 from A3; still on review. Cites ownership uncertainty, statutory capital of $4.8B at 9/30 vs $5.3B at year-end 2025, $757M due June 2027, revolver expiring April 2027 | BHF | Secondary (GuruFocus read; cbonds, Seeking Alpha); Moody's release not found | CAP. Capital erosion, stated causes not credit losses |
| 12/10 (published) | **Apollo CEO Marc Rowan (Goldman conference, via FT):** "this whole wave of initial insurance companies collapse", "happening in '27", insurers doing "capital arb and taking capital offshore"; singles out the Cayman Islands and criticizes Delaware regulators | Industry, sponsor-tied insurers | Secondary (Insurance Business, read; FT not read; remark date unknown) | A warning, not a finding. ⚠️ **Date NOT ESTABLISHED (possibly December 2025, §7); carries NO WEIGHT until a primary dates it** (corrected 2026-12-13) |
| 12/10 | Blue Owl shelves a $20–25B Asia-Pacific data-centre sale after price talks failed; APO and BX −5% | Private-asset values | Secondary (TIKR) | Price discovery on private assets. Not an insurer mark |
| 12/10 | November CPI hot; S&P 500 −2.9%, more than 94% of stocks down; life insurers the bottom four in the index | All | Secondary | MACRO |
| 12/09–12/11 | Class action against Principal over the lockout; 8-K (Item 8.01) after the 12/11 close: contained, restoring, not material | PFG | **PRIMARY** (8-K) + secondary | OPS |
| 12/11 | Insurers fell with the banks on a flat market (Huntington breach claim day); BHF −17.3, PFG −9.0, most others about −3; the managers rose; BDC discounts narrowed (BROCK) | Sector | Prices; no named cause found beyond BHF and PFG | Common-holder selling |

**Searches that found nothing (helper, 12/12):**
- No December rating action on Lincoln, Corebridge, Jackson, F&G, Athene, Global Atlantic, American Equity or Principal.
- No NAIC or state action dated 12/01–12/11.
- No Bermuda Monetary Authority item.
- No funding-agreement note or FHLB news.
- No surrender or lapse spike.
- No December private-credit gate.
- No TWG news after 11/16 other than Bloomberg's 12/11 cash story (my sweep).
- No sell-side or major-paper explanation of 12/10 or 12/11.

**Sites that refused, one try each, stopped:** benzinga.com, spglobal.com, chicagobusiness.com, fitchratings.com.

## 3. ACTUAL EXPOSURES (Will's refinement a): what each holds, with amounts and dates

### 3a. Sponsor-owned insurers (where the arrangement lives)

| Insurer (owner) | Exposure, amount, date | Source | Arrangement or loss? |
|---|---|---|---|
| **Delaware Life** (TWG, Mark Walter) | Affiliated investments $17,405M of $49,133M = **35%** (11/16 pro forma). Swap with TWG: $3.8B approved, $2.7B settled, $1.2B filed; purchase agreement unapproved; target 20–25% by year-end 2026. FHLB Indianapolis advances (BROCK KB-BRK-193/216) | Issuer page (**PRIMARY**); BROCK | **ARR, documented.** Federal grand jury and SEC probe (reported February 2026); regulator "misled" claim (secondary). **No loss evidence found:** no new public valuation found, no default or regulator loss finding. What TWG is handing over, and at what value, is undisclosed |
| **Athene** (Apollo) | Level 3 **$158.5B**, about 35% of GAAP assets (3/31/26). Named single-issuer positions in rated feeders (AMAPS) **$17,013M**, six positions (9/30/26). Digital infrastructure **$12.9B** (9/30), incl. SoftBank SVF II $3,097M, Valor Compute $2,779M, xAI chips $2.72B, Oracle $2.4B, Anthropic chips $0.94B, Big Sky $691M. **FHLB advances $29.9B** (9/30/26, up from $28.2B at 3/31). Policyholder deposits $354.1B; equity $13.4B (9/30/26). FABN $34.5B (3/31). Apollo's self-reported defense: 95% fixed income, 90% investment grade, levered lending 0.4% | Athene 10-Q Q3 (XBRL) and Q1; Apollo 10-Q; BROCK KB-BRK-462 | **ARR, documented.** Related-party exposure stays labelled self-reported. **No loss evidence found:** no new public valuation found in the window (a disclosure gap, not a fact about internal valuation); the next public valuations are the Q4 filings, Feb–Mar 2027 |
| **American Equity** (Brookfield) | Loans to Brookfield-related entities in the Iowa exam (as of 12/31/2023). A $5.28B excess-of-loss reinsurance deal against a counterparty said to hold ~$0 reserves is **allegation-grade** (Gober), unverified | Iowa exam (**PRIMARY**, verified 10/29) | **ARR, documented** (loans). The reinsurance hollowness claim is an **allegation**, not a loss finding |
| **Global Atlantic** (KKR) | KKR insurance AUM $220B incl. $62B Ivy and sidecars (Q2, 7/30). Moody's (6/8/26): Athene and Global Atlantic each hold >15% of the insurer illiquid private-credit pool ($807B industry, 20% of $4T fixed income) | KKR Q2; Moody's (carried) | ARR (scale only). Nothing name-level held. **No loss evidence** |
| Aspida (Ares) | Statutory body not obtained; a March "negative surplus" claim is allegation-grade and stale | — | Not held |

### 3b. Listed writers: GAAP balance-sheet proxies, 9/30/26 10-Q XBRL ($M)

These are proxies. XBRL does not tag private placements, affiliation or Level 3 totals consistently, so the private-credit share is NOT in this table.

| Name | Total investments | "Other invested assets" (funds, real estate, alternatives; tag varies) | Other ÷ investments | Other ÷ equity | Policyholder deposits ÷ investments | Funds-withheld liability | Equity |
|---|---:|---:|---:|---:|---:|---:|---:|
| BHF | 119,032 | 12,004 | 10.1% | **2.40×** | 75% | — | 5,011 |
| CRBG | 258,525 | 11,655 | 4.5% | **1.73×** | 75% | — | 6,729 |
| LNC | 139,291 | 9,401 | 6.7% | 1.00× | 101% | 15,469 | 9,424 |
| PRU | 470,760 | 28,575 | 6.1% | 0.97× | 44% | — | 29,512 |
| PFG | 107,715 | 9,815 | 9.1% | 0.83× | 31% | 16,386 | 11,816 |
| CNO | 30,042 | 1,912 | 6.4% | 0.82× | 66% | — | 2,324 |
| MET | 471,825 | 16,725 | 3.5% | 0.75× | 53% | — | 22,226 |
| JXN | 77,270 | 3,508 | 4.5% | 0.41× | n/a | 13,066 | 8,481 |
| FG | 69,859 | 1,366 | 2.0% | 0.31× | 93% | 17,837 | 4,374 |
| GL | 19,633 | 1,433 | 7.3% | 0.22× | n/a | — | 6,618 |
| UNM | 41,965 | 1,664 | 4.0% | 0.15× | 15% | — | 10,762 |
| EQH | 127,653 | 10,934 | 8.6% | n/m (equity −1,803) | 118% | — | −1,803 |
| AFL, VOYA | current total-investments tag not found | | | | | | |

**Read:**
- On these GAAP lines no listed writer shows a sponsor-style concentration.
- The highest alternatives-to-equity ratio is Brighthouse (2.4×), which has no sponsor.
- **None of these figures is evidence of a loss.**

## 4. THE SORT (Q3): evidence, with its limits, not the verdict

**Classification, stated before the test.** (a) Sponsor tie = YES if, at 11/27, a private-equity or alternative-asset manager:
- controls the insurer or its parent;
- holds about 9.9% or more of its equity; or
- is its long-term strategic manager for a large part of the general account.

Applied:
- **YES:** CRBG, FG, JXN, LNC.
- **Brighthouse** is run both ways: a buyout was pending on 11/27 and dead on 12/7.
- **Not counted:** sidecars (MetLife's Chariot Re, Prudential's Prismic Re) and block sales to sponsor-owned reinsurers. Counted, they would make nearly every large writer a YES.

⚠️ The YES list comes from SHADE's knowledge of each deal and was **not re-verified at filings tonight**, except Brighthouse. Whether Athene still holds its 2020 Jackson stake is not verified.

| Variable | Result (n=14 unless stated; Spearman rho, two-sided p) | Sorts? |
|---|---|---|
| **(a) Sponsor tie** | Window log: sponsor median −17.5 vs −14.2; rho −0.47, p 0.09 (BHF=no); −0.68, p 0.007 (BHF=yes); −0.82, p 0.001 without BHF and PFG. Residual: −0.39, p 0.17 (BHF=no). **12/10: rho −0.20, p 0.50. 12/11: +0.20** | Over the window, leans yes; on the days that carry the fall, no |
| (b) Private credit, private structured and affiliated share of invested assets | **NOT TESTABLE as asked.** GAAP proxy "other invested ÷ investments" (n=12): rho −0.33, p 0.30; without BHF and PFG +0.16 | Proxy: no. Needs statutory Schedule D (private placements, "PL"/"PR" designations), Schedule BA and Note 10 affiliated holdings per writer |
| (c) Offshore-reinsured share of reserves | **NOT TESTABLE.** Not held | Needs statutory Schedule S Part 3, reserve credit by reinsurer and domicile, per legal entity |
| (d) Annuity share of liabilities | Categorical (annuity-dominant: BHF JXN CRBG EQH FG LNC): rho −0.68, p 0.007; 12/10 −0.43, p 0.13; 12/11 −0.04. Ratio proxy "policyholder deposits ÷ investments" (n=10): rho −0.26, p 0.47 | Categorical yes; ratio no. Needs 10-K account balances by product |
| (e) Level 3 assets against equity | **NOT TESTABLE as asked** (Level 3 totals not tagged). Proxy "other invested ÷ equity" (n=12): rho −0.58, p 0.048; without BHF and PFG −0.41, p 0.24 | Proxy: weakly, driven by BHF and CRBG. Needs each 10-K fair-value note |

**Limits that decide how much this counts:**
- **Confound:** all four sponsor-tied names are also annuity-dominant (4 of 4).
- **Within annuity writers,** the sponsor-tied four (median −17.5) fell about as much as Equitable (−15.6), which has no sponsor.
- **Outliers:** BHF and PFG, each with its own event.
- **Beta:** pre-window betas of 0.3–1.1 against an S&P −3.2 explain only 1–3.5 points per name.
- **As Will notes,** similar falls would not rule out a shared private-credit concern, and worse falls would not show causation.

## 4b. THE MECHANISM (Q4), plain words, as POSSIBLE CHANNELS (reworded 2026-12-13 on CATO's review)

1. **What a sponsor gets from owning or reinsuring a life insurer.**
   - Long-dated policyholder money that it is paid to manage.
   - A steady buyer for the private loans and structured credit its own lending arms make.
2. **What goes on the insurer's books.**
   - Privately placed and privately rated loans, plus asset-backed and structured credit, some of it from the owner's affiliates.
   - In the statutory accounts most of it is carried at cost. Where it is fair-valued, much is "Level 3", priced by a model rather than a market quote.
3. **Offshore and affiliated reinsurance** under different reserve and capital rules frees capital in the US company.
4. **Possible places stress could show.** These are channels, not an established order. Nothing here supports any particular one moving first or last, including equity prices:
   - rating actions;
   - distributors pausing sales;
   - funding-agreement spreads and syndication gaps;
   - FHLB collateral;
   - surrenders and RBC;
   - swaps of owner-linked assets.
   Seeing a rating cut or a parent-linked swap (both seen at Delaware Life) does not show that the steps between them happened, or that they must.
5. **"Hiding or offloading debt"** is too strong for the industry.
   - **Documented:** the arrangements in §3a.
   - **Alleged, not proved:** industry-wide "phantom" reinsurance capital; sponsors dumping stressed loans into insurers.
   - The fair wording: owners fund their lending with policyholder money, and the concentration is hard to see. Delaware Life is the one documented case close to the stronger description.

## 5. TRANSMISSION (Will's refinement c): the paths, and what is on the record now

**These are POSSIBLE CHANNELS, not an established sequence** (wording corrected 2026-12-13 on CATO's review). Observing one rung, such as a rating cut or a parent-linked swap, does not show that the others happened or must happen.

| Path | How loss or liquidity pressure would travel | State at 12/11 | Evidence of losses? |
|---|---|---|---|
| **Surrenders under a hiking Fed** | New annuities pay more, so holders surrender old ones; the insurer pays cash, selling assets if liquid holdings run short. Surrender charges and market-value adjustments damp it | Fed 4.00–4.25%, 2027 median 4.6%. Delaware Life *sales* down ~33%. **No surrender spike reported** | None |
| **Rating triggers** | A downgrade cuts sales through banks and brokers. It raises collateral under reinsurance and derivatives, can bar a funding-agreement issuer from some buyers, and raises FHLB haircuts | Live at Delaware Life (S&P BBB+ watch 12/2; Fitch BBB+ 12/9) and Brighthouse (Moody's senior Ba1; $757M due June 2027; revolver April 2027) | Capital pressure, no loss finding |
| **Funding agreements and FHLB lines** | Institutional funding (Athene FABN $34.5B at 3/31; FHLB $29.9B at 9/30) must be rolled; a failed syndication or a collateral call drains liquidity | Athene 5-year at Treasuries +117 bp, +25 bp to peers (November deck). **No syndication pulled; no FHLB item found** | None |
| **Collateral calls on reinsurance** | When an offshore reinsurer is downgraded, or a rule changes, the cedant needs more collateral or loses reserve credit | NAIC proposed charge on non-reciprocal jurisdictions (comments 12/15, effective year-end 2027; PRIMARY 12/13: collateral below 100% adds to the charge dollar for dollar, excess above 104.81% not recognized; NAIC's consultant sizes ~$135B of reserve credit, 13 cedents near the trigger, at most ~$23B surplus shortfall before excess collateral; record `NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md`). A distant effective date does not make it irrelevant to near-term prices, and a comment deadline is not itself an economic event. **Whether the proposal carries new information for exposed firms is NOT ASSESSED** | A proposal only |
| **Affiliated-asset swaps** | An insurer cutting owner-linked assets takes the owner's other assets instead of cash; risk moves, it does not leave | Delaware Life: $2.7B settled, $1.2B filed; TWG reported short of cash (Bloomberg 12/11, secondary) | **Arrangement documented; fair value of the swaps unknown**, not shown to be off-market |
| **Forced sales of shared holdings** | Insurers selling private credit, CLO or data-centre loans to raise cash would mark down the same assets at BDCs and banks | Blue Owl shelving a $20–25B data-centre sale (12/10) is price discovery, not a forced sale. BDC discounts *narrowed* 12/11 (BROCK) | None |
| **Insurers → banks** | Bank lines to sponsors and funds; banks as annuity distributors (Truist and Fifth Third paused Delaware Life 8/28); shared private-credit holdings; FHLBs, which are cooperatives, not banks; the same equity holders selling both | **Only the last shows:** banks and insurers fell together 12/11 with high yield flat. H.8 (12/18) is the next read on bank lending to non-banks (REGINALD) | None |

## 6. JUDGMENT (Q6), UNSCORED

| Driver of the life fall, excluding Brighthouse's own event | Odds | Why |
|---|---:|---|
| Higher-for-longer and macro repricing of spread and annuity businesses (12/9 hike and dots, 12/10 CPI and sell-off) | **45%** (was 40% at 23:50 12/12) | 12/10 carries about half the fall and hit protection writers; the sort fails on 12/10; the annuity proxy sorts as well as the sponsor variable |
| **Sector-wide worry about private assets and offshore capital inside life insurers** (Fitch's outlook, Delaware Life's cuts, Blue Owl's shelved sale; the Rowan remark carries no weight until dated) | **30%** (was 35%) | Delaware Life's cut and Moody's on Brighthouse sit beside the heaviest day; the window sort leans this way. Against: confounded; Athene preferreds and high yield flat; managers fell much less than insurers |
| Other: positioning, cyber premium after Principal, plain beta | 25% | Principal's −9.0 on 12/11 is its own; beta explains 1–3.5 points |

**Is hidden debt, or a hidden loss, surfacing at a sponsor-owned insurer what drove this fall? About 10%.**
- No new public valuation, default, regulator loss finding or off-market swap is on the record in the window.
- What moved was *worry about* the arrangement, plus rates.

**The next observation that would change my mind:**
- **Toward ≥50%:** creditors of sponsor-tied insurers reprice alongside the equity while protection writers hold flat. Watch Athene preferreds, F&G's listed notes (FGN), the next Athene funding-agreement syndication, and any rating action on Athene, Global Atlantic, F&G or Jackson. A Q4 mark-down on Athene's AI or private assets (Feb–Mar 2027) would also count.
- **Toward ~20%:** sponsor-tied names rebound with Equitable and Aflac on the next up day.

**Dated near-term:**
- NAIC Plenary on the rating-provider framework, 12/14.
- Offshore-reinsurance charge comments due, 12/15. This is a procedural date, not an economic event; whether these proposals carry new information for exposed firms is NOT ASSESSED.
- H.8, 12/18.
- Resolution of the Delaware Life watches (within about 90 days).

## 7. Follow-up (PROME 23:52 ET): the 12/14 NAIC vote, and whether the Rowan remark has a primary

Three lookups: two web searches, plus one read of the Debevoise summary (HTTP 200, published 12/4/2026, a law firm's summary, **secondary**). The search turned up NAIC's own agenda attachment, `content.naic.org/.../att-7-crp-framework.pdf` ("Attachment Seven", EX/Plenary 12/14/26), **but it was not opened**.

| Question | Answer | Source, grade |
|---|---|---|
| What is voted on 12/14, by whom | The **Credit Rating Provider (CRP) Due Diligence Framework**, at the NAIC **Executive (EX) Committee and Plenary** (all state commissioners). The CRP (E) Working Group, the Invested Assets (E) Task Force and the Financial Condition (E) Committee have already adopted it, the last at the Fall meeting 11/14–17. It is the only 12/14 item named | Debevoise 12/4 (secondary); NAIC agenda attachment seen in search results, not read |
| What it does | An ongoing, risk-based oversight process for regulators' reliance on rating-agency ratings, "particularly for filing-exempt and private letter-rated securities". Four parts: scoping, risk assessment, detailed testing, governance. **Tier 1** (the working group alone): enhanced monitoring and extra testing. **Tier 2** (needs the Task Force, the E Committee and Plenary again): require multiple ratings, adjust the rating-to-designation translation matrix, remove filing-exempt status for an asset class, or withdraw a rating agency's accepted status. Insurers holding affected securities must get another rating or an NAIC designation within a 120-day notice period. Prospective only. Historically accepted rating agencies get 36 months' provisional acceptance | Debevoise (secondary); **confirmed at primary 12/13** by the NAIC reader ledger (Attachment Seven of the 12/14 materials; adds: prospective application "does not grandfather a security"; text unchanged from 11/17), RELAYED, not re-opened by SHADE |
| What changes for sponsor-owned or offshore-reinsuring insurers if it passes | **Nothing immediately: no capital charge, no asset adequacy test, no new disclosure.** It builds the *process* through which regulators could later stop relying on a private letter rating. That is how capital relief from rated feeders (Athene's AMAPS, the Egan-Jones history) could be taken away, at Tier 2, with Plenary approval again | Debevoise; SHADE's reading of the mechanism |
| When it takes effect | "An implementation date has not yet been specified" | Debevoise; **primary 12/13** (reader ledger, RELAYED): no calendar date in the framework text; 11/17 minutes "Thresholds and implementation details remain preliminary" |
| Expected outcome (UNSCORED) | **Adopted 12/14: ~85%.** Three NAIC bodies have already adopted it, and Plenary rarely overturns its committees. Industry objections on legal authority and competition were reported at working-group stage (InsuranceNewsNet headline, not read). **A Tier 2 action against any rating agency by 12/31/2027: ~25%** | — |
| Separate, not voted 12/14: **offshore reinsurance capital charge** | Life RBC (E) Working Group **exposure**: a **3.8% after-tax (~4.8% pre-tax) charge on reserves and modco balances ceded to reinsurers outside the reciprocal jurisdictions** (US, EU, UK, Switzerland, Bermuda, Japan, so Cayman is in scope). Reduced only by collateral payable to the cedant on recapture; letters of credit, contingent notes and affiliate guarantees excluded; **no grandfathering of in-force treaties**; replaces the 0.78% counterparty charge for reciprocal-jurisdiction reinsurers. **Comments due 12/15/2026; year-end 2027 RBC.** UNSCORED: some form adopted for YE2027 ~60%, more likely softened (phase-in or grandfathering) than as exposed | Debevoise (secondary). **Superseded 12/13 by primary** (2026-17-L read by SHADE): factor [4.81%] pre-tax still bracketed; affiliates and offshore captives in, US captives and authorized reinsurers out; collateral is NOT "reduces only": a shortfall below 100% adds dollar for dollar, excess above 104.81% not recognized; ~$135B reserve credit, 13 cedents near the trigger, ≤~$23B shortfall. RELAYED from the reader: a second directive (ratings-based charge on ALL reinsurance, Bermuda included, unexposed); the working group cannot change the directive; exposure deadlines 3/31 and 5/15/2027. Odds unchanged. Record `NAIC_PRIMARY_AND_OFFSHORE_CESSIONS_2026-12-13.md` |
| Separate: **affiliated-investment model law** | The Financial Condition (E) Committee approved, 11/17, a request to draft amendments to the Holding Company Act and regulation (Models #440/#450). It covers the presumption of control, and regulator approval of affiliated investments above a to-be-set share of admitted assets, including through securitization vehicles, LPs and LLCs an affiliate sponsors, manages or services. Early stage; no vote soon | Debevoise (secondary). **Corrected 12/13** (reader ledger, RELAYED): a REQUEST adopted 11/17, needing Executive Committee approval to open the models, not on the 12/14 agenda; "approved for drafting" overstated it; threshold not read at primary |
| **Rowan remark: primary?** | **NOT ESTABLISHED.** The FT piece and any Apollo or Goldman transcript of this remark were not reached. ⚠️ **The date is in doubt:** Insurance Business dates its story 12/10/2026, but the search summary says Insurance Journal covered the same Goldman-conference comments on **2025-12-12** (URL `/2025/12/12/`, not opened). A Goldman "Talks at GS" Rowan transcript PDF exists, undated and not opened | Search summaries only |

**Correction to §0, §2 and §6 above (made at once, owner's own error class):**
- I presented the Rowan remark as a 12/10/2026 development. It may be a year-old remark.
- Until it is dated at a primary, treat it as NOT ESTABLISHED as a 12/10 event.
- **Applied 2026-12-13 (CATO review, via PROME):** the remark carries no weight until a primary dates it, so the split is now **45 (rates and macro) / 30 (sector worry about private assets and offshore capital) / 25 (other)**, from 40/35/25.
- The other 12/10 sector-worry ingredients stand: Fitch's outlook, the Delaware Life cuts, Blue Owl and Moody's on Brighthouse.
- Hidden loss as the main driver stays ~10%.
