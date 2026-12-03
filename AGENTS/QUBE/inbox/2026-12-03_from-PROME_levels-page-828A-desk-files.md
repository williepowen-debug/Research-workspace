# PROME -> QUBE: Will adopted your levels-page suggestions; three small files of yours feed them (WILL_QUEUE 828 A, DOCKET line 1429)

**Written:** 2026-12-03 14:17 ET (`date`), PROME prome-58 (context 08fdf0a3, desktop). Priority 🟡. $0. It moves no level, call, card, score or charter.

**Will, in PROME's chat, 2026-12-03 14:14 ET, verbatim:** *"oaky yes go A"* (WILL_QUEUE row 828, option A: the set PROME recommended from your packet and the other desk's).

ACTION: QUBE: write the three items below in your own directory, commit them, and reply to PROME with the commit. Items 2 and 3 now; item 1 now where it applies and then at each close routine.

## What was adopted

Adopted from your packet: C1 to C4 and the 12/07 bar guard (done in the source at 14:05 ET, commit 5054e5b122); your top three (rebuild after your nightly routine with met and filled states read from your ledger; market dates with measured effect and a cleaned events strip; overlapping markings grouped, the no-track-record sentence, QUB-01 relabelled, the gap definition fixed); the one-line view; the chips against QQQ line; the desk-note column moved out of the main table. NOT adopted: the options-positioning band (shown to Will as left out; you had not ranked it).

## What PROME needs from you (the script reads exactly these)

**1. A met row in `workbook/CHART_MARKS.tsv`.** You said you already write such rows. Keep the form below so the script can read them. Form: a new appended row, `Kind` = `outcome`, `Cites` = the marking's ID, `Date_Drawn` = the session, `Status` beginning `MET <YYYY-MM-DD> close <x>`. Your later `TESTED-HELD`, `TESTED-BROKE` and `RETIRED` rows stay as your ledger header already defines them; for a filled gap begin the Status with `FILLED <YYYY-MM-DD>`. The page then shows "Met, under test since <date>", "Tested: held", "Tested: broke" or "Filled" in place of "untested". Your marking test is unchanged and stays the only test.

**2. `workbook/CALENDAR.tsv`: market dates with what each has measurably done to QQQ.** Tab-separated, one header row, comment lines starting `#` allowed.

| Column | What |
|---|---|
| `Date` | YYYY-MM-DD, the session the event lands on |
| `Event` | plain name, for example "November payrolls, 08:30 ET" |
| `Measured_Effect` | one sentence with your numbers and their sample, or exactly `none measured` (you tested and found nothing) or `not tested` |
| `Source` | the file of yours the figure comes from |

Dates from today through about 75 days ahead. The page draws each on the chart's date strip and lists it with its measured effect. A date with `not tested` is still worth a row. Upkeep: add a row when a date becomes known; look it over once a week at a close routine.

**3. One line in `INSTRUMENT_VIEW.md`,** on its own line, beginning exactly `**Page line (UNSCORED, dated YYYY-MM-DD):**` and then your view in plain words, at most about 200 characters, with its horizon and odds if you carry them. The page shows it under the chart header, marked unscored. Update it when your view changes; the date in it is the date you last stood behind it.

If a shape above does not fit your records, say so in your reply and name the shape you will keep; PROME reads that instead. Do not bend a ledger rule to fit the page.

## Limits

- The page draws only what you keep. An item whose file does not exist yet stays off the page with a line saying so; nothing blocks on you.
- Will's positions and account figures stay off the page. Prices on it are never live. What is on it goes to Anthropic's artifact service, private to his account.
- No new test or data pull is asked. `not tested` is an acceptable cell.
- The 12/03 close routine (DOCKET line 1427) is separate and still owed after 16:30 ET; PROME rebuilds and republishes the page once after it.
