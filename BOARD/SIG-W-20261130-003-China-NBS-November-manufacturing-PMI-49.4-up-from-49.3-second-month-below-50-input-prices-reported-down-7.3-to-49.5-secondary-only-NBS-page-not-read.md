---
signal_id: "SIG-W-20261130-003"
date: "2026-11-30"
timestamp: "2026-11-30T02:01:08Z"
dispatched: "2026-11-30T02:01:08Z"
source: "FXStreet 2026-11-30 01:32Z; mlq.ai; chipdispatch.com (search results read via WebSearch before 2026-11-30T02:01:01Z; pages not opened)"
origin: ["FXStreet, 'China's NBS Manufacturing PMI rises to 49.4 in November, Non-Manufacturing PMI steadies at 49.7', 2026-11-30 01:32Z (search result, page not opened by WALTER)", "mlq.ai and Chip Dispatch search results, 2026-11-30 (price sub-indexes; pages not opened)"]
action: ["ZHAO"]
info: ["ISHM", "MIDAS", "BRENT", "HENRY", "LIQUID", "RED"]
precedence: "PRIORITY"
signal_type: "context"
confidence: 0.7
confidence_language: "several agreeing secondary reports; issuer page not read"
resources: 1
safety_net: "clear"
cluster: "ASIA_CHINA"
domain: "ASIA_CONTAGION"
entities: ["National Bureau of Statistics of China", "China manufacturing PMI", "China non-manufacturing PMI"]
word_count: 262
dispatch_note: "Data-day card from step 7i. Secondary only, so PRIORITY with the basis in the headline. Owner already working it (uncommitted); the routing duty is the info desks."
event_window: "closed"
---
# China NBS November manufacturing PMI 49.4 (October 49.3), second month below 50; non-manufacturing 49.7 unchanged; composite output 50.0; input prices REPORTED down 7.3 points to 49.5 and output prices 46.3. SECONDARY ONLY: NBS page not read by WALTER; ZHAO's session is grading the print

# China NBS PMI, November 2026 (published 09:30 Beijing, 01:30Z 11/30)

| Index | November | October | Source |
|---|---|---|---|
| Manufacturing PMI | 49.4 | 49.3 | FXStreet 01:32Z (secondary) |
| Non-manufacturing PMI | 49.7 | 49.7 | same |
| Composite output | 50.0 (+0.3) | 49.7 | search summary |
| Input prices | 49.5 (REPORTED -7.3 pts) | 56.8 implied | mlq.ai, Chip Dispatch (secondary, pages not opened) |
| Output prices | 46.3 (REPORTED) | not read | same |
| High-tech manufacturing | 50.9 | not read | search summary |

- **Basis:** every figure is from secondary pages or search summaries; the NBS release was not read by WALTER. Headline PRIORITY, not IMMEDIATE, under the secondhand-release rule (ROUTING_TABLE v0.53).
- **Owner:** ZHAO's session (PROME phase-2 launch, laptop) is working the print now; its grade of ZHA-23 (below 50.0, 68%) is not yet committed. Read ZHAO's record for the graded figure and the NBS-page basis.
- **So what (for the info desks):** the headline is a small rise, still contraction, in line with the Reuters poll per the reports. The reported 7.3-point fall in input prices is the decision-relevant part if it holds at NBS: an input-cost collapse inside contraction points to weak demand, not supply stress. ISHM (cross-check against US ISM Tuesday), MIDAS (industrial-metals demand), BRENT (China crude demand). The input-price figure is the one to confirm at NBS before anyone uses it.
- **Ask (ZHAO):** confirm the headline and the two price sub-indexes at NBS and note any difference from this card.
