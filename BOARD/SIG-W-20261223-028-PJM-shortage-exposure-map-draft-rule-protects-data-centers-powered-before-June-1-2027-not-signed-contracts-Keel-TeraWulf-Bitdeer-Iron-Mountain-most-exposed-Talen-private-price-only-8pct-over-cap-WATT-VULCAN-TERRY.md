---
signal_id: "SIG-W-20261223-028"
date: "2026-12-23"
timestamp: "2026-12-23T23:51:54Z"
dispatched: "2026-12-23T23:51:54Z"
source: "PJM IRAS deck 2026-12-14 and fact sheet; SEC filings of Talen, Vistra, Keel, TeraWulf, Iron Mountain and others; three WALTER helper reports 2026-12-23"
origin: ["PJM Interconnection", "SEC EDGAR"]
action: ["WATT", "VULCAN", "TERRY"]
info: ["BROCK", "CREED", "LIQUID", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "analysis"
confidence: 0.75
confidence_language: "PJM draft, Talen and Vistra filings, and key Keel, TeraWulf and Iron Mountain figures read at source by WALTER; other rows one helper read; ranking is judgment"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["PJM Interconnection", "Keel Infrastructure", "TeraWulf", "Bitdeer", "Iron Mountain", "Digital Realty", "Talen Energy", "Vistra", "Constellation Energy"]
word_count: 934
dispatch_note: "Will request 18:35 ET. Builds on 20261222-016, 20261222-019, 20261223-012."
event_window: "open"
---
> ⚠️ **CORRECTED 2026-12-24 → `SIG-W-20261224-005`:** TeraWulf's exposure is UNKNOWN (its Kentucky utility supplies itself outside the auction); Digital Realty's own remaining spend is $1.94B, not $3.2B (all partners); Keel puts both substations in 2027. Direction: WEAKENS the ranking below Keel. The June 1, 2027 line and Talen ownership HOLD (WATT).

# PJM shortage, who is exposed: PJM's draft would protect data centers powered before June 1, 2027, not signed contracts; Keel, TeraWulf, Bitdeer and Iron Mountain rank highest; the one private power price found is only 8% over the auction cap

# Who is exposed to PJM's power shortage: PJM's draft protects data centers by the date power flows, not by a signed contract. First pass, researched on Will's word (18:35 ET)

## The line, read by WALTER at PJM's Dec 14 deck (slides 3, 4, 9, 10, 12)

| New large load | Treatment under the DRAFT |
|---|---|
| In service before **June 1, 2027** | Status quo; later added MW at the same site count as new |
| In service June 1, 2027 to about Q3 2029, utility study and agreements complete by Jan 1, 2028 | Interruptible, **unless it brings its own NEW capacity, and only once that plant runs** |
| After that, through "Fast Energization" | Must choose firm (own new capacity) or non-firm service |

- **Status: a draft.** Filing tentatively end of January. FERC rejected the August version on Oct 9.
- Interruptible means cut at an early emergency stage, before demand-response customers. Not a shutdown. Frequency UNKNOWN.
- **Inference:** power bought from an existing plant would not count as new capacity. That would leave deals such as Amazon's at Beaver Valley as supply and price cover, not priority.
- **Summer 2027 outage areas are named: BGE, Pepco and Dominion** (PJM fact sheet dated Dec 1 by its filename, read). Data centers go to backup generators first only if the Energy Department issues an order.

## Exposed: ranked by share of growth riding on new PJM power (shares are helper arithmetic on unlike bases)

| # | Name | New PJM power | Dates | What rides on it | Against |
|---|---|---|---|---|---|
| 1 | **Keel (KEEL, ex-Bitfarms)** | 460 of 478 MW secured; 350 MW is "contracted firm" at Panther Creek, PPL | 50 MW end-2026, 300 MW end-2027 | $1,046M convertibles; no signed lease | firm contracts gain value if newcomers are frozen; $780M cash |
| 2 | **TeraWulf (WULF)** | 1,000 MW Muskie, Kentucky Power | Q4 2028, 2029 | $360.7M letters of credit posted | none of its signed leases is in PJM |
| 3 | **Bitdeer (BTDR)** | 870 of 1,373 MW pipeline, Ohio | Clarington undated; Weathersfield Q4 2028 | no tenant at either | early stage |
| 4 | **Iron Mountain (IRM)** | 128 MW in Virginia due 2028 | Q1 to Q3 2028 | $1.70B expected cost; 96 MW not pre-leased | data centers about 14% of revenue |
| 5 | **Digital Realty (DLR)** | 390 MW N. Virginia, 85% leased | average Q4 2027 | $3.2B still to spend | 876 MW already running there |
| 6 | **Nebius (NBIS)** | Pennsylvania campus to 1,200 MW | first phase late 2027 | growth, not the Microsoft contract | Vineland is off-grid; its delay is not PJM's |
| 7 | CoreWeave | about 7% of contracted power at most | mid-2027 | up to $6B announced | small share |
| 8 | Cipher | 200 MW Ohio, about 6% | Q4 2027 | no lease found | small share |

**Cannot be ranked:** Amazon, Microsoft, Alphabet, Meta, Oracle, Equinix, QTS and other private owners. Their filings do not disclose PJM share. Exposure UNKNOWN, **not cleared**. **No PJM site found:** Galaxy, IREN; Core Scientific and Applied Digital with small caveats.

## Protected or helped

| Name | Why | Against |
|---|---|---|
| **Constellation** | 18,625 MW cleared Dec 22; looks to hold the most unsold nuclear (inference) | must sell 4.4 GW; no free-MW figure given |
| **Talen** | Only owner that clearly moved after the result (about +3.8% to Dec 23) | sold about $1.5B of 2027 to 2029 capacity income for $1.3B |
| **Vistra** | Amazon 1,872 MW for 20 years from Jan 1, 2027 (8-K, read) | with Meta's 2,176 MW, **all existing PJM nuclear is sold**; gas and coal remain |
| Data centers already running | status quo under the draft | added MW are exposed |
| Williams, Bloom, Caterpillar | on-site power, the way around the queue | mostly press; PJM share small or undisclosed |

**The evidence against the easy generator trade.** The one private price found: Talen's Guernsey plant, 750 MW for seven years at about $100M a year (8-K, Nov 12, read), **about $365 per MW-day, 8% over the $337.83 cap**. Capacity only, and signed before the auction. Owners except PSEG had risen 13% to 24% from Dec 11 to 21; so had unrelated AI names. Two thin sessions prove nothing about cause.

**For WATT:** Guernsey and Waterford, on KB-WATT-287's plant list with AEP inferred as buyer, are Talen's; it sold their 2029/30 capacity on Nov 9 to an unnamed "investment grade counterparty". AEP still unconfirmed.

## Helper odds by Dec 31, 2027 (judgment, unscored)

FERC approves mandatory interruption: **50%**. FERC lets PJM refuse load outright: 7%. A named contracted PJM site of 100 MW or more slips and blames the grid or utility: 55%.

**Dates:** Jan 12 and 20 PJM meetings; Jan 29 ruling asked on the backstop purchase; end of January filing; **June 1 the line**.

**No company was found blaming PJM, Dominion or AEP for a missed date.** This maps who would be hit, not who has been.

**ACTION WATT:** confirm or correct the reading of the June 1 line on slide 10, and the Talen ownership. **ACTION VULCAN:** correct the ranking and fill the hyperscaler gap if you can. **ACTION TERRY:** weigh the Guernsey price and Vistra's sold nuclear against `LOOK-VST-FEB155165-DEC22`; nothing here is a trade proposal. **By:** each desk's next session. Reports: `AGENTS/WALTER/research/2026-12-23_pjm-exposure/`
