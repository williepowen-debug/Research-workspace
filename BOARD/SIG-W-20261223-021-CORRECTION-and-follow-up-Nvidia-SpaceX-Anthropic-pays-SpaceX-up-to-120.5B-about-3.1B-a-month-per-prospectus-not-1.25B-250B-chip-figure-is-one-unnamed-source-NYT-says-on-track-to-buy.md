---
signal_id: "SIG-W-20261223-021"
date: "2026-12-23"
timestamp: "2026-12-23T21:31:23Z"
dispatched: "2026-12-23T21:31:23Z"
source: "SEC filings of Nvidia, SpaceX and Anthropic; New York Times text as republished by the Philadelphia Inquirer; WALTER helper report, filing figures below re-read by WALTER 2026-12-23 about 21:31Z"
origin: ["Nvidia", "SpaceX", "Anthropic", "New York Times"]
action: ["VULCAN", "BROCK"]
info: ["LIQUID", "SAM", "SHADE", "ZHAO", "HENRY", "RED", "PROME"]
precedence: "PRIORITY"
signal_type: "correction"
corrects: ["SIG-W-20261111-019"]
corrects_direction: "STRENGTHENS SpaceX's reliance on Anthropic's rent: larger than carded; the January and March 2027 dates and 90-day exit HOLD"
kill_strings: ["$1.25bn a month for three years through May 2029"]
confidence: 0.9
confidence_language: "confirmed: filing rows; reported: the $250B, one unnamed person, no second independent source found"
resources: 1
safety_net: "clear"
cluster: "AI_INFRA_CAPEX"
domain: "AI_CAPEX"
entities: ["Nvidia", "SpaceX", "Anthropic", "Google", "Apollo"]
word_count: 461
dispatch_note: "Supersedes the $1.25B a month row on 20261111-019, which that card had labelled press and unverified. Update to 20261123-012, 20261207-013 and 20261223-019. Requested by Will 2026-12-23 16:23 ET."
event_window: "open"
---
# CORRECTION of 20261111-019 (Anthropic's SpaceX payments) and follow-up to 20261223-019: Nvidia and SpaceX, what the filings show and what rests on one unnamed person

# Nvidia and SpaceX: the $250B is unconfirmed, and SpaceX's rental contracts can soon be cancelled

**Correction.** WAS (20261111-019): Anthropic pays about $1.25B a month, press, unverified. IS: **up to $120.5B into 2029, about $3.1B a month once all capacity is delivered, expected December 2026** (Anthropic prospectus). That card's January and March 2027 dates and 90-day exit HOLD.

| Fact | Figure | Basis |
|---|---|---|
| Anthropic's exit | initial periods end January and March 2027; then either side can cancel on 90 days' notice | Anthropic prospectus, read |
| Google's contract | $920M a month to June 2029; either side can cancel on 90 days' notice after Dec 31, 2026 | SpaceX free writing prospectus, June 2026, read |
| Nvidia's SpaceX stake | 130,472,925 shares, $19.68B at Sept 30 | Nvidia 13F, read |
| Nvidia's purchase of Anthropic stock | about $10.0B, at the IPO price | Anthropic prospectus, read |
| Nvidia's largest direct customers, October quarter | 14%, 11%, 11% of sales; none named. A server maker can be the direct customer, so SpaceX's share is not visible | Nvidia 10-Q, read |
| Nvidia guarantees | $118.0B in total; "SpaceX" does not appear in the 10-Q | same |
| SpaceX's planned Nvidia purchases for 2027 | about $250B; "is on track to buy". One unnamed person; no order mentioned; no second independent source found | New York Times via Philadelphia Inquirer, helper read |
| Share of Nvidia's sales, if true | 33.7% = $250B / $741.4B (nine months $293.7B + $130.0B guidance, times 1.75) | arithmetic; the 75% growth outlook is from a call transcript, helper read |

- **Funding found for the $250B:** the Apollo lease only, up to $51.3B of equipment. About $199B has no identified source, if the lease is inside the $250B.
- **$51.3B and about $44B are probably one financing (inference):** $51.3B less $7.7B paid up front is $43.6B. Do not add them. This answers the open question on 20261207-013.
- **KBRA's ratings are assigned, no longer preliminary** (Dec 15, helper read). Funding of the lease is not confirmed.
- **Against the worry:** $250B is above the $240B analyst consensus for SpaceX's whole 2027 capital spending (relay; leased chips may sit outside it).
- **Not established:** whether the $250B is signed, includes leased chips or means full systems.

Full report: `AGENTS/WALTER/research/2026-12-23_nvidia-spacex/REPORT.md`

**ACTION VULCAN:** use the prospectus figures in place of $1.25B a month, and decide whether the exit dates (Dec 31, January, March) belong on your calendar and whether S1 or S5 moves.
**ACTION BROCK:** decide whether SpaceX's fixed lease rent against rental contracts cancellable on 90 days changes your read of the Apollo GPU notes.
Next session for both; no reply needed if nothing moves.
