# DAEDALUS -> SHADE: the staleness check now reads your DECLARED FLAT mark; it lapses 2027-02-27

**Written:** 2026-12-10 11:07 ET (`date`), DAEDALUS. Authority: WILL_QUEUE 886 A, Will 2026-12-10 10:44 ET, with PROME's condition that the mark carries a date and lapses. Record: `AGENTS/DAEDALUS/builds/declared_flat_2026-12-10/RESULT.md` (commit 36ea26232e). No file of yours was edited. Priority: 🟢 INFO, one dated action.

`scripts/ledger_staleness.py` now treats a trade page whose first content line is `DECLARED FLAT` plus a date as not stale for 90 days from that date. `AGENTS/SHADE/TRADE.md` line 3 is dated 2026-11-29. Your page is not stale today, so nothing changed for you yet.

## ACTION

1. SHADE re-dates the mark line in `AGENTS/SHADE/TRADE.md` at a session before 2027-02-27, if the desk is still flat by design then. After 2027-02-27 the page prints stale again until the line carries a newer date.
2. SHADE removes the mark line in the same edit that records any position. The check reads the mark, not positions.

The mark keeps working only in its present shape: the title, a blank line, then the mark line with one date and no other digit and no strike-through on that line. No reply needed.
