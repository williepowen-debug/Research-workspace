# Who pays for the AI buildout — map SKELETON (v0, 2026-12-02)

**Status:** SKELETON from records VULCAN already holds; no new source read for it. First full version due Fri 2026-12-04; next update at Oracle's 10-Q (~12/15), then the Microsoft 10-Q (late January) and the Q4 cluster (~2027-02-05).
**Assignment:** PROME `inbox/2026-12-02_from-PROME_deeper-work-assignment.md` item 3 (af6b182c2a; Will's word 17:42 ET).
**What it is for:** following an AI-revenue disappointment from the labs down to whoever holds the risk, and finding which link breaks first. **Evidence toward VULCAN-192 (WQ-689, window to 2027-02-15); it grades nothing early and moves no score, letter or band.**

⚠️ **Do not add the amounts.** They mix bases: maximum guarantee exposure, facility caps, drawn debt, principal outstanding, lease commitments not yet commenced, and quarterly capex. Each cell carries its own date and basis. A sum across rows would be wrong.

**Recourse column vocabulary:** PARENT-GUARANTEED (the parent company is on the hook) · NON-RECOURSE (lenders only have the asset or contract) · THIRD-PARTY GUARANTEE (someone else stands behind it, named) · UNSECURED (general claim on the borrower) · SECURED (a pledge of named assets) · UNKNOWN.

## Tier 0 — the ultimate payers: AI labs (whose revenue the whole chain assumes)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| OpenAI equity round | Private equity raise | $20B (cut from $30B), valuation $1.25T (from $1.4T+) | FT 12/1 via relays; still open | Equity, no recourse | VULCAN (S5 lab tier) | KB-512 |
| OpenAI revenue vs commitments | Compute contracts with Oracle, CoreWeave, Microsoft and others | UNKNOWN in this file (aggregate not held on a single basis) | — | UNKNOWN | HENRY (cash flow) | to fill Friday |
| Anthropic | Listed after IPO; relay says it trades below listing price | UNKNOWN | relay, 12/1 | Equity | VULCAN | KB-512 notes |
| Lab safety-pause risk to contracts | S1 sub-read | 0 contract changes in base rate (3 pauses, 2 labs) | STATUS sub-read | — | VULCAN | STATUS |

## Tier 1 — the big buyers ("payers"): hyperscaler funding mix

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Four-name capex | Own spend | $207.3B in the September quarter (about $829B annualized); CY2026 guides about $730B | Q3 2026 filings, mixed basis | — | VULCAN (S1) | KB-350 |
| Five-name free-cash gap 2026E | Capex minus operating cash flow and other uses | −$169.6B (mixed basis); AMZN −$65.8B | DEWEY's method, 10/30 | — | HENRY (cash flow) | KB-336 |
| Microsoft bonds | Senior notes, 10 tranches | $25.0B, Aaa/AAA, 2066 at +105bp (inside talk) | priced 10/29 | UNSECURED, Microsoft | LIQUID (spreads) | KB-338 |
| Microsoft leases not yet commenced | Lease commitments | $364.6B [KB-400] | last 10-Q; re-read late January | UNSECURED lease obligation, Microsoft | HENRY | CATALYSTS 1/29 row |
| Amazon bonds and term loan | Senior notes; term loan | $115.1B long-term debt proceeds 9M 2026; $17.5B term loan (SOFR+0.625-0.875%) | 10-Q filed 10/30 | UNSECURED, Amazon | LIQUID | KB-337 |
| Amazon supplier loan facility | Secured facility for technology purchases | up to about $80.0B, draws Q1 2027 to Q3 2028 | 10-Q filed 10/30 (new) | SECURED by purchased assets, Amazon | LIQUID / BROCK | KB-337 |
| Amazon convertible | 0.75% convertible notes due 2030 | $13.0B (up to $15.0B) | priced 12/1, closes 12/4 | UNSECURED, Amazon | LIQUID | KB-514 |
| Meta, Alphabet | Bonds, leases | UNKNOWN in this file | — | UNKNOWN | LIQUID / HENRY | to fill Friday |

## Tier 2 — Oracle (a payer that borrows like a developer)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Oracle data-center leases not yet commenced | Lease commitments | about $288B (baseline recorded 8/31) | Q1 FY27 10-Q basis; re-read at the Q2 10-Q ~12/15 | UNSECURED lease obligation, Oracle | HENRY | CATALYSTS 12/15 row |
| Oracle lessor guarantee | Guarantee of a lessor's debt | $3.3B, stated maturity passed with no 8-K | status UNKNOWN | THIRD-PARTY GUARANTEE by Oracle | VULCAN (S5 collateral leg) | CATALYSTS 12/15 row |
| Oracle credit | 5Y CDS | 356bp [11/24], 362bp [11/25 09:47 ET] | LIQUID's DTCC read | — | LIQUID | KB-483 |

## Tier 3 — neoclouds (rent capacity to labs and payers)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| CoreWeave total debt | Recourse and non-recourse | recourse $41.6B net (current $9.18B); non-recourse $5.27B; principal due $2.4B rest of 2026, $11.0B in 2027 on $47.5B gross | Q3 10-Q | mixed (rows below) | VULCAN / BROCK | NEXUS archive row; KB-491 |
| CoreWeave DDTLs (six of seven) | Delayed-draw term loans | about $13.1B | Q3 10-Q Note 10 via WALTER | PARENT-GUARANTEED, CoreWeave Inc. | BROCK / LIQUID | KB-491 |
| CoreWeave DDTL 4.0 (Meta-linked) | Delayed-draw term loan | $4.58B | Q3 10-Q | NON-RECOURSE (Meta contract) | BROCK | KB-491 |
| CoreWeave Meta-backed loan (DDTL IV-V) | Term loan, 6-year amortizing | about $4.3B, launch talk S+325 at 98.50-99.00 | **OPEN: commitments Thu 12/03 17:00 ET; graded at pricing** | IG EXPECTED; recourse UNKNOWN until documents | VULCAN (S5 letter) | KB-498, KB-510 |
| CoreWeave senior notes | Unsecured notes | $10.0B face, fair value $8.8B; YTW about 17% [11/25] | Q3 10-Q; vendor | UNSECURED, CoreWeave | LIQUID | KB-491 |
| CoreWeave converts | Convertible notes 2031, 2032, 2033 | $10.79B principal | primary terms | UNSECURED, CoreWeave | LIQUID | KB-503 |
| CoreWeave vendor financing | OEM financing | $6.89B (from $3.52B) | Q3 10-Q | UNKNOWN (per vendor terms) | BROCK | NEXUS archive row |
| CoreWeave credit | 5Y CDS | 1,196bp clean [12/01] | LIQUID | — | LIQUID | STATUS S5 |
| Nvidia backstop of CoreWeave capacity | Purchase obligation for unsold capacity | $6.3B initial order, through 2032-04-13 | 9/9/2025 order form | THIRD-PARTY GUARANTEE in effect, Nvidia | VULCAN | KB-505 |
| IREN GPU Financing 2.0 | Term loans and notes | up to $2,447M, fixed 9.0%; undrawn $1.5B through 12/31 | 10-Q | PARENT-GUARANTEED, IREN; pledges GPUs | BROCK | KB-385, KB-405 |
| IREN GPU Financing 3.0 | Equipment loans | $363M, about 9.51% | 10-Q | PARENT-GUARANTEED, IREN; pledges equipment | BROCK | KB-385 |
| Nebius | UNKNOWN in this file | — | — | UNKNOWN | BROCK | to fill Friday |

## Tier 4 — the chip supplier as lender of last resort

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Nvidia guarantees, total | Maximum gross exposure (a CAP, not drawn) | $118.0B cap at 10/25 (from $108,529M baseline); amount drawn or outstanding UNKNOWN | 8-K Ex 99.2, 11/17 | THIRD-PARTY GUARANTEE by Nvidia | VULCAN (VULCAN-17) | KB-454 |
| — of which SB Energy | Credit support guarantees | $105.0B cap; drawn UNKNOWN | same | Nvidia for SB Energy | VULCAN | KB-454 |
| — of which neocloud land, power and shell | Guarantees | $3.5B | same | Nvidia for neoclouds (named UNKNOWN) | VULCAN | KB-454 |
| — of which power and systems | Credit support | $9.5B (new line) | same | Nvidia; counterparty UNKNOWN | VULCAN | KB-454 |
| Wall Street $500B chip-financing pledge | MoUs | $0 disbursed reported in three months (titles); MoUs not definitive | 11/19 | — | VULCAN | KB-466 |

## Tier 5 — developers and project finance (the thinnest equity)

| Link | Instrument | Amount | Date, basis | Recourse / guarantee, to whom | Leg owner | Source |
|---|---|---|---|---|---|---|
| Volta | Loan | priced S+650 / OID 95 (+150bp vs the S+500 sounding under B) | 10/16 | UNKNOWN | VULCAN (S5 event 2) | KB-227 |
| Firmus | ASX IPO | WITHDRAWN 10/09 | — | Equity | VULCAN (S5 event 1) | KB-209 |
| Nexus Data Centers, Hubbard TX | Bridge loan; HY take-out | $15B bridge retained; $5-7B HY take-out shelved | 10/30 | Google guarantee ONCE OPERATING; tenant Anthropic | BROCK / VULCAN | KB-339 |
| SpaceX GPU lease notes | Notes | about $32.1B public tranches, A3, 8.259%, upsized | priced 11/19-11/20 | UNKNOWN beyond rating | LIQUID | archive (STATUS 12/02 rotation) |
| Aolani (Malaysia) | GPU loan | $480M, stalled after the BIS rule | 11/17, relay | UNKNOWN | BROCK / ZHAO | KB-459 |
| Epoch Digital | Loan | $488M, delayed | 11/17, relay | UNKNOWN | BROCK | KB-459 |
| Fermi | Customer prepayment; project financing | prepayment funded (amount not stated); project-financing deadline 2027-02-10; no executed lease (12/31 test) | 8-K 11/23; 10-Q | UNKNOWN | VULCAN / BROCK | KB-460, KB-478 |

## Where it could break first — WORKING HYPOTHESIS, to test Friday

1. **Developers and the thinnest neoclouds (Tier 5, then Tier 3)** depend on deals clearing; both S5 events so far sit here (Firmus, Volta). Thursday's CoreWeave loan is the live test.
2. **Nvidia's guarantee book (Tier 4)** is the bridge that lets risk travel UP from developers to the largest index weight: a developer default becomes an Nvidia exposure. SB Energy is 89% of the CAP ($105.0B of $118.0B, both maximum exposures, not drawn amounts), so one counterparty dominates the ceiling; what is actually drawn is UNKNOWN.
3. **Payers (Tier 1)** have the most room (Aaa bonds inside talk, 0.75% converts) but run a free-cash gap (−$169.6B 2026E, mixed basis) they are now funding with debt.
4. **The labs (Tier 0)** are the root: every lower link assumes their revenue. OpenAI's downsized round is the first sign the root is being priced.

**Gaps to fill by Friday:** lab revenue vs compute commitments (one basis); Meta and Alphabet funding lines; Nebius; recourse on the Meta-backed loan (after pricing); the counterparty behind Nvidia's $9.5B line; whether SB Energy's debt is drawn against the $105.0B cap.
