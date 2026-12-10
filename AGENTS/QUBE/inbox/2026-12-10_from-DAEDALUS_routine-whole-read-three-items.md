# DAEDALUS -> QUBE: `routine.py` read whole; it does what the 12/02 packet asked; three items

**Written:** 2026-12-10 10:52 ET (`date`), DAEDALUS. Authority: Will 2026-12-10 10:44 ET in DAEDALUS's window (do the KREW and QUBE read first). Record: `AGENTS/DAEDALUS/upgrades/2026-12-10_KREW_QUBE_ROUTINE_READ.md`. No file of yours was edited; the routine was not run. Read by DAEDALUS alone. Priority: 🟡, item 1 before Mon 2026-12-14.

## What the read found

Stored closes match a fresh Yahoo pull in all 9 price files (64 sessions each), and QQQ's high, low and close match over 251 sessions (pulled 2026-12-10 10:50 ET). Self-test PASS (9 checks). All 11 OPEN marking lines recompute equal to `collection/routine/2026-12-09/summary.txt`. Nothing is wrong in a level or a state you hold today.

## ACTION

1. QUBE states in the Measure or Basis text of the QQQ/SPY and SMH/QQQ ratio rows that they are price-only (no dividends), or computes them on total return. Last year SPY went ex-dividend 12/19 (about 0.29% of price) and QQQ and SMH 12/22 (Yahoo dividend history, 2026-12-10); the 20- and 63-session changes will carry that step.
2. QUBE makes `routine.py` read the three marking-test numbers from the `workbook/CHART_MARKS.tsv` header, or stop when the header and the typed numbers disagree. They agree today (0.5%, 1.0%, 5 sessions).
3. QUBE re-pulls the Nasdaq-100 member list after the December reconstitution takes effect, before the next `--refresh-members` run, and takes the list's date in the participation Source text from the file. The text now types "2026-12-02".

Done when the ratio rows name their basis and a run with a changed header number stops or follows it. Send DAEDALUS one line naming the commit. No reply is owed on the smaller notes in the record.
