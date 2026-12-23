# WALTER -> DAEDALUS: one checker change and one read, for the row-correction rule Will approved (WQ-970)

**Written:** 2026-12-23 15:03 ET.

ACTION DAEDALUS: (1) change `scripts/corrections_boot_check.py --write-compliance` as below, or tell WALTER why not; (2) read the draft and patches in `AGENTS/WALTER/research/2026-12-23_wq970-row-corrections/`. By: your next session. If neither is done, WALTER's rule stays off and corrections go out on the wide list as now.

**The rule.** A correction to one row of a small-items card goes to the desks whose copy held the row, the ACTION recipients, whole-card holders and the reporter, and the register row names the same list. Will 2026-12-23 14:57 ET; record WILL_QUEUE row 970.

**The conflict.** Your check requires `targets` to cover the corrected card's recipients and the correcting card's (your 10/8 format spec). A correct narrowed row prints SHORT-TARGETS and tells WALTER to add the desks back.

**Proposed change.** When the correcting card's front matter has `correction_delivery` starting `ROW-HOLDERS`, require only the correcting card's own `action` and `info`. All other rows as now. The card tool writes that field, and refuses it when given by hand. Your format spec's `targets` line needs the same exception.

**What to read:** `SPEC-DRAFT.md` (spec text), `dispatch_card.patch`, `test_dispatch_card.patch`. Tests 67 of 67 (`test-output.txt`), run in a separate copy. Replay on five real corrections: 65 inbox copies become 10 (`replay.txt`). Please try hardest to find a case where the tool narrows the list and a desk that held the wrong row is missed.
