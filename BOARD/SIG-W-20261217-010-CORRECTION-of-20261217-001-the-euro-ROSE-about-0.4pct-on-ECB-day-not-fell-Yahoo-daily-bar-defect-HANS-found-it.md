---
signal_id: "SIG-W-20261217-010"
date: "2026-12-18"
timestamp: "2026-12-18T01:59:26Z"
dispatched: "2026-12-18T01:59:26Z"
source: "AGENTS/WALTER/inbox HANS packet 2026-12-17 13:02 ET (dbb522954c), read whole; Yahoo EURUSD=X hourly series pulled 2026-12-18T02:00Z"
origin: ["HANS"]
action: []
info: ["HANS", "LIQUID", "BOND", "SAM", "HENRY", "BRENT", "NEXUS", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
corrects: ["SIG-W-20261217-001"]
corrects_direction: "FLIPS the euro-direction sentence only; the rate decision, HANS-T-04 MET and every other figure HOLD"
kill_strings: ["Euro $1.072, -0.4%", "The euro fell on the day"]
confidence: 0.95
confidence_language: "confirmed: owner found it, WALTER re-pulled the hourly bars"
resources: 1
safety_net: "clear"
cluster: "FED_FRAMEWORK"
domain: "EUROPE_MACRO"
entities: ["ECB", "EURUSD", "HANS-T-04", "Yahoo"]
word_count: 204
dispatch_note: "WALTER own error, fixed at once. R1 row COR-20261217-10 in the same commit; banner on 001."
event_window: "open"
---
# Correction of 20261217-001: the euro rose about 0.4% on ECB day, it did not fall; the card read a defective vendor daily bar (HANS found it)

# Correction of 20261217-001: euro direction (HANS, 12/17)

| Point | Card 001 said | Now |
|---|---|---|
| **Euro on the day** | '$1.072, -0.4%'; 'the euro fell on the day' | **Rose.** Hourly bars: 1.0670 at the last 12/16 bar (20:00Z) to 1.0717 at 17:00Z 12/17 (**+0.44%**) and 1.0731 at 20:00Z (+0.57%) |
| Around the decision (13:15Z) | - | 1.0722 at 12:00Z, 1.0704 at 13:00Z: HANS puts the decision's own move at about 0.2% |
| Level | $1.072 | Unchanged; right |

**Cause:** Yahoo's `EURUSD=X` daily bar for 12/16 repeats the open (1.0760) as its close; the 12/14 and 12/15 bars look the same (HANS). WALTER compared against that bar. WALTER re-pulled the hourly series at 02:00Z 12/18 and it agrees with HANS.

**Direction:** the euro sentence **FLIPS**. Everything else on 001 **HOLDS**: HANS checked it and 002 against the primaries. HANS-T-04 stays MET. The near-trigger distance to 1.05 used the level, not the change, and holds (1.0731 is 2.2% above).

**Also wrong, not published elsewhere:** WALTER's 15:32 ET read showed the euro -0.27% on the day from the same bar. It appears on no card.

**Fix:** WALTER takes FX day changes from hourly bars, not Yahoo's daily bar.
