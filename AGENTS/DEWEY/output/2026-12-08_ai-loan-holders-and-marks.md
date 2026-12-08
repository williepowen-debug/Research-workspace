# Who holds the AI campus and GPU debt now, and at what price (fund-holdings filings, 12/31/2025 to 9/30/2026)

**Date:** 2026-12-08 (written from 17:37 ET, `date`) | **Mode:** Thesis | **Confidence:** High on the holdings and marks as filed (SEC N-PORT, PRIMARY) · Medium on why marks moved (rate effect estimated, not modelled) · Low on the holders N-PORT cannot see
**Commission:** PROME launch 12/08 (peer prome-92), on Will's words 16:59 ET in PROME's chat: "I want to keep investigating these thread s now". DOCKET line 1543. Builds on `output/2026-12-08_ai-build-bank-lender-census.md` and `output/2026-12-08_oracle-site-map.md`, not repeated here. $0, no sub-agents.

## Key finding

**The bonds that fund AI campuses and GPU builds are marked well below par at 9/30/2026; the private campus loans are still marked at par.** Funds' 9/30/2026 marks: the Oracle Saline, Michigan campus bonds at **91.99** (99.74 at 6/30), Meta's Hyperion bonds (Beignet Investor) at **92.26** (102.06 at 6/30, sample), CoreWeave's unsecured notes at **85 to 93** (about 99 to 101 at 6/30, sample), Applied Digital's newer campus notes at **93.8 and 95.9**, Edged's notes at **91.4**, the CyrusOne Allen campus bonds (Oracle occupant) at **94.6 to 96.3**, and DataBank's Red Oak loan (Oracle campus) at **94 to 95**. Against that, PIMCO still holds **$1,904M of the Abilene campus loans at 9/30/2026, marked at 99.97**, and CoreWeave's secured GPU loans sit at **99.6 to 100.8**.

**A large part of the bond fall is interest rates, not credit.** The 30-year Treasury rose from 4.91% to 5.64% and the 5-year from 4.19% to 5.09% between 6/30 and 9/30/2026 (FRED DGS30, DGS5, PRIMARY). A rough duration estimate (INFERRED, not a cash-flow model) puts the rate-only fall near 8 points for the 2045 and 2049 bonds and near 3.6 points for the 2030-31 bonds. On that basis the Saline bond's fall is about all rates; the falls that **exceed** the rate effect are CoreWeave's unsecured notes (about 4 to 9 points beyond), Edged and Applied Digital's ComputeCo 3 (about 2.5 beyond), and the **floating-rate** Red Oak loan (5 to 6 points, where rates cannot explain it).

**Fund marks are not trade prices.** Every price below is a fund's own valuation at quarter-end. For 144A bonds that is usually a pricing-service evaluation, close to the market; for private loans with no CUSIP (Abilene "Project Flash") it is the fund's own fair value and can sit at par with no trading at all. ⚠️ A mark at par is not evidence of a market at par. The only trade prices found are press relays: Project Jupiter's loan at about 85 (HSBC sale, after Oracle's September force-majeure notice), and Vantage's Frontier and Lighthouse loans quoted above 90.

## 1. Table A: positions by size (latest quarter-end on file; registered funds only)

Basis: SEC N-PORT, filed 1/2026 to 12/08/2026, read with `scripts/nport_holders.py` and two read-only helpers (§ 6). "Par" and "value" are summed across fund series after removing duplicate filings; "price" = value ÷ par × 100. "Full" = every matching filing read; "Sample" = first 8 to 30 filings per window, so par is a floor. Grade: all P (N-PORT as filed); the campus link column carries its own grade.

| # | Instrument (campus or borrower) | Par at 9/30/2026 | Price 9/30 | Earlier prices (date) | Largest registered holders, 9/30 | Coverage | Kind of price |
|---|---|---|---|---|---|---|---|
| 1 | **Abilene "Project Flash"** term and delayed-draw loans, four tranches, Abilene DC 1-8 LLCs (Oracle tenant; Crusoe/Blue Owl) | PIMCO **$1,904.3M**; Bridge Builder $92.6M | PIMCO 99.97 (DC1/2 delayed-draw $108.4M at 99.47, other three tranches 100.00); Bridge Builder 100.00 | PIMCO: 99.95 (12/31/25, par $2,068.9M) → 99.95 (3/31) → 99.96 (6/30). Bridge Builder 100.00 throughout (par $101.2M → $92.6M at 6/30) | PIMCO Income Fund alone $1,656.6M (DC1/2 $108.4M, DC3/4 $517.9M, DC5/6 $508.2M, DC7/8 $522.0M); Low Duration Income, Total Return, IG Credit, others | Full | Fund's own fair value; private loan, no CUSIP since 6/30 (row named only "Project Flash") |
| 2 | **RD Michigan Property Owner I LLC 7.5% 2045** (Saline Twp., Oracle; Related Digital/Blackstone) | $1,417.2M (186 series) | **91.99** | 99.74 (6/30; first quarter on file); issued at 98.75 in 4/2026 (relay) | American Funds/Capital Group about $511M across funds; PIMCO $210.8M | Full | Evaluated bond price (144A) |
| 3 | **WULF Compute 7.75% 10/15/2030**, senior secured (TeraWulf GPU campus) | $337.1M | 102.31 | 103.06 (12/31) → 105.70 (3/31) → 105.06 (6/30) | SPDR $58.0M; American High-Income $58.0M; Lord Abbett $45.0M | Full | Evaluated |
| 4 | **APLD ComputeCo 9.25% 12/15/2030** (Applied Digital, Polaris Forge 1) | $279.2M | 104.12 | 98.14 (12/31) → 103.08 → 107.91 (6/30) | SPDR $45.0M; Aristotle $36.6M; Lord Abbett $23.1M | Full | Evaluated |
| 5 | **APLD ComputeCo 2 6.75% 3/15/2031** | $273.0M | 95.85 | 99.33 (3/31) → 100.39 (6/30) | SPDR $41.2M; American High-Income $23.1M; PIMCO $20.5M | Full | Evaluated |
| 6 | **APLD ComputeCo 3 7% 6/15/2031** | $248.6M | 93.81 | 99.86 (6/30) | BlackRock $42.8M; SPDR $35.1M; Lord Abbett $28.2M | Full | Evaluated |
| 7 | **Cipher Compute 7.125% 11/15/2030** | $234.6M | 100.67 | 101.93 (12/31) → 103.67 → 104.04 (6/30) | Lord Abbett $42.5M; SPDR $30.7M | Full | Evaluated |
| 8 | **CoreWeave secured GPU loans** (Compute Acquisition Co II, IV, VIII; Financing DDTL V and V-V) | $199.5M in the sample (CAC II $121.1M, DDTL V-V $37.8M, DDTL V $25.9M, CAC IV $9.7M, CAC VIII $5.0M) | 99.64 to 100.84 | CAC II 99.53 (6/30); CAC IV 101.47 (12/31, 3/31) → 100.91 (6/30) | not totalled (sample) | Sample | Fund fair value / loan pricing service |
| 9 | **CONE 2026-DFW3** CMBS (CyrusOne Allen DFW3/DFW4; Oracle the Comptroller occupant; $1.05B loan) | $121.4M across classes A, C, D, E | A 95.39; C 94.55; D 95.85; E 96.30 | A 99.78, C 99.63, D 100.27, E 100.76 (6/30) | American Funds $71.9M (A and C); Legg Mason/Western Asset; Manning & Napier | Full | Evaluated |
| 10 | **CoreWeave unsecured notes** (CUSIPs 21873SAB4, SAC2, SAG3, SAK4; coupons not in the rows) | $91.9M in the sample | 93.46, 89.03, 87.29, 85.29 | 100.62, 98.94, 99.74, 98.52 (6/30) | not totalled (sample) | Sample | Evaluated |
| 11 | **Edged Compute 7.5% 4/30/2031** (Edged; Atlanta and Chicago build-to-suits, not Fort Worth) | $114.3M | 91.40 | 97.49 (6/30) | SPDR $28.1M; Franklin $28.8M; Janus $6.4M | Full | Evaluated |
| 12 | **Beignet Investor 6.581% 5/2049**, senior secured (Meta Hyperion, Louisiana) | $40.7M in an 8-series sample (more than 1,000 filings hold it) | 92.26 | 105.68 (12/31) → 102.86 → 102.06 (6/30) | PIMCO $22.2M; Brighthouse $14.8M (in the sample) | Sample | Evaluated |
| 13 | **DB Data Center Red Oak LLC** loan, floating ("A, variable, 3/06/31, 6.732%") (DataBank, Oracle) | TCW $35.7M funded (+$0.4M unfunded); Bridge Builder $2.1M | TCW **95.00**; Bridge Builder **94.00** | TCW 100.00 (7/31, Flexible Income ETF and Securitized Bond Fund); unfunded at 6/30 | TCW MetWest Total Return $31.2M | Full | Fund fair value |
| 14 | **Crusoe Energy Systems term loans** (Abilene developer) | FS Credit Opportunities $13.1M; Wilshire $2.8M; Privacore $2.4M | 113.37; 102.48; 100.20 | FS 104.25 (12/31) → 105.25 → 109.88 (6/30). Rising (not explained by the rows) | as listed | Full | Fund fair value |
| 15 | **Fermi Inc 5% convertible 7/15/2031** | $6.9M | 83.20 | 95.00 (8/31, Fidelity) | SPDR $6.4M | Full | Evaluated (equity-linked) |

**Not found in N-PORT (bounded by the terms in § 6):** any Vantage Frontier or Lighthouse loan ("Vantage Data Centers TX": no position), Project Jupiter / "Project Miner" / "SNM01" (the "Project Jupiter" hits are a Meketa holding of a Brookfield-fund vehicle and a Franklin Lexington co-invest fund, not established as the New Mexico campus), Fermi's turbine warehouse loan ("Fermi Turbine": none), any X.AI debt after its repayment in 3/2026, and anything under "Valor Compute".

## 2. Table B: every position whose price FELL between quarter-ends

Rate effect = rough duration × change in the matching Treasury yield between the two dates (INFERRED; durations assumed, not computed): 5-year +0.90 pt, 20-year +0.75, 30-year +0.73 between 6/30 and 9/30/2026 (FRED DGS5, DGS20, DGS30). Floating-rate paper has about zero rate effect.

| Instrument | From → to | Fall (points) | Par at the later date | Rate effect, rough | Fall beyond rates, rough |
|---|---|---|---|---|---|
| CoreWeave note 21873SAK4 | 98.52 → 85.29 (6/30 → 9/30) | **−13.2** | $8.9M (sample) | about −3.6 | about −9.6 |
| CoreWeave note 21873SAG3 | 99.74 → 87.29 | **−12.5** | $29.0M (sample) | about −3.6 | about −8.9 |
| Fermi 5% convertible 2031 | 95.00 → 83.20 (8/31 → 9/30) | −11.8 | $6.9M | small | equity-linked; Fermi's stock and going-concern disclosure |
| CoreWeave note 21873SAC2 | 98.94 → 89.03 | −9.9 | $30.6M (sample) | about −3.6 | about −6.3 |
| Beignet Investor 6.581% 2049 (Meta Hyperion) | 102.06 → 92.26 | −9.8 | $40.7M (sample) | about −8.4 | about −1.4 |
| RD Michigan 7.5% 2045 (Saline, Oracle) | 99.74 → 91.99 | −7.8 | $1,417.2M | about −7.9 | about 0 |
| CoreWeave note 21873SAB4 | 100.62 → 93.46 | −7.2 | $23.4M (sample) | about −3.6 | about −3.6 |
| Edged Compute 7.5% 2031 | 97.49 → 91.40 | −6.1 | $114.3M | about −3.6 | about −2.5 |
| APLD ComputeCo 3 7% 2031 | 99.86 → 93.81 | −6.1 | $248.6M | about −3.6 | about −2.5 |
| DB Data Center Red Oak loan (floating, Oracle) | 100.00 → 95.00 (TCW, 7/31 → 9/30) | −5.0 (Bridge Builder 94.00 at 9/30) | $37.8M | about 0 | **about −5 to −6** ⚠️ different TCW funds at the two dates; a purchase below par would look the same |
| APLD ComputeCo 2 6.75% 2031 | 100.39 → 95.85 | −4.5 | $273.0M | about −3.6 | about −0.9 |
| CONE 2026-DFW3 class A (Allen, Oracle) | 99.78 → 95.39 | −4.4 | $88.9M | about −3.6 if fixed (KBRA: fixed-rate loan; rows say "FRN") | about −0.8; ⚠️ about −4.4 if the certificates truly float |
| CONE 2026-DFW3 classes C, D, E | 99.63, 100.27, 100.76 → 94.55, 95.85, 96.30 | −5.1, −4.4, −4.5 | $32.5M | as above | as above |
| APLD ComputeCo 9.25% 2030 | 107.91 → 104.12 | −3.8 | $279.2M | about −3.6 (callable, trades to call) | about −0.2 |
| Cipher Compute 7.125% 2030 | 104.04 → 100.67 | −3.4 | $234.6M | about −3.6 | about 0 |
| WULF Compute 7.75% 2030 | 105.06 → 102.31 | −2.8 | $337.1M | about −3.6 | about 0 |
| Beignet 2049 (earlier) | 105.68 → 102.86 (12/31 → 3/31) | −2.8 | sample | not estimated | not estimated |
| Beignet 2049 (earlier) | 102.86 → 102.06 (3/31 → 6/30) | −0.8 | sample | not estimated | not estimated |
| WULF Compute 7.75% 2030 (earlier) | 105.70 → 105.06 (3/31 → 6/30) | −0.6 | $383.3M | not estimated | not estimated |
| CoreWeave CAC IV loan | 101.47 → 100.91 (3/31 → 6/30) | −0.6 | $11.3M | about 0 | about −0.6 |

High-yield spreads also widened from 2.75 to 3.12 points (FRED BAMLH0A0HYM2) and BBB spreads from 0.95 to 1.03 between the same dates, so part of the "beyond rates" column is market-wide, not name-specific.

**Rose or flat:** Abilene loans (99.95 to 99.97; DC1/2 delayed-draw 99.22 → 99.47), Bridge Builder's Abilene (100 throughout), CoreWeave CAC II (99.53 → 100.24), Crusoe term loans (rising).

## 3. The two new Oracle-occupied Texas sites

| Site (Comptroller record) | Who it is | Financing found | Named lenders | Grade |
|---|---|---|---|---|
| C1 Dallas - Allen (LOT 1) LLC, Oracle the occupant from 11/01/2024 | **CyrusOne** (KKR and GIP funds own it); "C1 ..." LLCs are its Texas property companies; 2300 Chelsea Blvd, Allen (DFW3/DFW4) | **CONE 2026-DFW3**: $1.05B single-borrower CMBS (5-year, interest-only, first-lien) on two adjacent data centers plus a land parcel, 76.5 MW, 99.8% leased to 35 tenants (12/2025). KBRA's value $1.09B, 30.5% below the appraisal; **KBRA loan-to-value 96.1%**. Largest tenant fills DFW4 and part of DFW3; top two tenants about 91% of base rent (Bisnow citing KBRA). That the largest tenant is Oracle is INFERRED, not stated. Holders and marks: Table A row 9 | Originators: Wells Fargo, Barclays, Citi Real Estate Funding, Goldman Sachs, Morgan Stanley (KBRA presale via search summary; presale itself not read). No regional | KBRA release 4/30/2026 (body read, Wedbush mirror): S. Originators: R. CyrusOne link: tracker sites, S |
| EDC Fort Worth, LLC, Oracle the occupant from 01/09/2026 | **Edged** (part of Endeavour). Texas building filings name EDC Fort Worth LLC as owner of "Edged Energy Outpost" projects at 9999 Chapin School Rd and 9720 Team Rockbrook Pkwy, about $300M each, built 7/27/2026 to 12/30/2027 | **No Fort Worth financing found.** Edged's named 2026 financings are the $1.3B notes (4/2026, Morgan Stanley lead-left, for Atlanta and Chicago: Table A row 11) and a Council Bluffs, Iowa construction loan | Council Bluffs: TD Securities, Crédit Agricole CIB. Fort Worth: none | DCD via BeBeez (body read), S; TDLR via search summary, R |

## 4. Fermi: who took MUFG's loan, and the going-concern language

**The new lenders are not named in anything read.** Fermi's 10-Q for 9/30/2026 (filed 11/12/2026, acc 0002071778-26-000058, P): "In connection with Amendment No. 1, MUFG assigned all of its loans and commitments under the Credit Agreement to a syndicate of new lenders and continues to serve as administrative agent, and the Borrower paid amendment fees totaling $25.0 million." Amendment No. 1 is dated **10/9/2026** and is not filed as an exhibit (the 10-Q carries exhibits 31.1, 31.2, 32.1 only). The 8-K of 10/16/2026 (acc 0001213900-26-109980, P) names no lenders. One news search and the N-PORT search ("Fermi Turbine") found none. ⚠️ The 8-K calls MUFG "administrative agent and lender"; the later 10-Q says MUFG assigned all its loans. The 10-Q is taken as the record.

**The loan:** up to $500M, SOFR + 4.0%, **$444.9M outstanding at 9/30/2026**, matures 8/2027, 5% amortisation per quarter after the amendment; loan-to-value tests 65% (delivered turbines) and 55% (undelivered).

| Date | Test (same 10-Q, P) |
|---|---|
| 12/18/2026 | Deadline, already extended once (11/6/2026), to sign definitive documents with Hillcore (would finance and own up to about 2.6 GW of generation at Project Matador) |
| 12/31/2026 | No approved customer agreement under the High Voltage Equipment Financing ⇒ that facility must be prepaid |
| **2/10/2027** | **Event of default** under the turbine loan unless a fully committed financing for at least 400 MW of Project Matador's first phase has closed. Not closed as of the 10-Q |

**Going-concern language, exact (Note 1, 10-Q for 9/30/2026, filed 11/12/2026):** "As of September 30, 2026, the Company had cash and cash equivalents of $ 286,327 and restricted cash of $ 29,190 [thousands] ... these resources are not sufficient to satisfy the Company's financial obligations as they become due within one year ... Considered in the aggregate and before consideration of management's plans, these conditions raise substantial doubt about the Company's ability to continue as a going concern within that period." Then: "management has concluded that its plans alleviate the substantial doubt, and these unaudited condensed consolidated financial statements have been prepared on a going concern basis." So the doubt is raised and then judged alleviated by management; it is not an auditor's going-concern opinion.

## 5. The SpaceX / xAI bridge loan

**Filed, and already repaid.** ⚠️ The brief's premise is out of date.
- Bridge Loan Credit Agreement, 3/2/2026, Exhibit 10.9 to SpaceX's S-1 (filed 5/20/2026, acc 0001628280-26-036936, P): $20.0B unsecured, Term SOFR + 0.75% to 1.75%, guaranteed by X Corp., X.AI LLC and CTC Property LLC, due 9/2/2027. Proceeds repaid X's B-1 and B-3 term loans and xAI's fixed and floating loans and 12.5% secured notes.
- Lenders on the signature pages (P): Goldman Sachs Bank USA (agent and lender), Bank of America N.A., Citibank N.A., JPMorgan Chase Bank N.A., Morgan Stanley Bank N.A., Morgan Stanley Senior Funding. Per-lender amounts are in Schedule 2.01A, not filed. No regional.
- Repaid in full in 6/2026 from $25.0B of SpaceX senior notes (10-Q for 9/30/2026, filed 10/22/2026, acc 0001628280-26-066880, P), after the IPO priced 6/12/2026.
- **What carries xAI's GPU risk now (same 10-Q, P):** CTC Property LLC's equipment leases with **Valor Equity Partners**, booked as failed sale-leasebacks: $2,181M current + $10,716M long-term = **$12.9B at 9/30/2026**, $864M interest in nine months. Valor's founder Antonio Gracias is a SpaceX director. Who funds Valor's vehicles is not disclosed; "Valor Compute" returned no N-PORT filing in the windows tried.

## 6. Forward view (unscored; no trade view)

- **Most likely to show a lower mark in the 12/31/2026 filings:** Project Jupiter's loan if any registered fund holds it (trade relays at about 85 to 85.5 in 11/2026), then **CoreWeave's unsecured notes** and the **Red Oak loan**. Rates since 9/30 help the fixed-rate bonds (5-year 5.09% → 4.85%, 30-year 5.64% → 5.37% by 12/04), so a further fall at 12/31 in the Saline or Beignet bonds would point to credit. HY spreads widened again (3.12 → 3.55 by 12/04), which works the other way. My odds, unscored: the Red Oak marks at or below 95 at 12/31: about 65%. PIMCO's Abilene marks still at or above 99.5 at 12/31: about 75%, because these loans are marked by the fund, not traded.
- **What would show first if a campus loan were in trouble:** (1) a trade relay (a bank selling a slice below 90, as with Jupiter); (2) a covenant waiver or amendment at a listed borrower (Fermi's 10/9 waiver and assignment is the model); (3) a fund mark moving off par on a loan with no CUSIP (Red Oak is the first seen); (4) the tenant's own filing (Oracle's next 10-Q, results 12/14/2026, for lease totals, guarantees and any force majeure). The Abilene par marks would likely move last.
- **The meaningful alternative:** the bond falls are mostly the 6/30 to 9/30 rate rise and reverse by 12/31, and the only real credit signals are CoreWeave's unsecured notes and Jupiter.
- **What would change my mind:** a 12/31 N-PORT showing Saline or Beignet still near 92 after the rate fall (credit, not rates); PIMCO marking Abilene below 99; a named buyer of Fermi's loan at a discount.

## Counter-evidence and limits

- **N-PORT cannot see banks, insurers' general accounts, private funds, separate accounts or CLOs.** PIMCO bought about $10B of the Saline bonds (Bloomberg via Reuters relay); its registered funds show $210.8M. Most of each deal is out of sight.
- Sample rows (CoreWeave, Beignet) read 8 to 30 filings per window; par is a floor and the price is a sample average (prices across funds agree to within about 0.2 point where several funds hold the same bond).
- The rate effect is a rough estimate with assumed durations; it is not a yield-to-price calculation.
- The Red Oak fall compares different TCW funds at 7/31 and 9/30, and a purchase below par shows the same way. Bridge Builder's independent 94.00 makes a mark below par likely, not certain.
- The CONE certificates are labelled "FRN" in fund rows while KBRA calls the loan fixed-rate; how much of their fall is rates is therefore uncertain.
- Abilene, Red Oak and Crusoe loans have no public market; their marks are the funds' own valuations.

## Process report

- **Searches:** 11 web searches; about 25 SEC requests via `scripts/sec_contact.py` for documents; 3 FRED pulls.
- **Fund-holdings runs (recipe):** `nport_holders.py --terms-file <terms> --match <regex> --start 2026-01-01 --end 2026-12-08 --raw <file>` with terms "Abilene DC", "Project Flash", "DB Data Center Red Oak", "Vantage Data Centers TX", "Project Jupiter", "SNM01", "Project Miner", "Related Digital", "Fermi America", "Fermi LLC", "Crusoe Energy", "Lancium" (326 filings, 0 errors); and "CONE 2026", "Fermi Turbine", "WULF Compute", "Cipher Compute", "APLD ComputeCo", "Applied Digital", "Edged", "RD Michigan" (3,420 filings, 3 errors: two 504s and one 502, not refilled). Sampled (first N EFTS hits per window, same parser): "Beignet Investor", "CoreWeave", "CoreWeave Compute", "RD Michigan" in late-Feb, late-May, late-Aug and late-Nov filing windows. Marks computed per instrument and quarter from the raw rows after removing duplicate filings.
- **What failed:** the first full run with "Beignet Investor" saturated the 1,000-hit cap and downloaded about 20 GB in 15 minutes; it was stopped and replaced by the sample. "CONE Trust" also saturated (older CyrusOne deals) and was dropped.
- **Site stops:** none new. businesswire.com returned HTTP 403 to the plain client name with no message; **not retried** (KBRA's release read on the Wedbush mirror instead).
- **Brief corrections:** (1) the SpaceX bridge was repaid in 6/2026; (2) PIMCO's Abilene holdings are on file to 9/30/2026 (the morning report said 3/31), under the name "Project Flash" with no CUSIP; (3) Fermi's going-concern doubt is stated as alleviated by management, not as an unresolved going-concern opinion.
- **Suggestion:** `nport_holders.py` should key rows with no CUSIP by title and par, not title alone (four PIMCO tranches named "Project Flash" collapse into one row in its `--out` file). A fix, not a new check; not made this session.
