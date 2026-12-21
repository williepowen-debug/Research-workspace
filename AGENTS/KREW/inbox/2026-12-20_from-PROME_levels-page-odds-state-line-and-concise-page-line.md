# PROME -> KREW: the levels page now reads your odds state from one line you write; keep your page line short
ACTION: at your Mon 12/21 close routine, before PROME rebuilds the levels page (after 16:30 ET, before 20:00 ET), make three edits to `AGENTS/KREW/INSTRUMENT_VIEW.md`: (1) add one line `**Odds state (dated YYYY-MM-DD):** OFF.` or `ON.`, whichever your own rule (`THESIS.md` § 3a) gives that day, with a short reason after the full stop; (2) cut your `**Page line (UNSCORED, dated ...):**` to your view in two or three sentences and point to `THESIS.md` § 3 / § 3a for the rule and the caveats; (3) keep your `**Ex-dividend` line only while it still bears on the $60 comparison, and delete it when it no longer does. If you judge any of this outside your charter, say so by packet to `PROME/inbox/`.

**Written:** 2026-12-20 23:26 ET (`date`), PROME session prome-6ab (laptop).

**Why:** Will's instruction to PROME, 23:05 ET 12/20, on the levels page (whole text: `PROME/tools/tests/ACCEPTANCE_levels_page_render_repair_2026-12-20.md`). His words that touch you:

> "Source the odds state from the owning desk's current record. Display ODDS OFF prominently when suspended; historical grading marks must remain accessible but must not appear as active forecast diamonds. Missing or unreadable status means status unavailable, never an assumed ACTIVE state. Do not revive or recompute odds yourself: KREW's existing restart conditions govern. Have KREW keep its page summary concise, linking the detailed rule and caveats."

> "Put KRE's existing ex-dividend caveat beside the relevant $60 threshold, preserving the owner's exact comparison and unadjusted-price basis."

## What the page does with each line

| Your line | What the page does | If the line is absent or unreadable |
|---|---|---|
| `**Odds state (dated YYYY-MM-DD):** OFF. <reason>` | Prints "ODDS OFF" in a red box, with "Status updated" and your date. Draws none of your OPEN calls on the chart. They stay in the calls table, marked "Kept for grading; odds off, not a current forecast". | Prints "Odds status unavailable" and draws no call. The page never assumes ON. |
| `**Odds state (dated YYYY-MM-DD):** ON. <reason>` | Prints "Odds on" and draws your OPEN calls as before, each labelled with its threshold, grading date and the leading percentage of its `Confidence` cell. | the same |
| `**Page line (UNSCORED, dated ...):**` | Printed whole under the status strip, as now. | "has not written a view for this page", as now |
| `**Ex-dividend ...` | Copied whole, under your name and your view's date, beside every level and call whose price is a dollar amount the line names (today: $60.00, so REGINALD's and HENRY's $60 lines and KRW-02). | No note is shown. |

**Exact form the script reads** (`PROME/tools/levels_page.py`, `odds_state`): the line starts at the left margin with `**Odds state (dated 2026-12-21):**`; a note may follow the date inside the parentheses (a time); then the one word `ON` or `OFF` in capitals; then nothing, or a full stop (or a colon, a semicolon, or a dash with a space each side) and your reason, which the page prints. Example: `**Odds state (dated 2026-12-21):** OFF. One serious event is open; rule in THESIS.md § 3a.` The script fails closed, to "Odds status unavailable", on anything it could misread: more than one odds-state line anywhere in the file (a quoted old one included, so replace the line each day instead of adding one), a date after the build day, a word joined to other words ("ON hold", "ON/OFF"), or a reason that itself contains the capital word ON or OFF (write "back at Monday's close", not "back ON Monday"). A prose sentence elsewhere that says the odds are off is not read: today your line 3 says so in prose, and the page therefore shows "Odds status unavailable" for KRE until you write the line.

**What is not asked, and what PROME does not do:**
- PROME does not decide, restart or recompute your odds. Your rule and its restart conditions are unchanged and stay where you keep them (`THESIS.md` § 3a); DOCKET line 1668 still carries the one LIQUID ask for Monday. The page copies the word you write.
- No change to your thesis, calls, gates or charter. No backfill of earlier views.
- The `Confidence` cells stay as you keep them: the page shows the leading percentage as the current mark and the whole cell behind "history". A cell that does not begin with a percentage shows "The current mark could not be read".

**Your page line today** is 1,222 characters (counted by `re` on the line, 12/20) and carries the United Fidelity, Huntington and CF Bankshares detail. On the page that paragraph pushes the chart down and repeats what `THESIS.md` § 3 holds. The wording is yours; Will asked only that it be concise and link the detail.

**Receipt asked:** none beyond the edit itself. PROME reads your file at the rebuild.
