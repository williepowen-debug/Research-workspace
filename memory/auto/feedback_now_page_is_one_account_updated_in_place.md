---
name: feedback_now_page_is_one_account_updated_in_place
description: PROME's NOW page (SCRATCH.md) is ONE current account that a checkpoint or pickup edits in place; never a stack of dated checkpoint and pickup bullets (Will 12/23)
metadata:
  type: feedback
symptoms: "the bullets below still govern where not overtaken", "RESTART CHECKPOINT 3 bullet on top of CHECKPOINT 2", "NOW page over its read budget mid-session", "pickup re-reads nine same-day bullets", "kept the newest bullet and dropped the rest"
---

Will, 2026-12-23, prompt clock 21:55 ET, in PROME's chat (pasted text he sent as his direction, after CATO and NEON reviewed PROME's own examination of its boot and pickup): "Reconcile SCRATCH.md into one current account of next actions, dependencies and session state. Update that account in place instead of stacking checkpoint and pickup narratives." And: "Do not simply keep the newest bullet and discard the rest. Preserve every surviving assignment, approval, restriction, unresolved PARTIAL/UNKNOWN condition, original session/run identity, consumed allowance and review ceiling. Keep obligations in their existing authoritative ledgers and historical evidence in existing archives/reports."

**Why:** on 12/23 the page stood at 45,362 B against a 32,550 B read budget. Its § Next held nine layered same-day bullets (three checkpoints, two pickups, two boots, two state notes), each saying the ones below still governed where not overtaken, plus about a dozen older "still binding" pointer bullets. Every pickup had to re-read and reconcile all of it by reading, which is slow and is where a limit gets lost.

**How to apply:**
- At a checkpoint, a pickup or a mid-session state change, EDIT the lines of the one account (the numbered next actions, the limits, the review counts). Add no dated bullet. The session header carries the stamps.
- When text leaves the page it leaves word for word into `PROME/archive/SCRATCH_ROTATED_<date>.md`, one block per line with its crc32, and the result gets the blind read its change class requires, counted inside the page's existing episode (no fresh budget).
- Stop below 22,785 B (70% of the budget), per `AGENTS/DAEDALUS/BLUEPRINTS/READ_CAP.md` rule 5.
- Same message, two related instructions: on a pickup use `boot_read.py --section` where the procedure calls for a section (STATUS "Restrictions — standing, binding this session"; WALTER `LAST_COMPLETION.md` "WILL_NEEDS"), each to eof, and never silently narrow a whole-file requirement; and improve the existing process rather than add a framework, checker or recurring audit ([[feedback_fewer_checkers_and_rules]]).
- Deferred by Will in the same message, do not start: an early daily note; a mandatory gate refresh at a checkpoint. Not to be removed: the two conditional rule sections of `PROME/BOOT_MODULES.md` (their contents go beyond the command the gate prints).

Interpretation that is PROME's, not Will's words: closeout-only lists (done without asking, skipped controls) may sit behind a pointer to their verbatim archive block, because the pickup does not need them and the closeout reads the block.

Related: [[finding_correction_beside_an_instruction_leaves_two_live_instructions]], [[finding_header_edit_is_the_edit_most_mistaken_for_maintenance]], [[finding_summary_section_merges_what_the_body_separates]].
