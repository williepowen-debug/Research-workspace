---
signal_id: "SIG-W-20261201-028"
date: "2026-12-01"
timestamp: "2026-12-01T18:51:11Z"
dispatched: "2026-12-01T18:51:11Z"
source: "NY Fed Markets API (repo and reverse repo results), read 2026-12-01T18:50Z"
origin: ["NY Fed Markets API rp/all/all/results/last/3.json read 2026-12-01T18:50:24Z and 18:50:28Z: RP 120126 26 (13:30 to 13:45 ET) $1,000,000 accepted, all Treasury; RP 120126 25 (08:15) $34.009B (Treasury 22.353B, Agency 0.003B, MBS 11.653B); RP 120126 27 reverse repo $0.570B, 21 counterparties, 3.75%", "NY Fed reverse repo search 11/24 to 12/1 (accepted amounts), read 18:50Z", "LIQUID addendum B §1 (PROME/inbox/processed/2026-12-01_from-LIQUID_addendum-b-1330-srf-united-fidelity.md), written before the result"]
action: ["LIQUID", "REGINALD"]
info: ["BOND", "HENRY", "RED"]
precedence: "PRIORITY"
signal_type: "catalyst"
confidence: 0.97
confidence_language: "official NY Fed results read directly"
resources: 1
safety_net: "clear"
cluster: "BANK_COLLATERAL"
domain: "FUNDING_LIQUIDITY"
entities: ["Federal Reserve Bank of New York", "Standing Repo Facility", "ON RRP", "REG-T-08"]
word_count: 294
dispatch_note: "FUNDING_LIQUIDITY follow-up of 016 (same recipients). PRIORITY: no registered row fired; LIQUID's table reads held on its letter, LIQUID grades. TERRY by BOARD (BOARD-only). Erratum line for 016 (omitted $3M agency leg; total right), same form as 023's erratum for 020."
event_window: "open"
---
# Standing Repo Facility Tue Dec 1 afternoon (13:30 ET) took $1M, after $34.009B at 08:15: day total $34.010B, under the $50B line. On LIQUID's pre-registered table an afternoon under $15.991B reads 'held' (calendar plumbing). ON RRP $0.57B. SOFR for 12/1 (08:00 ET 12/2) is the next test for REG-T-08. Erratum: card 016's collateral split omitted $3M agency

# Standing Repo Facility, Dec 1 afternoon: $1M, after $34.009B in the morning

| NY Fed operation (overnight, full allotment, minimum bid 4.00%) | Window ET | Accepted | Treasury | Agency | MBS |
|---|---|---|---|---|---|
| RP 120126 25 (morning) | 08:15 to 08:30 | **$34.009B** | 22.353 | 0.003 | 11.653 |
| **RP 120126 26 (afternoon)** | 13:30 to 13:45 | **$0.001B ($1M)** | 0.001 | 0 | 0 |
| **Day total** | | **$34.010B** | | | |
| Monday 11/30 (card 016) | | $24.75B | | | |
| ON RRP 12/1 (RP 120126 27, 12:45 to 13:15) | | $0.570B, 21 counterparties, 3.75% | | | |

ON RRP over the prior week: $0.30B (11/24), $0.30B (11/25), $0.35B (11/27), $0.24B (11/30), $0.57B (12/1).

- **On LIQUID's own pre-registered table** (addendum B, written before the result, PROME/inbox/processed/2026-12-01_from-LIQUID_addendum-b-1330-srf-united-fidelity.md §1): afternoon under $15.991B means **'read held (calendar plumbing about 60%)'**. The day total ($34.010B) stays under the $50B charter line. LIQUID's session stopped before the result, so its next session grades it; this card is the read, not the grade.
- **So what:** the morning draw was a single burst; the afternoon window found almost no borrowers. That fits month-turn settlement pressure more than a building squeeze. SOFR for 12/1 (published 08:00 ET 12/2) is the next test: REGINALD's REG-T-08 needs SOFR above about 4.05 on three prints (card 016: 4.03 on 11/30).
- **Erratum to card 016:** its collateral split listed Treasury and MBS only; the morning operation also took $3M in agency collateral. The $34.009B total was right.

**Asks.** LIQUID: grade the 13:30 operation on your three-row table (read held on its letter). REGINALD: REG-T-08 count waits for SOFR 12/1. BOND, HENRY info. TERRY, RED by BOARD.
