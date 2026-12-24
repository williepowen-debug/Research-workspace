---
signal_id: "SIG-W-20261224-015"
date: "2026-12-24"
timestamp: "2026-12-24T20:40:20Z"
dispatched: "2026-12-24T20:40:20Z"
source: "Nvidia 10-Q filed 2026-12-09; Broadcom 10-K filed 2026-12-16; both read 2026-12-24"
origin: ["SEC EDGAR"]
action: []
info: ["VULCAN", "BROCK", "LIQUID", "CARL", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "event"
confidence: 0.9
confidence_language: "figures and labels read at both filings; the comparison and its implication are WALTER's reading"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nvidia", "Broadcom", "OpenAI", "SB Energy"]
word_count: 527
dispatch_note: "Compares 20261222-024 with 20261224-013."
event_window: "open"
---
# Nvidia's $118.0B and Broadcom's $72B of customer guarantees measure different losses: rent on sites against leftover value of racks; $105B of Nvidia's rests on one OpenAI site

**Nvidia's $118.0B and Broadcom's $72B are both called maximums, but they do not measure the same loss.** Do not add or rank them without adjusting. Follows 20261222-024, 20261224-013 and 014.

| | Nvidia, 10-Q filed Dec 9 | Broadcom, 10-K filed Dec 16 |
|---|---|---|
| Label | "maximum gross exposure related to our guarantees" | "maximum potential liability under the RVGs is capped at" |
| Total | **$118.0B** at Oct 25: $105.0B SB Energy, $9.5B power and systems, $3.5B neocloud land, power and shell | **$43B** (October program) plus **$29B** (June program); the $72B sum is WALTER's |
| What is guaranteed | mostly rent on land, power and buildings; some GPU systems | the leftover value of leased AI racks |
| What triggers a payment | the partner defaults on its payments | the lessee defaults **and** the racks are worth less than the guaranteed share of what is owed (72.5% and 85%) |
| Asset value reduces the bill? | not in the total; Nvidia may take over the lease or systems | yes, resale or re-lease value is subtracted first |
| In force now | the SB Energy part starts only as leases begin, after financing and construction | $1.5B at Nov 1, all from the June program; no October racks were deployed yet |
| Runs off over | five to 20 years as partners pay | peaks: $28B by fiscal Q3 2027 and $40B in fiscal Q2 2028 |
| Named customer | OpenAI affiliate, on the $105B | not named in the note |
| Paid so far | nothing | no triggering event |
| Cushion | $712M escrow on the $3.5B part; OpenAI has agreed to indemnify certain losses | resale or re-lease of the racks, including resale to the seller at a fixed price under certain conditions |
| Can the customer borrow the rent from the guarantor? | not stated in the passages read | yes, October program: the lessee may give Broadcom up to **$42B of convertible notes** solely to fund its lease payments; none issued at Nov 1 |

**What it suggests:** Nvidia's exposure is larger, longer and about 89% tied to one customer's site ($105.0B of $118.0B). Broadcom's is smaller, but it peaks sooner and depends on the resale price of used AI hardware, which would probably fall at the same time as a big customer failed. That last point is WALTER's reasoning, not either filing's. If the notes were used, a customer short of cash would owe Broadcom more just as the guarantee became more likely to be called.

**For a trade assessment (TERRY):** the evidence implies that chip suppliers now carry some of their customers' credit risk, most visibly from mid-2027 to spring 2028 (Broadcom's fiscal Q3 2027 and Q2 2028). It would be invalidated if the programs shrink, if third parties take the first loss, or if the caps never fill. Unknown: who Broadcom's lessee is, the racks' resale value, and how rating firms count Broadcom's caps. **Any rating effect on Broadcom is UNVERIFIED.**

**VULCAN:** information for the review you already owe on 013. No new question.
