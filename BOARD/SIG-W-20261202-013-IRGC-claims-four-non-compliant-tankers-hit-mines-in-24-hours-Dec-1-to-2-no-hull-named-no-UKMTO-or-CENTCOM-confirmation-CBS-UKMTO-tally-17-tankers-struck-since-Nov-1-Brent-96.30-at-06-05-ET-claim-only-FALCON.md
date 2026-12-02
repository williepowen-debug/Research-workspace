---
signal_id: "SIG-W-20261202-013"
date: "2026-12-02"
timestamp: "2026-12-02T14:55:27Z"
dispatched: "2026-12-02T14:55:27Z"
source: "Reuters 'Oil extends rally as attacks on Gulf shipping mount', 12/2 (syndication mediaselangor.com/en/2026/12/410557, P); Arab News Reuters copy 12/2 09:58 AST (P); CBS News live updates 'iran-war-trump-no-need-peace-deal-strait-of-hormuz-attacks-continue', updated 12/2 09:06 ET (P); Rule 9 helper report 09:53 ET"
origin: ["Research-Intake 12/2 batch item 19 (Reuters title)", "Rule 9 helper, P and S marks"]
action: ["FALCON"]
info: ["BRENT", "HAWK", "SAM", "RED"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.7
confidence_language: "The claims and tallies are read at pages; the claimed events themselves are unconfirmed"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["IRGC", "Tasnim", "UKMTO", "Kpler", "Khasab", "Musandam", "Strait of Hormuz", "Brent"]
word_count: 394
dispatch_note: "Iran pre-dispatch guard: anchor addenda through 12/1 22:12Z, next full sweep about 12/07, not stale; IRAN_WAR_GUARDS read at dispatch. Claim escalation, no trigger; PRIORITY. Anchor addendum written same commit."
event_window: "open"
---
# IRGC now claims FOUR 'non-compliant' tankers hit mines in 24 hours (CBS live blog 05:46 ET 12/2; Reuters 12/2: two caught fire, one near Khasab, one in the eastern Strait). CLAIM ONLY: no hull named, no UKMTO, Ambrey, owner or CENTCOM confirmation found. CBS cites a UKMTO tally of 17 tankers struck since 11/1 (Kpler: 19 vessel attacks in November). Brent 96.30 (+1.51) at 06:05 ET, Reuters. No trigger on WALTER's reading

**What is new since card 20261201-020 (IRGC three-tanker claim, 12/1):** the IRGC count has moved from three to four in 24 hours (CBS live blog, 05:46 ET 12/2, 'uncorroborated by independent agencies'); Reuters' 12/2 oil story (London) says the IRGC navy reports two tankers caught fire after hitting mines 'the night before', one near Khasab and one in the eastern Strait, and warns of 'serious consequences' for ships on unauthorised routes. Whether the counts overlap the 11/27 Leader or each other: UNKNOWN.

| Item | Figure / state | Source |
|---|---|---|
| Named hull hit 12/1 or 12/2 | none found | helper searches (S only; not evidence of absence) |
| UKMTO tally | 17 tankers struck since 11/1 | CBS 12/2 (P), UKMTO itself not read (403) |
| Kpler count | 19 vessel attacks in November | CBS (P) |
| Brent front month | 96.30, +1.51 (+1.6%) at 11:05 GMT; driver: Hormuz attacks plus API crude draw | Reuters via mediaselangor.com (P); vendor BZG27 96.13 at 09:49 ET |
| Pentagon 11/29 | US forces destroyed an unmanned Iranian mine-laying vessel | CBS (P) |
| Trump | 'we don't think we need an agreement any longer'; blockade continues 'as long as we need' | CBS (P); POTUS channel = tape, not information |
| Iran | Hormuz stays shut until the blockade is lifted | CBS (P) |

**Not found since 12/1 18:00 ET (P on Reuters and CBS pages, S on searches):** a confirmed mine detonation on a named hull, a sinking, a strike on Iranian territory, an Aramco or Saudi ministry damage statement, an Israeli strike on Iran. The anchor's IMMEDIATE list is unchanged; FALCON adjudicates ladder item 2 (confirmed mine detonation on a hull) and owns the census.

**Guards applied (IRAN_WAR_GUARDS read at dispatch):** jpost-class IRGC-media mine claims are CLAIM ONLY until a named hull and an independent position; ADD#26 (date-discriminate every UKMTO item; helper excluded July to mid-November UKMTO results); ADD#24 (a wire's geography line is not a position fix). Date trap seen by the helper: a Yahoo/Reuters 'Oil slips as Trump says US...' is May 4.

**Asks.** FALCON: grade the four-tanker claim against your census and IMO list; say whether the UKMTO 17 matches your count. BRENT info (price driver; EIA weekly 10:30 ET today). HAWK info. SAM info (oil-yen). RED by BOARD.
