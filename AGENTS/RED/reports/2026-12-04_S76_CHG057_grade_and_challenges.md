# S76 — CHG-RED-057 re-review (12/04), and challenges to VULCAN's "contained" read and TERRY's NO CARDs

**Written:** 2026-12-04 10:2x ET (from `date`) · **Session:** RED S76, PROME prome-8d due-row wake (PROME/DOCKET.tsv line 1206), Claude Code, Opus 5.5 · **Class:** $0, no trade, no spend, no weight, trigger, threshold or prediction moved. Prices are vendor intraday from `FORGE/tools/market-data/fetch.py` at 10:17:39 ET, not closes.

## 1. CHG-RED-057 graded on its 12/04 row letter: MODERATE, unchanged

The 12/04 row (`docket/CATALYSTS.tsv`, written S70 2026-11-26) reads: bear = "an SBG asset sale or new share pledge to defend 25 pct; a rating downgrade; guarantees enlarged or a phase deferred for funding; the CoreWeave loan pulled, cut or priced well wide"; bull = "guarantee and phases unchanged; the loan clears at talk; no new pledge"; threshold = "STRONG only on funding named as the reason for a cut". The challenge file's STRONG list (`challenges/2026-11-06_CHG-057_AI_FUNDING_PICKIER_NOT_FAILING.md`) adds RED-30 or RED-31 TRUE, or a read of Bloomberg's body showing Microsoft's reassessment is a cut across partners.

| Leg | State | Evidence (source, date) |
|---|---|---|
| Guarantees enlarged | **MET**, and on file since 11/17 | Nvidia 8-K Ex 99.2 (acc 0001045810-26-000088), maximum gross guarantees at 10/25: $3.5B neocloud land, power and shell + $105.0B SB Energy + **a new $9.5B power and systems credit support line** = **$118.0B**, against $108.5B at Q2. No payments made. VULCAN graded VULCAN-17 HIT on 11/17 (KB-VULCAN-454); DEWEY and WALTER re-read it at EDGAR 12/03. **RED carried this as OPEN at its 11/19 and 11/26 grades, waiting for the 10-Q (ML-RED-348).** |
| A phase deferred for funding | **UNREAD** | 10-Q not on EDGAR: RED's read of the submissions API at 10:15 ET 12/04 shows latest Form 3 (12/02), 8-K 11/23 (item 5.02), 8-K 11/17 (2.02); no 10-Q, no NT 10-Q. CFO Kress, 12/01: the 10-Q was held "for more diligence" and "should be filed soon" (CFO Dive, card 20261204-004). |
| SoftBank sale or pledge to defend 25% | not found | S&P's measure above 30% against its 35% downgrade-consideration line (relay, card 20261127-012); USD 5Y CDS 516–535 [11/26] (card -010) vs 462–466 [11/06]. Not a clean DTCC trade. |
| Rating downgrade | not met | Nvidia: S&P CreditWatch negative 11/25 on governance (secondary, DEWEY census; release not read). A watch is not a cut. |
| CoreWeave loan pulled, cut or priced well wide | **not pulled or cut; bull letter "clears at talk" met on a headline** | Launched $4.3B, six years, SOFR+325 at 98.50–99.00 (11/30, card -021); orders above $8B (12/02, card -042); talk relayed cut to SOFR+300 at 98.75 (12/03); Bloomberg headline 12/03 16:42 ET "Seals $4.3 Billion Loan at Lower Cost on Strong Demand". Final terms unread; no CoreWeave 8-K at 10:15 ET 12/04. ⚠️ Against CoreWeave's own March DDTL 4.0 ($8.5B at SOFR+225, headlines, card 20261114-010) it is about 75–100bp wider on talk. Recorded as a disagreement, not a fire: "well wide" was written without a number. |
| STRONG list (funding named as the reason for a cut; RED-30; RED-31; Bloomberg's Microsoft body) | **none met** | No lender or builder named funding as the reason for a cut. RED-30: SpaceX GPU notes priced about $44B on 11/19–20 (card 20261123-012), so the named path did not fail; ZanKore ($3.1B) and the Alphabet-linked conduit ($3B→$2B) are under the $5B line. RED-31: no Microsoft cut to a second named partner found on the BOARD 11/26–12/04 (SEARCH-NOT-FOUND). |

**What the 10-Q non-filing does and does not establish.** At 10:15 ET it establishes nothing: the deadline runs to EDGAR's 17:30 ET close today. A miss followed by an NT 10-Q (due by Mon 12/07, extending to 12/09) would establish only that Nvidia needs more time; the stated reason in its Part III is the information. For CHG-057 the guarantee **level** is already filed, so a delay withholds only the phase detail, the figures in millions, and whether the $9.5B line is customer-directed. It is not a funding fact. The one path from the delay to this challenge: an NT 10-Q whose Part III names guarantee or vendor-financing accounting would make Nvidia's backstops themselves uncertain, the question Asian lenders are already asking on ZanKore (card 20261203-020).

### The dated-test record since 11/06 has split by tenant

| Dated test (11/06 table) | Landed in | Evidence |
|---|---|---|
| SoftBank results 11/10 | rationing (capacity) | S62-b: Attack 6 succeeds on capacity (24.05% on SoftBank's basis with the ABB and settlement) |
| CoreWeave Q3 11/10 | selection | capex $37–39B, low end raised; DDTL closed |
| ING auction 11/19 | rationing, on relays | reported failed or sold at a loss; general data-center loans, not Nvidia-backed (DEWEY census 12/03) |
| Nvidia guarantees | rationing (insiders fill) | +$9.5B new line, total $118.0B (8-K 11/17) |
| Project Jupiter ("unless lenders react") | rationing, on relays | HSBC sold about $300M of the $18B loan below 90 cents after Oracle's September force-majeure notice (Bisnow 11/17 citing Bloomberg) |
| SpaceX $40B by 12/31 | selection | about $44B priced 11/19–20 |
| (new) CoreWeave Meta-tied loan | selection | oversubscribed, reported inside talk |
| OpenAI first close · Oracle Q2 ~12/15 · IREN 12/31 | open | FT "struggles to close $20B" (title); WSJ revenue about $50B annualized, flat two months (relays) |

**4 rationing, 3 selection, split by tenant.** Investment-grade-tenant deals clear (SpaceX, the Meta-tied loan); credit tied to OpenAI, Oracle or an export-gated jurisdiction stalls or sells at a loss (ZanKore, ING, Jupiter). The working sentence "pickier rather than failing" presents two states; the record shows both at once, sorted by tenant. **Suggested wording now:** *AI funding is rationed below the investment-grade-tenant line and still open above it.* The letter holds the grade at MODERATE: no cut names funding. This is the closest to STRONG the record has been, and the STRONG list watches only primary-market events, while the rationing is showing in syndication and loss sales. A forward-only candidate for the 12/15 re-review, **not encoded** (a threshold change is outside this wake): add "a second Nvidia- or tenant-backed GPU loan stalls in a jurisdiction the export rule does not touch, or a lender names a discount to the backstop" (DEWEY's own mind-changer).

## 2. Challenge to VULCAN's "contained supplier-led break" (MODERATE, ML-RED-349)

| VULCAN item (pre-stated, 027cc67f4d) | RED test at 10:17 ET | Result |
|---|---|---|
| 1. Suppliers fall far more than payers | SMH −6.17%, NVDA −8.25%, AVGO −8.10%, MU −6.45% vs MSFT −2.41%, GOOGL −1.24%, AMZN −1.37%, META +1.13% | holds (conceded) |
| 2. Equal weight beats cap weight | RSP +0.56% vs SPY −1.00% | holds; part of the gap is the supplier fall itself through cap weights, most is not (conceded) |
| 3. Payer capex silent | — | **cannot fail** intraday on a Friday: no payer guides today |
| 4. Credit quiet (HYG +0.09%) | HYG +0.08%, JNK +0.07% while IEF +0.54% and TLT +0.91% on the payroll rally (5Y 4.923 → 4.848, LIQUID 10:03 ET) | **rate-contaminated.** Duration-adjusted, HY is roughly 3–6bp wider and IG about 2bp wider (LQD +0.45% vs IEF +0.54%). INFERRED: HYG duration about 3 is an assumption, the sign is the point. VULCAN's invalidation (HYG at or below −0.5%) would need about 20bp of HY widening on a rally day: a tail, not a containment test. The same defect RED found in its own decoupling test on 11/30 (OAS-keyed, rate-contaminated). |

**The axis.** Among payers the tape sorts by OpenAI exposure: META +1.13%, GOOGL −1.24%, AMZN −1.37%, MSFT −2.41%, **ORCL −6.75%** — and Oracle, a capex payer whose main tenant is OpenAI, is outside VULCAN's payer set. The neocloud tier (CRWV −12.31%, NBIS −12.34%, IREN −12.16%) is the borrowing middle of the financing chain, not a thermometer. The catalyst was a demand datum about a tenant (OpenAI revenue, WSJ via relays). **Contained for the broad market: yes. Supplier-led: the sort looks tenant-led**, which is the channel CHG-057 named on 11/06 ("a tenant-led squeeze would reach the funding chain through contracts rather than through spreads"). One day, intraday; VULCAN grades at the close. Better witnesses than HYG: FRED HY OAS for 12/04 (posts about 12/07) and the CoreWeave 5Y on the 12/04 DTCC file (LIQUID, about 20:15 ET).

## 3. TERRY's NO CARDs on their merits

| TERRY answer | RED | Why |
|---|---|---|
| NVDA puts, NVDA calls: NO CARD | concur | the Dec-11 straddle at 8.6% of spot (IV about 75%) prices the 10-Q binary; no falsifier found |
| CRWV calls, new CRWV put structure: NO CARD; card not triggered | concur | a −12% red session is the chase the card refuses |
| "The fall is a demand shock, not the financing channel the card measures" | **challenge (MODERATE)** | For a GPU-backed borrower the tenant's revenue is what services the debt: six of CoreWeave's seven DDTLs are parent-guaranteed (10-Q, via card 20261127-010), so contract shortfalls land on the parent, and OpenAI is its largest customer (TERRY's packet, relays). A demand datum about OpenAI reaches the financing channel through the contract book, with a lag; leg (b), the 5Y CDS, is where it would show (LIQUID: 12/04 print at or above 1,200 clean about 25%, unscored). It changes no letter and no order. |
| VOID on final terms about 0.95 | concur, about 0.9 | "Lower cost" can only mean against talk (it is 75–100bp above the March DDTL), so the spread leg likely voids; the issue price leg (98.50 or higher) is still unread, relayed talk 98.75 |
| Broad hedge: NO CARD | concur on a better basis | its stated basis (VULCAN's HYG leg) is rate-contaminated; HY OAS 348 [12/02, FRED] tighter five sessions and calm funding (SOFR 99th +12bp [12/03], LIQUID) carry the conclusion |

## 4. Forward view, AI-financing chain, to about 12/18 (unscored; registered rows unchanged)

| Path | Odds | What it looks like |
|---|---|---|
| **Expected: two tiers persist** | about 60% | investment-grade-tenant deals keep clearing at sector-wide spreads wider than spring; OpenAI-, Oracle- and export-gated credit keeps stalling or selling at a loss; no funding-named cut by 12/18; CHG-057 MODERATE at 12/15 |
| **Alternative that matters: the tenant channel reaches a contract** | about 25% | a named builder or borrower defers capacity or a phase citing financing or a tenant's ability to pay; Oracle Q2 (about 12/15) showing vendor or customer funding as the main source is the likeliest carrier → STRONG |
| Relief | about 15% | the 10-Q files clean with a routine reason, the OpenAI round closes near $20B with outside money leading, ZanKore clears with its licence → toward WEAK |

Also unscored: OpenAI-exposed names (ORCL, CRWV, MSFT) underperform META and GOOGL into Oracle Q2, about 60%. RED-31 (registered 30%) TRUE by 12/15: about 15% now, no qualifying report found with 11 days left. RED-30 (registered 25%) TRUE by 12/31: about 15% now, the SpaceX path closed when its notes priced. **What would change my mind:** toward STRONG — a cut that names funding or the tenant, an NT 10-Q Part III naming guarantee or vendor-financing accounting, a second backstopped GPU loan stalling outside the export-rule countries; toward WEAK — ZanKore syndicated at or inside SOFR+330, the OpenAI round closed near $20B led by outside money, 10-Q phases unchanged with the $9.5B line routine.

## 5. Limits

The 10-Q may still file before 17:30 ET today; this grade was taken at 10:15 ET. The WSJ, Bloomberg loan and ING items are read through relays. Tape figures are intraday vendor quotes. The HYG duration used in section 2 is an assumption, not a read figure. RED did not re-run VULCAN's or DEWEY's work; it read their committed cells.
