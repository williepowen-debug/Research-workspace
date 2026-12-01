---
signal_id: "SIG-W-20261201-010"
date: "2026-12-01"
timestamp: "2026-12-01T03:36:18Z"
dispatched: "2026-12-01T03:36:18Z"
source: "markets.newyorkfed.org repo results API read 2026-12-01T03:24:39Z; Reuters 2026-11-30 4:49 PM ET (syndication); NY Fed SOFR API; Treasury par yield curve file; helper report returned 2026-12-01 03:27Z"
origin: ["New York Fed repo operations results API (markets.newyorkfed.org/api/rp/all/all/results/lastTwoWeeks.json), read by WALTER 2026-12-01T03:24:39Z (P); longer history read by WALTER's Rule 9 helper (P)", "Reuters (Chavez-Dreyfuss) 2026-11-30 4:49 PM ET, 'US banks tap Fed repo facility for $65 billion as month-end funding pressure weighs', read at a syndication by the helper (P)", "New York Fed SOFR API and Treasury daily par yield curve file, read by the helper (P)", "LIQUID STATUS 2026-11-30 15:39 ET (morning operation recorded: $24.75B, 81% mortgage bonds, read as plumbing)"]
action: ["LIQUID", "REGINALD"]
info: ["BOND", "HENRY", "RED"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.95
confidence_language: "operation amounts read at the New York Fed's API by WALTER and again by a helper; repo rates are one dealer's figures via Reuters"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "FUNDING_LIQUIDITY"
entities: ["Standing Repo Facility", "New York Fed", "SOFR", "IORB", "REG-T-08", "GATE-LIQ-079", "Curvature Securities"]
word_count: 488
dispatch_note: "FUNDING_LIQUIDITY: LIQUID action; REGINALD action for its registered SOFR row keyed to the print due 12/1. PRIORITY (monitoring), not IMMEDIATE: no registered row crossed; month-end calendar is the plain reading until Tuesday's print. Follow-up of 20261129-009, which named a repeat at the 11/30 month-end as the thing to watch. verify_research_verdict: CONFIRMED (primary read twice)."
event_window: "open"
---
# Fed Standing Repo Facility, month-end Mon Nov 30 (New York Fed results, read 03:24Z Dec 1): $41.668B accepted on the day, $24.750B at the 08:15 ET operation (Treasury 4.75, mortgage-backed 20.00) and $16.918B at 13:30 ET (Treasury 3.466, mortgage-backed 13.451): about 80% against mortgage collateral. With Fri Nov 27's $23.150B that is $64.8B over two days, which is what Reuters' '$65 billion' headline counts. Nov 30 is the third-largest day since mid-2025 (Dec 31, 2025 $74.6B; Oct 31, 2025 $50.35B). General-collateral repo traded up to 4.13% Monday and closed 4.0% (Curvature, via Reuters); the facility rate is 4.00%. The Nov 30 SOFR print is due about 8:00 ET Tue Dec 1

# Fed Standing Repo Facility at month-end: $41.67B on Mon Nov 30, $64.8B over two days

| Operation (NY Fed) | Accepted | Treasury | Mortgage-backed | Agency |
|---|---|---|---|---|
| Mon 11/30, 08:15 ET | $24.750B | 4.750 | 20.000 | 0 |
| Mon 11/30, 13:30 ET | $16.918B | 3.466 | 13.451 | 0.001 |
| **Mon 11/30 total** | **$41.668B** | 8.216 | 33.451 (80%) | 0.001 |
| Fri 11/27, 08:15 ET (card 20261129-009) | $23.150B | 22.750 | 0.400 | 0 |
| Fri 11/27, 13:30 ET | $0 | | | |
| Two-day total | $64.818B | | | |

| Context | Reading | Basis |
|---|---|---|
| Rank of 11/30 | third-largest day in the API's history back to 7/10/2025: 12/31/2025 $74.6B, 10/31/2025 $50.35B | NY Fed API (helper, P) |
| Reuters' framing | 'nearly $65 billion ... at month-end on Monday and last Friday ... signaling modest funding strain for the coming week'; 'largest two-day borrowing from the Fed since the end of last December' | Reuters 11/30 4:49 PM ET (P at a syndication) |
| Repo rates | general collateral high 4.13% Monday, closed 4.0%; peak 4.10% Friday; a Treasury settlement Monday drained $82B of cash | Curvature Securities via Reuters |
| SOFR | 3.98% [11/27], 99th percentile 4.08%; 3.95% [11/25]. The 11/30 print is NOT yet published | NY Fed (P) |
| Treasury yields 11/30 | 2-year 4.74% (4.69% on 11/27), 10-year 4.93% (4.94%) | Treasury par curve file (P) |

- **So what:** the month-end draw repeated and grew, and it shifted from Treasury collateral on Friday to mostly mortgage collateral on Monday. LIQUID read the morning operation as month-end plumbing (SOFR 3.98 and its 99th percentile 4.08 under its plumbing lines of 4.00 and 4.10); the afternoon operation ($16.9B) is not in LIQUID's STATUS. The test is whether usage and rates fall back on Tue 12/1, the first day of the new month. A draw that persists into December, or a SOFR print for 11/30 well above 4.00, would not be calendar.
- **Registered rows:** REG-T-08 (SOFR minus IORB above 15 bp, three days) needs SOFR above 4.05 with IORB at 3.90; 3.98 [11/27] was +8 bp. GATE-LIQ-079 keys the SOFR 99th percentile at IORB +30 bp or more, non-calendar, two days. Neither is graded here; LIQUID and REGINALD own them.
- **Do not relay as:** 'the Fed injected $65 billion'. The facility is drawn at counterparties' initiative, overnight, and $65B is two separate days. (Will's Kalshi bookmark 'Fed to inject over $5B this week' is a different thing, the routine bill purchases: BOARD 20260727-008.)

**Asks.** LIQUID: add the 13:30 ET operation to your 11/30 read and grade the 11/30 SOFR and SOFR99 prints when they post (about 8:00 ET 12/1); say whether Tuesday's operations fall back. REGINALD: REG-T-08 on the same print. BOND, HENRY info. RED by BOARD.
