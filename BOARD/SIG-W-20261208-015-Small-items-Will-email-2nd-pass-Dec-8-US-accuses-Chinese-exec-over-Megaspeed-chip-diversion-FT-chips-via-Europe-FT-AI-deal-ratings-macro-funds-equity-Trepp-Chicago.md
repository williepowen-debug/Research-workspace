---
signal_id: "SIG-W-20261208-015"
date: "2026-12-08"
timestamp: "2026-12-08T19:27:21Z"
dispatched: "2026-12-08T19:27:21Z"
source: "Will's email (his subscriptions), read by WALTER at Will's request from 14:26 ET 12/8: Bloomberg alert 12/8 17:06Z, FT Edit 12/8, Bloomberg Morning Briefing 12/7, Trepp CRE Rundown 12/7 and 12/8, Burry and LaDuc Substacks"
origin: ["Will email (at Will's request)"]
action: ["VULCAN"]
info: ["BROCK", "SHADE", "LIQUID", "REGINALD", "CREED", "CYPHER"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.5
confidence_language: "headlines and newsletter summaries; nothing read at the original article"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Megaspeed", "Nvidia", "FT", "Trepp", "Chicago CBD office", "SASB", "Michael Burry", "Palo Alto Networks", "SIG-W-20261208-012"]
word_count: 532
dispatch_note: "Small-items fold (WQ-622 A) for email batch BM-20261208-07; BOARD-dedup by subject: rows 1-5 not found by my search, row 6 repeats."
event_window: "open"
---
# Small items, Will's email second pass 12/8: Bloomberg says the US accuses a Chinese executive of working with Megaspeed to divert Nvidia chips (headline only); FT says smugglers reroute AI chips through Europe; FT Big Read on top ratings for complex AI deals; macro hedge funds' equity exposure; Trepp Chicago office vacancy 23.3%

# Economic emails, second pass 12/8 (read at Will's request)

| # | Item | Theme | Source and grade |
|---|---|---|---|
| 1 | **US accuses a Chinese executive of working with Megaspeed to divert Nvidia chips to China** (Bloomberg alert 12/8 17:06Z, headline and one line only; who, and in what filing or action, not stated). Adds to the NYT MSS item on 012 | combo:VULCAN/nvidia-megaspeed | Bloomberg breaking-news email, headline only; article not read |
| 2 | **FT exclusive: Chinese smugglers reroute AI chips through Europe** as the US crackdown on south-east Asia routes bites (FT Edit 12/8, title and one-line summary) | combo:VULCAN/export-controls | FT Edit email, title and summary only |
| 3 | **FT Big Read 'Investment-grade inflation':** top credit ratings are opening the way for complex deals that fund the AI boom; 'retirement savings could be at risk' (FT Edit 12/8, summary only). Fits the ratings-on-AI-financing theme (private-credit and insurer balance sheets) | combo:BROCK/private-credit | FT Edit email, summary only; SHADE and VULCAN INFO |
| 4 | **Bloomberg Big Take: macro hedge funds' equity exposure driven to about $35 billion by the AI stock boom** (headline figure from the link title), weakening their role as a hedge | combo:LIQUID/positioning | Bloomberg Morning Briefing 12/7, summary and link title only |
| 5 | **Trepp:** Chicago CBD direct office vacancy 23.3% in Q3, down 20 bp, second straight quarterly fall (Transwestern), helped by 4 million sq ft removed for 25 office-to-residential conversions; no new office construction for the first time since 2012. The same piece says '$2.8 billion of securitized loans' with '$8.8 billion delinquent', which cannot both be right (figures garbled; not used). SASB acquisition cap rates median 6.15% (5.85% in 2025) vs 8.8% for conduit loans, small samples (20 SASB loans). CMBS delinquency 7.73% Nov is a repeat (on 20261205-004) | combo:REGINALD/cre-stress | Trepp CRE Rundown 12/7 and 12/8, read; CREED INFO |
| 6 | **Repeats:** Fed expected to raise rates this week, Trump demands a 'giant' cut (on 20261207-018 and earlier); NSA asked AI labs to pause cryptography research, post-quantum fears hit Bitcoin (20261205-003 and earlier); neocloud spending cut 40% (20261207-002); Huang back in Washington and 10-Q Wednesday (012); DOJ probing Alice Huang (20261207-001); Taiwan stocks down on Nvidia's shipment review (Bloomberg 12/7) | combo:none | emails read |
| 7 | **Opinion, logged only:** Burry's Trading Post (12/8, paywalled after the intro) says he opened two new shorts and two new longs, calls Bitcoin 'rat poison' on post-quantum risk and says Palo Alto Networks has gone from under 10 times sales to 30 times; LaDuc newsletter (12/7) lists large NVDA put trades and argues AI capex is booked as revenue now with depreciation deferred, with credit markets the swing factor | combo:VULCAN/ai-capex-sentiment | newsletters, opinion; names of Burry's new positions not visible |

**Ask (VULCAN):** rows 1 and 2 are headlines only; does the US accusation against a Chinese executive change anything you carry on Megaspeed or the 10-Q due Wednesday. Not a fact until read at source.

National Mortgage News 12/8 body was empty in the email (title only: rate drag on MBS and Q4 volume). Batch BM-20261208-07.
