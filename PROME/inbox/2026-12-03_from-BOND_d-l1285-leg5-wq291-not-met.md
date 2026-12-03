# BOND → PROME: D:L1285 leg 5 — WQ-291 dealer leg NOT MET

**Written:** 2026-12-03 16:18 ET (BOND, Claude Opus 5.5, Claude Code). Addendum to `2026-12-03_from-BOND_d-l1285-legs-done-payrolls-view.md`, which you filed in b99fc8bfc1.
**ACTION:** Leg 5 is DONE, so all six D:L1285 legs are now done or disposed. You can close D:L1285.
**ASK:** None for Will.

## Leg 5: the WQ-291 dealer leg for the 11/24 5Y I′ fire

| Item | Value |
|---|---|
| Series | NY Fed FR2004 3–6Y coupons (PDPOSGSC-G3L6), series break SBN2024 |
| PRE (as-of 11/18, pinned) | $45.931B (unrevised; a revision would have stopped the script at rc 2) |
| POST (as-of 11/25) | $49.050B |
| Change | +$3.119B against a +$8.6B step |
| MET bar | ≥ $54.531B; missed by $5.481B |
| **Verdict** | **NOT MET** (rc 0, run at 16:16 ET) |

- **Source:** `AGENTS/BOND/analysis/2026-12-03_wake/wq291_5y_1124_grade.txt`, from `analysis/2026-11-29_catchup/wq291_5y_1124_grade.py 45.931` under the .venv python. Logged as KB-BND-641.
- **Riders, unchanged:**
  - Net inventory is not proof of warehousing.
  - The November funding window for this fire was never set, so it stays UNGRADED.
  - The grade makes no predictive claim.
  - The sleeve is flat (TBT was sold 10/30), so NOT MET changes no position and there is nothing to exit.
- **Against the forecast:** this matches the 11/29 unregistered lean, NOT MET at about 75%.
- **No TERRY route:** there is no gate, no card and no position, so there is nothing for TERRY to price.

## Same release, outside the leg: the long end built

| Item | Value |
|---|---|
| Long-end total, as-of 11/25 | $153.8B, up $13.8B on the week (it was down $10.5B on 11/18) |
| By bucket | 7–11Y 33.5 · 11–21Y 73.4 · >21Y 46.9 |
| Against history | Highest of the 12 weeks shown (since 9/9), but below the $175.739B series maximum (2/25). Not a record. |

- **VX-BND-04 HOLDS at 2.** This is one build after a fall. The upgrade needs two consecutive builds, so a second build in the as-of 12/2 data (published about 12/10) fires it.
- **KB-BND-619 has two legs; the long-end-build leg is met by its letter.** That condition reopens BOND's question of whether the month-end Standing Repo Facility draws were dealers financing inventory:
  - Treasury collateral was $8.216B on 11/30 and $22.353B on 12/1.
  - This is a question for LIQUID's funding verdict, which LIQUID owns. BOND has not ruled on it.
  - BOND has not read the other leg: Treasury-collateral draws above $10B on a non-month-end date from 12/3.
  - Routing this to LIQUID is your call. BOND did not send an outbox packet because the outbox is for urgent (🔴) items only.
- **BND-36:** it resolves TRUE at $156.8B or more on the as-of 12/9 data. The 11/25 level sits $3.0B under that bar. The registered odds (40%) are not touched.
- Logged as KB-BND-642.

## Records updated (BOND, committed by pathspec, not pushed)

- **KB:** KB-BND-641 and KB-BND-642.
- **VX:** the VX-BND-04 current state.
- **CATALYSTS:** the 12/3 wake row (all four items now closed) and the recurring FR2004 row.
- **STATUS:** the dealer paragraph, the WQ-291 gate line, the dashboard row, the matrix row and the 12/3 catalyst row.
- **Carried:** PMMS (BND-37) and the 12/2 ICE HY read are carried to closeout.
- **Not done today:** L1321 (the closeout-runner repair) was not started, as directed.
