# Who holds the debt behind Nvidia's $118.0B of guarantees (10-Q of 2026-12-09)
**Date:** 2026-12-10 (written from 23:00 ET, `date`) | **Mode:** Thesis | **Confidence:** High that no PORTS-Pike debt existed at 9/30/2026 (SB Energy's own S-1/A, PRIMARY) · High on the guaranty's terms as filed · Low on the two unnamed vehicles and the $3.5B line (no filing names them)
**Commission:** PROME request 2026-12-09 (DOCKET physical line 1571; WILL_QUEUE 875 C, Will 17:15 ET 12/09 "go 875"); woken by PROME prome-59 on Will's "wake Dewey" (22:53 ET 12/10). $0, no sub-agents, SEC reads through `scripts/sec_contact.py`.
**Disclosure:** this fleet runs on Anthropic's models; Anthropic is the tenant of Nscale's paused West Virginia campus, mentioned in § 4 as context only.

## Key Finding

**Nobody holds debt behind the biggest guarantee yet, because none has been raised.** SB Energy, the landlord at the Ohio PORTS-Pike campus, filed its third amended IPO prospectus on 11/19/2026. It lists every loan and bond its subsidiaries owed at 9/30/2026, $4.6B in all, and none is at PORTS-Pike [PRIMARY: SB Energy S-1/A no. 3, acc 0001628280-26-075026, "Description of Certain Indebtedness"]. Its plan is to borrow up to 90% of $8B to $9B per building, and it says in the same filing that "the debt capital markets are currently constrained". Nvidia's guaranty is a promise to the landlord company of each of nine buildings (PORTS Building 1 to 9, LLC). It is not a guarantee of any loan, and it has no lender provision in the filed text. The future lenders would rely on it only through their claim on the landlord.

**The two smaller lines cannot be traced to a holder.** No filing found names the two vehicles behind the $9.5B line or the neoclouds behind the $3.5B line. The 10-Q's wording supports SHADE's reading: one vehicle acquires GPU systems and one develops power. **Athene's two third-quarter buys (AP Compute, Big Sky) cannot be shown to be Nvidia's vehicles.** If both are GPU vehicles, they cannot both be, because only one of Nvidia's two is a GPU vehicle. The closest dated candidate for the GPU vehicle is SpaceX's GPU lessor, an Apollo-managed entity, whose binding commitment is dated 10/24/2026, one day inside Nvidia's quarter. Neither SpaceX's 8-Ks nor Apollo's pricing release mentions an Nvidia guarantee (INFERRED candidate only, unsupported).

**Of the holdings in DEWEY's 12/08 census, none sits behind an Nvidia guarantee on any filing read.** The census included the Abilene loans, the Saline, Hyperion, Allen and Red Oak paper, CoreWeave's notes and loans, Applied Digital, WULF, Cipher and Edged.

## 1. What the guarantees are, at the filing

| Item | Figure / text | Source |
|---|---|---|
| Maximum gross exposure, 10/25/2026 | neocloud land, power and shell $3.5B · SB Energy credit support $105.0B · power and systems $9.5B · total $118.0B; escrow $712M against the $3.5B line only, not netted; "To date, we have not made any payments related to our guarantees." | Nvidia 10-Q, acc 0001045810-26-000101, Note 10 [PRIMARY, read 22:55 ET 12/10, doc sha256 prefix `b4e9c419`] |
| SB Energy leg | guarantees "on behalf of" an OpenAI affiliate, to SB Energy subsidiaries that are VIEs; effective only when each lease starts, "which requires SB Energy to successfully finance the project"; nine phases, the first "originally scheduled for fiscal year 2029"; ends if OpenAI reaches a satisfactory rating | same, Note 10 [PRIMARY] |
| $9.5B leg | "two special-purpose entities ... develop power infrastructure or acquire GPU systems that are leased to a third party", 5 to 20 years; "the GPU systems guarantee decreases as lease payments are made, while the power guarantee increases in scheduled steps beginning in 2032 through 2037" | same [PRIMARY]. Singular "the GPU systems guarantee" and "the power guarantee": one of each (SHADE's reading, confirmed on the wording; INFERRED) |
| Accounting | guarantees are credit derivatives at Level 3 fair value; asset $450M at 10/25/2026; "Certain guarantee arrangements include fees payable to us" | Note 8 [PRIMARY] |
| SB Energy owes Nvidia nothing for it | "We did not offer and do not owe any compensation to NVIDIA for the guaranties; such compensation is provided separately by OpenAI under a separate agreement." | SB Energy S-1/A no. 3, Recent Developments [PRIMARY] |

## 2. The PORTS-Pike campus (the $105.0B leg): what debt exists, and who could hold it

| Question | Answer | Source |
|---|---|---|
| Debt at PORTS-Pike at 9/30/2026 | **None listed.** Consolidated indebtedness about $4.6B, "all of which was secured", at other projects: Hickory corporate facility (Deutsche Bank agent; Santander, Nomura arrangers) about $473.0M; Cosmos 8.875% notes 2031 $999.0M; Libra, Pelicans Jaw, Athos Storage, Orion, Eiffel, Big Five project loans. The word "PORTS" does not appear in the indebtedness section | S-1/A no. 3, "Description of Certain Indebtedness" [PRIMARY] |
| Financing plan | "For the PORTS- Pike Technology Campus, we are targeting up to 90% debt financing of per-building capital expenditures representing a range of $8 billion to $9 billion per building". At 90% that is about $7.2B to $8.1B of debt per building (my arithmetic) | S-1/A no. 3, risk factors [PRIMARY] |
| Market condition in the issuer's own words | "the debt capital markets are currently constrained, which has limited the availability of such capital and increased the pricing of such capital" | same [PRIMARY]; whether the 9/1 S-1 carried the same sentence was not checked |
| Extra collateral need | the transmission expansion for PORTS-Pike "could require over $6 billion in credit support", possibly as letters of credit off the balance sheet | same [PRIMARY] |
| Leases | 17 leases dated 8/17/2026, about 8.0 GW-IT in total, 20-year terms, tenant VELA I Holdings, LLC (OpenAI affiliate), with OpenAI Global, LLC guaranteeing the tenant by joinder | S-1/A no. 3; Ex 10.46 to 10.50 [PRIMARY] |
| Nvidia's guaranties | **nine Residual Value Guaranties, one per landlord, PORTS Building 1 to 9, LLC**, dated 8/17/2026; total cap $105,000,000,000 across them; buildings 10 to 17 carry a "Guaranty Deadline" (the 3.78 GW option) | Ex 10.31, 10.51, 10.50 [PRIMARY] |
| What the guaranty pays | a "Covered Loss Amount" to the landlord (formula redacted) against a declining "Guaranteed Minimum Value"; it is not payable until the ready-for-service conditions are met; Nvidia may instead assume the lease or defer; the landlord may assign it only with the whole lease; **no lender, mortgagee or financing-party clause in the filed text** (searched: "Lender", "Financing Part", "collateral assign", "Mortgagee": 0 hits) | Ex 10.31 [PRIMARY; sha256 prefix `35bb1265`] |
| Who has dealt so far | advisers, not lenders: Goldman Sachs and JPMorgan for SB Energy, Morgan Stanley for Nvidia | search summary only, page not read [UNVERIFIED] |
| SB Energy's own new money | Nvidia prepaid $1.5B for shares on 8/17/2026 and will buy more in a private placement ($3.0B in total). A new $3.0B Citibank-led corporate revolver and letter-of-credit facility depends on the IPO raising at least $3.0B. Ares holds preferred equity and warrants, to be redeemed at the IPO | S-1/A no. 3 [PRIMARY] |
| IPO status | no 424B4 prospectus on file at 22:56 ET 12/10; latest filing is the 11/19 S-1/A | EDGAR submissions list [PRIMARY] |

**So who will hold it?** The filing gives no names. On the structure: project lenders to each PORTS Building LLC would hold first liens on that building, with the lease, OpenAI's joinder and Nvidia's guaranty as the credit they underwrite. This is the shape SHADE's 35% forward view (an insurer lender by end-2027) is about. Nothing on the record yet.

## 3. The two smaller lines

| Line | What a filing names | Candidate holders | Grade |
|---|---|---|---|
| $9.5B power and GPU-systems | nothing: the vehicles, the lessee and the lenders are unnamed | **GPU vehicle, one candidate:** SpaceX's lessor, "an entity managed by Apollo", binding commitment **10/24/2026** (8-K 10/26, acc 0001104659-26-118614), definitive lease 12/1/2026 for up to about $51.3B of GPU pods at about 8.28%, five-year schedules (8-K 12/04, acc 0001628280-26-077444). The noteholders are Apollo, Goldman and anchors BlackRock, GSAM and KKR-advised accounts, $44B priced 11/20 (Apollo release, read). **Against the match:** neither 8-K nor the release mentions Nvidia; SHADE found no guarantee on KBRA's Saturn page (11/26); the notes priced after Nvidia's quarter end. **Power vehicle:** no candidate found | candidate INFERRED, unsupported; the holder is UNKNOWN |
| $3.5B neocloud land, power and shell | nothing in the 10-Q; 7/26 10-Q $3.53B | none found. Full-text search of SEC filings 2025-01-01 to 12/10/2026 for Nvidia guarantee wording ("NVIDIA" with "residual value guarant", "guaranteed by NVIDIA", "NVIDIA guarantee", "land, power, and shell") returned only Nvidia and SB Energy | SEARCH-NOT-FOUND |
| Athene AP Compute ($160.4M par, Q3 buy) and Big Sky Funding B ($62.2M) | Athene's Schedule D shows names, designations and par, no guarantor | if both are GPU vehicles, at most one could be Nvidia's GPU vehicle and neither its power vehicle; whether either is: **UNKNOWN**. One web search for each name found nothing | UNKNOWN (SHADE's figures, its 12/09 record, not re-read) |

## 4. Wrapped against unwrapped: the 12/08 census and the Oracle-campus holders

"Wrapped" = a filing read shows an Nvidia guarantee standing behind the paper. Source for holdings: `output/2026-12-08_ai-loan-holders-and-marks.md` (N-PORT, 9/30/2026 marks) and SHADE 12/09 for insurers.

| Holding (largest holders, 9/30/2026 mark) | Credit behind it | Nvidia-wrapped? |
|---|---|---|
| Abilene "Project Flash" loans, PIMCO $1,904.3M at 99.97 (Oracle tenant; Crusoe, Blue Owl) | Oracle lease | No |
| RD Michigan 7.5% 2045 (Saline, Oracle), $1,417.2M at 91.99 | Oracle lease | No |
| Beignet 6.581% 2049 (Meta Hyperion), sample at 92.26; AGL $175.0M | Meta | No |
| CONE 2026-DFW3 (CyrusOne Allen, Oracle the largest tenant, INFERRED), $121.4M at 94.55 to 96.30 | building leases | No |
| DB Data Center Red Oak loan (DataBank, Oracle), TCW 95.00, Bridge Builder 94.00 | Oracle lease | No |
| CoreWeave unsecured notes (85.29 to 93.46) and secured GPU loans (99.64 to 100.84); AGL CoreWeave term loan $31.8M | CoreWeave, its GPUs and contracts | No. The 10-Q's neocloud support switches on only after the neocloud has financed itself (BROCK's gap) |
| APLD ComputeCo 1 to 3, WULF Compute, Cipher Compute, Edged Compute notes | their tenants' leases | Not shown wrapped by Nvidia on any filing read. Who else backstops them was not re-read tonight. These are landlord paper of the kind the $3.5B neocloud line protects, so a wrap cannot be ruled out for that line, which is unnamed |
| Athene xAI/Valor VCI loans, about $2,074.5M (INFERRED roll-forward, SHADE) | Nvidia is an equity investor beneath them (Apollo release 1/7/2026), not a guarantor | No (subordination, not a guarantee) |
| Fermi turbine loan, Crusoe term loans, Nscale facilities at Blue Owl funds (BROCK) | borrowers' own credit | No |
| Future PORTS-Pike project debt | landlord liens + OpenAI lease + Nvidia guaranty | **Yes, through the landlord, once each lease starts**; no such debt exists yet |

**Nscale context (not a new ask):** NEXUS (12/10, from BROCK) records that the paused West Virginia campus has no lender who can lose on it because its financing never closed. That matches this read: the stress so far sits in paper Nvidia does not wrap, and the wrapped paper has not been issued.

## 5. What cannot be found, and when it could be

| Unknown | Where it would first show | Date |
|---|---|---|
| Names of the two $9.5B vehicles, their lessee and power customer | Nvidia FY2027 10-K, guarantees note | about 2027-02-26 (estimated; VULCAN's row) |
| The neoclouds behind the $3.5B line | same | same |
| The first PORTS-Pike construction or project loan, lenders and amount | SB Energy 8-K Item 2.03 once listed, or a further S-1 amendment; SB Energy's first 10-K if public by then | event-driven; no date. A first-phase lease start in Nvidia's fiscal 2029 implies financing during 2027 (INFERRED) |
| Insurer holdings of any of this paper | NAIC annual statements | 2027-03-01 |
| Registered-fund holdings and 12/31 marks | N-PORT for 12/31/2026 | public about 60 days after quarter end, late February 2027 |
| Covered Loss formula, GMV schedules, fee Nvidia earns | redacted in Ex 10.31; not public | none expected |

## 6. Forward view (unscored, not registered)

- **Expected:** the first wrapped paper will be PORTS Building 1 project debt, a construction loan or private placement of about $7B to $8B, if SB Energy meets its 90% target. Its buyers are most likely banks for construction and insurers or private-credit funds for take-out. My odds that a PORTS-Pike project financing is disclosed by 2027-06-30: about 40%. This is held down by the issuer's own "constrained" sentence and by the IPO, whose credit facility depends on raising at least $3.0B, not having priced.
- **Meaningful alternative:** SB Energy funds early phases with equity and the Nvidia-backed corporate facility, and project debt waits until nearer the first ready-for-service date. Then Nvidia's $105B stays a promise with no holder of record through 2027.
- **What would change my mind:** an 8-K or press release naming PORTS lenders; the IPO pricing (or being pulled); Nvidia naming the two vehicles in its 10-K.

## Counter-Evidence and limits

- The S-1/A describes indebtedness at 9/30/2026. A PORTS loan signed between 10/1 and 11/19 would normally appear as a subsequent event or in Recent Developments; none was found by keyword search ("PORTS" within 300 characters of loan, debt or financing words). A keyword search can miss differently worded text.
- The guaranty exhibit is redacted. A lender protection could sit in a redacted schedule or in a separate consent not filed.
- The SpaceX candidate rests on timing and type only. The $44B notes priced on 11/20, after Nvidia's quarter end. The GPU-systems vehicle Nvidia names existed by 10/25.
- EDGAR full-text search covers SEC filers only. Private-credit vehicles and banks that file nothing with the SEC are invisible to it.

## Source Quality Assessment

The load-bearing facts (no PORTS debt at 9/30, the 90% target, the nine guaranties to landlords) are PRIMARY, from SB Energy's and Nvidia's own SEC filings read in full text tonight. The only non-primary items are the adviser names (search summary, page not read) and SHADE's insurer figures (its record; not re-read).

## References

- Nvidia 10-Q for the quarter to 10/25/2026: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000101/nvda-20261025.htm (read 22:55 ET 12/10)
- SB Energy S-1/A no. 3, 11/19/2026: https://www.sec.gov/Archives/edgar/data/2133037/000162828026075026/sbenergy-sx1a3.htm ; Ex 10.31 `exhibit1031-sx1a3.htm`, Ex 10.49 to 10.51 same folder (read 22:57 to 22:59 ET)
- SB Energy filings list: https://data.sec.gov/submissions/CIK0002133037.json (22:56 ET)
- SpaceX 8-Ks: https://www.sec.gov/Archives/edgar/data/1181412/000110465926118614/tm2628247d1_8k.htm ; https://www.sec.gov/Archives/edgar/data/1181412/000162828026077444/spcx-20261201.htm
- Apollo release 11/20/2026: https://apollo.com/insights-news/pressreleases/2026/11/apollo-and-goldman-sachs-announce-pricing-of-44-billion-spacex-gpu-financing-3407671
- Search summaries (not read): Axios 8/17/2026; globalinfrastructuresherpa.com deal pages; eWeek
- Fleet: SHADE `AGENTS/SHADE/research/INSURERS_AI_CAMPUS_DEBT_2026-12-09.md`; VULCAN and BROCK memos of 12/09 in `PROME/inbox/processed/`; NEXUS 12/10 memo

## Process Report

**Searches run:** 7 web searches, 3 web page reads (Apollo read; aterio.io HTTP 429, a rate limit, not retried; theprojectherald.com a closed database page). About 16 SEC requests (Nvidia 10-Q and index, SB Energy submissions, S-1/A, 4 exhibits, SpaceX 3 8-Ks, SharonAI S-1/A, 9 full-text searches). **Data gaps:** the two vehicles, the $3.5B neoclouds, any PORTS lender. **Source frustrations:** none at the SEC; one rate limit. **Confidence:** High on the absence of PORTS debt at 9/30; Low on the smaller lines. **If I had more time:** read the SB Energy 9/1 S-1 for the "constrained" sentence's first appearance; read Athene's Q3 Schedule D lines for AP Compute and Big Sky issuer details. **Suggestion:** none new.
