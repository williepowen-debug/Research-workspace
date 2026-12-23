# DRAFT: BOARD_CONSUMPTION_SPEC v0.39, corrections to one row of a small-items card (WQ-970)

**State:** INSTALLED 2026-12-23 as v0.39 with DAEDALUS F1 to F4; the live text is in BOARD_CONSUMPTION_SPEC.md, this draft is history. Will approved the rule 2026-12-23 14:57 ET (WILL_QUEUE row 970; packet `inbox/2026-12-23_from-PROME_RULING-wq970-correction-copies.md`). Reader asked: DAEDALUS, who read v0.38.

## Section 3.2, condition (5): replacement text

> (5) **Correction to one or more rows (v0.39, WQ-970, Will 2026-12-23 14:57 ET).** It is delivered to every desk whose copy held a corrected row, every ACTION recipient of the corrected card, every desk that received the whole card, and the desk that reported the error; two or more rows take the union. No other recipient of the corrected card gets a copy, and the register row names the same list. The card tool works out the list, never a hand (`corrects_rows`, `reported_by`; tests R1 to R13), and writes the register row. **If the holders cannot be told** (the owner table cannot be read, the delivery log does not match the slices, a row label repeats), it goes to every recipient of the corrected card. **Unchanged:** the BOARD banner, the INDEX back-marker and the `corrects:` header (section 3.6); a correction to a single-topic card, or to a card's text outside its owner table, goes to every recipient of that card; pull-complete desks as before; ACTION routing; the slices; who receives any card that is not a correction.

## Section 3.6 item 4: added sentence, after the `targets` definition

> **Exception (v0.39, WQ-970):** when the correcting card's front matter says `correction_delivery: "ROW-HOLDERS"`, `targets` = the correcting signal's `action:` and `info:` only (section 3.2 condition 5). The card tool writes both.

## Version line

> - **v0.39 (cut-over date):** section 3.2 condition (5) and section 3.6 item 4, row corrections go to the row's holders (WQ-970, Will 2026-12-23 14:57 ET "Go ahead with the shadow clone first build and instructions to Walter"). Dependents: `tools/dispatch_card.py` and tests R1 to R13; `scripts/corrections_boot_check.py` (DAEDALUS); charter Rule 10 version pointer; SPEC_OWNERSHIP.md; STATE.md section 1. Reader: DAEDALUS.

## What must change in the checker first (DAEDALUS's file)

`scripts/corrections_boot_check.py --write-compliance` requires `targets` to cover the corrected card's recipients and the correcting card's. A correct narrowed row therefore prints SHORT-TARGETS, and its message says to add the desks back. Proposed: when the correcting card's front matter has `correction_delivery` starting `ROW-HOLDERS`, require only the correcting card's own recipients. Every other row is checked as now.

## Cut-over, in one sitting

Checker change live, then apply `dispatch_card.patch` and `test_dispatch_card.patch`, the three spec edits, and the version pointers; run the tests, `version_drift_check.py` and `--write-compliance`.
