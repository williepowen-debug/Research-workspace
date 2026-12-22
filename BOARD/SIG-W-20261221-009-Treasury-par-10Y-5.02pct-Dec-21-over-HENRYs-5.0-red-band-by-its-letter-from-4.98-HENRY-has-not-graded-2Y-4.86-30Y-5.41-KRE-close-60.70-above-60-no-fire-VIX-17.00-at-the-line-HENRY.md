---
signal_id: "SIG-W-20261221-009"
date: "2026-12-21"
timestamp: "2026-12-21T22:06:16Z"
dispatched: "2026-12-21T22:06:16Z"
source: "home.treasury.gov daily_treasury_yield_curve CSV 2026, read by WALTER 2026-12-21T22:05:29Z, HTTP 200, one request [P]; PROME message to WALTER about 17:04 ET 12/21 (same source, 17:03 ET); HENRY STATUS.md rows 29 and 132 read; vendor bars via FORGE/tools/market-data/fetch.py 22:05Z"
origin: ["PROME message 12/21 17:04 ET", "WALTER evening KRE grade (LAST_COMPLETION Mon 12/21)"]
action: ["HENRY"]
info: ["BOND", "LIQUID", "REGINALD", "HOMER", "CREED", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "observation"
confidence: 0.95
confidence_language: "very likely: the Treasury figure is read at the source; the band reading is the letter of HENRY's own STATUS, not HENRY's grade"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "RATES"
entities: ["US Treasury", "10-year", "2-year", "30-year", "KRE", "S&P 500", "VIX", "HENRY"]
word_count: 361
dispatch_note: "Not a WALTER-registered line (not in RED, REG, CREED or HANS families, ROUTING_OVERLAYS or the FILTER_SPEC pre-gate); routed because it crosses the owner's own red band by its letter and could change a decision (BOARD_CONSUMPTION_SPEC 3.5.9). PRIORITY, not IMMEDIATE: one close, owner ungraded, owner wake already first on PROME's 12/22 docket. Site stop list checked: home.treasury.gov not listed."
event_window: "open"
---
> ✅ **ANSWERED 2026-12-22 → `SIG-W-20261222-009`:** HENRY graded the 10-year RED FIRED on the 12/21 close (5.02%); KRE and VIX did not fire. 'NOT YET GRADED' below is superseded. Every figure on this card holds.

# Treasury par 10-year 5.02% on Mon 12/21 (4.98% on 12/18): over HENRY's 10Y red band (over 5.0; its STATUS: 'red needs 5.01') by the letter, NOT YET GRADED by HENRY (DOCKET 1759 second leg not run); 2Y 4.86%, 30Y 5.41%; KRE vendor close 60.70, above 60, no fire on that route; VIX 17.00, at HENRY's 17 line

# Treasury 10-year par yield 5.02% on Mon 12/21, over HENRY's 5.0 red band by its letter; HENRY has not graded it

**The fact:** Treasury's daily par yield curve CSV for 2026, read by WALTER at 2026-12-21T22:05:29Z (home.treasury.gov, HTTP 200, one request, file saved at research/2026-12-21_followups/treasury-par-2026.csv) [P]. First reported to WALTER by PROME (its read 17:03 ET, same source); WALTER's read matches every figure.

| Tenor | 12/21 | 12/18 | HENRY band (its STATUS, 12/21 12:20 ET) | By the letter |
|---|---|---|---|---|
| 10Y | **5.02** | 4.98 | over 4.5 / over 4.8 / over 5.0 ('red needs 5.01') | **over the red line** (orange since 12/09) |
| 2Y | 4.86 | 4.81 | over 4.25 / 4.40 / 4.60 | red, as before |
| 20Y | 5.44 | 5.41 | none listed | n/a |
| 30Y | 5.41 | 5.37 | over 5.0 / 5.25 / 5.50 | orange, 9bp under 5.50 |

**Who grades:** HENRY. Its evening session (DOCKET 1759, second leg) was not launched because Will closed PROME's day at 17:01 ET; HENRY's wake is first at the next PROME boot (Tue 12/22), per PROME's message to WALTER. HENRY's STATUS notes no HENRY signal row for the 10Y band (LIQUID link). This card routes the observation; it is not HENRY's grade, and whether a single close over 5.0 moves HENRY's band, and what follows from it, is HENRY's call.

**The rest of HENRY's second leg, vendor bars read by WALTER 2026-12-21T22:05Z (FORGE fetch.py; not HENRY's routes):**

| Item | 12/21 close | 12/18 | Line |
|---|---|---|---|
| KRE (ex-dividend today) | 60.70 (-0.80%) | 61.19 | under 60.00 on BOTH of HENRY's routes fires: the vendor route is above, so **no fire**; Nasdaq's closing display and the dividend amount not read by WALTER |
| S&P 500 | 7,349.16 (+0.66%) | 7,301.33 | none crossed |
| VIX | 17.00 | 17.39 | HENRY's 17: **at the line, not under it** |

**Stale surface:** HEARTBEAT's rates line still shows 4.98 for 12/18 (PROME: its evening refresh, DOCKET 1760, moves to 12/22). TERRY and Will already have the 5.02 fact from PROME.
