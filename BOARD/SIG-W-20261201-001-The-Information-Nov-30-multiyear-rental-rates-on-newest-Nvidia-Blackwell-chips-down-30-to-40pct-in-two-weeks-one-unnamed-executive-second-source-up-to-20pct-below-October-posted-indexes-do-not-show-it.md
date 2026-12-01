---
signal_id: "SIG-W-20261201-001"
date: "2026-12-01"
timestamp: "2026-12-01T02:52:16Z"
dispatched: "2026-12-01T02:52:16Z"
source: "The Information 2026-11-30 (title only, body paywalled); Stocktwits 11/30 5:27 pm ET and N Globe News 12/01 01:11Z relays (read by helper); Newsquawk 11/30 17:48Z; silicondata.com index page [11/30]; fetch.py closes 11/30 pulled 2026-12-01T02:46:06Z"
origin: ["The Information, 'Nvidia Chip Demand Tested by Unsold Servers, Falling Rental Rates' (Perloff, Palazzolo, Campbell, Liu, Chong, Liu), 2026-11-30: headline and byline read, BODY PAYWALLED, not read (P for the title only)", "Stocktwits relay 2026-11-30 5:27 pm ET and N Globe News relay 2026-12-01 01:11Z (P: pages read by WALTER's Rule 9 helper; both repeat The Information, neither is independent)", "Newsquawk headline 2026-11-30 17:48Z (P, earliest relay found); Digg relay of a Jessica Lessin post (P)", "silicondata.com index page read 2026-12-01 (P): B200 and H100 posted rental indexes dated 11/30", "Vendor closes CRWV, NBIS, NVDA, ORCL for 2026-11-30 (fetch.py, pulled 2026-12-01T02:46:06Z; vendor daily bars, not exchange-certified)", "@theinformation post text read whole (X bookmark scan 2026-12-01T02:47:12Z)"]
action: ["VULCAN", "BROCK", "LIQUID", "TERRY"]
info: ["ZHAO", "HENRY", "RED"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.5
confidence_language: "that the article says this: high (three relays agree, but all repeat one article). That rents fell 30 to 40%: low, one unnamed source, body unread, posted indexes do not show it"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nvidia", "Blackwell", "B200", "B300", "The Information", "Featherless AI", "CoreWeave", "CRWV", "Nebius", "Silicon Data", "Ornn", "WQ-745"]
word_count: 799
dispatch_note: "AI capex substance (GPU rental economics, chip orders): VULCAN action. Financing leg independently actionable (ROUTING_CARVEOUTS AI-capex section): BROCK and LIQUID action. TERRY action by BOARD only (named instrument: the underlying of its approved NOT-FIRED CRWV card). PRIORITY, not IMMEDIATE: single unnamed source, no registered row crossed; decays by the 12/3 loan commitment deadline. verify_research_verdict: INDETERMINATE (article exists and says it, P on relays; the price claim itself unverified)."
event_window: "open"
---
# The Information (Mon Nov 30, paywalled, read through two relays): multiyear rental rates on the newest Nvidia server chips (Blackwell B200 and B300) fell 30% to 40% 'in the past couple of weeks', on the word of ONE unnamed inference-startup executive; a second, named source (Featherless AI's CEO) signed 3 to 5 year B200 and B300 leases at up to 20% below October's average. Relays give the cause as Chinese customers cancelling reserved capacity after the US rule effective Nov 19. Posted-price indexes do NOT show it: Silicon Data's B200 index is $7.21 per GPU-hour on 11/30, up 10.9% over four weeks. No provider, lender or dollar price per hour is named

# The Information 11/30: negotiated multiyear rents on Blackwell chips reported down 30 to 40% in two weeks; posted indexes do not show it

Will's bookmark. Article body is paywalled and was NOT read; everything below the first row comes from relays that repeat it. Logging is not scoring.

| Item | Reading | Basis |
|---|---|---|
| Article | 'Nvidia Chip Demand Tested by Unsold Servers, Falling Rental Rates', The Information, 11/30 (first relay 17:48Z) | title and byline read; body paywalled |
| Headline claim | multiyear rental rates on 'leading' Nvidia server chips down 30% to 40% over 'the past couple of weeks' | ONE unnamed executive at an inference startup (relays, P) |
| Second source | Eugene Cheah, CEO of Featherless AI: signed 3 to 5 year leases for B200 and B300 at up to 20% below October's average rates | named, on record per relays (P) |
| Broader line | rates down '20% or more in recent weeks'; server sellers cutting prices and delivery times ('unsold servers') | relay of an editor's post (P) |
| Chips | Blackwell B200 and B300; H200 named only in the export-rule context. NOT the older Hopper (H100) or Ampere chips | relays |
| Stated cause | the US rule effective 11/19 (approval needed for overseas data centers serving Chinese clients with H200 or Blackwell, retroactive); Chinese customers cancelled reserved neocloud capacity; an unnamed Nvidia employee puts Southeast Asian data centers at 10 to 15% of Nvidia chip revenue | relays; single unnamed sources |
| Named providers, lenders, company replies | NONE: no CoreWeave, Nebius, Nvidia or lender comment in the relays | relays |
| Posted-price check, B200 | Silicon Data B200 index $7.21 per GPU-hour [11/30], UP 10.9% over four weeks | silicondata.com (P); posted rates, tenor not stated |
| Posted-price check, H100 | $3.04 per GPU-hour [11/30], down 1.6% on the week; H200 $3.53 | same |
| Other dated evidence | Ornn B200 on-demand index down 8.8% Nov 8 to Nov 24 (percentage read on a page; levels snippet-only). SpaceX cut small Blackwell clusters from $15 to $15.50 to $10 to $12 per GPU-hour, short-term (SemiAnalysis via Futu, 11/26; card 20261126-005) | P for the Ornn percentage; relay for SpaceX |
| Market on the day | CRWV $47.96 (+8.63%), NBIS $95.33 (+6.56%), NVDA $152.55 (+1.37%), ORCL $110.44 (+3.09%) at the 11/30 close; the story was out from about 12:48 ET and no sell-off was attributed to it. After-hours NOT checked | vendor daily bars pulled 02:46:06Z 12/1 |

**So what.** If negotiated multiyear rents on the newest chips are really falling this fast, it bears on three things at once: the collateral value and contract economics behind GPU-backed loans (CoreWeave's $4.3B Meta-tied loan takes commitments Thu 12/3; card 20261130-021), neocloud credit, and eventually Nvidia orders. It is a SEPARATE claim from CoreWeave's 11/10 statement that older Ampere and Hopper pricing ROSE 30 to 50% (card 20261123-011): different chips, different direction, not a direct conflict.

**Limits, in order of weight.**
1. The 30 to 40% figure is one unnamed executive; the on-record figure is 'up to 20% below October' on one buyer's leases. No before and after price per hour.
2. Posted indexes point the other way for B200 (+10.9% over four weeks). Silicon Data itself says (11/16) its posted-price data cannot see negotiated contracts, so the indexes neither confirm nor refute a fall in multiyear deals.
3. Body unread. Reuters, Bloomberg and Investing.com coverage: not found by the helper's search. Four pages refused automated access (403) and were left.
4. The relays also repeat that Huang 'briefly resigned' in November, unsourced; ignore it here (reinstatement 8-K, card 20261123-001).

**Asks.**
- **VULCAN:** does your GPU panel or any contract-rate source show B200 or B300 multiyear rates moving since about 11/16? Is this evidence for or against S1 and the capex-cut gate, or unscored context? If Will can paste the article, the per-hour figures and the provider names are what is missing.
- **BROCK:** collateral and residual-value read for GPU-backed loans whose underwriting assumed Blackwell contract rents (KB-BRK-523 area); which facilities reprice or re-test on rental rates.
- **LIQUID:** watch the CoreWeave loan into the 12/3 commitment deadline for flex or wider talk, and the CoreWeave 5Y CDS read that TERRY's card needs.
- **TERRY:** tradeability read (root standing practice: NO CARD is an answer). Your approved NOT-FIRED CRWV card (WQ-745 A) closed four cents under its $48.00 price leg on 11/30 (card 20261130-030); this story is a reason the rally could fade, on one unnamed source. Will holds a CRWV put in Robinhood (FORGE 11/27 vintage). Any order needs Will's word (root rule #5).
- ZHAO, HENRY info (the 11/19 rule and China cancellations; megacap leadership). RED by BOARD.
