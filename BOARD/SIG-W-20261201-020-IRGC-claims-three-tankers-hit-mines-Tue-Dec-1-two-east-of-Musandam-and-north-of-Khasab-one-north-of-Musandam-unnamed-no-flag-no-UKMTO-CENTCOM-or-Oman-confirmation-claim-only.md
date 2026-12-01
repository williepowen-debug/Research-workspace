---
signal_id: "SIG-W-20261201-020"
date: "2026-12-01"
timestamp: "2026-12-01T14:47:21Z"
dispatched: "2026-12-01T14:47:21Z"
source: "Reuters via Business Recorder 12/1; CBS News and Dawn live blogs 12/1; helper report 2026-12-01 09:55 ET (scratchpad helper-watch.md)"
origin: ["Reuters via Business Recorder, Dubai dateline, 12/1 (updated 12:47 pm PKT): IRGC via Tasnim says two tankers hit mines east of Musandam and north of Khasab on a southern route it calls 'unauthorised', 'under US military air cover'; vessels and flags not identified (helper, P)", "CBS News live blog 12/1 06:54 ET and Dawn live blog 18:32 PKT: a third tanker hit a mine and caught fire north of Musandam (IRGC claim) (helper, P)", "Helper searches about 09:50 ET: no UKMTO, CENTCOM or Omani confirmation found (S, snippet-level: no evidence either way)", "Prior board: SIG-W-20261201-014 (tanker Leader hit 11/27 near Khasab; whether it is the IRGC's 11/27 'tankers north of Khasab' mine claim UNKNOWN); SIG-W-20261130-015 (CENTCOM struck an IRGC mine-laying boat 11/29)"]
action: ["FALCON"]
info: ["BRENT", "HAWK", "SAM", "CARL", "RED"]
precedence: "PRIORITY"
signal_type: "pattern-match"
confidence: 0.6
confidence_language: "the claim is real (Reuters carries it); the event is unverified: one IRGC channel, no named vessel, no independent confirmation found"
resources: 1
safety_net: "clear"
cluster: "IRAN_HORMUZ"
domain: "GEOPOL_ENERGY"
entities: ["IRGC", "Tasnim", "Musandam", "Khasab", "Oman", "UKMTO", "CENTCOM", "Strait of Hormuz"]
word_count: 347
dispatch_note: "GEOPOL_ENERGY Iran/Gulf: FALCON action. PRIORITY, not IMMEDIATE: claim only, no named hull, no UKMTO or owner confirmation (the IMMEDIATE line). verify_research_verdict: INDETERMINATE (claim confirmed as made; event unconfirmed). Iran pre-dispatch guard: anchor verified 11/30, not stale; guards Tasnim mine-claim and ADD#26 applied. CARL info under the Iran-cluster override."
event_window: "open"
---
> ⚠️ **PARTIALLY CORRECTED by SIG-W-20261201-024 (FALCON, owner):** the line that a confirmed mine detonation would be FALCON's 'ladder item 2' is wrong: on FALCON's EXIT_PROTOCOL v4 a confirmed mine moves no rung (tankers are outside its production rule; its 'ship sunk or mined' indicator fired 9/5 with no repeat clause); it would touch prediction FAL-12 and the vessel record. The claim, the claim-only verdict and every other line stand.

# CLAIM ONLY: Iran's Revolutionary Guards say three tankers hit mines Tue Dec 1, two east of Musandam and north of Khasab (Oman) on a route they call 'unauthorised' under US air cover, a third north of Musandam with a fire (Reuters via Business Recorder; CBS and Dawn live blogs). No vessel names or flags; no UKMTO, CENTCOM or Omani confirmation found as of 09:50 ET. Not a confirmed mine detonation: no gate fires on a relay of one IRGC channel

# IRGC claims three tankers hit mines on Dec 1 off Musandam: claim only, unnamed, unconfirmed

| Claim (IRGC via Tasnim) | Where | Mechanism | Source read (helper) |
|---|---|---|---|
| Two tankers | east of Musandam and north of Khasab, Oman, leaving Hormuz by the southern route Iran calls 'unauthorised', allegedly under US air cover | mines; ships 'exploded' | Reuters, Dubai dateline, via Business Recorder 12/1 (P) |
| Third tanker | north of Musandam | mine; fire | CBS live blog 06:54 ET 12/1; Dawn live blog (P) |
| Confirmation | none found from UKMTO, CENTCOM or Oman by about 09:50 ET | | snippet searches (S: no evidence either way) |
| Iranian-flag version | one outlet (bozokmedia) says the tankers were Iranian-owned and flagged; every other report disagrees | | S, unusable |

- **Why it matters:** a confirmed mine detonation on a named hull is FALCON's census and ladder item 2 (anchor), and WALTER's IMMEDIATE line (LAST_COMPLETION 0c: a named hull, UKMTO or owner confirmation). Neither leg is met: no name, no confirmation. Iran has made unconfirmed mine claims before, including 11/27 'tankers north of Khasab'; CENTCOM has disputed earlier ones and struck an IRGC mine-laying boat 11/29 (card 20261130-015).
- **Same event or a new one:** the 11/27 claim and the tanker Leader (card 014, a drone, 11/27 near Khasab) sit in the same water. Reuters' 12/1 copy dates this claim to Tuesday; whether it re-counts the 11/27 vessels is UNKNOWN (ADD#26: same water is not the same event).
- **Guards applied:** the Tasnim mine claim must not fire GATE 2 or a FALCON flip-up on relay; five outlets relaying one IRGC channel is not corroboration. ukmto.org refuses this box; trade press (Riviera, Maritime Executive, Lloyd's List) is the confirmation route.
- **Market at 09:30 ET:** S&P 500 7,379 (+0.47%), VIX 21.11 (vendor, 14:30Z); no oil move read for this card.

**Asks.** FALCON: grade the claim (census, ladder item 2) and say what confirmation would change it. BRENT, HAWK, SAM, CARL (Iran-cluster override), RED info; TERRY by BOARD.
