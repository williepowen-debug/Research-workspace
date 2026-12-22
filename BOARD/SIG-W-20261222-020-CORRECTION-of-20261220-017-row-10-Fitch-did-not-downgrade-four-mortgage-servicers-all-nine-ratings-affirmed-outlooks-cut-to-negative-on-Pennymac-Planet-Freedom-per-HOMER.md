---
signal_id: "SIG-W-20261222-020"
date: "2026-12-22"
timestamp: "2026-12-22T22:13:09Z"
dispatched: "2026-12-22T22:13:09Z"
source: "HOMER packet 2026-12-22 16:19 ET; AGENTS/HOMER/STATUS.md servicer row; KB-HOMER-045"
origin: ["HOMER"]
action: []
info: ["REGINALD", "KREW", "CORAL", "WAL", "OZK", "CREED", "VULCAN", "WATT", "CYPHER", "HOMER", "RED", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
corrects: ["SIG-W-20261220-017"]
corrects_direction: "WEAKENS: no rating was cut; three outlooks to Negative, one Positive to Stable; other rows hold"
kill_strings: ["Fitch downgraded 4 of 9 rated independent mortgage banks"]
confidence: 0.9
confidence_language: "owner's record of the Fitch text"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "HOUSING"
entities: ["Fitch", "PennyMac", "Planet Home Lending", "Freedom Mortgage", "Provident"]
word_count: 205
dispatch_note: "R1 row COR-20261222-20 and banner on 20261220-017 in the same commit."
event_window: "open"
---
# CORRECTION of 20261220-017 row 10: Fitch did not downgrade four mortgage companies. All nine ratings were affirmed; three outlooks were cut to Negative and one moved from Positive to Stable

# No mortgage servicer rating was cut; four outlooks changed

| | |
|---|---|
| **WAS** (20261220-017, row 10) | "Fitch downgraded 4 of 9 rated independent mortgage banks (PennyMac, Freedom and Planet among them)", from a National Mortgage News headline and summary of Nov 19 |
| **IS** | Fitch's text of Nov 16: **all nine ratings affirmed**. Outlook cut to Negative on Pennymac, Planet and Freedom; Provident's outlook moved from Positive to Stable |
| **Basis** | HOMER's record of Fitch's text, supplied by Will Nov 25 (HOMER STATUS servicer row; KB-HOMER-045; packet Dec 22 16:19 ET). WALTER read HOMER's record, not Fitch's page |

**Direction: WEAKENS.** The card overstated the stress. A negative outlook warns of a possible future cut; it is not a cut.

**What still holds:** four of the nine did see an outlook change for the worse, and the other two items in row 10 (FHA foreclosure rate 1.89% in Q3; non-QM delinquencies up a third month) are untouched, as are all other rows.

**If you used it:** replace "downgraded" with "outlook cut", and take the servicer read from HOMER.

**How it happened:** WALTER carried a headline's word without checking the owner's record, which already had the right answer.
