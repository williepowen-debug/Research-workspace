# The lead banks on the AI-campus loans, read at their own filings (12/08)

**Written:** 2026-12-08, from 17:10 EST (`date`), GIBBS, PROME launch (Will 16:59 ET: "I want to keep investigating these thread s now"; DOCKET line 1545). Claude Code, Opus 5.5 (`claude-opus-5-5`). Research only, $0, no sub-agents.
**Builds on, does not redo:** DEWEY `AGENTS/DEWEY/output/2026-12-08_ai-build-bank-lender-census.md`, `AGENTS/DEWEY/output/2026-12-08_oracle-site-map.md`; REGINALD `PROME/inbox/processed/2026-12-08_from-REGINALD_ai-route-regulatory-data-12-08.md`.
**Firms read (12):** JPM, BAC, C, WFC, GS, MS, PNC, USB, TFC (named in the brief) plus BK, STT, FITB (named in DEWEY's tables). Their Q3 2026 10-Qs (whole text, keyword and table reads) and every 8-K exhibit filed 10/01 to 12/08 (earnings releases, supplements, decks, the FITB 12/08 conference deck, debt and governance 8-Ks). EDGAR via `scripts/sec_contact.py` User-Agent, paced; each response named the intended issuer (one exception noted in § 6). No transcript was read: none free was found (Quartr not used, no subscription).

## 1. What each firm says about data-center, AI or digital-infrastructure lending

"Nothing" is bounded by the documents above: the Q3 10-Q and the 8-K exhibits 10/01-12/08. Conference remarks (12/08 GS, C, SCHW, COF; 12/09 JPM, BAC, FITB, USB) are not in filings and were not read here.

| Firm | Own words on AI / data-center lending | Where |
|---|---|---|
| C | The only firm that names the credit risk: "risks associated with AI, such as financing and counterparty exposures to capital-intensive AI technology and infrastructure, as well as indirect credit risks and competitive pressures facing corporate borrowers across sectors undergoing technological transition" (forward-looking-statement list), and "a market correction in AI-related technology, infrastructure and other sectors". Corporate credit portfolio +$97B (+12%) since 12/31/2025, "largely driven by higher client demand in technology, media and telecom, primarily within Banking". No dollar figure for AI or data centers | 10-Q acc 0000831001-26-000056 |
| JPM | Only filer that names data centers in a credit table: CRE "Other Income Producing Properties ... including data centers" (loans and commitments $29.284B at 9/30 vs $23.390B at 12/31, not split, KB-GIB-053). AI otherwise appears only as a technology risk | 10-Q acc 0001628280-26-069523 |
| MS | No AI or data-center words in credit sections. Institutional Securities Information Technology loans and commitments $42.324B vs $17.252B at 12/31, "driven in part by a certain lending commitment held for sale at September 30, 2026" (borrower not named) | 10-Q acc 0000895421-26-000293 |
| GS | AI only as operating environment ("a focus on investments related to AI") and own-use risk. No lending figure. The 12/08 conference line (AI-related funded loan commitments "mid-single digits" percent, KB-GIB-094) has no base in any filing | 10-Q acc 0000886982-26-000532; 8-K 0000886982-26-000529 |
| WFC | CEO in the Q3 release: "strong positive forces such as the investment in AI infrastructure, high employment levels and consistent wage growth continue to outweigh the risks" (macro view, not a lending figure) | 8-K Ex 99.1, acc 0000072971-26-000318 |
| PNC | Economic outlook only: growth "supported by very strong AI-related capex"; risk of "a reversal in AI-related sentiment". Nothing on its own AI or data-center lending, though DEWEY finds PNC Bank lender on three CoreWeave facilities and Oracle's revolver | 8-K 0001628280-26-065936 and -065997; 10-Q acc 0001628280-26-069377 |
| BAC | AI only as own-use (200,000 employees using AI tools) and technology risk; "a deterioration in private credit markets" in its risk list | 8-K Ex 99.1, acc 0000070858-26-000481 |
| USB, TFC, FITB, BK, STT | Nothing on AI or data-center lending; AI appears only as technology, cyber or own-use risk. FITB's 12/08 Goldman-conference deck (8-K Item 7.01, acc 0000035527-26-000245) lists "syndications" as a capability and says nothing on data centers | 10-Qs and 8-Ks as listed in § 6 |

**Finding:** 11 of 12 say nothing about AI or data-center lending as an exposure; Citigroup alone names AI-infrastructure financing as a credit risk, in risk-factor text, with no figure. No firm states a total, pipeline, or unsold amount tied to AI.

## 2. Paper not yet sold: held-for-sale loans and commitments, 12/31/2025 to 9/30/2026

PRIMARY, each firm's Q3 10-Q (both dates are columns in the same filing). Held for sale = loans or commitments a bank intends to sell, carried at the lower of cost or fair value, so a price fall is a mark through earnings.

| Firm | Line | 12/31/2025 | 9/30/2026 | Change | Note |
|---|---|---|---|---|---|
| **MS** | Institutional Securities corporate loans HFS | $7,202M | $13,452M | +$6,250M (+87%) | |
| MS | All loans HFS | $9,374M | $16,508M | +$7,134M (+76%) | |
| MS | Lending commitments HFS (unfunded) | $41,445M | $58,031M | +$16,586M (+40%) | |
| MS | Total HFS exposure (loans + commitments) | $50,819M | $74,539M | +$23,720M (+47%) | Largest unsold book found among the 12 |
| MS | Other net revenues (Inst. Securities), nine months | $1,024M (9M 2025) | $7M (9M 2026) | -$1,017M | "primarily reflecting mark-to-market losses on corporate loans, inclusive of hedges, and higher funding costs ... compared with realized gains on the sale of corporate loans held-for-sale in the prior year period". Q3 alone: $60M vs $130M, with "lower mark-to-market losses on corporate loans" than 3Q25. Charge-offs nine months "including certain loans that were transferred to held for sale and subsequently sold" |
| **GS** | Loans HFS excluding credit cards (DERIVED: total less the Apple Card book) | $2,324M | $4,426M | +$2,102M (+90%) | Total HFS $22,066M to $24,330M is mostly the Apple Card portfolio ($19,742M to $19,904M) |
| GS | Corporate loans HFS | $918M | $2,282M | +$1,364M | Corporate class includes bridge loans |
| GS | Other collateralized loans HFS | $625M | $1,662M | +$1,037M | |
| **BAC** | Loans HFS, balance sheet | $5,165M | $8,102M | +$2,937M (+57%) | |
| BAC | Commercial HFS, utilized | $3,450M | $5,049M | +$1,599M | |
| BAC | Commercial HFS, unfunded | $17,151M | $12,372M | -$4,779M (-28%) | |
| BAC | Commercial HFS, total committed | $20,601M | $17,421M | -$3,180M (-15%) | The pipeline shrank while the funded part grew |
| **JPM** | Wholesale "loans held-for-sale and loans at fair value" | $51,007M | $61,586M | +$10,579M (+21%) | Mixes fair-value loans with HFS: not an HFS-only line |
| **C** | Corporate loans sold and/or reclassified to HFS | $1.3B (3Q25), $3.2B (9M 2025) | $1.8B (3Q26), $4.3B (9M 2026) | flows, not balances | HFS balance sits inside "All other assets", not isolated |
| WFC | Loans HFS (other-assets table) | $4,482M | $3,792M | -$690M | |
| USB | Loans HFS (mostly mortgages, $2,353M to $2,199M at fair value) | $2,538M | $2,426M | -$112M | |
| TFC | Loans HFS | $1,883M | $1,558M | -$325M | XBRL company facts |
| FITB | Loans HFS | $733M | $728M | -$5M | XBRL company facts |
| STT | Loans HFS | $92M | $58M | -$34M | XBRL company facts |
| PNC, BK | not extracted | | | | PNC's HFS line not parsed this session; BK has no HFS line in the 10-Q text |

**Reading (INFERRED, not established):** the investment banks carry rising unsold corporate paper (MS most, then GS); the deposit-funded lenders' HFS books are flat or down. Nothing in any filing ties the MS or GS increase to an AI or data-center borrower, except MS's one Information Technology commitment held for sale (borrower unnamed). MS booked year-to-date mark-to-market losses on corporate loans, but Q3's were smaller than a year earlier, so this is not evidence of a Q3 AI-loan mark. BAC's unfunded HFS commitments fell 28% since year-end: if anything, less bridge paper waiting to be sold at 9/30. All of this predates the November reported Jupiter price (near 85) and the 11/23 Core Scientific bridge (MS, GS $375M each, a Q4 commitment).

## 3. Lending to non-bank finance, 12/31/2025 to 9/30/2026

| Firm | Line | 12/31/2025 | 9/30/2026 | Change | Source / note |
|---|---|---|---|---|---|
| BAC | Asset managers and funds, utilized | $149,178M | $168,022M | +12.6% | 10-Q Table "Commercial Credit Exposure by Industry". Committed $234,323M to $257,435M (+9.9%) |
| BAC | Finance companies, utilized | $94,444M | $100,138M | +6.0% | Committed $129,652M to $135,102M |
| C | Asset managers and funds, total exposure | $27,725M | $34,446M | +24.2% | 10-Q corporate credit by industry. ⚠️ C is a BRK-31 name: BROCK's figure governs; this is context sent to BROCK |
| MS | Inst. Securities Financials, loans and commitments | $83,193M | $89,390M | +7.4% | 10-Q |
| MS | Secured lending facilities, HFI loans | $69,149M | $75,342M | +9.0% | footnote collateral includes capital-call commitments, corporate loans |
| GS | Other collateralized loans, gross (all classes) | $98,999M | $112,573M | +13.7% | includes fund and warehouse lending; not an NDFI line |
| USB, FITB, TFC, STT, BK, PNC | Q3 lines vs 6/30 only, in `workbook/READS.tsv` (USB NDFI $50B; FITB $14.3B; TFC about $19.3B DERIVED; STT fund lines $40.8B; BK capital call $5.4B; PNC financial services $49.1B) | not in my ledger | | | 12/31 comparisons not read this session |
| JPM, WFC | BROCK's figures (WQ-426 one figure) | | | | not restated |

**Who funds the funds that hold the campus loans.** The holders DEWEY found after sale are PIMCO, Bridge Builder (Edward Jones) and TCW funds; no filing I read names a perimeter bank lending to those three. The perimeter banks DO sign the revolvers of the private-credit vehicles in the same ecosystem (DEWEY § 1b, PRIMARY at the fund exhibits; not re-read by me): Blue Owl Capital Corp (BofA, JPM, GS, USB, MS Bank, Wells, State Street, Truist agent), Blue Owl Technology Finance (GS, JPM, State Street, BofA; Truist agent), Blue Owl Credit Income (USB, Citi, State Street, GS, MS Bank), Apollo Debt Solutions (JPM agent; BofA, PNC, State Street, Truist, Wells, USB, Fifth Third, MS, GS, Citi). Blue Owl is the developer-sponsor of Project Jupiter (Stack) and an equity owner at Abilene, but its BDCs are not shown holding those campus loans: the link from these revolvers to the campus loans is NOT ESTABLISHED.

## 4. Named roles: perimeter firm against each deal

Grades as DEWEY gave them: P = filed exhibit; S = secondary press; R = relay of Bloomberg/FT/WSJ. ✔ = verified by GIBBS at SEC 12/08 (§ 5).

| Firm | GPU and campus deals (role, grade) | Fund revolvers (P) |
|---|---|---|
| JPM | CoreWeave revolver agent, lender (P); CCAC V, CCAC VIII lender (P ✔ name present); DDTL V-V agent, sole lender at closing $2.6B (P); Core Scientific revolver agent $25M (P); IREN JLA (P); Cipher lender (P); Oracle revolver co-syndication agent, JLA (P ✔); Abilene ph.1 $2.3B arranger (S; Kirkland P for role), ph.2 $7.1B lead (R); Vantage $38B lead with MUFG (R); SpaceX bridge lender (S) | ADS agent; OBDC, OTF lender |
| GS | Core Scientific bridge lender **$375M** (P ✔) and revolver $25M (P); CoreWeave revolver, CCAC V, CCAC VIII lender (P ✔); DDTL V bookrunner (P); IREN JLA (P); Cipher, TeraWulf lender (P); Applied Digital lead left (P); Oracle revolver co-syndication agent, JLA (P ✔); **Project Jupiter $18B one of four administrative agents (R)**; Vantage named by one aggregator (R); SpaceX bridge agent (S) | OBDC, OTF, OCIC, ADS lender |
| MS | Core Scientific bridge agent and lender **$375M** (P ✔) and revolver $25M (P); CoreWeave revolver, CCAC V, CCAC VIII lender (P ✔); DDTL V agent, sole lender at closing $3.1B (P); TeraWulf, Cipher agent (P); SpaceX bridge lender (S) | OBDC, OCIC, ADS lender |
| C | Nebius bridge $3.5B MLA and lender (P, 6-K); CoreWeave revolver, CCAC VIII lender (P ✔ name present); DDTL bookrunner (P); Oracle revolver co-syndication agent, JLA (P ✔); TeraWulf, Applied Digital lender (P); DataBank Red Oak notes co-placement agent, DataBank revolver JLA (P, release); ZanKore GPU loan underwriter (S); SpaceX bridge lender (S) | OCIC, ADS lender |
| BAC | Oracle $10B revolver administrative agent (P ✔); TeraWulf lender (P); Saline Twp., MI campus, reported seller of about $14B of bonds (R, unconfirmed); SpaceX bridge lender (S) | OBDC, OTF, ADS lender |
| WFC | CoreWeave revolver, CCAC VIII lender (P ✔ name present); DDTL bookrunner (P); Oracle revolver co-syndication agent via Wells Fargo Securities (P ✔); Applied Digital, TeraWulf, Cipher lender (P); DataBank revolver JLA (P); Vantage named by one aggregator (R) | OBDC, ADS lender |
| PNC | CoreWeave revolver, CCAC V, CCAC VIII lender (P ✔ name present); DDTL bookrunner (PNC Capital Markets, P); Oracle revolver co-syndication agent, JLA (P ✔); DataBank revolver JLA (P) | ADS issuing bank, arranger |
| USB | CoreWeave revolver lender; collateral agent and depositary on every CoreWeave DDTL (trust role, P); Oracle revolver co-syndication agent, JLA (P ✔); DataBank revolver JLA (P) | OBDC, OCIC, ADS lender |
| TFC | DataBank revolver JLA (Truist Securities, P); Vantage $2.75B corporate upsize bookrunner (R) | OBDC, OTF agent; ADS issuing bank |
| BK | Oracle revolver co-managing agent (P ✔) | none found |
| STT | none found | OBDC, OTF, OCIC, ADS lender |
| FITB | none found (its CEO: "largely avoided financing data center construction", S) | ADS lender |
| AXP, COF, NTRS, SCHW | not named in either DEWEY report | |

Of the 16, only **Goldman** is reported in the Project Jupiter agent group, and only by relays; only **JPMorgan** leads Vantage and Abilene (secondary). The foreign banks (SMBC, BNP, MUFG, HSBC, Santander, ING, Société Générale) and Jefferies carry the reported Jupiter holdings and sales; they are outside my perimeter and not graded.

## 5. Rows verified at SEC by GIBBS (12/08, before 17:08 EST, the `date` stamp of the next step)

| Row | Document | What I saw |
|---|---|---|
| Core Scientific bridge | 8-K acc 0001839341-26-000033 (issuer header "Core Scientific, Inc./tx"), exhibit `corescientificnovemberbr.htm` | Schedule 2.01 Commitments: Morgan Stanley Senior Funding $375,000,000.00; Goldman Sachs Bank USA $375,000,000.00; The Toronto-Dominion Bank, New York Branch $375,000,000.00; TOTAL $1,125,000,000.00; MSSF administrative and collateral agent; dated November 23, 2026. **Matches DEWEY exactly** |
| Oracle $10B revolver | 10-Q acc 0001193125-26-101045 (issuer "ORACLE CORP"), EX-10.17 `orcl-ex10_17.htm` | Cover dated March 6, 2026: Bank of America, N.A. administrative agent; Citibank, Goldman Sachs Bank USA, JPMorgan Chase Bank, PNC Bank, U.S. Bank, Wells Fargo Securities (with BNP, Deutsche, HSBC USA, Lloyds, SMBC) co-syndication agents and joint lead arrangers; Bank of New York Mellon co-managing agent; U.S. $10,000,000,000. **Matches DEWEY** |
| CoreWeave CCAC VIII $8.5B | 8-K acc 0001769628-26-000129 (issuer "CoreWeave, Inc."), EX-10.1 `ex1011.htm` | "$8,500,000,000" present; MUFG (18 mentions), Goldman Sachs Bank USA, JPMorgan Chase Bank, Morgan Stanley Bank, Wells Fargo, Citibank, PNC Bank named. Name presence checked, not each signature-page role; the $4.04B / $4.46B split not found as written figures. **Consistent with DEWEY; roles not re-read** |

## 6. Bounds and source notes

- Not read: conference transcripts (none free found; one web search 17:08 ET found no Goldman "mid-single digits" base), earnings-call transcripts, FR Y-9C (FFIEC NIC CAPTCHA, standing block), PNC HFS table.
- XBRL company facts for BAC (CIK 70858) returned entityName "BofA Finance LLC"; BAC figures in this note are therefore taken from the BAC 10-Q text, not that feed.
- JPM's line mixes fair-value loans with HFS; C's HFS balance is not isolated; GS's total is dominated by credit cards. Same-basis comparisons are within a firm only.
- No site stop. No price cited.

## 7. Forward view (UNSCORED, labelled; horizon Q4 prints 2027-01-14 onward and 10-Ks by 2027-03-01)

| Outcome | Odds (unscored) | Why | What changes my mind |
|---|---|---|---|
| A perimeter firm discloses a mark, loss or held-for-sale build it ties to AI or data-center lending, in Q4 results or the 10-K | about 15% | Banks report HFS and marks by class, not borrower; the stressed paper named in press sits with foreign banks and Jefferies; MS's Q3 marks were smaller than a year earlier | A Q4 "other revenue" loss at MS or GS described as corporate-loan marks with an industry named; any 12/09 remark on marks |
| MS's or GS's corporate HFS rises again at 12/31 (MS IS corporate HFS above $13.452B; GS corporate HFS above $2.282B) | about 50% | New Q4 bridges (Core Scientific $375M each 11/23) and slow syndication push up; Q4 sell-down and year-end risk shedding (KB-GIB-083 SRT) push down | Q4 10-K tables, early March 2027 (Q4 releases may not carry them) |
| At least one of the 16 states an AI, data-center or digital-infrastructure lending total by the 10-K deadline | about 30% | Fed FSR (KB-GIB-070) and supervisors are asking; Citi already writes the risk; JPM already names data centers inside CRE | A 12/09 or January statement giving a figure |

Basis: GIB-01 (70%, no attributed non-bank loss) stands; none of these is registered; nothing here moves a tag, score or gate.
