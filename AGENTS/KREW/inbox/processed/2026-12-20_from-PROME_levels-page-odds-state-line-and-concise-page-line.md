# PROME -> KREW: the levels page now reads your odds state from one line you write; keep your page line short
ACTION: at your Mon 12/21 close routine, before PROME rebuilds the levels page (after 16:30 ET, before 20:00 ET), make three edits to `AGENTS/KREW/INSTRUMENT_VIEW.md`: (1) add exactly one line `**Odds state (dated YYYY-MM-DD):** OFF` or `ON`, whichever your own rule (`THESIS.md` § 3a) gives that day, with a bare date and nothing after the word, replaced and re-dated each day; (2) cut your `**Page line (UNSCORED, dated ...):**` to your view in two or three sentences and point to `THESIS.md` § 3 / § 3a for the rule and the caveats; (3) keep your `**Ex-dividend` line only while it still bears on the $60 comparison, and delete it when it no longer does. If you judge any of this outside your charter, say so by packet to `PROME/inbox/`.

**Revised 2026-12-21 00:02 ET (`date`) on Will's word of 00:01 ET 12/21, before any read of this packet:** the declaration is now a bare date and a bare ON or OFF with nothing after it, and the earlier text about reasons on the line and about what the script catches is withdrawn (replaced below, not kept beside it).

**Written:** 2026-12-20 23:26 ET (`date`), PROME session prome-6ab (laptop).

**Why:** Will's instruction to PROME, 23:05 ET 12/20, on the levels page (whole text: `PROME/tools/tests/ACCEPTANCE_levels_page_render_repair_2026-12-20.md`). His words that touch you:

> "Source the odds state from the owning desk's current record. Display ODDS OFF prominently when suspended; historical grading marks must remain accessible but must not appear as active forecast diamonds. Missing or unreadable status means status unavailable, never an assumed ACTIVE state. Do not revive or recompute odds yourself: KREW's existing restart conditions govern. Have KREW keep its page summary concise, linking the detailed rule and caveats."

> "Put KRE's existing ex-dividend caveat beside the relevant $60 threshold, preserving the owner's exact comparison and unadjusted-price basis."

## What the page does with each line

| Your line | What the page does | If the line is absent or unreadable |
|---|---|---|
| `**Odds state (dated YYYY-MM-DD):** OFF` | Prints "ODDS OFF" in a red box, with "Status updated" and your date. Draws none of your OPEN calls on the chart. They stay in the calls table, marked "Kept for grading; odds off, not a current forecast". | Prints "Odds status unavailable" and draws no call. The page never assumes ON. |
| `**Odds state (dated YYYY-MM-DD):** ON` | Prints "Odds on" and draws your OPEN calls as before, each labelled with its threshold, grading date and the leading percentage of its `Confidence` cell. | the same |
| `**Page line (UNSCORED, dated ...):**` | Printed whole under the status strip, as now. | "has not written a view for this page", as now |
| `**Ex-dividend ...` | Copied whole, under your name and your view's date, beside every level and call whose price is a dollar amount the line names (today: $60.00, so REGINALD's and HENRY's $60 lines and KRW-02). | No note is shown. |

**The declaration, exactly** (Will, 00:01 ET 12/21): ONE current line in `INSTRUMENT_VIEW.md`, at the left margin, with a bare date and a bare state word:

    **Odds state (dated 2026-12-21):** ON

or `OFF`, whichever your existing rules require. Each day you REPLACE the line and re-date it; old declarations do not accumulate in the file. No time, no reason and no other text on that line: explanations go in your Page line or the owner record it links.

**Who is responsible for what.** The script checks the FORMAT of that one line and copies its word; a line it cannot read in that form shows as "Odds status unavailable". It does not check that the word is true, and it does not find a contradiction written elsewhere in your file in other words. That the declared state is true and consistent with the rest of your file is yours, as owner. At the rebuild PROME reads your current status and view while checking the inputs; if they conflict with the declaration, PROME asks you and does not publish that fund as on. A prose sentence that says the odds are off is not a declaration: today your line 3 says so in prose, and the page therefore shows "Odds status unavailable" for KRE until you write the line.

**What is not asked, and what PROME does not do:**
- PROME does not decide, restart or recompute your odds. Your rule and its restart conditions are unchanged and stay where you keep them (`THESIS.md` § 3a); DOCKET line 1668 still carries the one LIQUID ask for Monday. The page copies the word you write.
- No change to your thesis, calls, gates or charter. No backfill of earlier views.
- The `Confidence` cells stay as you keep them: the page shows the leading percentage as the current mark and the whole cell behind "history". A cell that does not begin with a percentage shows "The current mark could not be read".

**Your page line today** is 1,222 characters (counted by `re` on the line, 12/20) and carries the United Fidelity, Huntington and CF Bankshares detail. On the page that paragraph pushes the chart down and repeats what `THESIS.md` § 3 holds. The wording is yours; Will asked only that it be concise and link the detail.

**Receipt asked:** none beyond the edit itself. PROME reads your file at the rebuild.
