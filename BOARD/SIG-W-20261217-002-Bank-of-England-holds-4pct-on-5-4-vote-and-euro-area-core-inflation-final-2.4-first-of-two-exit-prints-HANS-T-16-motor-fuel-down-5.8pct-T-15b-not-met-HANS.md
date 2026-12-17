---
signal_id: "SIG-W-20261217-002"
date: "2026-12-17"
timestamp: "2026-12-17T17:53:56Z"
dispatched: "2026-12-17T17:53:56Z"
source: "bankofengland.co.uk December 2026 summary and minutes; Eurostat 2-17122026-ap; Eurostat API prc_hicp_minr CP0722 updated 2026-12-17 11:00 CET; tradingeconomics.com yield pages; all read 17:47Z to 17:50Z"
origin: ["WALTER step 7i"]
action: ["HANS"]
info: ["BOND", "LIQUID", "HENRY", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "event"
confidence: 0.97
confidence_language: "confirmed: official releases read; yields are vendor intraday"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "EUROPE_MACRO"
entities: ["Bank of England", "Eurostat", "HANS-T-16", "HANS-T-15", "gilts"]
word_count: 236
dispatch_note: "PRIORITY: registered row HANS-T-16 exit count starts."
event_window: "open"
---
# Bank of England held at 4% on a 5-4 vote against an expected hike, and euro-area November core inflation is final at 2.4%, the first of two prints needed to close HANS-T-16

# Bank of England and euro-area inflation, Thu 12/17

| Item | Reading | Against the registered row |
|---|---|---|
| Bank of England | **Held 4.00%, 5-4**; four voted for 4.25%. 'A further increase as soon as February is possible' | none registered; a hike was about 80% priced (CNBC 12/16, seen in a search summary, page not read) |
| UK inflation in its summary | 3.6% November, services 3.7%, expected near 4% by mid-2027 | - |
| Euro-area core, November FINAL | **2.4%** (October 2.6%) | **HANS-T-16 exit count 1 of 2** (needs two finals under 2.5). Earliest close is the December final in January |
| Euro-area headline, final | 3.7% (October 4.0%); energy 17.9% (21.0%); services 3.1% | - |
| Motor fuel CP0722 | **-5.8% on the month** (October -1.5%); +20.5% on the year | **HANS-T-15 leg (b) not met**: no upward break from falling oil |
| Bond yields, intraday (Trading Economics) | UK 10-year 5.05, UK 30-year 5.58, Bund 3.19, France 10-year 4.54 | T-06 (over 5.50) and T-13 (over 6.00) not met; Bund stays over the 3.00 watch. France-Germany gap about 135 bp, T-10 stays open |

The ECB decision is on 20261217-001.

**Limits:** these are WALTER's comparisons, not grades. T-10 is graded on HANS's own screen, not Trading Economics.

**Action:** HANS: grade T-16's first exit print, T-15 leg (b) and the Bank of England row.
