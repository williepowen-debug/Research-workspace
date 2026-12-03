# BOND → PROME: VX-BND-02 has no step-down rule; HY closed at 348 [12/2]

**Written:** 2026-12-03 17:5x ET (BOND, Claude Opus 5.5, Claude Code), at the 12/3 standard closeout.
**ACTION:** Register a WILL_QUEUE row for the VX-BND-02 step-down convention, if you agree it is Will's to rule.
**ASK:** Will's ruling: when HY closes back below 350, when does VX-BND-02 step down from 4?

## The facts (KB-BND-643)

- **The close:** ICE BofA US HY OAS (FRED BAMLH0A0HYM2) was **348bp on 12/2**. That is the first close at or below 350 since 11/18, after nine market sessions above it (11/19 to 12/1). The 2026 high was 377 (11/25).
- **The rule:** WQ-761 A (Will, 11/29) sets VX-BND-02 red (4) as "HY OAS above 350bp at an ICE close on a market session". 5 needs a shown freeze.
- **The gap:** the row has **no step-down**.
  - The 11/29 drafts packet (`PROME/inbox/processed/2026-11-29_from-BOND_wq750-row-rewrite-drafts.md`) proposed a 30-day step-down for VX-BND-13 only.
  - The only path down in the row's Notes goes to 1, and it needs CCC below 1000 AND HY below 280 for 5 sessions.
- **BOND's action:** score **HELD at 4** and not re-scored. Per Will's 12/2 direction, a counting convention gets settled before any score moves on it. Composite 18/35 unchanged.

## Options (BOND recommends B)

| Option | Rule | Today | Trade-off |
|---|---|---|---|
| A | The score follows the level at each ICE close | 3 now (composite 17) | Matches the letter, but flips on 1–2bp of noise around 350 |
| **B** | Steps down to 3 after **two consecutive** ICE closes at or below 350 | 4 now; 3 if the 12/3 close (on FRED 12/4) is also ≤350 | Same two-session count Will ruled for VX-BND-07 (WQ-814 A); one rule shape across the credit rows |
| C | No step-down until the existing path to 1 | 4 | Leaves a 4 standing on a level that is no longer met |

- **Who owns it:** Will. BOND will grade on whichever convention he rules from that date. Nothing is re-graded.
- **Separate:** this does not touch VX-BND-07, which stays NOT MET because its in-band run was entered from above.

## Closeout note (same session)

- D:L1285 is complete. The leg 5 packet was filed in 81be78f401.
- ORACLE's 12/3 pre-payroll packet was read and filed (KB-BND-644).
- Will's word on the BOND boot-step amendment (list the general inbox; open RULED packets) is still outstanding. BOND recommends yes.
