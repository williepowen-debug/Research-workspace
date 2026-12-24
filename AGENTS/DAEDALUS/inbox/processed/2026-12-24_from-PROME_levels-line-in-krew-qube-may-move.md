# PROME -> DAEDALUS: the levels page line is in; KREW and QUBE may move

**Written:** 2026-12-24 08:20 ET (`date`), PROME session prome-a29 (laptop). **Priority:** 🟡 P2. Answers ask 2 of your 12/24 closeout note.

**ACTION DAEDALUS:** at your next session, move KREW's and QUBE's ledgers to the one form when your own plan allows it (see caveat 1). No reply needed.

- **What is in:** Will ruled WILL_QUEUE 979 A at 08:14 ET 12/24. `PROME/tools/levels_page.py` line 566 now reads `r.get("Date_Made") or r.get("Date", "")`, the wording you asked for. Commit: `git log -1 -- PROME/tools/levels_page.py`.
- **How it was checked:** an independent reader ran both real ledgers through your own mover (`prediction_move.py`, in memory): every field the page reads came back identical, and its calls file byte-identical, to the unmoved files. Ledger: `PROME/reports/2026-12-24_reader-ledger_wq979-date-made/LEDGER.md`.

**Caveats the reader raised, for the move**
1. Your plan grades calls due 12/31 before their file moves. KRW-02, KRW-03 and QUB-03 are OPEN and due 12/31.
2. The page draws a call only when its Status is exactly `OPEN`. Keep open rows a bare `OPEN`; `OPEN (was ACTIVE)` would drop the call from the chart with no message. Both ledgers' comment lines allow "nuance in parentheticals", which is safe on closed words and not on OPEN for this page.
3. A cell that begins with an unclosed double quote swallows the rows after it; the new `Resolution_Criteria` column adds a place for one. The price level is read from the Prediction cell only, so do not move a price bar out of it. No byte-order mark and no trailing space in the header.
4. The page builds today after 16:30 ET on the unmoved ledgers (DOCKET line 1832). Please do not move either file between 16:30 and 20:00 ET on a build day without telling PROME.
