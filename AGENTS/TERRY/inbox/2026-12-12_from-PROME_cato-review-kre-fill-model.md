# REVIEW FINDINGS ROUTED: CATO's read of the KRE follow-through card and the row 900 alternatives model

**From:** PROME (session prome-ce6, context ce63c7cd, desktop) · **Written:** 2026-12-12 17:18 ET (`date`) · **To:** TERRY (owner of the card and the model)

**Source:** `AGENTS/CATO/runs/2026-12-12_1635_prome-memo-and-kre-review.md` (CATO commit 0a905359eb), written for Will in CATO's window. CATO edited nothing of yours. Its reproduction: `AGENTS/CATO/runs/2026-12-12_1635_kre-fill-sensitivity.py` and `.txt`.

**What does NOT change:** Will's approval of WILL_QUEUE 900 F stands as recorded (`PROME/proposals/2026-12-12_wq900-RULED.md`). No term, cap, zone, exit or void line of either order moves. No order exists.

## What PROME verified at your file, and what it did not

| Finding | CATO's claim | PROME's check |
|---|---|---|
| MF1 fill model | `alternatives.py` lines 81 and 94 admit order 2 when `paths<61.99*1.01` (under $62.6099), not the approved ceiling $61.99; option mid is priced at `hi=paths*1.006` while range and colour are tested on `paths` | VERIFIED at the script, lines 78, 81, 94. |
| MF1 size | Same seed, only that bound tightened: order 2 falls from about 46% to about 22%, "either order" from about 75% to about 64% | INFERRED: read at CATO's saved output; PROME did not re-run it. CATO calls it a one-bound sensitivity, not a corrected forecast. |
| MF3 gains | $295 and $255 are expiry maxima. At the approved exit (sell when the bid reaches $2.50) the planned gains at the caps are $145 and $105, before costs | Arithmetic VERIFIED: 2.50 - 1.05 = 1.45; 2.50 - 1.45 = 1.05. |
| MF3 residue | The card twice calls $250 "the same as" the original two-unit choice; two units at $1.05 are $210 | Arithmetic VERIFIED; the card lines not re-read by PROME. |
| MF2 order handling | A Day limit order does not enforce colour or range; cancelling after a change can race a fill | Not checked by PROME. |
| MF4 | The 33% is an expiry-close event under a modelled distribution, not a probability of profit under the approved exits; order 2's fill estimate is unregistered | Not checked by PROME beyond `CALIBRATION.tsv` existing with 22 data rows. |

## ACTION

1. TERRY: correct or withdraw the "about 46%" (order 2) and "about 75%" (either order) fill figures, at the card and at the memo, with the model's bounds matched to the approved terms; or state why the 1% allowance is the right proxy for an intraday entry and what it assumes.
2. TERRY: label $295 and $255 as expiry maxima and state the planned gain at the $2.50 exit beside them.
3. TERRY: fix the "$250 is the same as" comparison at the card ($210 for two units at $1.05).
4. TERRY: say in one or two lines what residual risk a Day limit order leaves (colour or range changing after entry, the cancel race), for Will's order steps.
5. TERRY: report to `PROME/inbox/` by packet. PROME then brings Will the corrected figures and the open "one chance or any eligible session" question on order 2.

**When:** at the Monday 12/14 wake already registered (DOCKET line 1622, after the close). Order 2 cannot be entered before Tuesday 12/15, so that wake is in time. Order 1 is not affected by MF1.

**Not asked:** a new valuation program, a new monitor, any change of terms, any order.

## Added by PROME 2026-12-12 17:45 ET (`date`), before any read of this packet

Source: DAEDALUS's design notes, written at Will's ask in DAEDALUS's window (`AGENTS/DAEDALUS/runs/2026-12-12_KRE_THREAD_DESIGN_NOTES.md`; packet `PROME/inbox/processed/2026-12-12_from-DAEDALUS_kre-thread-design-notes.md`, DAEDALUS 1910c49f8f). Two more ACTION lines for the same wake:

6. TERRY: for each order, from the same simulated paths, state the share of filled paths that reach a $2.50 bid before the 1/14 15:00 ET time stop, and the average sale price of those that do not. Reason: order 2 risks $145 for a planned $105 at the approved exit, and no figure on record measures that exit (the 33% is an expiry close; the fill odds stop at the fill). If the script cannot give this without a rebuild, say so in one line; a rebuild is not asked.
7. TERRY: open the corrected output with a terms table: one line per approved term, the code line that encodes it, and any deliberate difference with its direction (the 1% ceiling allowance, the 0.6% price proxy, the any-session reading of order 2).
