# Nvidia's credit support behind third-party GPU and data-center loans: a census, and whether lenders are discounting it
**Date:** 2026-12-03, 15:16–15:40 ET (`date`) | **Mode:** Thesis | **Commission:** REQ-DEWEY-20261203-001 (WALTER, Will-approved 15:12 ET 12/3, "Yes approved go ahead") | **Status:** PARTIAL, delivered early (deliver-by 12/08): the CoreWeave final terms and Nvidia's Q3 FY27 10-Q were not out when this was written | **Confidence:** High on Nvidia's own disclosed totals (read at the filing); Medium-Low on the per-deal rows (mostly relays of Bloomberg, several of them AI-drafted aggregators).

**P/S marks:** **P** = read on the source page itself; **P-relay** = read on a page that relays Bloomberg, Reuters or The Information (the original is paywalled); **S** = search snippet, headline or summary only. **Measured** = a figure read at a source; **Inferred** = DEWEY's reading, labelled.

**What was already held, not rebuilt:** VULCAN's packet `inbox/2026-12-03_from-VULCAN_nvidia-backstop-cells-held.md` (commit `3ca3b85e99`) and its who-pays map skeleton (`AGENTS/VULCAN/reports/2026-12-02_evening/WHO_PAYS_MAP.md`). DEWEY re-read Nvidia's 11/17 filing independently, and it matches VULCAN's cells exactly.

## Key finding
- **Nvidia's own disclosure (measured, P):** at 2026-10-25 Nvidia had **$118.0B of maximum guarantee exposure**: $105.0B for SB Energy/OpenAI, $3.5B land, power and shell for unnamed neoclouds, and $9.5B "power and systems credit support" with no counterparty named. Separately it had **$32B of "neocloud agreements"**, its commitments to buy capacity, which "take effect only if the neoclouds secure financing." **"To date, we have not made any payments related to our guarantees."** [PRIMARY: NVIDIA CFO Commentary Q3 FY27, Ex 99.2 to 8-K acc 0001045810-26-000088, filed 2026-11-17]
- **The ZanKore stall is real and unresolved (P-relay).** The $3.1B loan was signed 9/9/2026 by Citi, ING, Natixis, Qatar National Bank and UOB at SOFR+330 for 5 years. Its syndication missed the end-October target. **Nvidia's 6-year contract to buy up to 100 MW of unsold compute is still unsigned**, and no report of a signing or completed syndication was found as of 15:18 ET 12/3. **Kill condition (b) did not fire; the stall section stays.**
- **Whether lenders are discounting Nvidia's support: not shown (inferred from what was and was not found).** Three things hit the ZanKore deal at once: Nvidia's contract is unsigned; since 11/19 a **US export licence is needed for advanced chips going to Indonesia, Malaysia, Singapore and Thailand**, and the lead banks must get Commerce (BIS) clearance before restarting; and Nvidia's governance troubles. The public record cannot separate them. **No lender was found putting a number on a discount to Nvidia's support.** Asian lenders are reported *asking* what Nvidia's troubles mean for the "billions in credit support" (Bloomberg 12/3 via relays, P-relay). The bank loan sales at a loss that were found (HSBC, SocGen, ING) are **Oracle-linked or general data-center loans, not Nvidia-backed**.

## 1. Census, one row per arrangement (do not add the amounts: the bases differ)

| Counterparty | Instrument | Size | Tenor | Nvidia's role | Status | Lenders | First report, source | P/S |
|---|---|---|---|---|---|---|---|---|
| **SB Energy / OpenAI** (PORTS-Pike campus, Ohio, ~4.25 GW, 9 buildings) | Residual-value / credit-support guarantees on land, power and shell | **$105.0B cap**; about 3.8 GW more is an option | Each building's guarantee starts when it is ready for service (first expected fiscal 2029); declines over 20-year OpenAI leases | Pays only if OpenAI defaults (per SB Energy 8-K 8/17, S) | **SIGNED** (August 2026); none yet in effect | Not named | Nvidia 8-K 11/17 (above) | P |
| **CoreWeave** | Capacity-purchase order (buys unsold capacity) | **$6.3B** initial | To 2032-04-13 | Buyer of last resort for capacity | **SIGNED** 9/9/2025 | n/a | CoreWeave 8-K acc 0001769628-25-000047, via VULCAN KB-505 | P (VULCAN) |
| **ZanKore** (Indonesia; JV of Indosat Ooredoo Hutchison, Ooredoo, Nvidia, Nokia) | Senior GPU term loan, 100 MW AI factory | **$3.1B** | Loan 5 yr; Nvidia contract 6 yr | Would buy unsold compute up to 100 MW; ZanKore's 9/9 release calls it a "revenue-sharing and credit-support model" | **Loan SIGNED 9/9; Nvidia contract UNSIGNED; syndication INCOMPLETE** | Citi (also advised the borrower), ING, Natixis, QNB, UOB | Bloomberg 9/8 (signing); Bloomberg 12/2–12/3 "AI Chip Loan Worth $3.1 Billion Stalls Despite Nvidia Backstop", via stockanalysis.com, aiweekly.co, finance.biggo.com | P-relay |
| **ZanKore follow-on** (same borrower, to 1 GW) | Bank loan | **$6B** | not found | **Not reported** for this loan | **REPORTED ONLY** (talks, UOB leading, per chairman Vikram Sinha) | UOB; Citi, JPMorgan, Barclays, Deutsche, Santander, SMBC "evaluating GPU-linked loans" in the region, not named on this deal | Bloomberg ~late Oct 2026 via w.media (date not on page) | P-relay; date S |
| **GMI Cloud** (Taiwan) | Syndicated loan backed by GPU compute contracts | Commitments ~NT$30B (~$947M) vs NT$13.9B sought (a 5-yr tranche of a NT$20.45B / $635M package); a deal tracker shows a **$445M** facility closed 9/30. **These do not reconcile.** | 5 yr; Nvidia lease-back up to 6 yr | Rents unused capacity at a pre-agreed price; debt reportedly capped at 55% of the value of Nvidia's service agreements; Nvidia in a "quasi-super-senior payment position" (IFR, S); Nvidia also an equity investor | **SIGNED / closed** | CTBC (arranger) + ~12 banks | Bloomberg 7/14 via DCD; NextFin; amcompute tracker 12/1 | P-relay; terms S |
| GMI Cloud, Thailand facility | GPU loan | ~$300M | — | not stated | at least one fund **exited** | not named | The Edge 9/19; market leg 12/3 | S |
| **Nscale** (Ward County TX) | Rent guarantee tied to Nscale warrants | **$860.3M**, ~1/3 of ~$2.6B lease revenue | 5 yr | Rent guarantor | REPORTED ONLY | — | measuredai substack | S |
| **Nscale** (460 MW site for Anthropic) | Construction credit guarantees, residual-value structure; Nvidia takes over the facility on default | >$5B | — | Guarantor | **UNSIGNED** (talks) | — | cryptobriefing, futunn relays (Bloomberg) | S |
| **Nscale** (West Virginia) | Construction-credit support | not stated | — | — | **UNSIGNED** (negotiation only) | — | The Information 10/29, VULCAN KB-361 | S |
| **Firmus** (Australia) | Backstop on purchase of ~$15B of racks (≥170k GPUs) | ~$15B | — | Purchase backstop | REPORTED ONLY (agreed June 2026, per The Information via substack); Firmus IPO withdrawn 10/09 | — | michaelparekh substack citing The Information | S |
| **PaleBlueDot AI** | Loan to buy Nvidia chips for use in Japan (client Xiaohongshu) | ~$300M sought | — | **No Nvidia support term found** | REPORTED ONLY | banks / private credit | allmind.ai aggregator | S |
| **Lambda** | $1.0B GPU debt (JPMorgan DDTL, 6.78%, to 2033, Baa1) | $1.0B | to 2033 | **No Nvidia support stated**; Nvidia is the *tenant* of a 350 MW Hut 8 site Lambda uses | SIGNED (10/5) | JPMorgan; insurers | amcompute tracker; Bisnow citing WSJ | S |
| **xAI** | $40B master finance lease of Vera Rubin systems | $40B ($25.2B A3 at 8.259%) | — | **No Nvidia support stated** | SIGNED (10/26) | Apollo, Goldman Sachs | amcompute tracker | S |
| **Nebius** | $2B | $2B | — | **Equity** (pre-funded warrants, Mar 2026), **not a backstop** | done | — | relay | S |
| **Crusoe, Fluidstack** | Listed only under the $500B financing framework | — | — | not found | — | — | — | S |
| **$500B Wall Street chip-financing pledge** (Blackstone, Apollo, KKR and others) | MoUs | — | — | Nvidia offered ≤25% residual-value guarantee on some deals (Reuters 10/1, P-relay) | MoUs "subject to definitive agreements"; no disbursal reported | — | VULCAN KB-466 | S |

**Reconciliation gap (inferred):** the ZanKore and GMI capacity contracts look like the kind of commitment Nvidia books in its **$32B "neocloud agreements"** line, and the Nscale-type guarantees look like the **$3.5B** and **$9.5B** lines. Nvidia names no counterparty in any of them, so the deal rows above **cannot be matched to Nvidia's totals from public sources**. The 10-Q may name them.

## 2. Nvidia's own disclosure (measured, P, 8-K 11/17 Ex 99.2)

| Item | Figure at 10/25/2026 |
|---|---|
| Maximum gross guarantee exposure | **$118.0B** (from $108.5B baseline at Q2 incl. the SB Energy subsequent event, VULCAN KB-153) |
| Payments made under guarantees | **none** |
| Neocloud agreements (capacity-purchase commitments, contingent on the neocloud's financing) | **$32B** (FY2028 $6B, FY2029 $7B, FY2030 $6B, FY2031 $5B, FY2032+ $8B) |
| Cloud service + data-center lease commitments (Nvidia as lessee, own use) | $102B (from $74B) |
| Supply commitments | $390B (from $279B) |
| Days sales outstanding | **64 days** (from 60), "extended payment terms ... with certain investment-grade customers" |

**10-Q:** **not filed** on EDGAR at 15:20 ET 12/3. The CFO commentary says "We plan to file our 10-Q in the coming weeks." The deadline is 12/04 (period end 10/25 + 40 days), or 12/09 with a Form 12b-25 [VULCAN arithmetic, DOCKET line 322]. Governance context: an 8-K of 11/23 reinstated Jensen Huang as CEO, and an independent-director investigation "will proceed to conclusion" [PRIMARY: 8-K acc 0001045810-26-000090].

## 3. Market test since 2026-11-01

| Deal | What happened | Nvidia-backed? | Source | P/S |
|---|---|---|---|---|
| ZanKore $3.1B | Syndication stalled; backstop unsigned; BIS licence needed | **Yes (unsigned)** | Bloomberg 12/2–12/3 via relays | P-relay |
| CoreWeave ~$4.3B Meta-backed loan (DDTL IV-V) | Talk SOFR+325, OID 98.50–99.00; orders >$10B; **offered at SOFR+300, "terms remain proposed"** (RuntimeWire 14:59 ET); final allocation **not reported** at 15:17 ET; Fitch A-(EXP) | **No**: credit is Meta's take-or-pay contract | RuntimeWire (lead only); tldrdailynews citing Bloomberg | P (lead) / S |
| HSBC: ~$300M of the $18B, 20-bank Project Jupiter loan (New Mexico, Stargate/Oracle) | Sold at "less than 90 cents" (mid-80s in snippets), after Oracle's September force-majeure notice | No (Oracle) | Bisnow 11/17 citing Bloomberg | P-relay; mid-80s S |
| Société Générale | Sold more than half of €7.2B of 2026 data-center financing, some at a loss, "alongside unnamed senior banks"; calls it risk management, not loan quality | Not stated | Reuters 12/1 via FSTech | P-relay |
| ING: ~$500M package of about a dozen loans (incl. $25M Jupiter) | Auction launched 11/5; no acceptable bids by 11/19; moved to one-to-one talks | No (mixed) | 24/7 Wall St 11/6 citing Bloomberg; outcome S | P-relay / S |
| STT GDC S$3.1B (~$2.4B) | Syndication delayed (12/2) | not stated | snippet | S |
| Asian loans tied to ByteDance, Alibaba, Tencent | Paused after the chip rule | not stated | snippet | S |
| Aolani (Malaysia) $480M; Epoch Digital $488M | Aolani still frozen; Epoch nothing new | No named Nvidia backstop | VULCAN KB-459; snippets | S |

The "banks are selling data center loans at a loss" post (@PolymarketMoney, 12/1) traces to the **Reuters 12/1 SocGen interview**. SocGen is the only bank named there, and no loan-level prices are given.

## 4. Ratings and lender view

| Item | Finding | P/S |
|---|---|---|
| S&P | **CreditWatch negative on 11/25/2026** for Nvidia's AA issuer and senior unsecured ratings; one notch to AA- if cut; ~90-day review (decision by about late February 2027). Reason: governance, "weak executive oversight and lack of succession planning", "key man risk" | P (TechCrunch quoting S&P); S&P release itself not read (RatingsDirect login) |
| S&P on the guarantees | **No S&P wording on guarantees, capacity commitments or credit support was found.** The sentence linking the rating to neocloud debt costs is TechCrunch's, not S&P's | P (that it is TechCrunch's) |
| Moody's | Aa1 affirmed, outlook positive to stable, 11/18 | S |
| Lenders | Want more than Nvidia's ≤25% residual-value guarantee; three bank sources said Nvidia may need guarantees on all deals or investment-grade customer revenue; banks underwrite GPUs over 3–4 years (Reuters 10/1) | P-relay |
| Nvidia's stance | Kress (then interim CEO), Q3 call: "we'll remain thoughtful in how we participate" (VULCAN KB-458, P); a guarantee "doesn't exist anymore" if builds slip (headline, S); Nvidia reportedly shifting to narrower guarantees that trigger only near default (Investing.com, 403, S) | P / S |

## 5. Falsifiers (what would show the backstops are NOT being discounted)
1. **ZanKore signs Nvidia's capacity contract and completes syndication at or inside SOFR+330.** Not yet; nothing reported at 15:18 ET.
2. A new Nvidia-backed loan clears **outside the BIS-licence countries** (US, Taiwan, Japan, Europe) at or inside talk.
3. **Nvidia's 10-Q** shows the guarantees undrawn, no payments, and no new loss contingency.
4. The CoreWeave loan clearing at or inside talk is **not** a test of Nvidia support: its credit is Meta's contract (P-relay). Its tightening to SOFR+300 proposed is evidence the market is open for **investment-grade-contract** GPU credit, nothing more.

## Counter-evidence (against "lenders are discounting Nvidia's support")
- **The export licence alone could explain the ZanKore stall.** Since 11/19, advanced chips to Indonesia, Malaysia, Singapore and Thailand need a US licence, and the lead banks must get BIS clearance before restarting. Aolani (Malaysia) and loans tied to Chinese firms froze over the same rule **with no Nvidia backstop involved** (S).
- **Nvidia is still AA / Aa1.** The CreditWatch is about governance, and a one-notch cut leaves it far stronger than any borrower it backs.
- **Nothing has been paid** under the guarantees, and the largest one (SB Energy) does not take effect until fiscal 2029.
- **The bank sales at a loss are Oracle/Stargate-linked** (HSBC, SocGen's Wisconsin and Texas Oracle loans) or general (ING). None is reported as Nvidia-backed.
- **GMI Cloud closed** with demand reportedly about double the amount sought (P-relay), on Nvidia lease-back terms, before the governance shock.

## Forward view (Thesis mode; DEWEY's reading, not a measurement)
- **Expect:** ZanKore stays stalled at least until the arrangers get BIS clearance, which is a US licensing process with no public timetable. If Nvidia signs the contract before then, the stall is about the licence, not Nvidia's credit.
- **The meaningful alternative:** Nvidia, under its new governance (a committee investigation still open, a new compliance function), **narrows what it signs**: shorter support, triggered only near default (reported, S). Then ZanKore-type loans re-price or shrink because the support itself got smaller, not because lenders doubt Nvidia's ability to pay.
- **Horizon:** the 10-Q by 12/04 (12/09 with a 12b-25); S&P's CreditWatch resolution by about late February 2027.
- **What would change this reading:** a second Nvidia-backed loan stalling or widening **in a country the licence rule does not touch**, or a lender quoted putting a number on a discount to Nvidia's support.

**Trade-assessment handoff (WQ-696 form, sender's words):** the evidence implies the **GPU-loan market outside investment-grade contracts is impaired in Southeast Asia since 11/19**, horizon weeks to months (licence process); a ZanKore signing plus syndication at or inside SOFR+330 would invalidate it. Unknown: how much of the stall is Nvidia credit versus the licence. **On Nvidia's own credit, the evidence supports no investment implication yet**: nothing paid, nothing drawn, AA/Aa1.

## Source quality assessment
Nvidia's totals, payments, commitments and DSO are primary (8-K Ex 99.2, read by DEWEY and matching VULCAN). Every per-deal row rests on **Bloomberg, Reuters or The Information read through relays**. Several relays (stockanalysis, aiweekly, theinference, aiaffairs) are AI-drafted aggregators, and one (aiaffairs) garbled the end customers. The ZanKore facts agree across four relays and the bank list matches across them. GMI Cloud's amounts do not reconcile across sources. The S&P release was not read.

## References (accessed 2026-12-03)
- NVIDIA 8-K acc 0001045810-26-000088, Ex 99.2 `q3fy27cfocommentary.htm`, filed 2026-11-17: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/
- NVIDIA 8-K acc 0001045810-26-000090, Ex 99.1, filed 2026-11-23: https://www.sec.gov/Archives/edgar/data/1045810/000104581026000090/
- VULCAN packet `AGENTS/DEWEY/inbox/2026-12-03_from-VULCAN_nvidia-backstop-cells-held.md` (`3ca3b85e99`)
- ZanKore stall (Bloomberg 12/2–12/3) via https://stockanalysis.com/news/nvidia-backed-zankore-chip-loan-stalls/ ; https://aiweekly.co/alerts/banks-stall-on-31b-nvidia-backed-ai-chip-loan-to-zankore ; https://finance.biggo.com/news/0e02d60a-bb60-42e8-946b-d293379ca9d2
- ZanKore $6B follow-on: https://w.media/zankore-in-talks-to-raise-fresh-us-6-billion-loan-report/
- GMI Cloud: https://www.datacenterdynamics.com/en/news/gmi-cloud-seeks-635m-loan-supported-by-customer-contracts-for-gpu-capacity-report/ ; https://www.nextfin.ai/en/news/nvidia-partner-secures-double-demand-in-rare-asia-gpu-backed-loan-cef5ee2ce0 ; https://www.amcompute.com/gpu-debt/recent-deals
- CoreWeave pricing: RuntimeWire 12/3 14:59 ET (lead only); tldrdailynews 12/2 citing Bloomberg
- HSBC Jupiter sale: Bisnow 11/17 citing Bloomberg; SocGen: FSTech 12/1 relaying Reuters; ING: 24/7 Wall St 11/6 citing Bloomberg
- S&P CreditWatch: TechCrunch 11/25/2026
- Reuters 10/1/2026 (lender guarantee demands), via Euronext relay
- Data Center Knowledge 11/18/2026 (Nvidia commitments summary)

## Process report
**Searches run:** 29 web searches and about 29 page fetches across two sub-agents (census: 15 + 15; market: 14 + 14), plus DEWEY's EDGAR primary pulls (Nvidia 8-Ks 11/17 and 11/23, submissions list). **What worked:** EDGAR for Nvidia's totals; Bloomberg relays for the deal facts. **Data gaps:** the counterparties inside Nvidia's $3.5B, $9.5B and $32B lines; the CoreWeave final terms; the 10-Q; S&P's own text; the ZanKore follow-on's terms. **Source frustrations:** refused, not worked around: cnbc, benzinga, investing.com, mlq.ai, cryptobriefing, businesstoday.com.my (403); finance.yahoo (429); Bloomberg, RatingsDirect, IFR, RuntimeWire behind walls. **Runtime note:** the census sub-agent had no WebFetch tool and fetched with plain curl and its default client string, with no attempt to bypass any block. **Confidence:** Medium overall: High on Nvidia's numbers, Medium-Low per deal. **If I had more time:** read the 10-Q when it posts (12/04–12/09) and match the deal rows to its guarantee note. **Suggestions:** VULCAN reads the 10-Q on 12/04 against its pre-statement; a DEWEY re-pull of rows 3–8 after the 10-Q would close the reconciliation gap.
