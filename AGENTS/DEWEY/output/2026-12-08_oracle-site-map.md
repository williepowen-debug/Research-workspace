# The Oracle site map: which banks financed the campuses Oracle leases

**Date:** 2026-12-08 (written from 16:50 ET, `date`) | **Mode:** Thesis | **Confidence:** High on Oracle's tenancy at the Texas sites (state record) and on fund holdings (SEC filings) · Medium on the deal leads (press relays) · Low on who else is in each bank group (rarely published)
**Commission:** PROME launch 12/08 (peer prome-92), on Will's words in PROME's chat: "okay so Oracle like I mentioned earlier.  Lets go deeper on this.  We need to find ways to find out what regional banks are connected to AI construction". DOCKET line 1541. Builds on `output/2026-12-08_ai-build-bank-lender-census.md` (D:L1536), which is not repeated here. $0, no sub-agents, no site stops met.

## Key finding

**In the Oracle-campus construction financings I could read about, no US regional bank is named as a lender. One is named in a placement role:** Citizens Bank was one of three co-placement agents on the $250M private-placement notes that partly funded DataBank's Red Oak, Texas campus, where Oracle is the registered occupant of all four buildings (DataBank release 6/15/2026; Texas Comptroller list). That is an arranging role, not proof Citizens holds any of the notes. Citizens also led DataBank's separate $800M company-wide revolver, with PNC, Truist and U.S. Bank among the joint lead arrangers. That loan is to DataBank as a whole, not to the Oracle campus.

**What did surface is who holds the loans after the banks sold them on.** SEC fund-holdings reports (N-PORT) show PIMCO funds holding about **$1.90B** of the Abilene campus term loans ("Project Flash", four tranches, as of 3/31/2026). Bridge Builder Trust (the Edward Jones-sponsored fund family) held **$92.6M** of three Abilene tranches at 9/30/2026, and TCW funds held **$39.4M** of DataBank Red Oak debt (7/31 to 9/30/2026). The big Oracle campus loans moved from the lead banks (JPMorgan, MUFG, SMBC and others) to institutional investors, at least in part. Banks, insurers' general accounts and private funds do not file N-PORT, so this shows a floor of non-bank holdings, not the whole holder list.

**Bounds.** "No regional named" covers the sources listed in § 6 and nothing more. The DataBank Red Oak bank tranche ($2.0B plus $400M) names only MUFG and "a strong group" of banks. The Vantage package is reported at more than 50 lenders and Jupiter at about 20 banks, and none of these lists has been published in anything I could read. Regionals may sit in any of them.

## 1. Where Oracle is the tenant, and how that is established

The **Texas Comptroller's list of qualified data centers** (free, no login; https://comptroller.texas.gov/taxes/data-centers/data-center-lists.php, read 12/08) registers a single "qualifying occupant" for each certified building. Oracle America Cloud Services LLC is the occupant (and Oracle America, Inc. an operator) on these records. Grade: PRIMARY (state record).

| Record on the list | Owner of record | Certified | Oracle the occupant? |
|---|---|---|---|
| Lancium Abilene Clean Campus I to VIII | Abilene DC 1 to DC 8 LLCs (Lancium operator) | 5/26/2022 to 3/16/2025 | Yes, all eight |
| Lancium Abilene Clean Campus IX, X | Abilene DC 9, DC 10 LLCs | 6/17/2026 | **No** (occupant is the owner LLC itself) |
| DFW 9, 10, 11, 12 (Red Oak) | DB Data Center Red Oak, LLC (DataBank) | 10/01/2025 | Yes, all four |
| TX 301 to TX 310 Data Center | Vantage Data Centers TX301 to TX310, LLCs | 10/08/2025 | Yes, all ten (ten buildings matches Vantage's 10-building Frontier campus in Shackelford County: INFERRED, the list gives no address) |
| TX11-12 and TX21-22 Data Center | Vantage Data Centers TX11/TX12, TX21/TX22, LLCs | 11/05/2025 | Yes (location not on the list; not established which campus) |
| C1 Dallas - Allen (LOT 1) LLC | C1 Dallas - Allen (LOT 1) LLC | 11/01/2024 | Yes (developer and financing not searched today) |
| EDC Fort Worth, LLC | EDC Fort Worth LLC (operators EDC OPCO LLC, CDE Acquisitions LLC) | 01/09/2026 | Yes (developer and financing not searched today) |
| Vantage TX4, TX5 | Vantage TX41, TX51 LLCs | 11/16/2026 | No (Vantage is the occupant) |

Outside Texas (no equivalent state list found): **Port Washington, Wisconsin** ("Lighthouse", Vantage; Oracle and OpenAI named as primary customers in the Oracle/OpenAI/Vantage release, 10/2025, read as a relay); **Doña Ana County, New Mexico** (Project Jupiter, Stack and BorderPlex; Oracle Cloud Infrastructure the 18-year lessee per Albuquerque Journal, relay); **Saline Township, Michigan** (Related Digital; "purpose-built for Oracle" in the Simpson Thacher release, PRIMARY for that statement).

⚠️ Abilene beyond the original eight buildings: Bloomberg (March 2026, via a secondary summary, not read) reported that Oracle and OpenAI walked away from an expansion and Microsoft agreed to lease about 700 MW. The Comptroller list agrees as far as it goes: Oracle is not the occupant on the two newest Abilene records (IX and X).

## 2. Table A: one row per financing

Grade key: **P** = read by DEWEY today at the primary document (filing, state record, the borrower's or law firm's own release) · **S** = trade-press article whose body was read · **R** = relay (search-engine summary or aggregator of Bloomberg, FT or WSJ; body not read).

| Campus and location | Developer / sponsor | Financing (type, date, size) | Named lead arrangers and agents | Every other NAMED lender or participant | Source, date, grade |
|---|---|---|---|---|---|
| Abilene, TX, phase 1 (Abilene DC 1-2, mapping INFERRED from the fund tranche names) | Crusoe, Blue Owl funds, Primary Digital | Construction loan, 1/2025, $2.3B | JPMorgan (arranger) | none named | Kirkland release (advised Blue Owl and the JV), P; Bloomberg 1/22/2025 title, R |
| Abilene, TX, phase 2 (Abilene DC 3-8, mapping INFERRED) | same | Construction loan, 5/2025, $7.1B | JPMorgan-led consortium; Newmark arranged (broker) | none named | Bloomberg 5/22/2025, CoStar, Commercial Observer titles, R |
| Abilene, both phases: **holders after sale** | same | "Project Flash" term loans and delayed-draw term loans | — | **PIMCO funds**: $122.0M (DC 1/2), $595.9M (DC 3/4), $585.0M (DC 5/6), $600.4M (DC 7/8) = $1,903.3M at 3/31/2026. **Bridge Builder Trust**: $31.2M (DC 7), $31.0M (DC 4), $30.4M (DC 5), maturity 6/9/2028, at 9/30/2026 | SEC N-PORT via `scripts/nport_holders.py`, P |
| Shackelford Co., TX ("Frontier", Vantage TX301-310 INFERRED) | Vantage Data Centers (DigitalBridge, Silver Lake equity) | Construction loan, about $23.25B, part of a $38B two-campus package; syndicated from 9/2025, close expected Q2 2026 (WSJ via summary); closing not confirmed | JPMorgan, MUFG (leads) | Wells Fargo, BNP Paribas, Goldman Sachs, SMBC, Société Générale (one aggregator); "more than 50 lenders" (WSJ, 4/2026); $300M minimum ticket for top fees (Bloomberg 11/10/2025) | Bloomberg 9/4/2025 and 11/10/2025 titles, DCD, FStech, R |
| Port Washington, WI ("Lighthouse") | Vantage | Construction loan, about $14.75B, same $38B package | JPMorgan, MUFG | same as above | same, R |
| Vantage platform (part may fund Oracle build) | Vantage | Debt facility, 2/2026, $2.4B | Ares funds (lender); Proskauer advised Ares | none | Proskauer release title, Bloomberg 2/10/2026 title, R |
| Doña Ana Co., NM (Project Jupiter; loan marketed as "Project Miner") | Stack Infrastructure (Blue Owl), BorderPlex Digital Assets | Project-finance construction loan, signed 11/2025, about $18B; "Loan A" first lien, SMBC agent, matures 11/2029 | SMBC, BNP Paribas, Goldman Sachs, MUFG (administrative agents) | about 20 banks; named: HSBC (sold about $300M near 85, 11/2026), Santander and Jefferies (quoted 89-91, 9/2026), ING (marketed a $500M portfolio including Jupiter, one source) | Bloomberg 11/7/2025 via summary; Bisnow; FT via Reuters relays, R |
| Project Jupiter: equity | Blue Owl Digital Infrastructure Trust | 16.0% of "SI SNM01B Aggregator JV LLC (Miner JV)" for $109.2M, 9/21/2026 ("formed to fund the development of a data center property in New Mexico") | — | — | ODIT 10-Q for 9/30/2026, acc 0002069692-26-000069, P |
| Project Jupiter: county bonds | Doña Ana County (issuer) | Taxable industrial revenue bonds, up to $165B, Series 2025A/B/C, ordinance 9/19/2025 | none (the purchaser is the company side) | The bond purchaser agrees to subordinate to "any financial institution, lender or other financing party providing all or any part of the Company Financing", **none named** | Series C indenture (DRAFT copy hosted at haussamen.com), P for the draft |
| Saline Twp., MI | Related Digital; Blackstone funds (equity) | Fixed-rate long-term debt "anchored by PIMCO-managed funds and accounts", 4/24/2026, campus $16B; closing subject to conditions | Bank of America (sold about $14B of bonds, aggregator summary, unconfirmed) | none named | Simpson Thacher release (advised Blackstone), P; BofA newsroom page served no text to a script; R for BofA |
| Red Oak, TX (DFW 9-11) | DataBank (DigitalBridge) | Construction loan, 4/21/2026, $2.0B ("bank-bond" facility) | MUFG (administrative agent, coordinating lead arranger, sole bookrunner) | "a strong group of leading digital infrastructure banks and institutional lenders", none named | DataBank via Dallas Innovates (body read), S; Davis Polk experience page, P |
| Red Oak, TX (DFW 12, fourth building) | DataBank | Upsize, 6/15/2026, $650M = $400M bank + $250M private-placement notes | MUFG (agent; lead placement agent); TD Securities, Barclays (joint placement agents) | **Citizens Bank, N.A.**, Citibank, National Bank of Canada (co-placement agents) | DataBank release, PR Newswire 6/15/2026, P |
| Red Oak: **holders after sale** | DataBank | Notes or loan | — | **TCW funds** $39.4M (7/31 to 9/30/2026); Bridge Builder Trust $2.0M "DB Data Center Red Oak LLC A, variable, 3/06/31, 6.732%" (9/30/2026) | SEC N-PORT, P |
| DataBank company-wide (not campus) | DataBank | Corporate revolver, 6/15/2026, $800M, matures 2031 | **Citizens Bank, N.A.** (led) | Joint lead arrangers Citibank, MUFG, **PNC Bank**, TD Securities, **Truist Securities**, **U.S. Bank**, Wells Fargo Securities | DataBank release 6/15/2026, P |

**Oracle's own filings (sizes only, no sites):** $260B of signed data-center leases not yet started at 5/31/2026, rising to **$288B at 8/31/2026**, terms of 15 to 19 years, starting between fiscal Q2 2027 and fiscal 2029 (10-K acc 0001193125-26-277521; 10-Q acc 0001193125-26-389274, P). The 10-K also says Oracle **guaranteed up to $3.3B of one lessor's borrowing, maturing September 2026**, site not named. The 8/31/2026 10-Q passage no longer carries that sentence, and what happened to the guarantee is not established. EDGAR full-text search of Oracle's filings since 6/2025 for "Abilene", "New Mexico", "Shackelford" and "Wisconsin" returned zero hits.

## 3. Table B: US regional banks named anywhere in these financings

| Bank | Where | Role | What the source shows | What it does not show |
|---|---|---|---|---|
| **Citizens Bank, N.A.** | DataBank Red Oak $250M private-placement notes (Oracle campus) | Co-placement agent | A role at signing (6/15/2026) | Any holding. Placement agents sell notes to investors, and the release names no buyers |
| **Citizens Bank, N.A.** | DataBank $800M corporate revolver | Led the syndicate | A role at signing | Its commitment (not published). Lends to DataBank as a whole, not to the Oracle campus |
| **PNC Bank** | DataBank $800M corporate revolver | Joint lead arranger | A role at signing | Commitment; not campus debt |
| **Truist Securities** | DataBank $800M corporate revolver; Vantage $2.75B corporate upsize, 6/2025 (joint bookrunner, R, Vantage release not read) | Arranger / bookrunner | Roles at signing | Commitment; neither is an Oracle-campus loan |
| **U.S. Bank, N.A.** | DataBank $800M corporate revolver | Joint lead arranger | A role at signing | Commitment; not campus debt |

**Not named in any source read for Abilene, Frontier, Lighthouse, Jupiter, Saline or the Red Oak bank tranche:** KeyBank, Fifth Third, Regions, Huntington, M&T, First Citizens, Zions, Comerica, Texas Capital, Frost, BOK Financial, Cadence, Synovus, Western Alliance, Webster, Associated, Old National, Bank OZK. This is bounded by § 6. In particular, the Red Oak "strong group", the 50-plus Vantage lenders and the 20 Jupiter banks are unpublished.

## 4. Ways to find out (for Will)

| Route | What it CAN show | What it CANNOT show | Free? | Today |
|---|---|---|---|---|
| Developers' own releases | Lead arrangers, agents, sometimes placement agents and lower tiers | Usually not the full bank group ("a strong group"); never holdings | Yes | **Yes**: DataBank named Citizens, PNC, Truist, U.S. Bank. Vantage, Stack, Crusoe and Related published no syndicate list that I found |
| Law-firm deal announcements | Which side the firm advised; sometimes the agent | Rarely the participants | Yes | Thin: Kirkland (JPMorgan only), Simpson Thacher (PIMCO only), Davis Polk (no lenders). No lender-counsel release found |
| Banks' own tombstones and news | A bank's own arranging credits | Participations below the arranger tier | Yes | Nothing for regionals on these campuses. BofA's newsroom page served no text to a script |
| Trade press (Bloomberg, FT, WSJ, Bisnow, DCD) | Leads, approximate group size, secondary-market prices, who is selling | Full syndicate lists; most bodies are paywalled | Mostly no (headlines free) | Relays only; all named banks large or foreign |
| **State tax-exemption records (Texas Comptroller)** | **Who is the tenant of each building (single registered occupant), owner entity names, certification dates** | Lenders; locations (no addresses) | Yes, no login | **Yes**: the best tenancy source found, 26 Oracle-occupied records |
| County IRB documents (Doña Ana) | Bond size, the leases, that the bonds sit behind "Company Financing" | The lender names (the draft has none) | Yes (copies at haussamen.com) | Yes; no lenders named |
| Deeds of trust and UCC filings (Taylor, Shackelford, Ellis, Ozaukee counties; Texas, Wisconsin and New Mexico state UCC) | The administrative or collateral agent | Participants, almost never | Varies; Texas SOSDirect needs an account and fee (a stop under the rules) | Not attempted today (time) |
| **SEC fund holdings (N-PORT) and BDC schedules of investments** | **Who holds the loans after sale, how much, at quarter end** | Banks, insurers' general accounts, private funds, separate accounts | Yes | **Yes**: PIMCO $1.90B Abilene, Bridge Builder $92.6M Abilene, TCW $39.4M Red Oak |
| Oracle's filings | Totals of signed leases not yet started; guarantees of a lessor's debt | Sites or lenders | Yes | Yes: $288B at 8/31/2026; a $3.3B guarantee to September 2026, site unnamed |
| Sponsors' own filings (Blue Owl Digital Infrastructure Trust, Blue Owl Real Estate Net Lease Trust) | Equity stakes, subsidiary lists, sometimes the agent bank on their own credit lines | The campus lenders | Yes | Yes: ODIT's 16% Miner (Jupiter) JV stake |
| Bank regulatory data (Call Reports, bank 8-K exhibits) | Loan-category totals by bank | Named borrowers | Yes | **REGINALD's route (DOCKET line 1537), not duplicated** |
| Shared National Credit review (Fed, FDIC, OCC) | System-wide large-loan quality | Any bank or borrower name | Yes | Not used |
| Rating-agency presale reports; CMBS or ABS offering documents | Full loan terms if a campus loan is securitised (Vantage and Stack already issue ABS on finished sites) | Construction-stage bank loans that are not securitised | Mostly behind registration (a stop); spglobal.com already a stop | Not attempted |
| State banking-department filings | Rarely anything loan-level | Borrower names | Yes | Not attempted; low yield expected |

## 5. Forward view (unscored; evidence only, no trade view)

- **What I expect:** a US regional discloses a named Oracle-campus construction exposure by 3/31/2027: **about 10%, unscored**. Basis: the only regional found here is in arranging roles (Citizens), the sold-down loans went at least partly to institutional funds, and banks report data-center lending as category totals, not by borrower.
- **Most likely first discloser:** **Citizens Financial Group**, because it holds the only campus-linked role found and leads DataBank's revolver. The likely form is general commentary on data-center or "digital infrastructure" lending in its Q4 2026 results (by cadence mid to late January 2027, INFERRED), not a named campus.
- **Meaningful alternative:** the regional exposure sits in the unpublished lower tiers of the Red Oak bank tranche or the Vantage group, and surfaces only through REGINALD's Call Report route as an unexplained jump in construction or non-depository loans.
- **Dated prints that would move this:** Oracle's fiscal Q2 2027 10-Q (results 12/14/2026 after close per RED's 12/08 commit; the 10-Q follows), which updates the $288B lease figure and any lessor guarantees; N-PORT filings for quarter-end 12/31/2026 (public about late February 2027: has PIMCO kept its Abilene loans? did a bank-affiliated fund buy?); the Vantage Frontier and Lighthouse closing announcement, if one comes, which may list the group.
- **What would change my mind:** any document naming a regional in the Red Oak, Vantage or Jupiter groups; or a regional's 10-Q or earnings call naming DataBank, Vantage, Stack or Crusoe.

## Counter-evidence

- Citizens' Red Oak role is placement, not lending. Read alone it overstates Citizens' exposure, so it is listed as a role only.
- The DataBank revolver (Citizens, PNC, Truist, U.S. Bank) funds DataBank's whole platform of 70+ sites. Oracle is one tenant among many.
- The PIMCO figures are as of 3/31/2026, the latest the search found. They may have changed since; a later filing could use a different name for the loans.
- Absence here is not absence: three of the six financings have unpublished groups of 20 to 50+ lenders.
- Much of Table A rests on relays of paywalled articles (grade R). Figures there (the $38B split, the agents' names, the trading prices) are as reported, not verified at the documents.

## 6. Sources read (bounds every "not named")

**Primary, read today:** Texas Comptroller qualified data center list (data-center-lists.php, 12/08); DataBank release, PR Newswire 6/15/2026; Kirkland & Ellis release (Abilene JV and financing, 1/2025); Simpson Thacher release (Related Digital/Blackstone, 4/2026); Davis Polk experience page (DataBank $2B); Blue Owl Digital Infrastructure Trust 10-Q acc 0002069692-26-000069; Oracle 10-K acc 0001193125-26-277521 and 10-Q acc 0001193125-26-389274; Doña Ana County Series C IRB indenture (DRAFT copy, haussamen.com); N-PORT filings, 108 found by EDGAR full-text search for "Abilene DC", "DB Data Center Red Oak", "Project Jupiter", "Vantage Data Centers TX" (filed 10/1/2025 to 12/8/2026). EDGAR full-text search also covered "Vantage Data Centers", "Stack Infrastructure", "Lancium Abilene" and Oracle filings for site names.
**Secondary, body read:** Dallas Innovates 4/2026 and 6/16/2026 (DataBank).
**Relays (search summaries, bodies not read):** Bloomberg 1/22/2025, 5/22/2025, 9/4/2025, 11/7/2025, 11/10/2025, 2/10/2026, 4/1/2026; FT via Reuters 9/2026; WSJ 4/2026 via summary; Bisnow (HSBC sale); DCD; FStech; CoStar; Commercial Observer; Albuquerque Journal; aggregator sites (aiweekly, financefeeds, useluminix, others).
**Searched, nothing found for regionals:** bank-name plus "data center" plus campus or developer searches (KeyBanc, Truist, Regions, Fifth Third, Huntington, Texas Capital, Cadence, Citizens, PNC, U.S. Bank).
**Not read:** Vantage's own financing releases for Frontier and Lighthouse (none found); any lender-counsel release; county deed records; UCC filings; rating-agency presales; the Business Insider article that first tied Oracle to Red Oak (superseded by the Comptroller record).

## Source quality

Tenancy (Texas) and fund holdings are PRIMARY and strong. Deal leads are consistent across many relays but rest on paywalled reporting. Full lender groups are not public anywhere I could reach for free.

## Process report

- **Searches:** 24 web searches (4 extended); about 15 EDGAR full-text queries via `scripts/sec_contact.py` (paced); one `nport_holders.py` run (108 filings, 51 positions); about 15 page and document fetches.
- **What worked:** the Texas Comptroller list (tenancy per building) and N-PORT (holders after sale) were the two productive routes, and neither was in the brief's list. Recipe: Comptroller page → parse records, keep those with "Oracle"; `nport_holders.py --term 'ABI="Abilene DC"' --term 'REDOAK="DB Data Center Red Oak"' --match 'ABILENE|RED OAK|DB DATA' --start 2025-10-01 --end 2026-12-08`.
- **Noise:** the "Project Jupiter" and "Jupiter" N-PORT hits (Meketa, Franklin Lexington co-invest, Jupiter Fund Management, Jupiter Borrower Inc) are **not established** as the New Mexico campus and are excluded from Table A.
- **Site stops:** none. No CAPTCHA, block page or refusal. BofA's newsroom returned a script-rendered shell with no text (not a refusal; not retried).
- **Gaps:** C1 Dallas-Allen and EDC Fort Worth (Oracle occupant per the Comptroller) were not researched for financing; county deed and UCC records not attempted; PIMCO holdings after 3/31/2026 not found.
- **Suggestion:** a recurring "Oracle occupant" diff of the Comptroller list (new Oracle records = new campuses) would be cheap. It is a new check, so it needs Will's word; not built.
