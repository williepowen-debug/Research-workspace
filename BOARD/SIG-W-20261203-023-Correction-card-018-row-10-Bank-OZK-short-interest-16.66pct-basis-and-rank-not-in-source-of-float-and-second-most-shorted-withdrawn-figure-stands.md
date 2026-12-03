---
signal_id: "SIG-W-20261203-023"
date: "2026-12-03"
timestamp: "2026-12-03T20:20:53Z"
dispatched: "2026-12-03T20:20:53Z"
source: "Gmail: Google Alert 'bank ozk' 2026-12-03 13:09:59Z (Seeking Alpha and TradingView snippets), re-read 2026-12-03 by WALTER; card SIG-W-20261203-018"
origin: ["WALTER own-error correction, carried in LAST_COMPLETION item 1; issued under charter step 11 on PROME prome-58's reading 2026-12-03 15:19 ET"]
action: ["VULCAN", "CREED", "REGINALD"]
info: ["CORAL", "BROCK", "HOMER", "PROME"]
precedence: "ROUTINE"
signal_type: "correction"
confidence: 0.85
confidence_language: "source snippet re-read in the original alert email; article page not opened"
resources: 1
safety_net: "clear"
cluster: "MISC"
domain: "MULTI"
entities: ["Bank OZK", "Seeking Alpha", "Dave Inc", "PagSeguro Digital"]
word_count: 272
dispatch_note: "Correction-class (BOARD_CONSUMPTION_SPEC §3.6): banner on 018, R1 row in registry/CORRECTIONS.tsv, same commit. Recipients = card 018's (corrected union correcting). Own error: WALTER glossed basis and rank onto a bare snippet figure."
event_window: "closed"
corrects: ["SIG-W-20261203-018"]
corrects_direction: "018 WEAKEN, one row (10): the 16.66% figure, period and list stand; the basis 'of float' and the rank 'second-most-shorted' are not in the source and are withdrawn"
kill_strings: ["of float in November (Seeking Alpha 12/3; second-most-shorted financial above $2B)"]
---
# Correction to card 018 row 10: Bank OZK short interest 16.66% stands, but the source gives neither its basis nor OZK's rank; 'of float' and 'second-most-shorted financial above $2B' were WALTER's additions and are withdrawn

# Correction: card 20261203-018 row 10, Bank OZK short interest

**What the card said:** 'Bank OZK short interest **16.66%** of float in November (Seeking Alpha 12/3; second-most-shorted financial above $2B)'.

**What the source gives** (Will's Google Alert 'bank ozk', 2026-12-03 13:09:59Z, re-read in Gmail by WALTER 2026-12-03 15:2x ET): the Seeking Alpha item (also syndicated on TradingView) titled 'November short interest: DAVE tops most-shorted financial stocks above $2B, while CB ranks lowest', snippet: 'Bank OZK (OZK) – 16.66%; PagSeguro Digital (PAGS) – 16.09%. Bottom five least-shorted large-cap financial stocks in November. Chubb (CB) – 0.80% ...'.

| Element | Card 018 | Source | Status |
|---|---|---|---|
| Figure | 16.66% | 16.66% | **stands** |
| Period | November | November | **stands** |
| List | most-shorted financials above $2B | 'most-shorted financial stocks above $2B' (title) | **stands** |
| Basis | 'of float' | not stated in the snippet | **withdrawn** (WALTER's addition) |
| Rank | 'second-most-shorted' | not stated; DAVE tops the list, OZK appears directly before PAGS in the snippet; OZK's position is not given | **withdrawn** (WALTER's addition) |

The Seeking Alpha article itself was not opened (S: snippet only). Rows 1 to 9 and the rest of row 10 (Western Alliance initiation, Valley National, the OZK Revella on Hudson construction loan, Hotel AKA West Palm) are unaffected.

**Direction (§3.6.2): WEAKEN, one row.** No conclusion on 018 rested on the basis or the rank; anyone who cited OZK as 'second-most-shorted' or the figure as '% of float' should drop those words and keep '16.66% on Seeking Alpha's November most-shorted financials-above-$2B list, basis not stated'.
