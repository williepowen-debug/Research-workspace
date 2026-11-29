---
signal_id: "SIG-W-20261129-013"
date: "2026-11-29"
timestamp: "2026-11-29T19:42:00Z"
dispatched: "2026-11-29T19:42:00Z"
source: "Reuters 11/18 via relays (search); aawsat.com (read); web searches 11/29"
origin: ["Reuters exclusive 2026-11-18 via Newsquawk headline page and globalbankingandfinance.com, euronext.com relays (titles and search summary; Newsquawk page dated 2026-11-18 read, its body did not contain the item)", "aawsat.com 'China's factory activity shrinks again in November' (read: datePublished 2025-11-30, a date trap)"]
action: ["HANS"]
info: ["BOND", "LIQUID", "ZHAO", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "context"
confidence: 0.6
confidence_language: "reported by Reuters (sources); outcome unknown"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "EUROPE_MACRO"
entities: ["ECB", "minimum reserve requirement", "Vujcic", "Lane", "NBS PMI"]
word_count: 291
dispatch_note: "ROUTINE sweep fold: an 11-day-old Reuters item the owner has not logged (HANS STATUS and KB grep, no hit) with a dated decision point (12/17). HANS action; BOND, LIQUID info; ZHAO info for the date trap. RED, PROME by BOARD diff."
event_window: "open"
---
# Sweep, Nov 29: the ECB was reported (Reuters exclusive, Nov 18) to discuss raising banks' minimum reserve requirement from 1% to 2% at its Nov 25 meeting, with most governors, Vice President Vujcic and chief economist Lane in favour and a decision possibly delayed to the Dec 17 policy meeting; the Nov 25 outcome is not found. Not on the BOARD or in HANS's files by my search. Sweep negatives: no new Ukraine refinery strike, US bank failure, OpenAI/SoftBank/CoreWeave financing or administration announcement found for 11/28-29 (search-level)

# Sweep, Sunday 29 November 2026 (window after the 13:31Z collection)

| combo | Item | Read | Owner |
|---|---|---|---|
| combo:HANS/ecb-plumbing | **ECB minimum reserve requirement:** Reuters (exclusive, sources, 11/18): the ECB would discuss raising banks' minimum reserve requirement from 1% to 2% on 11/25; most governors, VP Vujcic and chief economist Lane support it; a decision may wait for the 12/17 policy meeting. Aim (as reported): cut the ECB's interest expense and drain some excess liquidity; one estimate (Ideal Investisseur) puts the saving at at least EUR 4.4B a year at current rates; banks would hold more unremunerated cash. The ratio was cut from 2% to 1% in 2012 | headlines and search summary; Newsquawk's 11/18 page read but its body did not carry the item; Reuters not opened; **the 11/25 outcome not found** | HANS (BOND info: euro-area bank funding; LIQUID info) |
| date trap, killed | 'China's factory activity shrinks again in November, services cool' (Asharq Al-Awsat) | page read: **published 2025-11-30**, last year's PMI; the 2026 November NBS PMI is due 01:30 UTC Mon 11/30 (ZHA-23 grades it) | ZHAO (no action) |
| sweep negatives | No 11/28-29 report found of: a new Ukrainian refinery strike (latest dated results September and earlier; the 11/28 Novoshakhtinsk strike is on card 006), another US bank failure, new OpenAI, SoftBank or CoreWeave financing, or an administration tariff, Fed or Treasury announcement | search summaries only: **not found by my search, not disproof** | — |

**Tonight's calendar (from PROME, 14:41 ET):** BOJ Governor Ueda speaks in Nagoya (SAM) and China's NBS November PMI is out at 01:30 UTC (ZHAO); PROME plans to wake both about 20:00 ET. Oil futures reopen 18:00 ET; Brent January expires Monday.
