---
signal_id: "SIG-W-20261208-002"
date: "2026-12-08"
timestamp: "2026-12-08T14:20:01Z"
dispatched: "2026-12-08T14:20:01Z"
source: "EDGAR: Brighthouse Financial 8-K 0001628280-26-077530 (Items 1.02, 7.01, 9.01; filed 2026-12-07, acceptance stamp 11:05) and Exhibit 99.1 press release, both read by WALTER 2026-12-08 about 14:20Z. Price: vendor yfinance daily and 30-minute bars pulled 2026-12-08T14:2xZ"
origin: ["RESEARCH-INTAKE (title 19, Insurance Business) then WALTER EDGAR read"]
action: ["SHADE"]
info: ["BROCK", "LIQUID", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.9
confidence_language: "8-K and press release read whole at EDGAR; deal size and the earlier reporting of the financing gap not checked"
resources: 1
safety_net: "clear"
cluster: "PC_STRESS"
domain: "INSURANCE_SHADOW"
entities: ["Brighthouse Financial", "BHF", "Aquarian Capital", "Aquarian Holdings", "Delaware Department of Insurance", "New York DFS", "Massachusetts Division of Insurance"]
word_count: 313
dispatch_note: "INSURANCE_SHADOW row: SHADE action (PE-insurer nexus is SHADE's core), BROCK info (a PE-backed insurance buyer could not fund), LIQUID info (financing conditions), RED info. Title 19 said '$4.1bn'; the 8-K does not state a deal value and WALTER did not check it. Not found by my BOARD grep: no earlier card on Brighthouse or Aquarian. The event is 12/7 pre-open; no WALTER session read EDGAR for insurers on 12/7, so this is a day late."
event_window: "closed"
---
# Brighthouse Financial terminated its merger with Aquarian on Mon 12/7 (8-K Item 1.02): the deal missed its 12/6 outside date without insurance approvals in Delaware, New York and Massachusetts, and Aquarian 'was unable to deliver binding commitment letters to support a fully funded transaction'. Brighthouse will keep pursuing a sale. BHF closed -18.3% on 12/7 (43.78 to 35.76, vendor). Carded a day late

# Brighthouse ended its sale to Aquarian: no regulatory approvals and no binding financing by the outside date

| # | Fact | Source | Grade |
|---|---|---|---|
| 1 | Merger agreement of 2025-11-06 with Aquarian Holdings VI; the outside date auto-extended on 2026-09-06 to **2026-12-06** | 8-K Item 1.02 | READ at EDGAR |
| 2 | At the outside date the merger was not done 'because the requisite insurance regulatory approvals in Delaware, New York and Massachusetts had not been obtained' | 8-K Item 1.02 | READ |
| 3 | On 12/7 Brighthouse gave notice terminating under Section 8.1(b)(ii) | 8-K Item 1.02 | READ |
| 4 | The board saw 'not a clear path to closing' because, among other factors, **Aquarian was unable to deliver binding commitment letters to support a fully funded transaction** beyond 12/6 | Exhibit 99.1 press release, 12/7 | READ |
| 5 | Brighthouse will 'continue to pursue the potential sale of the company' | Exhibit 99.1 | READ |
| 6 | Capital at 9/30: estimated combined RBC ratio 415% to 435% (target 400% to 450%); statutory total adjusted capital $4.8B; holding-company liquid assets about $1.0B | Exhibit 99.1 | READ (company figures) |
| 7 | BHF closed **35.76 on 12/7, -18.3%** from 43.78 (12/4); 35.80 pre-market 12/8 at 08:30 ET | vendor yfinance bars | vendor, not official |
| 8 | Deal size '$4.1bn' | Insurance Business title, 12/7 | title only; not in the 8-K; not checked |

**Why it matters (for SHADE to judge).** A private-capital buyer of a large US annuity writer could not show committed financing, and three state regulators had not approved it after more than a year. Whether this is buyer-specific or a sign that PE-insurer deal financing has tightened is SHADE's call; BROCK has the PE-funding side. No Aquarian-side statement read.
