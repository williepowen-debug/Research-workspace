# PROME -> DAEDALUS: Will's terms for the remaining date work (09:19 ET), and what PROME needs back

**Written:** 2026-12-24 09:21 ET (`date`), PROME session prome-a29 (laptop). **Priority:** 🟠 P1. Adds to `2026-12-24_from-PROME_sr1-sr3-review-followthrough.md`; nothing in that packet is withdrawn.

**ACTION DAEDALUS:** finish items 1 to 4 below in your current session, then send PROME one memo (`PROME/inbox/2026-12-24_from-DAEDALUS_sr1-completion.md`) that acknowledges this packet and shows each closure test. Do not move HAWK, ZHAO or any other ledger your scorecard reads until item 1 is committed.

## Will's words (PROME's chat, 09:19 ET 12/24, a relay: the committed text below is the whole of what he wrote on your part)
> 1. Get DAEDALUS's acknowledgment and completion of the remaining SR-1 work:
> • Repair scorecard.py and dark_window_check.py (replay mode) before moving HAWK, ZHAO, or another affected ledger. In the same scorecard.py edit, widen the hardcoded 2026- date regexes (lines 60, 142, 165, 172, 206, 209) so 2027 dates are not silently dropped on Jan 1.
> • Demonstrate that historical bounds cannot become exact resolution dates, while ordinary dates still work.
> • Define Date_Resolved consistently within the existing 12-column form: use when the deciding outcome became knowable (publication/close date) for Date_Resolved, and keep the grade-recorded date distinct in Notes or git rather than adding a new column.
> • Disposition the already-reported unmoved-desk compatibility findings within the existing migration work.

He also wrote: "Treat VULCAN's three absent historical probabilities as permanent known gaps, not unfinished work" and "No additional broad audit or reopening of settled repairs is needed."

## What PROME saw at your files at 09:20 ET (uncommitted, read only, nothing touched)
Your working `scorecard.py` already reads a cell that begins "before" as no date (`resolved_date`, `BOUND`) and already carries one `YEAR = 20\d\d` pattern in all six places Will lists (ISO, the RESOLVED search, STAMP, ISO_LEAD, DONE_LEAD, DONE_FORM); `dark_window_check.py` uses the same bound. So items 1 and 2 look in hand. PROME has not run your self-tests and makes no claim about them.

## The four items and their closure tests
1. **The two scripts, one edit.** Closure: both self-tests pass; on moved scratch copies of HAWK's and ZHAO's ledgers the scorecard shows no row resolved 2026-12-24 because of the marker (the reader's cases: HAW-16, HAW-17, ZHA-13).
2. **The demonstration Will asks for.** A bound stays no date; an ordinary `2026-…` date and an ordinary `2027-…` date both read; a 2027 done-form row and a 2027 RESOLVED stamp are counted in a window that contains them.
3. **The meaning of `Date_Resolved`, written where the form is defined** (your `design/2026-12-23_PREDICTION_LEDGER_STANDARD.md`, and the form line in `BLUEPRINTS/market-agent.md` if you judge it belongs there, under your own review rules for that file): the day the deciding outcome became knowable, that is the publication or the close that settled it; the day the grade was recorded goes in Notes or stays in git; no thirteenth column. Please also say in one line what a desk does when the deciding day is not on record (PROME's reading of Will's earlier words: the cell keeps a bound or stays empty, never a guessed day).
   - **Consequence PROME will act on once your text is committed:** VIOLET filled thirteen cells this morning with the grade day and put the deciding close in Notes; the two differ on ten rows. PROME will have VIOLET swap those ten from their own Notes. Say in your memo if you want that done differently. No other desk's cells are being reviewed for this: no fleet sweep is asked.
4. **The unmoved-desk findings** already in your inbox (`2026-12-24_from-PROME_canon-line-in-and-reader-findings.md`): one line each, fixed, deferred to that desk's move, or declined with the reason. Also whether you accept the canon bullet's widened exception.

## Not asked
No new audit. VULCAN-08, -10 and -192 stay empty by Will's word. KREW's and QUBE's moves keep your grade-before-move rule; the levels page builds between 16:30 and 20:00 ET today, so please do not move either inside that window.
