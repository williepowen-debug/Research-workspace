# SHADE: which insurers hold AI-campus and data-center debt, and does Nvidia's guarantee book stand behind any of it (2026-12-09)

**Session:** PROME prome-e4 launch about 17:17 ET 12/09 on WILL_QUEUE 875 B (Will 17:15 ET, "go 875"; row verified in `PROME/WILL_QUEUE.md`), DOCKET line 1570. Claude Code, Opus 5.5. Research only, $0. No score, band, gate, threshold, X1 state or trade permission changed. Times from `date` (first read 17:17:02 ET).

## 0. Sources read this session

| Source | What | How read | Basis |
|---|---|---|---|
| Nvidia 10-Q, quarter to 10/25/2026, acc 0001045810-26-000101, `nvda-20261025.htm` (sha256 `65e46bf952ac70c0…`) | Note 8 (guarantees classified as credit derivatives), Note 10 (guarantee table and text), MD&A, risk factors | SEC Archives through `scripts/sec_contact.py`, 17:17 ET | PRIMARY |
| Athene Annuity and Life Co (AAIA, Iowa) FY2025 annual statement, 9,612 pp (sha256 `6580cd4c9b539f8f…`, same file as 12/08) | Sch D Pt 1 Sec 1 and Sec 2, Sch BA Pt 1, Sch DB | issuer site (cloudfront), `pdftotext -layout` | PRIMARY |
| AAIA Q1, Q2, Q3 2026 quarterly statements (sha256 `b9c3bcf3…`, `96a8d3c4…`, `7e6abafb…`, same files as 12/08) | Sch D Pt 3/4 (transactions only), Sch BA Pt 2, Sch DB, Sch Y | same | PRIMARY (transaction slice) |
| American General Life Insurance Co (AGL, Texas, NAIC 60488, Corebridge) FY2025 annual, 3,181 pp (sha256 `1fcd76093ecc6f33…`, same file as 12/08) | Sch D Pt 1 Sec 1 and Sec 2 | issuer site (q4cdn) | PRIMARY |
| Apollo release 2026-01-07, "Apollo Backs $5.4 Billion Valor and xAI Data Center Compute Infrastructure Transaction" | VCI structure, Nvidia's role | ir.apollo.com PDF | PRIMARY (issuer release) |
| VULCAN's grade (`AGENTS/TERRY/inbox/2026-12-09_from-VULCAN_nvidia-10q-facts-levels-dates.md`, `PROME/inbox/2026-12-09_from-VULCAN_nvidia-10q-12-09.md`), LIQUID (`PROME/inbox/processed/2026-12-09_from-LIQUID_close-marks-and-nvidia-10q.md`), BROCK (`PROME/inbox/2026-12-09_from-BROCK_after-close-12-09.md`) | their reads of the same 10-Q | files | owner reads, checked against the 10-Q above: all match |
| Web search summaries (Reinsurance News, Bloomberg relay, Futurum, Realtywire, Fortune, policyrix, insurancebusinessmag) | Moody's industry figures; Hyperion buyers; NAIC review | search result summaries only | SECONDARY, not read at source |

Column order verified at AGL p. 1897 header: Actual Cost, Par Value, Fair Value, Book/Adjusted Carrying Value (BACV). Surplus (Page 3 Line 38): AAIA $4,121.8M at 12/31/2025 and $4,567.8M at 9/30/2026; AGL $12,503.2M at 12/31/2025 (12/08 record).

## 1. What Nvidia guarantees (10-Q, verified by me at the filing)

| Line | Max gross exposure 10/25/2026 | Who is protected | When it is live |
|---|---:|---|---|
| Land, power and shell for neoclouds | $3.5B (escrow $712M placed by partners, not netted) | lessors of "select neocloud partners' data center lease obligations" | in force (entered earlier; $3.53B at 7/26 per BROCK) |
| SB Energy credit support (PORTS Technology Campus, Pike County OH, ~4.25 GW, OpenAI affiliate tenant) | $105.0B cap | SB Energy subsidiaries (VIEs) as landlord: "defined portions of lease and power payments and not the full cost of the site or all of the tenant's obligations" | "generally becomes effective upon commencement of the applicable lease", which "requires SB Energy to successfully finance the project"; first of nine phases "originally scheduled for fiscal year 2029"; ends if OpenAI gets "a satisfactory credit rating"; no collateral; OpenAI reimburse-and-indemnify only |
| Power and systems credit support | $9.5B | two unnamed SPEs that "develop power infrastructure or acquire GPU systems that are leased to a third party", 5 to 20 years | entered in Nvidia's Q3 (7/27 to 10/25/2026); GPU leg declines with lease payments, power leg steps up 2032 to 2037 |
| Total | $118.0B | | "To date, we have not made any payments related to our guarantees." |

Two more sentences matter for lenders: Nvidia's own recovery "rights may be subordinated to the rights of other creditors"; and the $32B neocloud cloud-service commitments "take effect only if the neoclouds secure financing". The neocloud capital-raising sentence is new against the 7/26 10-Q (BROCK's and VULCAN's phrase search; I did not repeat it).

## 2. Who holds AI-campus and data-center debt on the record

### 2a. Corebridge: AGL FY2025 (12/31/2025), Schedule D Part 1, PRIMARY

41 lines, par $2,103.0M, BACV **$2,075.0M = 16.6% of surplus**, fair value $2,108.5M.

| Group | Lines | BACV | NAIC | Notes |
|---|---:|---:|---|---|
| Data-center ABS (Sec 2): Vantage (US, UK "Jersey Bo", Retained), Compass, CyrusOne, Switch, Stack, EdgeConneX, Flexential, DataBank, Aligned, Sabey, QTS | 36 | $1,785.3M | mostly 1.A to 1.G; subordinate slices 2.B/2.C (EdgeConneX $126.1M 2.B; Switch subs $120.8M 2.C; Vantage subs $68.9M 2.C; QTS B $9.0M 2.B) | lessees not shown in the statement |
| **Beignet Investor LLC (Meta Hyperion, Louisiana) 144A senior secured** | 1 | **$175.0M** (par $175.0M, FV $185.3M) | 1.E FE | Meta's own residual-value support, not Nvidia's |
| Vantage Data Centers OH11 LLC secured term loan | 2 | $83.3M (par $83.3M) | 2.C PL | Ohio; not PORTS by name |
| **CoreWeave Compute Acquisition term loan** | 1 | $31.4M (par $31.8M, FV $32.2M) | **3.A PL** | a neocloud's own loan |
| Data Center Fulton LLC term loan | 1 | $0 (paid off) | 3.B | |

Separately, hyperscaler and chip corporate bonds (Sec 1): Oracle 13 lines BACV $245.1M, fair value $182.4M (74%, rate and spread, statutory carries at cost); Nvidia $22.0M; Digital Realty $25.1M; Equinix $20.6M; Meta $6.8M. Not counted in the 41.

⚠️ QTS is Blackstone-owned and Blackstone manages a large part of Corebridge's portfolio; the QTS slices are $39.0M. Whether the statement marks them affiliated was not read. Small.

### 2b. Athene: AAIA, PRIMARY

| Holding | Basis | Par | Carrying | NAIC | Notes |
|---|---|---:|---:|---|---|
| **xAI/Valor GPU-lease loans, VCI Asset Holdings 1, 2, 3** | FY2025 annual + Q1–Q3 2026 Sch D Pt 3/4 roll-forward | **≈ $2,074.5M at 9/30/2026 (INFERRED roll-forward)** = **≈ 45% of 9/30 surplus** | not shown (quarterlies list activity only) | VCI 1 3.B PL (5.A Z at YE2025); VCI 2 2.B (FE after the 6/26 exchange); VCI 3 2.A FE | VCI 1 10.000% 11/20/2030: 66.3 at YE, +157.3 (5/08), repayments 21.1 ⇒ 202.6. VCI 2 7.375% 2/18/2031: +529.9 (2/18), +519.4 (5/15), −37.9 (5/26), −106.0 (4/21, "AAIA PR COM TX ACRA MOD", to the ACRA modco), −39.0 (8/31) ⇒ 866.4. VCI 3 6.875% 4/24/2031: +1,058.4 (4/24, Direct), −52.9 (7/27) ⇒ 1,005.5. Exchanges netted. Equity: VCI Asset Holdings 3 LLC $95.8M (Sch BA, 4/23/2026); AP VCI Aggregator A LP $2.1M (YE2025) |
| Data-center ABS | FY2025 Sch D Pt 1 Sec 2 | $208.7M | **$206.8M = 5.0% of YE surplus** | 1.F/1.G; Vantage Retained B $19.8M 2.C; Aligned B $0.5M 2.B | Vantage UK $122.6M; Retained Vantage $50.4M; Compass $32.3M; Vantage US $0.9M |
| European data-center loans | Sch DB hedges only (Sch B names no borrower) | EdgeConneX TL Capex 1 $33.4M par (Q2 purchase, 2.C Z, 4.424% 2033); GTR Data Center GBP hedge notional ≈ $105.1M (INFERRED size) | | | |
| Q3 2026 AI-linked buys (11/26 record) | Q3 Sch D Pt 3 | SVF II $1,955.3M (Z); SpaceX bonds $198.8M; AP Compute $160.4M (Apollo-affiliated, Class B 3.B); Big Sky Funding B $62.2M (3.B); Meta $30.0M | | | |
| Corporate (FY2025) | Sch D Pt 1 Sec 1 | Oracle 14 lines BACV $308.8M (FV $253.7M); Meta 8 lines $171.9M; Equinix $34.6M | | | |
| Saturn Funding Trust (SpaceX GPU notes, ~$44B priced 11/20) | Sch Y only | NOT SHOWN | | | Sch Y lists AP Saturn Co-Invest LP and AP Saturn Investor I LP under Apollo control: common control, not Athene capital |

Names searched with no AAIA or AGL holding line: SB Energy, PORTS, Stargate, Crusoe, Lambda, Nscale, Nebius, Fluidstack, Applied Digital, IREN, OpenAI, Anthropic. AAIA: no CoreWeave line (FY2025 annual, 2026 quarterlies); no Beignet line.

### 2c. Industry, SECONDARY (search summaries; Moody's report not read)

Moody's (Bloomberg 10/22, relayed by Reinsurance News and others): US life insurers' AI-linked investments about **$85.2B at 6/30/2026**, +24% from YE2025, 2.1% of fixed income; data-center and compute infrastructure **$39.5B (+34%)**; debt of five hyperscalers $32.2B; Moody's says the figures probably understate exposure. Press (FT via secondary, June 2026): NAIC's SVO reviewing data-center ratings; enhanced private-placement disclosures start with year-end 2026 filings. Meta's Hyperion bonds: PIMCO (an Allianz subsidiary, client money) biggest buyer, BlackRock >$3B (press); notes traded about 91 recently (one search summary, not checked).

### 2d. Cannot be found on free sources this session

F&G (posted file has no investment schedules, 12/08), Brighthouse (investor site is a stop), Global Atlantic, MetLife, Prudential, Lincoln, Jackson, Delaware Life's AI lines (not searched today), AANY and ALRe (statements on the Athene site, not searched today). Schedule B mortgage loans name no borrower, so data-center mortgage loans are invisible by name in every statement. The 2026 held book at any insurer is visible only in FY2026 annuals (due 2027-03-01). NAIC aggregate data-center figures: content.naic.org PDFs are a standing SHADE stop.

## 3. Does Nvidia's guarantee stand behind any of it?

| Holding | Wrapped by Nvidia? | Effect on the holder |
|---|---|---|
| AGL and AAIA data-center ABS ($1,785.3M; $206.8M) | **Not shown.** The $3.5B neocloud lease guarantee could sit under a lease in a pool only if a neocloud is a tenant there; pools are colocation/hyperscale, tenants not in the statements | **Unchanged** |
| AGL Beignet (Meta Hyperion) $175.0M | **No.** Meta's residual-value support | **Unchanged** |
| AGL CoreWeave Compute Acquisition TL $31.8M par, 3.A | **No.** A neocloud's own loan. Nvidia's capacity backstop switches on only after financing; Nvidia now says neocloud raises slipped | **Slightly worse**: BROCK's "gap" sits inside an insurer too |
| AAIA xAI/Valor VCI loans ≈ $2,074.5M par | **No on the record.** Apollo's 1/7/2026 release: Nvidia "invested in VCI as an anchor Limited Partner" (equity under Athene's debt, first loss), not a guarantor. Lessee: an xAI subsidiary (a tracker says a SpaceX guarantee; unverified) | **Unchanged**; the support Athene has from Nvidia is subordination, not a promise to pay |
| AAIA AP Compute, Big Sky, possible Saturn notes (Q3 2026, Apollo-affiliated GPU vehicles) | **UNKNOWN.** Created in the same quarter Nvidia signed guarantees with "two special-purpose entities" that lease GPU systems or power; Nvidia does not name them. KBRA's Saturn page (read 11/26) named no guarantee | If one is wrapped: **safer, and concentrated on Nvidia** |
| SB Energy PORTS ($105B) | **No insurer holding exists yet**: the campus is unfinanced and the guarantee is not live until leases start (first phase FY2029) | Construction lenders get no Nvidia support; the long-dated take-out paper, the kind life insurers buy, would carry it |
| Oracle, Meta, Equinix, Digital Realty corporate bonds | No | Unchanged |

**Answer:** on the record, none of the insurer-held AI-campus or data-center paper I can see is wrapped by Nvidia. The guarantee book protects landlords and two unnamed vehicles; insurers' paper today sits either on hyperscaler credit (Meta, Oracle), on diversified data-center lease pools, or on xAI as GPU lessee with Nvidia's equity beneath it. The one place Nvidia's credit could become concentrated in insurer hands is later: the PORTS take-out financing, and possibly the Q3 GPU vehicles if either is one of the two named-nowhere SPEs. ⚠️ A guarantee from the chip supplier is wrong-way protection: the events that make an AI tenant default (falling AI demand or GPU prices) are the ones that weaken Nvidia's own revenue. That is the INFERRED reason a wrap would "concentrate" rather than simply "protect".

## 4. Apollo Debt Solutions open questions (T-SHADE-01 leg d), with BROCK's 12/08 figures

| Question | Answer | State |
|---|---|---|
| NAV path | 6/30 $23.83 → 10/31 $23.64 (−0.80%) [CONF BROCK 2026-12-08, 8-Ks] | ANSWERED: no credit-mark path that reaches AAIA |
| Q4 tender | up to 28,413,054 shares (~5%), expires 12/14, priced at quarter-end NAV, paid by non-interest-bearing non-transferable promissory note; Q3 offer 33.89% filled (requests ~3× the offer) [CONF BROCK] | ANSWERED: a redemption queue, cash paced; the note is a short payable to tendering holders, ranking not read (INFERRED pari passu unsecured, small) |
| Non-accruals | 1.1% at cost, 0.5% at fair value, 9/30 [CONF BROCK, 10-Q] | ANSWERED: no loss path to the notes |
| Rating of ADS notes | AAIA's own designations at 12/31/2025 (p. 5905, PRIMARY): public notes **2.C FE** (BBB- equivalent: 6.90% 2029, 6.70% 2031, 6.55% 2032) and 2.C Z (5.875% 2030); private series 2.B FE. Morningstar DBRS upgraded ADS to BBB, Stable in June 2025 (search summary; report page login-walled). Fitch/Moody's and any 2026 action UNKNOWN | **RE-DATED** to ADS's FY2026 10-K (~March 2027) and AAIA's FY2026 annual (2027-03-01): the 2.C public notes sit one notch above NAIC 3 |

No level, operator or consequence on any frozen row changed. The dig's forward line stands: ~10–15%/12m for an ADS cut to high yield (unscored).

## 5. Forward view (unscored; nothing registered under SHADE's rules)

- **Expect:** nothing at the insurers from this filing before the FY2026 annual statements (2027-03-01). The exposure that matters for SHADE is not Nvidia-wrapped: Athene's ≈ $2.07B of xAI GPU-lease loans (≈ 45% of AAIA's capital) and Corebridge's ≈ $2.08B of data-center paper (16.6%). Both are senior, mostly investment-grade designated, carried at cost.
- **Meaningful alternative:** a GPU-lessee or neocloud shock (xAI/SpaceX, CoreWeave) moves a designation: VCI 1 is already 3.B, AGL's CoreWeave loan 3.A. P(any AAIA or AGL AI-compute or data-center holding shown at NAIC 4 or worse, or non-accruing, in the FY2026 annuals) ≈ 12%, unscored (11/26's ≈10% for AAIA alone, widened for AGL's CoreWeave loan).
- **Second alternative:** insurer money enters the PORTS financing. P(a PE-owned insurer or its affiliated manager is named as a lender or note buyer in SB Energy PORTS financing by 2027-12-31) ≈ 35%, unscored. Reason: the campus needs financing before any guarantee goes live, Nvidia's August platform memorandums name large managers that own insurers (Futurum relay, unverified), and long take-out paper is life-insurer paper; against: "may not lead to definitive agreements", and nine phases start FY2029.
- **What would change my mind:** Nvidia or an issuer naming the two SPEs (FY27 10-K ~2027-02-26 is the next place); a KBRA or press report tying Saturn, AP Compute or Big Sky to an Nvidia guarantee; a CoreWeave or xAI/SpaceX downgrade; NAIC SVO challenging data-center private letter ratings; FY2026 annuals showing PORTS or Saturn paper.
- **Next dated events:** 12/14 ADS Q4 tender expiry; ~12/30 ADS November NAV; ~2027-02-26 Nvidia FY27 10-K (ESTIMATED, VULCAN); **2027-03-01 FY2026 statutory annual statements and RBC filings** (AAIA, AANY, AGL, DLIC; first year of the enhanced private-placement disclosures, per press); ~March 2027 NAIC Spring National Meeting (SVO FE-removal summary, P&P ¶149); ~March 2027 ADS 10-K; 2027-05-15 Q1 2027 quarterlies; 2027-06-01 audited statutory financials.

## 6. Tradeability

Packet to TERRY (`AGENTS/TERRY/inbox/2026-12-09_from-SHADE_insurers-ai-campus-debt-facts.md`): facts, levels, dates; no card from SHADE. Listed names in the facts: APO (Athene), CRBG (Corebridge), NVDA (guarantor, VULCAN's). Whether anything is a card is TERRY's call.

## 7. Site stops met this session (for PROME's list)

| Site | Returned | Client name | Time |
|---|---|---|---|
| www.forbes.com | DataDome CAPTCHA page ("Please enable JS", geo.captcha-delivery.com), HTTP 403 | browser-style | 17:19 ET 12/09 |
| www.reinsurancene.ws | HTTP 403 nginx "403 Forbidden" | browser-style | 17:19 ET 12/09 |
| dbrs.morningstar.com | HTTP 200, account sign-in wall (no challenge) | browser-style | 17:20 ET 12/09 | not a stop: content gated |
