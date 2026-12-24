4 ❌, 10 ⚠️, 10 ✓. Verdict: NO, a builder should not start yet; fix the window definition, unusable-pull rows, the blank-Close rule and one false code statement first (all small wording changes).

PLAN = PROME/proposals/2026-12-23_wq976-RULED.md; ACC = PROME/tools/tests/ACCEPTANCE_levels_page_missing_day_2026-12-23.md; CODE = PROME/tools/levels_page.py.
Fields: claim | quoted sentence(s) | how checked | observed | smallest fix

## Owner's conditions, one by one
| # | His words | Plan P | ACC D | Grade |
|---|---|---|---|---|
| 1 | "Compare settled dates only within the build's intended history window, using matching unadjusted Close values. Do not compare against the desks' entire historical archives." | P3 | D4, D7 | PARTLY (F1) |
| 2 | "Allow up to THREE distinct missing dates PER FUND PER BUILD, counted across that whole window. Fill only dates present in the desk's saved file but absent from a successful fresh pull. If more than three are missing, refuse the build; do not fill three and ignore the rest." | P4, P5 | D2, D3, D7 | PARTLY (F1, F3) |
| 3 | "Insert those closes before calculating daily changes and moving averages. Disclose each filled date and its source on the page. Leave the desks' source files untouched." | P5, P6 | D2, D9, D11 | FULLY (see W6) |
| 4 | "Refuse the build if overlapping closes differ by more than $0.01. Report the conflicting dates and values to the owning desk; do not resolve them silently." | P3 | D4 | FULLY (see W4) |
| 5 | "A failed or unusable fresh pull must stop the normal build. Do not silently substitute the entire saved file and bypass the gap cap. Fix the offline file paths, but keep explicit offline mode separately labelled; it does not constitute a fresh-source cross-check." | P1, P9 | D5, D10 | PARTLY (F2) |
| 6 | "Do not invent adjusted prices or substitute unadjusted closes into relative-performance calculations. Leave affected relative values blank/unavailable with an explanation unless valid adjusted inputs exist." | P7 | D6 | FULLY in data (see W1) |
| 7 | "Dates missing from both sources remain explicitly outside this repair. The saved files are earlier captures from the same vendor, not independent price confirmation. Three dates is my chosen operating cap." | note after P10, P6 | ACC "Outside this repair" | FULLY (but see F3) |
| closing | "Write the acceptance conditions before editing and retain the required plan and result independent reads." / six cases / "do not ... run overlapping builders. Schedule this levels repair after the current approved build finishes, subject to the existing resource checks." / "Report each result briefly: what changed, tests and independent review, unresolved limits, and PROME's intervention or rework." | header | | FULLY except W8 |

Six cases: complete inputs D1; allowed small gaps D2; over-cap D3; conflicting prices D4; fresh-pull failure D5; adjusted-value handling D6. Each is testable (✓), subject to F2 (D5 covers only two kinds of unusable).

## ❌
F1 | Window is what the pull returned, not the intended history | His: "within the build's intended history window" / "counted across that whole window". PLAN L52: "*Window:* from the pull's first date through the build's settled cut date". ACC D7: "A desk-file date before the pull's first date is neither filled nor counted toward the cap." | CODE L90-91 (period="2y", accepted if len>250), L103 tail(505) | A pull returning 251 to ~500 rows, or lacking its first day(s), shrinks its own window: the absent desk dates are not counted, not filled, no refusal; the 2-year chart and early averages are built short. D7 locks this in. | Define the window start from the request: "desk-file dates after the same calendar date two years before the pull date" (today 2024-12-24 onward); D7 uses that start; add a D test: pull missing its first four dates refuses.

F2 | An unusable pull is narrowed to "raises or <=250 rows"; blank or duplicate pull rows are unhandled | His: "A failed or unusable fresh pull must stop the normal build." PLAN P1: "If the pull raises or returns 250 rows or fewer, the build stops". PLAN L52: "*Missing date:* a date in the desk file, inside the window, that the pull does not hold." | CODE L99 df.dropna(subset=["Close"]) runs after load; ACC searched for pull blank/duplicate cases: none (Overlap covers desk-file duplicates only) | A pull row with blank Close can count as "held" (builder A checks before dropna), passes the $0.01 test (NaN compare is False), is then dropped: wrong one-day change and averages reach the page. A duplicated last date in the pull gives a 0.00% change. Two builders would differ. | Add to P1/D5: "A pull row with a blank Close is not held (drop before the gap check, so it counts as missing); a duplicate date in the pull is unusable and refuses." One test each.

F3 | Blank desk Close lets a build write with a known missing day; contradicts V1 | ACC Neighbours: "A desk-file row with a blank Close inside the window: that date is not usable as a reference; if the pull also lacks it, it is the both-missing case and outside this repair; the build prints the count". PLAN V1: "A build that writes output has, for each fund, a pull that held every desk-file date in the window, or at most three filled dates that the page names". | read both | That date is a desk-file date the pull did not hold and was not filled; V1 is violated. Any number of such dates pass the cap, and only a count is printed, not on the page. | "A desk-file date the pull lacks and whose desk Close is blank refuses the build (it cannot be filled)". If PROME instead keeps it as both-missing, amend V1 and name the dates in source_note; the refusal is the smaller and safer reading of condition 2.

F4 | Code description is false for the short-pull path | PLAN L41: "If the pull raises, or returns 250 rows or fewer, it prints a warning to stderr and SILENTLY uses the saved desk file instead." | CODE L91-96: warning is printed only inside `except`; len(h)<=250 falls to L96-98 with no print | On a short pull there is no warning at all (only src="saved desk file" in the printed line and summary.csv). | "If the pull raises it warns on stderr; if it returns 250 rows or fewer it says nothing; either way it uses the saved file."

## ⚠️
W1 | Page draws across the blank relative value | P7 "the relative value for that date is blank" | index.html L802-816: line is drawn from relv (finite rows only), so it joins over the gap; if the FINAL date is filled, the prior day's value is the end label, and the aria-label says "at the last close" | declare it, or have source_note say "the relative line ends one session earlier / joins across the date".
W2 | "price_source says the same" vs P10/D1 | P6 "`price_source` says the same in the build's printed line"; P10 "every output column other than the one added" unchanged | CODE L688 price_source is a summary.csv column | unclear whether its value changes on a filled build | "the printed line mentions the fill; the price_source column keeps its values".
W3 | P3 stop vs ACC Overlap; fund two after fund one refuses | P3 "the build stops"; Overlap "refuses on the conflict and reports both findings" | read | a builder following P order never reports the gap, or the other fund's conflicts | "check both funds, run P3 and P4 both, report all findings, then stop".
W4 | Report to desk is a manual PROME step | P3 "as a block PROME sends to that desk" | D4 tests printing only | acceptable; name the send as PROME's duty on any refusal.
W5 | Duplicate desk date with the SAME close; non-numeric desk Close | ACC Overlap names only "two different closes" | read | builders may dedupe, refuse, or insert two rows | "identical duplicates collapse to one date; a non-numeric Close refuses".
W6 | D11 has a NOT TESTED exit for a condition-3 requirement | D11 "reported NOT TESTED, never assumed"; V6 | rig uses Chrome, so a render is available; the published page must also be re-uploaded or the note never shows | "condition 3 is not complete until D11 passes; PROME republishes index.html".
W7 | P2 adds a refusal and tests no overlap | P2 "(no cross-check is possible)" | a stale desk file sharing few or no recent dates passes P2 and P3 silently (the running files hold 501 window dates today) | state as limit, or print the desk file's last date.
W8 | Report fields and resource check | His: "PROME's intervention or rework"; "subject to the existing resource checks" | ACC completion note lists only the four states; header omits the resource check | add both phrases.
W9 | D1 byte-identity needs a fixed clock and a stubbed yfinance for the old code | D1 "byte-identical to the output of the code before this repair" | summary.built is a timestamp (L688); old loader takes no frame | "compare with frozen now, yfinance stubbed with the same frames".
W10 | "saved file" reading | His cond. 2 "desk's saved file"; code's `saved` key means the 12/02 snapshots; plan uses the running files | DESKS L45-50; row 976 as recorded in WILL_QUEUE says "running price file" | holds on that record; state the equivalence once in PLAN.

## ✓
C1 Running paths, columns, no adjusted column: verified (501 window rows each, no duplicates, no blank closes, sorted).
C2 Snapshots named in DESKS stop 12/01-12/02: verified (last row 12-02; consistent with a blank final QQQ close).
C3 No cross-reference today; change is last/previous row; averages roll over what arrived: verified.
C4 add_relative blanks dates either side lacks; main writes one fund at a time: verified.
C5 Page does not show price_source; odds_note drawn by note(): verified (grep, index.html L135/L862).
C6 After P1 no non-offline path reaches a saved file as a substitute; P8 covers fund-two refusal.
C7 D2's three positions are consistent with the window running through the settled cut.
C8 D1 and P6 added column are consistent (D1 carves it out). 250 threshold is pre-existing and both funds return about 500 rows.
C9 Desk date after the settled cut: D7 covers it. Last-date and final-date gaps: D2 covers them. Desk files untouched: D9.
C10 No unapproved fill, fallback, outside-window comparison or desk-file change found in P1 to P10 (P2 is a stricter refusal, W7).

Not tested: no build or rig was run; DOCKET rows 1179 and 1832 not opened.
