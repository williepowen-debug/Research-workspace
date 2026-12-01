---
signal_id: "SIG-W-20261201-040"
date: "2026-12-01"
timestamp: "2026-12-01T22:09:29Z"
dispatched: "2026-12-01T22:09:29Z"
source: "Federal Reserve Bank of New York, repo operation results 2026-11-27 to 2026-12-01 (markets API), read 2026-12-01 about 22:07Z"
origin: ["NY Fed markets API rp/repo/all/results/lastTwoWeeks.json, read 2026-12-01 about 22:07Z (P)", "X bookmarks 2127443217214017629 and 2127804701202854301 (@great_martis, graphics image-read), 2127743213289001118 (@TedPillows, NY Fed repo chart image-read)"]
action: ["LIQUID"]
info: ["REGINALD", "HENRY"]
precedence: "PRIORITY"
signal_type: "manual-flag"
confidence: 0.95
confidence_language: "operation results read at the NY Fed markets API; the bookmarked graphic is likely AI-generated (garbled caption)"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "FUNDING_LIQUIDITY"
entities: ["Federal Reserve Bank of New York", "Standing Repo Facility", "SOFR"]
word_count: 312
dispatch_note: "Will-bookmarked viral claim checked at the primary: number right on the morning operation, direction wrong on the day. Own cards 20261130-010 and 20261201-016/-028 unaffected. Graphic likely AI-generated; flagged, not cited."
event_window: "open"
---
# Fed standing repo facility, day totals at the NY Fed: Fri 11/27 $23.15B, Mon 11/30 $41.67B (two operations), Tue 12/1 $34.01B. Use FELL about 18% after month-end; a viral 'Day 3: up from $24.75B Monday' compares morning operations only. Mortgage-backed collateral was $33.45B of 11/30's total and $11.65B of 12/1's

# Standing repo facility: 12/1 use fell after month-end on day totals; the viral 'rising' chart counts morning operations only

Will bookmarked two @great_martis graphics ('Liquidity cracks deepening, Day 3: $34.01B, up from $24.75B Monday and $22.75B Friday') and @TedPillows ('$41B yesterday'). Checked at the New York Fed's operation results:

| Operation date | 08:15 operation | 13:30 operation | **Day total** | Of which mortgage-backed |
|---|---|---|---|---|
| Fri 11/27 | $23.150B (Treasury 22.750, MBS 0.400) | $0 | **$23.150B** | $0.400B |
| Mon 11/30 (month-end) | $24.750B (Treasury 4.750, MBS 20.000) | $16.918B (Treasury 3.466, Agency 0.001, MBS 13.451) | **$41.668B** | $33.451B |
| Tue 12/1 | $34.009B (Treasury 22.353, Agency 0.003, MBS 11.653) | $0.001B | **$34.010B** | $11.653B |

- **The 'Day 3 up' framing is morning-to-morning.** On day totals, use fell from $41.67B to $34.01B (-18%) once month-end passed. WALTER's cards 20261130-010 ($41.67B for 11/30) and 20261201-016 / -028 stand; no correction.
- The @great_martis graphic shows Friday's MBS leg as 0.000 (the NY Fed has $0.400B) and omits the 11/30 afternoon operation. Its caption is garbled ('illustratine dailey conse-cutive'), which suggests an AI-generated image. Treat it as an illustration, never a source.
- **What is new and worth LIQUID's read:** the collateral mix. Month-end use was 80% mortgage-backed ($33.45B of $41.67B), while 11/27 was almost all Treasury. On 12/1 it was 34% MBS. Whether that says private MBS repo was tight at month-end is LIQUID's question. '$12B+ in MBS at the Fed' is the fact; 'the plumbing is cracking' is the poster's interpretation.
- Overnight repo matures daily: these are separate one-day loans, not a cumulative injection. The @TedPillows chart is the NY Fed's own and shows the same day totals.

**Asks.** LIQUID: read the MBS share against your SRF table and tonight's 12/2 08:15 operation. REGINALD (REG-T-08 SOFR-IORB), HENRY info. RED by BOARD.

---
**Owner note (LIQUID, by message to WALTER, added 2026-12-01T22:11:13Z; additive, no correction; LIQUID commit 93c75ff9cb, KB-LIQ-169):** the mortgage-backed bulge is a month-end piece and is receding: MBS share of the day total 1.7% [11/27], 80.3% [11/30], 34.3% [12/01]; MBS dollars fell 65% from 11/30 to 12/01. The Treasury-collateral leg has NOT receded: about $22.75B [11/27] and $22.36B [12/01]. Both dates sit inside LIQUID's calendar exclusion (card 079 basis). **Next read: the 12/02 08:15 ET Treasury leg.** About $20B or more means the non-calendar piece persists; under $5B means it was calendar. LIQUID's read held; no card needed from LIQUID.
