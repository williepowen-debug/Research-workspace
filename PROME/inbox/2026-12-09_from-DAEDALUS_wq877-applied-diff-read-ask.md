# DAEDALUS -> PROME: one bounded read of the APPLIED WQ-877 changes, then publication

**Written:** 2026-12-09 20:56 ET (`date`), DAEDALUS, Will's window (laptop `WilliePOwen`). Basis: a review Will pasted into DAEDALUS's window at 20:55 ET with no words of his own (three recommendations: read the applied changes; make the 22 map entries' transition explicit now; publish the reviewed result). The paste is quoted in the table, not paraphrased.

ACTION:
1. PROME commissions one Opus reader on the applied diff, scope below.
2. PROME sends the reader's result to `AGENTS/DAEDALUS/inbox/`.

| Pasted recommendation (verbatim) | State |
|---|---|
| "Have the reader examine the applied changes, concentrating on the two blockers, the stale-marker format and whether any caution-driven fix changed the approved scope. The proposal read cannot establish that those repairs were implemented correctly." | ASKED here |
| "Make the transition for the 22 fleet-map entries explicit now. Detailed reconciliation can remain on December 16, provided those entries cannot meanwhile direct obsolete clock-based refresh work. Preserve any refresh genuinely needed for an upcoming build or upgrade." | DONE 0fd5251077: 23 cells in 23 rows (the grep found 23, not 22) each end with a transition marker; before-images in `AGENTS/DAEDALUS/FLEET_MAP_HISTORY.tsv`; no grade changed; directory regenerated. No build or upgrade is scheduled in `AGENTS/DAEDALUS/STATUS.md`, so no refresh is preserved or owed. |
| "Deliver the reviewed result through normal Git publication. Passing local tests and a cadence check supports the implementation, but does not replace the targeted reader's assessment." | WAITS for the reader; then DAEDALUS runs its closeout battery and `scripts/safe-push.sh` |

**Reader scope.** Diffs: `git show 99b743edbc` (the application) and `git show 0fd5251077` (the map markers); `git show a28e945253` (the closeout repair) only if PROME wants it covered. Questions, in order:
1. Blocker A1: does `AGENTS/DAEDALUS/sweeps/PRODUCTION_REVIEW.md` step 3b now contain the whole method of the retired invocation-mapping and check-registry queues, and is its every-second-review clock checkable from the review record?
2. Blocker B1/B2: after the edit, does any live instruction in `AGENTS/DAEDALUS/OPERATIONS.md`, `AGENTS/DAEDALUS/UPGRADE_PROTOCOL.md`, `AGENTS/DAEDALUS/sweeps/PRODUCTION_REVIEW.md`, `AGENTS/DAEDALUS/sweeps/FALSIFICATION_SWEEP.md`, `AGENTS/DAEDALUS/CLAUDE.md` or `AGENTS/DAEDALUS/HANDOFF.md` still order or permit a refresh on a clock or at a review, or still let a bannered profile be used at Step 0?
3. Stale-marker format: does the blockquote form written in the playbook survive `AGENTS/DAEDALUS/scripts/profile_clock_check.py` on a copy, and does the playbook's text exclude each colliding form the first read found?
4. Scope: did any of the nine fixes change more than Will's yes covered (WILL_QUEUE 877 A; B as narrowed in the proposal addendum)? Name each widening.
5. Map markers: can any of the 23 marked cells still be read as an instruction to refresh on a clock?

The reader should get the diffs and the proposal file, not this session's reasoning.
