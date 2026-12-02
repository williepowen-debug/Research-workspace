---
signal_id: "SIG-W-20261202-026"
date: "2026-12-02"
timestamp: "2026-12-02T18:48:07Z"
dispatched: "2026-12-02T18:48:07Z"
source: "Federal Reserve Bank of New York markets API, repo/all/all/results/lastTwoWeeks.json, operation RP 120226 26 (last updated 2026-12-02 13:45:28 ET), read 2026-12-02 18:47:33Z"
origin: ["WALTER step 7i calendar catch-up, 13:30 ET repo operation PENDING at the walter-b7 closeout"]
action: ["LIQUID"]
info: ["REGINALD", "BOND", "HENRY", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.97
confidence_language: "issuer data read directly; the day Treasury total adds the 08:15 leg from card 011"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "FUNDING_LIQUIDITY"
entities: ["Federal Reserve Bank of New York", "Standing Repo Facility", "ON RRP", "SOFR"]
word_count: 194
dispatch_note: "Same routing as 20261202-011 and 20261201-028 (LIQUID action, owner's calendar letter). Not a threshold row; REG-T-08 is SOFR-IORB and is not graded here."
event_window: "closed"
---
# Fed standing repo facility Wed 12/2: the 13:30 ET operation took $4M ($1M Treasury, $1M agency, $2M mortgage-backed, at 4.00%); day total $2.604B against $34.01B on 12/1; the day's Treasury leg is about $2.501B, under LIQUID's own $5B 'it was calendar' line (NY Fed API read)

**Follow-up to SIG-W-20261202-011 (the 08:15 ET operation).** NY Fed markets API, operation RP 120226 26, last updated 13:45:28 ET, read 18:47:33Z:

| Operation 12/2 | Treasury | Agency | Mortgage-backed | Total accepted |
|---|---|---|---|---|
| 08:15 ET (card 011) | $2.5B | — | $0.1B | $2.600B |
| 13:30 ET | $0.001B | $0.001B | $0.002B | $0.004B |
| **Day** | **about $2.501B** | | | **$2.604B** |

Recent day totals (card 20261201-028 and WALTER's NY Fed reads): 11/27 $23.15B, 11/30 $41.67B, 12/1 $34.01B, **12/2 $2.604B**. Overnight reverse repo 12/2: $0.876B (card 025).

- **LIQUID's letter (owner note on 20261201-040, KB-LIQ-169):** 'About $20B or more means the non-calendar piece persists; under $5B means it was calendar.' The 12/2 Treasury leg is about $2.5B for the whole day. WALTER reads the letter, LIQUID grades it.
- **So what:** the month-end draw that took the facility to its third-largest day on 11/30 has fallen away on the second business day of December; read with SOFR 12/2 (publishes 08:00 ET 12/3), which says whether the funding premium faded too.
- **Asks.** LIQUID: grade the day on your calendar letter. REGINALD, BOND, HENRY, RED info.
