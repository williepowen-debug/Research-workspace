---
signal_id: "SIG-W-20261129-008"
date: "2026-11-29"
timestamp: "2026-11-29T19:08:53Z"
dispatched: "2026-11-29T19:08:53Z"
source: "FDIC BankFind financials API cert 29566; X bookmark images (OCC AA-CE-2023-40, FRB Docket 24-014-WA/RB-HC, management email, Rebel Cole post)"
origin: ["X @SEC_digger 2026-11-02 reply image: United Fidelity management email ('Steven') on the multifamily nonaccrual figure (image read; provenance not verified)", "X @LeylaKuni 2026-11-28, three images of Rebel Cole's LinkedIn post (read)", "X @TimyanBankAlert 2026-11-28, images of OCC Consent Order AA-CE-2023-40 (#2023-031) and Federal Reserve Written Agreement Docket 24-014-WA/RB-HC (read)", "FDIC BankFind financials API, cert 29566, 2023-06-30 to 2026-09-30 (read by WALTER 11/29)", "X bookmarks @KenTumin, @JWPopeo (x2), @onechancefreedm (x2), @commbankerguy, @SueFinkam (Carmel mayor), @lawprofblawg (Pedcor 2021 merger page), @rcwhalen (x2), @DonutShorts, @TheCREReport_ (x2), 11/27 to 11/29"]
action: ["REGINALD"]
info: ["HOMER", "CREED", "CORAL", "LIQUID", "DEWEY", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.8
confidence_language: "FDIC figures confirmed; email and analysis claims as labelled"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "BANK_CRE"
entities: ["United Fidelity Bank", "Pedcor Financial", "Fidelity Federal Bancorp", "FFED", "OCC AA-CE-2023-40", "FRB Docket 24-014-WA/RB-HC", "Rebel Cole", "First Citizens", "Carmel"]
word_count: 789
dispatch_note: "PRIORITY: Will-originated bookmarks that answer the open 'how did past dues stay at zero' question and add an undercapitalization fact at 9/30 (FDIC). REGINALD action (BANK_CRE owner; holds the case). HOMER, CREED info (multifamily, CRE), CORAL info (Florida branches on 020), LIQUID (brokered and uninsured deposits). RED, PROME by BOARD diff. TERRY by BOARD: no tradeable instrument named; FCNCA appears only as acquirer."
event_window: "open"
---
# United Fidelity bookmarks (Will, 11/27 to 11/29): a management email posted 11/2 says the multifamily loans were CURRENT at 9/30 and went to nonaccrual through the collateral-dependent fair-value election (not missed payments), which explains $2.14B nonaccrual with almost nothing past due; FDIC data confirm Rebel Cole's figures: net interest margin negative 13 straight quarters from Q3 2023, brokered deposits peaked at $2.53B (46% of deposits), and total risk-based capital fell from 15.09% (6/30) to 7.26% at 9/30, below the 8% adequately-capitalized line, consistent with the 9/17 PCA directive

# United Fidelity: what Will's bookmarks add (11/27 to 11/29)

## 1. Why the loans went from 'current' to nonaccrual in one quarter

| Claim | Source | Check |
|---|---|---|
| 'All these multifamily mortgages are current as of 9/30'; the Call Report instructions require the collateral-dependent election, so provision and charge-offs leave a nonaccrual balance equal to the collateral's fair value from recent appraisals; interest is recognized on a cash basis; the bank 'expects to continue to receive payments' | email signed 'Steven', posted as a reply image by @SEC_digger on 11/2 (who asked about the 'MF N/A figure') | **image read; sender and date NOT verified**. Consistent with the FDIC data below |
| 9/30 real-estate loans: **nonaccrual $2,159.0M**, 30-89 days past due **$4.0M**, 90+ days **$1.7M** | FDIC API cert 29566 (NARE, P3RE, P9RE) | **CONFIRMED** |

So the 'zero past dues to failure' puzzle (@commbankerguy) has a mechanical answer: the loans were reclassified on collateral value, not on missed payments. Rebel Cole's guess is that an onsite exam forced the classification (opinion).

## 2. Rebel Cole's analysis (LinkedIn, 11/28, via @LeylaKuni), checked at the FDIC

| Cole's figure | FDIC (cert 29566) |
|---|---|
| Net interest margin negative for 13 straight quarters from Q3 2023 | **CONFIRMED**: NIMY -0.19% (Q3 2023) to -0.65% (Q3 2026), negative every quarter |
| Brokered deposits from $25M to $2.5B, about 46% of deposits at the peak | peak **$2,525.9M at 12/31/2023** of $5,499.9M deposits = **45.9%**; $1,006.5M at 9/30/2026 (the $25M start not checked) |
| 6/30/2026 leverage 10.2%, total risk-based capital 15.1% | **10.16% and 15.09%** |
| Equity $653M to $390M in Q3 | **$652.5M to $389.7M** |
| Multifamily from $51M (2020) to $3B (2022), 90% of loans; CRE 719% of equity (2022), 485% (6/2026); loans yield about 3.7% vs funding 4.0-4.6%; hidden losses 75-105% of equity | not checked (his estimates and arithmetic) |

**New from the same FDIC pull:** at 9/30 leverage was **5.82%** and total risk-based capital **7.26%**, below the 8% adequately-capitalized line. That fits the OCC prompt corrective action directive dated 9/17 (DEWEY, card 003).

**Conflict, carried:** Cole: 'There never is just ONE cockroach ... many more such banks with less than $10 billion in assets with massive CRE exposures but virtually no NPLs.' DEWEY's 9/30 screen (card 003) found no bank shaped like United Fidelity on its criteria (real-estate ventures 257% of capital; next 38%). The two are different tests: Cole's is CRE concentration with clean NPLs; DEWEY's is the multifamily-plus-ventures shape. REGINALD owns the read.

## 3. Regulatory history (images read)

- **OCC Consent Order AA-CE-2023-40** (OCC #2023-031), entered **October 31, 2023**: unsafe or unsound practices including board oversight, capital planning, stress testing, contingency funding, concentration risk, credit review, allowance methodology, internal audit (already noted on card 1127-022).
- **Federal Reserve Written Agreement, Docket 24-014-WA/RB-HC**, between the Federal Reserve Bank of Chicago and **Pedcor Financial, LLC; Pedcor Financial Bancorp; Fidelity Federal Bancorp (FFED)**, all of Carmel or Evansville, Indiana: the holding companies must serve as a source of strength to the bank. Date on the document not visible in the image (docket number says 2024). Not found by my BOARD search.
- United Fidelity had bought several failed banks from the FDIC (First City Bank, Fayette County Bank, Premier Bank, Highland Community, Columbia Savings of Cincinnati), per @TimyanBankAlert (not checked). Pedcor's own page records an International City Bank merger into United Fidelity in 2021 (@lawprofblawg link, not read).
- City of Carmel: the mayor says United Fidelity was the city's primary bank from 2016 and that the city moved after the October 2023 consent order (statement via youarecurrent.com, not read). Cole asks where the uninsured deposits that replaced brokered funding came from; unanswered.

## 4. Context and counterpoints (titles or post text)

- DIF cost $1.83B is about 3x Republic First's $667M in 2024 (@KenTumin quoting the 2024 FDIC release; not re-read). Fewer large qualified acquirers could make resolutions costlier (@JWPopeo, opinion).
- Fed H.8 (11/27): banks outside the largest 25 hold about 70% of domestic bank CRE loans and 59% of multifamily, with 31% of assets; largest 25 have $1.385T of loans to nonbank financials (@onechancefreedm; not checked at H.8).
- Counterpoint for HOMER and CREED: US multifamily vacancy 8.6% in Q3 2026, lowest since Q3 2023, absorption about 350,000 units in nine months, +14% y/y (Cushman and Wakefield via @TheCREReport_, 11/27; not read). All-bank multifamily loss given default near 95% in 2026 Q3 on @rcwhalen's chart (source series not named).

**Do not relay as:** 'the Fed seized it' (the OCC closed it; FDIC receiver); 'looting' or 'fraud' (opinion in @DonutShorts and others; no charge or finding seen); 'Piermont or anyone is next' (DEWEY, card 003).
