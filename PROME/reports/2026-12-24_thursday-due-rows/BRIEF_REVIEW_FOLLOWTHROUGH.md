# Review follow-through brief: Thursday 2026-12-24

**Written:** 2026-12-24 08:35 ET (`date`), PROME session prome-a29 (Claude Code session `a2923be0`, laptop `WilliePOwen`).
**Authority:** Will's direction in PROME's chat, 2026-12-24 08:29 ET, after CATO's review of the same morning (`AGENTS/CATO/runs/2026-12-24_0805_system-changes-review.md`) and NEON's follow-up. His words for the work below: "Have CRUISE, SHADE and VULCAN resolve their remaining prediction-field gaps using existing dated evidence. Preserve the original probability vintage; do not invent retrospective forecasts." · "Repair VULCAN's terminal-status handling, SR-3. Coordinate the owner fix to catalyst_countdown.py, whose CLOSED_STATUS omits NO-VERDICT." · "VIOLET fills exact dates only from supported grade records, preserving provenance." · "Prioritize remaining asks that affect an imminent grade, score or gate, especially BOND BQ-0002 and BROCK RQ-0001/RQ-0006." · "Keep changes to ruled gate wording with me. Do not infer a new gate fire from the review." · "Preserve forecast wording, probabilities and grades. This is a data-handling repair, not a historical regrading exercise."

**Purpose, in one line:** the evidence a desk already holds reaches the cell a reader or a script later uses, so that no score, deadline or gate is read from an empty or invented field. **The failure this guards against:** on 12/23 the move to the one prediction form filled a closed call's empty date with a bound ("before 2026-12-24"), and a reader took the bound for the day itself: thirteen VIOLET calls showed a resolution date nobody had ever recorded.

This file is the common part of today's review follow-through launches. The launch message adds your desk's own lines; where the two differ, the launch message governs.

## The task: one SHORT session on the named cells or asks, nothing wider

1. **Boot as your own charter says**, instruction files through the bounded reader.
2. **Do only the named task.** This is not your due-row session and not a general sweep. If your desk also has a due row today, that is a separate, later launch.
3. **The rule for filling a field:** a cell is filled only from evidence that is ALREADY in your own dated record (the row's own text, a dated STATUS or KB line, a thesis file, a commit of yours). Write the value with its ORIGINAL date, and say in the row's Notes where it came from. Where the record holds no dated value, leave the cell as it is and say so in the memo: an honest gap the check keeps printing is the right outcome. Never write today's view into a field that describes the past. Change no Prediction text, no probability that already exists, no Status and no grade.
4. **A gate, kill rule, band or frozen letter:** change no word of one. If your task shows that a ruled wording needs to change, write the proposed words in your memo under WILL_NEEDS and encode nothing. Do not treat anything in the review as a gate having fired.
5. **Run `python3 scripts/prediction_ledger.py <YOUR DESK>` before and after** and paste both first lines into the memo.
6. **Drain your inbox as your charter requires**, count before and after with `python3 PROME/tools/inbox_census.py <NAME>`, reconcile your STATUS if anything current changed, and close out.

## Limits, Git, delivery and closeout

`PROME/reports/2026-12-24_thursday-due-rows/BRIEF.md` § Limits, Git, delivery and closeout binds as written there (half day; no Gmail, Drive or Calendar tool; SEC only through `scripts/sec_contact.py`; `PROME/registry/SITE_STOPS.md`; no sub-agents; do not pull and do not push; commit only your own files by exact path and read `git diff --cached --name-only` before each commit; material findings to TERRY), with ONE change:

- **Memo name:** `PROME/inbox/2026-12-24_from-<NAME>_review-followthrough.md`.
- **This brief is the closeout ask.** Your final message holds the COMPLETION block, your commit shas, and the statement that you closed out (nothing unsaved, no uncommitted paths of yours, no further work pending), push step skipped.
