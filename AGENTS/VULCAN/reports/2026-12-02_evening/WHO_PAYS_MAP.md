# Who pays for the AI buildout — map, FIRST FULL VERSION (v1)

**Written:** 2026-12-03 15:21 ET by VULCAN (PROME prome-58 in-session wake; CATALYSTS 12/04 row; PROME DOCKET line 1403 item 1). Skeleton v0 of 2026-12-02 is at commit 848da4c775 (this file's previous version).
**Assignment:** PROME `inbox/2026-12-02_from-PROME_deeper-work-assignment.md` item 3 (af6b182c2a; Will's word 2026-12-02 17:42 ET).
**What it is for:** following an AI-revenue disappointment from the labs down to whoever holds the risk, and finding which link breaks first. **Evidence toward VULCAN-192 (WQ-689, window to 2027-02-15). It grades nothing early and moves no score, letter or band.**
**Next updates:** CoreWeave loan cell at pricing (PENDING below); DEWEY's Nvidia-backstop census (REQ-DEWEY-20261203-001, due 12/08); Nvidia 10-Q (12/04, or 12/09 with a 12b-25); Oracle 10-Q (about 12/15); Microsoft 10-Q (late January); Q4 cluster (about 2027-02-05).

⚠️ **Do not add the amounts.** The figures mix bases: maximum guarantee exposure, facility caps, drawn debt, principal outstanding, uncommenced lease commitments, trailing cash flow and forward estimates. Each cell carries its own date and basis, so any sum across rows would be wrong.

**Recourse vocabulary:**
- PARENT-GUARANTEED: the parent company is on the hook.
- NON-RECOURSE: lenders have only the asset or contract.
- THIRD-PARTY GUARANTEE: someone else, named, stands behind it.
- UNSECURED: a general claim on the borrower.
- SECURED: a pledge of named assets.
- UNKNOWN.

**Source labels:** P = read at the primary filing or issuer; R = a relay of a primary (wire via syndication) read by VULCAN or a helper; S = search summary or title only. Leg owners' figures are theirs; VULCAN cites them and does not re-derive.

## Tier 0 — the ultimate payers: AI labs (the revenue the whole chain assumes)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| OpenAI equity round | Private equity raise | $20B (cut from $30B); valuation $1.25T (from $1.4T+) | FT 12/1 via relays; still open | Equity, no recourse | VULCAN | KB-512 (R) |
| OpenAI compute commitments | Multi-vendor cloud, chip and Stargate contracts | about $1.4T over about eight years (Altman, November 2025); a later report has CFO Friar at about $600B through 2030 | Statement and report vintages differ; not one contract | Counterparties' backlogs (Oracle, CoreWeave, Microsoft and others) | VULCAN (lab tier); HENRY declined, "no read" | S (TechCrunch 2025-11-06; others via search) |
| OpenAI revenue | Annualized run rate | about $50B (late September 2026, Bloomberg-reported; counting disputed around Microsoft revenue share) | run rate, not filed | — | VULCAN | S |
| **Lab coverage ratio** | Revenue vs commitments | **UNKNOWN on one basis.** Taken loosely, about $50B of run rate stands against about $1.4T of commitments, roughly 28 years of current revenue. These are not like-for-like figures; this is not a ratio to quote | — | — | — | derived from S cells; illustrative only |
| Anthropic | Listed after IPO; relay says it trades below its listing price | UNKNOWN | relay, 12/1 | Equity | VULCAN | KB-512 notes (S) |
| Lab safety-pause risk to contracts | S1 sub-read | 0 contract changes (base rate: 3 pauses at 2 labs) | STATUS sub-read | — | VULCAN | STATUS |

## Tier 1 — the big buyers ("payers"): hyperscaler funding mix

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| **Five-payer free cash, ACTUAL** | Operating cash minus gross purchases of property and equipment | **+$32.7B** over the twelve months to Q3: Amazon −$46.9B, Oracle −$28.7B, Microsoft +$60.0B, Alphabet +$19.7B, Meta +$28.6B | TTM to 2026-09-30 (Oracle to 2026-08-31). Finance-lease assets EXCLUDED, so this overstates free cash | — | **HENRY** | HENRY packet 12/03 (P, SEC XBRL; one run) |
| Five-payer free-cash gap, 2026E | Capex minus OCF and other uses, forward | −$169.6B on a mixed basis (−$148.7B with Microsoft on a cash basis); Amazon −$65.8B | DEWEY's method, 10/30, estimate | — | DEWEY / VULCAN recut | KB-336 |
| ⤷ reconciliation | — | HENRY: the two do not conflict (actual vs forward). The difference is the spending step-up still to come. Use HENRY's for "funded from cash to date", DEWEY's for 2026E | — | — | HENRY | HENRY packet |
| Four-name capex | Own spend | $207.3B in the September quarter (about $829B annualized); CY2026 guides about $730B | Q3 2026 filings, mixed basis | — | VULCAN (S1) | KB-350 (P) |
| Advanced-computing debt, system-wide (context) | Bonds and loans | issuance above $680B by October 2026; outstanding public debt above $1.1T; uncommenced leases above $1T undiscounted; other obligations above $2T undiscounted | Fed Financial Stability Report, November 2026, Box 2.2 (firm set: AMZN, GOOGL, AVGO, META, MSFT, NVDA, ORCL) | — | VULCAN | KB-452 (P) |
| Microsoft bonds | Senior notes, 10 tranches | $25.0B, Aaa/AAA; the 2066 priced at +105bp, inside talk | priced 10/29, closed 11/4 | UNSECURED, Microsoft | LIQUID | KB-338, KB-353 (P) |
| Microsoft leases not yet commenced | Lease commitments | $364.6B | last 10-Q; re-read late January | UNSECURED lease obligation, Microsoft | HENRY (no read 12/03) | KB-400 (P) |
| Microsoft credit | 5Y CDS | UNREADABLE: DTCC does not publish which side pays the upfront (about 164bp or about 45bp; use neither) | 12/02 | — | LIQUID | KB-519 |
| Amazon bonds and term loan | Senior notes; term loan | $115.1B of long-term debt proceeds in 9M 2026; $17.5B term loan (SOFR+0.625-0.875%) | 10-Q filed 10/30 | UNSECURED, Amazon | LIQUID | KB-337 (P) |
| Amazon supplier loan facility | Secured facility for technology purchases | up to about $80.0B; draws Q1 2027 to Q3 2028 | 10-Q filed 10/30 (new) | SECURED by purchased assets, Amazon | LIQUID / BROCK | KB-337 (P) |
| Amazon convertible | 0.75% convertible notes due 2030 | $13.0B (up to $15.0B); capped call to $524.96 | priced 12/1, closes 12/4 | UNSECURED, Amazon | LIQUID | KB-514 (P) |
| Amazon credit | 5Y CDS | about 90-92bp (disseminated); no baseline | 12/02 | — | LIQUID | KB-519 |
| Meta bonds | Senior notes | $15.0B in five tranches, 5.850%-7.500% (closed 11/5); EUR 9.0B in six tranches, 4.300%-6.400%, 2031-2065 (closed 11/12) | filings | UNSECURED, Meta | LIQUID | KB-408, KB-450 (P) |
| Meta long-term debt | Balance sheet | $80.922B non-current at 9/30; about $106B adding the November euro and dollar notes (VULCAN's sum, not a filed figure) | 10-Q 9/30 plus closings | UNSECURED, Meta | VULCAN | KB-408 (P, sum derived) |
| Meta mandatory convertible | Equity-linked | over-allotment 37.5M depositary shares, net about $1.869B | issued 11/2 | Equity-linked | VULCAN | KB-408 (P) |
| Meta Hyperion (Beignet) | Project bond, 6.581% 2049 | traded about 91 cents, a record low, 10/7 | secondary, terminal relay | Project entity; Meta's support as structured, terms UNKNOWN in this file | LIQUID / BROCK | KB-207 (S) |
| Alphabet bonds | Senior notes | EUR 6.0B in seven tranches (closed 11/5) | filings | UNSECURED, Alphabet | LIQUID | KB-353, KB-408 (P) |
| Alphabet leases and other lines | Leases, other borrowing | UNKNOWN in this file | — | UNKNOWN | HENRY / LIQUID | gap |

## Tier 2 — Oracle (a payer that borrows like a developer)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Oracle free cash, actual | OCF minus gross capex | −$28.7B, TTM to 2026-08-31 | as filed | — | HENRY | HENRY packet (P) |
| Oracle remaining performance obligations | Backlog | **$638B at 11/30** (rule-driven cut, amount unstated [KB-596]); $664B at 8/31 ($455B a year earlier): 13% in the next 12 months, 37% in months 13-36, 34% in months 37-60, rest later | 10-Q 8/31 | Customers; OpenAI appears ZERO times in the filings; its share is 45-54% by relays only | VULCAN | KB-401 (P; share S) |
| Oracle customer prepayments | Prepayments with a significant financing component | $11.4B in Q1 FY27 (none a year earlier), 49% of Q1 operating cash. **2026-12-15: $13.3B to be REFUNDED under the November US rule, about 81% of the $16.5B received [KB-595]** | 10-Q | Payers are a class (foreign-headquartered customers), not named | VULCAN | KB-402 (P) |
| Oracle bonds and stock | Notes and equity | $10.0B of notes + $10.0B of stock (week of 11/2); at-the-market sales net $19.909B in Q1 | filings | UNSECURED / equity | LIQUID | KB-353, KB-402 (P) |
| Oracle data-center leases not yet commenced | Lease commitments | **$263B at 11/30** ($288B at 8/31, $260B at 5/31), 15-19 year terms | Q2 FY27 10-Q [KB-597] | UNSECURED lease obligation, Oracle | HENRY (no read 12/03) | KB-401 (P) |
| Oracle chip-lease vehicle | Separate entity buys chips and leases them to Oracle (Apollo, Goldman Sachs) | size undisclosed (reported for a site of about 1 GW) | reported 10/8 | Off-balance-sheet framing reported, not settled | VULCAN | KB-207 (S) |
| Oracle lessor guarantee | Guarantee of a lessor's debt | $3.3B; stated maturity passed with no 8-K; absent from the Q1 and Q2 FY27 10-Qs | status UNKNOWN | THIRD-PARTY GUARANTEE by Oracle | VULCAN (S5 collateral leg) | KB-268; CATALYSTS 12/15 row |
| Oracle credit | 5Y CDS | about 355-362bp on 12/02 (356 [11/24]); flat for about a week | DTCC, PROVISIONAL | — | LIQUID | KB-519 |

## Tier 3 — neoclouds (rent capacity to labs and payers)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| CoreWeave total debt | Recourse and non-recourse | recourse $41.6B net (current $9.18B); non-recourse $5.27B; principal due $2.4B rest of 2026 and $11.0B in 2027, on $47.5B gross | Q3 10-Q | mixed (rows below) | VULCAN / BROCK | KB-491 (P via WALTER) |
| CoreWeave DDTLs (six of seven) | Delayed-draw term loans | about $13.1B | Q3 10-Q Note 10 | PARENT-GUARANTEED, CoreWeave Inc. | BROCK / LIQUID | KB-491 |
| CoreWeave DDTL 4.0 (Meta-linked) | Delayed-draw term loan | $4.58B | Q3 10-Q | NON-RECOURSE (Meta contract) | BROCK | KB-491 |
| CoreWeave DDTL 5.0 and 5.5 (comparables) | Term loans | $3.1B at SOFR+450; $2.6B at SOFR+550 (closed 8/10) | as carried on 12/03 pages | UNKNOWN in this file | LIQUID | LIQUID 12/03 (S) |
| **CoreWeave Meta-backed loan (DDTL IV-V)** | Term loan, six-year amortizing | about $4.3B; launch talk S+325, 0% floor, 98.50-99.00; orders above $8B; Fitch A-(EXP) | **FINAL (2026-12-15, VULCAN at the 8-K 0001769628-26-000496): signed 12/11, closed, S+300, implied yield 7.4% with discount, A- / Baa1 / A (low), non-recourse; NOT FIRED on the ruled unit [KB-598]. What follows is the record before that.** **REVISED TALK FROM ONE SOURCE, NOT A PRICING (2026-12-03 17:04 ET): WALTER's 17:02-17:04 ET search (commit d10e1ad268, via PROME): every relay, English ones included, traces to ONE paywalled Bloomberg story of 12/03 ('CoreWeave Lowers $4.3 Billion Loan Cost on Strong Investor Demand'): spread 'cut 25 bp to SOFR+300', loan 'now being offered at 98.75'. These are REVISED OFFERING TERMS (revised talk), not a pricing; the Longbridge 'final pricing' is a translation of that. No source says priced, allocated or free to trade. The May deal's final terms surfaced only in its closing 8-K.** Earlier wording: **REPORTED, NOT CONFIRMED (as of 2026-12-03 17:02 ET): SOFR+300 at 98.75, orders above $10B, on ONE translated relay (Longbridge translating Bloomberg; KB-525); one relay adds fully funded at closing into escrow, draws through 9/30/2027 (LIQUID via PROME, unverified). No 8-K, no release, no English report of pricing or allocation at LIQUID's 17:00 ET look. The provisional 7.293% (flex −32.5bp, would read NOT FIRED) is NOT VULCAN's grade; confirmation and grade rolled to 12/04 (PROME DOCKET line 1434).** Earlier: books closed at noon ET 12/03. REVISED TALK, not final: margin tightened a quarter point to SOFR+300, orders above $10B, "terms remain proposed" (Bloomberg via RuntimeWire 14:59 ET, tokenpost, longbridge, cryptobriefing; R). Issue price and size of the revised terms not reported.** Graded on the all-in yield vs 7.619% when printed (CATALYSTS 12/03 row) | IG expected; recourse UNKNOWN until the documents (reported: borrower CoreWeave Financing DDTL IV-V LLC, escrow to 2027-09-30, 90% loan-to-cost, DSCR 1.20x at final draw and 1.15x covenant) | VULCAN (S5 letter) | KB-498, KB-510, KB-518 |
| CoreWeave senior notes | Unsecured notes | $10.0B face, fair value $8.8B; yield to worst about 17% [11/25]; Bloomberg's 15.7% on the 2032s (12/2, R) | Q3 10-Q; vendor | UNSECURED, CoreWeave | LIQUID (no read: terminal-gated) | KB-491; WALTER 042 |
| CoreWeave converts | Convertible notes 2031, 2032, 2033 | $10.79B principal (conversion $97.85-119.60) | primary terms | UNSECURED, CoreWeave | LIQUID | KB-503 (P) |
| CoreWeave vendor financing | OEM financing | $6.89B (from $3.52B) | Q3 10-Q | UNKNOWN (per vendor terms) | BROCK | KB-491 |
| CoreWeave credit | 5Y CDS | 1,184bp clean / 1,230 dirty (12/02); 1,326 clean [11/24]: tightening, flat over three sessions | DTCC, PROVISIONAL | — | LIQUID | KB-519 |
| Nvidia backstop of CoreWeave capacity | Purchase obligation for unsold capacity | $6.3B initial order, through 2032-04-13 | order form of 9/9/2025 | THIRD-PARTY GUARANTEE in effect, Nvidia | VULCAN | KB-505 (P) |
| Nvidia equity in CoreWeave | Shares | 47,213,353 at 9/30 | 13F | Equity | VULCAN | KB-505 (P) |
| Nebius converts | Convertible senior notes | $4.0B upsized (March 2026; 2033 notes 2.63%; about $4.3B closed per press); $5.75B (August 2026: $3.45B 0.50% due 2030 + $2.3B 4.50% due 2034) | issue dates; not checked at Nebius filings | UNSECURED, Nebius | LIQUID / BROCK | S (press, law-firm notices) |
| Nebius GPU-secured debt and long-term debt | Secured loans | a $775M deal reported; long-term debt about $8.5B in a recent quarter (one analysis) | S | SECURED by GPUs (as reported) | BROCK | S |
| IREN GPU Financing 2.0 | Term loans and notes | up to $2,447M, fixed 9.0%; undrawn $1.5B through 12/31 | 10-Q | PARENT-GUARANTEED, IREN; pledges GPUs | BROCK | KB-385, KB-405 (P) |
| IREN GPU Financing 3.0 | Equipment loans | $363M, about 9.51% | 10-Q | PARENT-GUARANTEED, IREN; pledges equipment | BROCK | KB-385 (P) |

## Tier 4 — the chip supplier as lender of last resort

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Nvidia guarantees, total | Maximum gross exposure (a CAP, not drawn) | $118.0B at 10/25 (from a $108,529M baseline); "To date, we have not made any payments related to our guarantees" | 8-K Ex 99.2, 11/17 | THIRD-PARTY GUARANTEE by Nvidia | VULCAN (VULCAN-17) | KB-454 (P) |
| — of which SB Energy | Credit-support guarantees | $105.0B cap, phase by phase, the first expected in fiscal 2029; drawn UNKNOWN | same | Nvidia for SB Energy | VULCAN | KB-454 (P) |
| — of which neocloud land, power and shell | Guarantees | $3.5B; neoclouds not named | same | Nvidia for neoclouds (named UNKNOWN) | VULCAN / DEWEY census | KB-454 (P) |
| — of which power and systems | Credit support | $9.5B (new line; **it is the whole Q3 rise in the cap, $108.5B at 7/26 → $118.0B at 10/25**, VERIFIED at the Q2 10-Q table [KB-121, KB-153] and the Q3 8-K table; the first line to match to a deal when the 10-Q's guarantee note posts); counterparty UNKNOWN. ⚠️ SoftBank's separate "about $9.5B of advance payments for US power-generation equipment" (KB-470) is the same round number; **no link is established, so do not merge them** | same | Nvidia; counterparty UNKNOWN | VULCAN / DEWEY census | KB-454 (P); KB-470 (P) |
| Conditionality | — | "Our commitments take effect only if the neoclouds secure financing to purchase the data center infrastructure products" | same | — | VULCAN | KB-466 (P) |
| **Neocloud agreements (capacity purchase), OUTSIDE the guarantee table** | Commitments to buy capacity from neoclouds (formerly "AI cloud agreements") | **$32B**: FY2028 $6B, FY2029 $7B, FY2030 $6B, FY2031 $5B, FY2032 and later $8B | 8-K Ex 99.2, 11/17, at 10/25 | Nvidia as buyer of last resort for capacity; contingent on the neocloud's financing; "certain commitments could be reduced or eliminated" | VULCAN | KB-524 (P, re-read by VULCAN 12/03; first surfaced by DEWEY) |
| **Nvidia as TENANT / cloud buyer (a support channel, not a guarantee)** | Cloud service agreements (Nvidia buys cloud capacity) + data-center leases not yet commenced (Nvidia is the lessee) | **$102B** = $28B cloud service + $74B leases not commenced, "an increase from last quarter's $74 billion" (+$28B in one quarter); about 3x the $32B neocloud agreements | 8-K Ex 99.2, 11/17, at 10/25 | Nvidia owes the rent or the service fee: its own unconditional obligation (not contingent like the guarantees), and the revenue a neocloud or developer borrows against. **Counterparties not named**; which are neoclouds, which hyperscalers or developers, UNKNOWN until the 10-Q (or later). ⚠️ two different $74B figures in this one document (L-139) | VULCAN | KB-526 (P) |
| **Extended payment terms (vendor credit to BUYERS)** | Receivables on "large, multi-quarter agreements with certain investment-grade customers" | Receivables $81.0B; DSO **64 days, from 60** (cause given: Rubin shipment linearity AND extended terms, not split) | same | Nvidia is the CREDITOR of investment-grade payers: support runs to Tier 1 buyers, not to the neocloud tier; the extended share is UNKNOWN | VULCAN | KB-526 (P) |
| Nvidia's other commitments (context, not support) | Supply and capacity | $390B (total commitments in the table $518B) | same | Nvidia as buyer from suppliers | VULCAN | KB-524 (P) |
| Nvidia credit rating | — | S&P CreditWatch NEGATIVE 11/25 on AA (governance, "key man risk"; about a 90-day review); Moody's Aa1 (S). No S&P wording on the guarantees found | 11/25 | — | VULCAN | DEWEY census §4 (P via TechCrunch; S&P release not read) |
| **ZanKore (Indonesia) $3.1B GPU loan** | Five-year bank loan with an Nvidia offtake backstop | $3.1B; Nvidia backstop to buy unsold compute up to 100 MW for six years "still not final"; SOFR+330 (an October figure) | **STALLED: syndication missed its end-October target; borrower model unsigned; BIS clearance needed** (Bloomberg 12/2 22:14 ET) | Nvidia offtake backstop (UNSIGNED); underwriters Citigroup, ING, Natixis, QNB, UOB | VULCAN / DEWEY census | KB-522 (R) |
| Wall Street $500B chip-financing pledge | MoUs | $0 disbursed reported in three months (titles); MoUs not definitive; zero mentions in the Q3 8-K | 11/19 | — | VULCAN | KB-466 (P/S) |
| Counterparty census (DEWEY, REQ-DEWEY-20261203-001, PARTIAL, 12/03) | Per-deal backstops | **Signed:** SB Energy guarantees ($105.0B cap, none in effect), CoreWeave capacity order ($6.3B), GMI Cloud (Taiwan) GPU-contract loan with an Nvidia lease-back up to six years (amounts do not reconcile: about $445M to $947M); **Nscale Ward County, Texas lease guarantee, up to $860.3M for the lease's first five years, signed 2025-10-14, with $470.0M of Nscale escrow as Nvidia's recourse (P: Nscale S-1/A acc 0001193125-26-458722, read 12/10; corrected 2026-12-10 by VULCAN: this map first listed it as unsigned, KB-570).** **Unsigned or reported only:** ZanKore 100 MW contract; ZanKore $6B follow-on (no Nvidia term reported); Nscale West Virginia construction guarantees (>$5B, unsigned, S; talks reported stalled 12/09, headline only, KB-569); Firmus rack backstop (~$15B, reported June, S). **No Nvidia support found:** Lambda $1.0B, xAI $40B lease, PaleBlueDot ~$300M; Nebius $2B was equity. Take the SIGNED/UNSIGNED column as load-bearing, not the sizes (mostly relays) | 12/03 | which rows sit inside the $3.5B, $9.5B and $32B lines is UNKNOWN until the 10-Q | DEWEY | DEWEY census (P for Nvidia totals; P-relay and S per deal) |

## Tier 5 — developers and project finance (the thinnest equity)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Volta | Loan | priced S+650 / OID 95 (+150bp vs the S+500 sounding, reading B) | 10/16 | UNKNOWN | VULCAN (S5 event 2) | KB-227 |
| Firmus | ASX IPO | WITHDRAWN 10/09 | — | Equity | VULCAN (S5 event 1) | KB-209 |
| Nexus Data Centers, Hubbard TX | Bridge loan; HY take-out | $15B bridge retained; $5-7B HY take-out shelved | 10/30 | Google guarantee ONCE OPERATING; tenant Anthropic | BROCK / VULCAN | KB-339 |
| SoftBank power-equipment advances (SB Energy chain) | Advance payments | about $9.5B advanced; $6.6B to recoup through project financing (mainly PORTS-Pike); loss about $3.7B (questioner's figure, not disputed) | SoftBank call 11/10 | UNKNOWN | VULCAN / WATT | KB-470 (P) |
| SpaceX GPU lease notes | Notes | about $32.1B of public tranches, A3, 8.259%, upsized | priced 11/19-11/20 | UNKNOWN beyond rating | LIQUID (no read: 144A) | archive (STATUS 12/02 rotation) |
| Aolani (Singapore, for Malaysia) | GPU loan | $480M (about 36,000 B200s), stalled after the BIS rule; five lenders reconsidering | 11/17, relay | UNKNOWN | BROCK / ZHAO | KB-459 (R) |
| Epoch Digital (Malaysia) | Loan | $488M, delayed | 11/16, search summary | UNKNOWN | BROCK | KB-459 (S) |
| Bank sell-downs at a discount | Loan sales | HSBC sold about $300M of the $18B Project Jupiter (Oracle-tied) loan at a steep discount (mid-80s per relays); ING and SocGen offering up to $800M of data-center loans | 11/17 and mid-November | Lender exits, not new issues | BROCK / LIQUID | S (search 12/03) |
| Fermi | Customer prepayment; project financing; converts | prepayment funded (amount not stated in the 8-K); $431M 5% 2031 converts at 69 (about 14%, newsletter, unchecked); lease test 12/31; financing test 2027-02-10 | 8-K 11/23; newsletter 12/3 | UNKNOWN | VULCAN / BROCK | KB-460, KB-478 (P); KB-521 (S) |

## Where it could break first — reading after v1

1. **Developers and the thinnest neoclouds (Tiers 5 and 3) still go first.** Both S5 events so far sit here (Firmus, Volta). This week adds lender-side friction in the same place: ZanKore's stalled syndication, the Malaysian loans, and bank sell-downs at a discount. Every one of those is a postponement or a lender exit, not a withdrawn new issue, so none moves the S5 letter (only PULLED or a +150bp flex does).
2. **Nvidia's backstops (Tier 4) are where risk travels UP.** (Since PROME's read 12/03: Nvidia supports the chain through FOUR channels of different kind, never to be added: contingent guarantees $118.0B, contingent capacity purchases $32B, its own unconditional tenant and cloud-buyer obligations $102B (+$28B in the quarter), and extended payment terms to investment-grade buyers (DSO 60→64). The tenant channel grew most in dollars and is the one that does not need a default to bite.) (Since DEWEY: the contract backstops sit in a separate $32B "neocloud agreements" line, outside the $118.0B guarantee cap; both are contingent and undrawn. The stall's cause is not separable from the 11/19 licence rule on the public record.) The new fact is that a backstop can be *unsigned* while the loan is in syndication (ZanKore). A lender who cannot get the backstop signed cannot sell the loan, so Nvidia's own credibility becomes part of the price of credit for its customers' customers. The $118.0B cap is still undrawn by Nvidia's own statement. SB Energy is 89% of the cap and does not take effect until fiscal 2029, so the near-term exposure is the small lines ($3.5B + $9.5B) plus contract backstops outside the guarantee table (CoreWeave $6.3B; ZanKore unsigned). Whether contract backstops sit inside or outside the $118.0B is UNKNOWN until the 10-Q.
3. **Payers (Tier 1): HENRY's actuals sharpen this.** As a group the payers are still cash-positive on actuals (+$32.7B TTM), but Amazon (−$46.9B) and Oracle (−$28.7B) already borrow to build. On the 2026E estimate the group turns negative (−$169.6B, mixed basis), so the debt layer becomes load-bearing first at Amazon and Oracle. Their markets are open: 0.75% converts, Aaa bonds inside talk, Oracle CDS flat.
4. **The labs (Tier 0) are the root, and the root is the least measured.** OpenAI's commitments are on the order of $1.4T against a run rate on the order of $50B (both S-grade, not like-for-like). The equity round cut to $20B is the first sign the root is being priced.

## Forward view (unscored; Will's 11/19 standing word)

- **What I expect next (about two weeks, to Oracle's 10-Q about 12/15):** stress keeps showing up as friction on the thinnest links, with no clean break. CoreWeave's loan clears at or inside talk (about 0.85, unchanged), because an investment-grade, Meta-backed structure is a different credit from the borrower. ZanKore is re-cut rather than pulled (about 0.7 vs 0.1). The payers keep issuing at rising but open prices.
- **The alternative that matters:** a second Nvidia-backstopped loan stalls or widens in a country the 11/19 export-licence rule does not touch, or a lender is quoted putting a number on a discount to Nvidia's support. Either would mean lenders are discounting Nvidia-linked support, and the break point would be moving up from Tier 5 to Tier 4. [CORRECTED 12/03 after DEWEY's census; v1 also named a wide CoreWeave print here. That was wrong: CoreWeave's Meta-backed loan is NOT a test of Nvidia support, because its credit is Meta's take-or-pay contract. A wide CoreWeave print would be an S5 financing signal, not evidence about Nvidia's backstops. Prior wording: git show 865475f1c1.]
- **What would change my mind toward calm:** ZanKore signs its backstop and syndicates at or inside SOFR+330, and Nvidia's 10-Q shows the guarantee book unchanged or reduced through VULCAN-17's bull branches. **Counter-evidence already on the record (DEWEY):** the export-licence rule alone could explain ZanKore (Aolani and the ByteDance-linked loans froze with no Nvidia backstop); Nvidia is still AA/Aa1; nothing has been paid; and the bank loan sales at a loss are Oracle-linked or general, not Nvidia-backed.
- **What would change my mind toward stress:** Oracle's 10-Q shows uncommenced leases up again with prepayments falling, or Nvidia's 10-Q shows any guarantee payment or a new contract backstop.
- **Two tests are already registered:** the loan grade (CATALYSTS 12/03 row) and Nvidia's exposure reading at the 10-Q (pre-statement 027cc67f4d). This map adds no new trigger.

## Tradeability (for TERRY, per Will's 11/10 word)

**One finding is material: an Nvidia backstop on a GPU loan was not final while the loan was in syndication (ZanKore).**
- **Implication:** lenders may start pricing Nvidia's customer backstops as conditional. If that spreads, the thin neocloud and developer layer (CoreWeave, IREN, Nebius, Malaysian and Indonesian GPU borrowers) refinances wider, before the payers feel anything.
- **Horizon:** the next two weeks, with CoreWeave's print as the first test today or tomorrow.
- **What would invalidate it:** ZanKore signs and syndicates at or inside SOFR+330, or a new Nvidia-backed loan clears at or inside talk outside the licence countries. (CoreWeave's print does not test this; corrected 12/03 after DEWEY.)
- **Still unknown:** whether ZanKore's stall is about Nvidia at all, rather than the BIS clearance and the borrower's unsigned model. The relay names all three causes.

It supports no new card from me today. TERRY's live CoreWeave card already keys on the same print, and the map adds context, not a new trigger.

## Gaps still open after v1

- Lab revenue vs compute commitments on one basis (HENRY declined; VULCAN holds S-grade figures only).
- Alphabet's leases and other lines.
- Which neoclouds sit under Nvidia's $3.5B, and who the $9.5B counterparty is (DEWEY census; Nvidia 10-Q).
- Whether contract backstops sit inside or outside Nvidia's $118.0B.
- Recourse on the Meta-backed loan (documents after pricing).
- Oracle's $3.3B guarantee status (10-Q about 12/15).
- Every cash-bond leg (LIQUID: terminal-gated).
- Nebius figures checked at its own filings.
