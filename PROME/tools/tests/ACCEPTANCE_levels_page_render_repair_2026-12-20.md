# ACCEPTANCE — levels page: chart collapse, status vintage, tiles, dates, precision, lighter default view

**Written 2026-12-20 23:09 ET (`date`), BEFORE any edit, by PROME session prome-6ab (context 6ab332a3, laptop).** Will's instruction, PROME's chat, prompt clock 23:05 ET Sun 2026-12-20, pasted text, whole and unedited below. Findings: `AGENTS/CATO/runs/2026-12-20_2256_levels-page-review.md` (CATO 4faaf51f86, e0bb188ef0; LP-1 to LP-6), read whole. Base: `PROME/state/levels_page/index.html` equals the published page document byte for byte (store document `files/index.html`, version 5; sha256 of both begins 52800c5aedd1; compared 12/20).
**reads: 3** (the ceiling; all three on the result: one on the whole repair, two bounded to `odds_state` after its fixes. Will stopped any fourth edit-and-review cycle on the odds reader, 00:01 ET 12/21; his words are below.)

## Will's words, whole

> PROME — Keep the levels page under WQ-938 A and fold these focused repairs into Monday’s existing DOCKET 1757 rebuild. Use the current page and components; no second dashboard or broader redesign.
>
> CATO’s consolidated findings are in AGENTS/CATO/runs/2026-12-20_2256_levels-page-review.md, including the NEON follow-up. The supplied PDF shows the rendering problem; the source review identifies its mechanism. Live interactive behavior remains to be verified.
>
> Please address the following:
>
> 1. Fix the QQQ chart collapse. The chart currently uses complete probability-revision histories as labels and reserves an uncapped right margin for them. Use short labels containing the threshold, date and applicable probability mark. Preserve full revision histories in expandable detail, reusing the existing components. Also bound label space and guarantee a usable plotting width—the shorter text alone is insufficient. Both the price and relative-performance panels must draw correctly.
> 2. Separate settled-price vintage from current operating status. Show “Prices through…” and “Status updated…” separately. Source the odds state from the owning desk’s current record. Display ODDS OFF prominently when suspended; historical grading marks must remain accessible but must not appear as active forecast diamonds. Missing or unreadable status means status unavailable, never an assumed ACTIVE state. Do not revive or recompute odds yourself: KREW’s existing restart conditions govern. Have KREW keep its page summary concise, linking the detailed rule and caveats.
> 3. Clarify nearby-level tiles without inventing an analytical rule. Label them “Nearest recorded level above/below” and show the owner’s latest state beside the value. Apply the same clarity to the “inside” tile. Do not automatically exclude every broken level: former support can remain relevant as resistance. Use an “active” subset only if the owner already defines it. A filled gap must not be described as open. Keep the saved summary and rendered selections consistent.
> 4. Correct upcoming-date presentation. Use the current America/New_York calendar date, retaining today’s entries when their time is unknown. Move past market events into recent history, but retain pending desk grades as overdue until their owner closes them. Keep the calendar’s source/update date visible. An old snapshot with no future entries should say that—not imply the current calendar is empty. Date filtering must not imply fresh data or declare an ongoing event completed.
> 5. Make the small accuracy improvements. Show cents or sufficient precision instead of rounding a positive nearby distance to “+0.0%.” Put KRE’s existing ex-dividend caveat beside the relevant $60 threshold, preserving the owner’s exact comparison and unadjusted-price basis.
> 6. Lightly simplify the default view after the functional repairs. Keep the last settled close, nearby recorded levels and their status, current desk view/odds state, and upcoming events prominent. Keep complete histories and filled/broken records available through expandable detail. Preserve ownership, provenance and historical records.
>
> Use the existing review requirements. Verify the repaired rendering before publication and inspect the published result afterward, alongside the existing dataset checks. Cover both funds, both chart panels, all three time windows, desktop and narrow widths, long confidence histories, OFF/unavailable status, broken-but-retained levels, filled gaps, weekend/New York date boundaries, overdue grades and stale calendar data.
>
> Return a concise receipt stating what changed, what was tested, what was actually seen on the rendered page, and any remaining limitations. If the hosted rendering cannot be inspected, report that as UNVERIFIED; CSV hashes alone are not proof that the display works. No trading rule, threshold, odds-restart condition or broker action is authorized by this repair.

## The defects, in their own terms

1. **Collapse.** `index.html` builds each scored call's chart label from the whole Confidence cell (QUB-03's is 1,043 characters) and sets the right margin to the widest label with no bound. The x-scale then ends at `W - mr`, which goes negative, and both panels share that scale.
2. **Vintage.** The page has one date per fund (the last close). A desk's operating state (odds suspended or not) has its own date and is nowhere a field; calls are drawn as diamonds whenever their ledger Status is OPEN.
3. **Tiles.** The three tiles pick by position only and print no state, so a broken zone or a filled gap reads as a live level.
4. **Dates.** "Next dates" is the first three rows of a snapshot and the table's window starts at the snapshot's first row, so an old snapshot shows passed dates as next.
5. **Precision.** A distance under 0.05% prints as "+0.0%". KREW's ex-dividend note about the $60 close sits only in the dense text.
6. **Default view.** Full revision chains and the track-record prose stand in the default reading path.

## The contract chosen

- **Short call label:** `ID`, the comparison sign and threshold, the grading date, and the leading percentage of the Confidence cell (the desk's current mark). A cell with no leading percentage gives no mark and the label says so; the page never picks a figure out of the history. The whole cell stays in `calls.csv` and is shown in the calls table behind the page's existing "more" disclosure.
- **Bounded label column:** the right margin is at most what leaves the plot the larger of 160 px and 55% of the chart's width; a label that does not fit is cut with an ellipsis (its full text is in the table and the tooltip).
- **Odds state is the desk's own line**, one per desk, in its `INSTRUMENT_VIEW.md`: `**Odds state (dated YYYY-MM-DD):** ON` or `OFF`, optionally followed by the desk's short reason. The builder copies it into `summary.csv` as ON, OFF or UNAVAILABLE. No line, or a line whose label or value cannot be read, is UNAVAILABLE. Nothing is inferred from other prose, and ON is never a default. The page computes, restarts and re-marks nothing.
- **Diamonds only when ON.** With OFF or UNAVAILABLE the chart draws no call diamond, line or label and says how many calls are held back and why; the calls table still lists every call with its mark and history, labelled as kept for grading.
- **Tiles select exactly as before** (position only, every recorded level, other desks' lines included). No "active" subset is used because no owner defines one. Each tile prints the owner's latest state from the ledger; another desk's line prints "graded only by its owner".
- **Today is the New York calendar date in the reader's browser.** A date equal to today stays in "upcoming" (its time is unknown). A market date before today moves to a recent-history list, worded as "dated before today", never as finished. A desk grade before today stays up front as overdue, worded as pending when the snapshot was built. The snapshot's build date and each desk's calendar-file date are printed beside the dates. A snapshot with nothing dated today or later says so and says it is not a statement about the desk's current calendar.
- **Distance:** dollars and cents always; the percentage takes a second decimal when one decimal would print zero for a non-zero distance.
- **Ex-dividend note:** the line beginning `**Ex-dividend` in the desk's `INSTRUMENT_VIEW.md`, copied whole and attributed with the view's date, shown beside every level and call on that fund whose price is a dollar amount the note itself names.

## Acceptance conditions

**Chart (both funds, both panels, windows 126 / 252 / 505, widths 1163, 640, 360 and 320 px)**
1. The x-scale's right end is greater than its left end and the plot is at least 50% of the chart width at every width tested; the price path's and the relative path's drawn extent lies inside the chart's own width.
2. No chart label holds more than 60 characters, and no label's right edge passes the chart's right edge.
3. With today's real ledgers (QUB-03's 1,043-character cell) and with a fixture cell of 5,000 characters, conditions 1 and 2 hold.
4. The calls table shows the current mark first and the whole Confidence cell, unshortened, behind "more".
5. A Confidence cell with no leading percentage draws a label with no percentage and a table cell that says the mark could not be read; nothing is taken from the history.

**Status**
6. `Odds state (dated 2026-12-20): OFF …` gives OFF with that date and the desk's reason; `… ON` gives ON; a missing line, a wrong label, a missing date, or a value other than ON or OFF gives UNAVAILABLE, each with a reason that tells "not written" from "could not be read". `--selftest` carries these.
7. The page prints "Prices through <date>" and "Status updated <date>" as two separate items for each fund.
8. OFF: the words "ODDS OFF" stand in the fund's status strip; the chart has zero call diamonds, call lines and call labels; the calls table still lists that fund's calls, each marked as kept for grading. UNAVAILABLE: the strip says the status is unavailable, never ON or active, and the chart likewise draws no diamonds. ON: diamonds are drawn as before, with short labels.
9. The other fund's calls are unaffected by one fund's state.

**Tiles**
10. Tile titles read "Nearest recorded level above", "Nearest recorded level below", and for the third "Recorded zone or gap the close sits inside"; each tile prints the selected row's state.
11. The rows the tiles show are the rows `summary.csv` names in `next_above`, `next_below` and `inside`, and `summary.csv` carries the same state text.
12. A broken level that is nearest stays selected and prints "Tested: broke (date)"; a filled gap that is selected prints "Filled (date)" and the word "open" does not appear in the tile.

**Dates**
13. With today set to a date after every row, "Next dates" says there is no upcoming date in this snapshot, names the snapshot's date, and does not say "None registered".
14. A market date before today is absent from "Next dates" and the two-week table and present in the recent-history list. A row dated today is in "Next dates".
15. A desk grade dated before today is shown as overdue, with the snapshot date, and is not in recent history.
16. Today is taken in America/New_York: at 2026-12-21 03:30 UTC (Sunday 22:30 in New York) the page's today is 2026-12-20, and a row dated 12/20 is still upcoming.
17. The dates block prints the snapshot's build date and each desk's calendar-file date.

**Precision and the note**
18. QQQ's 678.13 against a 677.90 close prints "+0.23" and "+0.03%", never "+0.0%". A distance of exactly zero inside a zone prints "inside" as before.
19. With KREW's file as committed, the KRE rows at 60.00 (REG-T-01, HEN-KRE-R) and the call KRW-02 carry KREW's ex-dividend note whole, attributed to KREW with the view's date; a level at another price does not. With no such line in the desk's file, no note is shown and nothing else changes.

**Default view and records**
20. Every level row of the old page is still on the new page (main table or the "every row" disclosure), with its owner, record id and the desk's later rows; no level is dropped for its state.
21. `levels_*.csv` keeps each old column with the same value for every row, except `dist_pct` where condition 18 applies; new columns are added at the end. `prices_*.csv` is unchanged by the edit for the same input.
22. `--selftest` exits 0 with the old cases unchanged and the new ones added.
23. The one-writer rule holds: every word the data decides is written inside a `data-draw` element; scripts write nothing else.

## Neighbours considered

- **Ordinary:** conditions 20 to 22; the KRE chart, which drew before, still draws with the same levels.
- **Overlap:** one fund OFF and the other ON on the same page (condition 9); a level that is both nearest and carries the ex-dividend note; markings that share one chart label ("same place") still share it after truncation.
- **Wrong owner:** REGINALD's and HENRY's lines keep "graded only by its owner" and never take a KREW state; the ex-dividend note on REGINALD's 60.00 line is printed as KREW's note, not as REGINALD's condition.
- **Missing information:** no odds-state line (condition 6); no leading percentage (5); no ex-dividend line (19); an empty or failed events file keeps its own "did not load" words; a call with no grading date is not drawn, as before.
- **Concurrent activity:** N/A for the build (one read of each committed file, no write to a desk's file). For publication: the published page document is read again and compared with the base before it is replaced, because a person can edit the page's words by hand.

## Not covered, declared

- Whether a desk's state line is true. The page prints the owner's line and its date; a desk that has not updated its line shows an old date, which is why the date is printed.
- A desk grade closed by its owner after the snapshot was built still shows as overdue until the next build. The page says "pending when this snapshot was built".
- Actual browser font metrics on Will's devices. The local check uses headless Chrome on this laptop with stand-in style tokens; the hosted page is inspected separately after publication, and reported UNVERIFIED if it cannot be.
- The tooltip and the window buttons are exercised by script in the local check, not by a hand on a touch screen.
- No level, threshold, odds figure or restart condition is changed, added or computed by this repair.

## Status, 2026-12-20 23:39 ET (`date`), PROME prome-6ab

**Nothing is published.** The hosted page is still the 12/18 document (store document `files/index.html`, version 5), whose QQQ chart is collapsed. `PROME/state/levels_page/index.html` in the repository is now the REPAIRED page and so no longer mirrors the hosted one; the base to compare the hosted document against at publication is `git show cde6eaeae6:PROME/state/levels_page/index.html`. The CSV files in `PROME/state/levels_page/` are still the 12/18 build as published. Publication is DOCKET line 1757 (Mon 12/21 rebuild).

| State | What |
|---|---|
| **IMPLEMENTED** | All six points, in `PROME/tools/levels_page.py` and `PROME/state/levels_page/index.html`. One wording difference from condition 4: the disclosure on a call's odds is labelled "history", not "more" (same component, `details.lv-more`). Two desk packets ask KREW and QUBE for the one line the page reads (`AGENTS/KREW/inbox/2026-12-20_from-PROME_levels-page-odds-state-line-and-concise-page-line.md`, `AGENTS/QUBE/inbox/2026-12-20_from-PROME_levels-page-odds-state-line.md`). |
| **TESTED** (author's own) | `--selftest` rc 0. `PROME/tools/tests/levels_page_rig.py` (headless Chrome, the page drawn from a scratch build of the 12/18 closes): 912 of 912, at widths 1163, 640, 360 and 320 and windows 126, 252 and 505, both funds, both panels, with ON, OFF and UNAVAILABLE states, the 5,000-character fixture, the filled-gap and overdue-grade fixtures and the New York date boundary. The same rig run on the page as it stood at cde6eaeae6 fails 531 of 912, with the QQQ price path drawn at x = -4661 on a 574 px chart: the rig reproduces the defect it guards. PROME looked at four screenshots (desktop and 360 px, QQQ ON with KRE OFF; as built; the long fixture): both charts and both lower panels draw, labels are short, "ODDS OFF" stands in a red box, tiles carry the state line, the ex-dividend note stands in the KRE below-tile and on both $60 rows and KRW-02. |
| **INDEPENDENTLY VERIFIED** (reader 1, Sonnet, own counterexamples and nine page mutations) | Conditions 1 to 3 at widths 320 and up; 4, 5, 7 to 14, 16, 17, 19, 21 to 23; no HTML injection path (hostile `mark`, `call`, `caveat`, notes: nothing inserted as HTML); the one-writer rule by reading every write and by a mutation the watcher caught; New York date across both daylight-saving changes and the year end; old CSV columns unchanged in name, order and value, new ones appended. |
| **STILL UNRESOLVED** | The `odds_state` counterexamples below: not fixed, and accepted by Will as limitations under the one-line convention (00:01 ET 12/21). Then the declared residue. |

### `odds_state`: accepted limitations, not fixed (corrected 2026-12-21 00:03 ET (`date`) on Will's word)

**Correction.** This block first said that every remaining failure needs the desk to state its odds twice. That was wrong and is withdrawn: reader 3's own single-line cases disprove it. The record now separates the two kinds.

**What the function is.** FORMAT VALIDATION of one desk-owned declaration, by the convention Will set:

    **Odds state (dated 2026-12-21):** ON

(or OFF): exactly one current line, a bare date, a bare word, replaced and re-dated each day; explanations in the Page line or the linked owner record, not on that line. A missing or malformed declaration gives UNAVAILABLE and the page draws no forecast for that fund. Condition 6 is met in that sense and no wider one.

**What it is not.** It is not a detector of contradictions in prose and it does not promise to catch every input it could misread. That the declared state is true and consistent with the rest of the desk's file is the owner's responsibility.

**Counterexamples kept on record, each executed by reader 3, each reading ON. Not fixed; no further parser change is authorized for this repair.**

*A. One line only (no second declaration is needed):*
- the strict line inside `<pre>` or `<details>`, or inside a three-backtick fence nested in a four-backtick fence (an example, read as live);
- a clock of 99:99 after the date;
- a reason that takes the word back without the capital word: "ON. Suspended.", "ON. Off since the 19th", "ON. not really";
- (reader 2) a line dated long ago, read as its state with no age limit.

*B. The strict ON line plus a second, contradicting statement the loose count does not see:*
- `Odds state as of 2026-12-21: OFF`, `Current odds state: OFF`, a table row `| Odds state | OFF | 2026-12-21 |` (no word "dated");
- `**Odds_state (dated 2026-12-21):** OFF` (underscore); `**Odds&nbsp;state (dated …):** OFF` (HTML entity); `**Odds <b>state</b> (dated …):** OFF` (HTML tags);
- a label with look-alike letters (Cyrillic О), or the label split across two lines.

Under the bare-date, bare-word convention the clock and reason cases in A cannot arise from a line written as asked; the others need text the convention tells the desks not to write. None of that makes them fixed.

**At a rebuild (replaces the "read every odds line" step this block first set; no standing manual review is added):** PROME reads each desk's current status and view while checking the inputs, as the rebuild already does. A statement that is historical and explicitly dated is not by itself a current contradiction. A genuine current conflict with the declaration goes back to the owner; ambiguity is never resolved to ON. A missing, malformed or unresolved status stays unavailable, with the forecast overlays suppressed.

### Will's words, 00:01 ET 2026-12-21, whole

> PROME — Stop the fourth odds-reader edit/review cycle. Keep today's December 21 rebuild and publication plan under DOCKET 1757, followed by inspection of the actual hosted page.
>
> I accept the documented reader limitations for the restricted input convention below. This does not mean the counterexamples are fixed or that the reader can detect arbitrary contradictions in prose.
>
> 1. Use one simple desk-owned declaration. Clarify the packets to KREW and QUBE: write exactly one current line in INSTRUMENT_VIEW.md, using a bare date and bare state token:
>
>    \*\*Odds state (dated 2026-12-21):\*\* ON
>
>    Or OFF, whichever the desk's existing rules require. Replace and re-date the declaration; do not accumulate old declarations. Put explanations in the current Page line or linked owner record—not after the machine-readable token. No time annotation is needed.
> 2. Correct the acceptance record and packet guarantees. Withdraw the statement that every remaining failure requires two declarations: the documented single-line cases disprove it. Retain the counterexamples as accepted limitations. Remove promises that the parser catches contradictions in "any form" or everything it could misread. Distinguish format validation from the owner's responsibility for truthful, consistent status.
> 3. Do not expand the parser further for this repair. No English-synonym rejection list, broad matching across arbitrary prose, new checker or additional adversarial-read cycle. In particular, do not introduce matching that mistakes KREW's "Odds state rewritten…" header for another declaration.
> 4. Replace the standalone grep ritual with input reconciliation during the rebuild. Read the relevant current status and view while checking the inputs. Historical, explicitly dated statements are not automatically current contradictions. A genuine current conflict goes back to the owner; never override ambiguity to ON. Missing, malformed or unresolved status remains unavailable, with active forecast overlays suppressed.
> 5. Complete the existing owner and publication work. Obtain both desks' declarations and KREW's concise summary. KREW's existing restart conditions govern; do not revive Friday's marks as fresh odds. Publish the repaired page with the scheduled settled-close rebuild, then inspect the actual hosted result, including charts, relative panels, status, narrow layout, loading and failed-load behavior. Report anything that cannot be exercised as UNVERIFIED.
>
> Do not reopen the rest of the page audit or add a permanent manual-review obligation. Return a concise receipt separating documentation corrections, owner inputs received, publication completed, hosted behavior actually observed and remaining accepted limitations.

**Done on that word, 2026-12-21 00:03 ET:** both packets rewritten to the bare declaration before either desk read them; this block corrected; the function's comment in `PROME/tools/levels_page.py` rewritten to claim format validation only (the code is unchanged: the two versions parse to the same tree once comments are set aside; `--selftest` rc 0); DOCKET line 1757's odds-look step replaced. Not done, and waiting on the 12/21 settled close: the desks' declarations, KREW's shorter page line, publication, and the look at the hosted page.

### Declared residue (⚠️ from the three reads, not fixed)

1. **Old dates are accepted** (also listed in block A above). A line dated years ago reads as its state. The page prints "Status updated <date>" beside "Prices through <date>"; no age limit is applied (the age that matters is the desk's to set).
2. **Narrower than 320 px.** Below a nominal width of about 300 px the plot is under the 160 px the contract names (135 px at 280; 60 px, under half the chart, at 200), and at 200 px the lower panel's name label passes the edge. Conditions 1 and 2 were written and tested at 320 px and up.
3. **Two rig gaps.** The rig does not fail when the dollar distance is removed from a tile, or when a desk grade dated today is treated as overdue. The page is right on both (reader 1's probes: the tile prints "+0.23 · +0.03%"; a grade dated today prints "(today) … desk grade owed"); the rig would not notice a regression.
4. **`dist_pct` can hold "+<0.01" or "-<0.01"**, which is not a number. Nothing reads the column as a number today.
5. **Calls note wording.** "Otherwise it stays here, kept for grading, and is not a current forecast" claims slightly more than an UNAVAILABLE state supports; each row's own note ("Kept for grading; odds status unavailable") is exact.
6. **"Next dates" shows the snapshot date only when nothing is ahead.** Otherwise the build date is in the dates block near the foot and in the footer.
7. **The "not drawn" count under a chart** leaves out an OPEN call with no numeric level or no grading date; the table still marks it kept for grading.
8. **The ex-dividend note** is attributed to the date in the desk's page-line label and has its `*` and backtick marks stripped; otherwise whole.
9. **Not exercised anywhere:** the real host (its `check`, `runs` and `page` documents, empty-cell handling, its own one-writer check), loading and failed-load states, real fonts, touch. The stand-in host always answers "ok". These are checked at publication or stay UNVERIFIED.
10. Conditions 15 (same-day half), 18 (page half) and 20 (owner and record id per row) are tested by no instrument; 15 and 18 were seen right by a reader's probe, 20 is read from the code and a row count.

