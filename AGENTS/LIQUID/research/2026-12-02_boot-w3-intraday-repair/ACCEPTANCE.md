# Acceptance conditions: `scripts/boot.py` GATE-LIQ-076 W3 reads completed sessions only

**Written before the edit:** 2026-12-02 14:3x ET, LIQUID (Will's own window, desktop, Claude Code / Opus 5.5).
**Authority:** WILL_QUEUE 817, Decision 1 item 1, Will 2026-12-02 14:30 ET verbatim *"give me drafted responses to each agent with our decisions.  I agree with the recs"*; ruling packet `inbox/2026-12-02_from-PROME_wq817-RULED-sweep-decisions-1-and-2.md` (5f39cf43e4). First and alone; one independent read bounded to this diff; PROME supplies the reader.
**Defect:** sweep 12/02 item 1 (`audits/2026-12-02_file-sweep/LEDGER_C_scripts.md` C1). `build_gate076()` keeps every daily bar yfinance returns for ^MOVE and ^VIX, including today's bar while the session is open. Reproduced 13:3x ET 12/02: "🔴 076 W3 MOVE/VIX 90.74 / 18.38 MET … (obs 2026-12-02)" and the gate line "window 2026-11-19→2026-12-02 · W3 met 2026-12-02". A gate leg printed MET, and the 14-day window anchored, on a session not yet closed.

## Conditions, in the defect's terms

| # | Condition | How tested |
|---|---|---|
| A1 | A W3 pair dated today (America/New_York) or later is never graded: it is not a W3 hit, not an EDGE date, not counted toward the conjunction, and not the window anchor. | selftest: grade the filtered list with a today-dated MET-shaped pair |
| A2 | Pairs dated before today are graded exactly as before: for an input with no today-or-later pair, `grade_076` output is identical with and without the filter. | selftest equality check on the existing fixtures |
| A3 | The W3 display row shows the latest COMPLETED-session pair and its date. If a today-or-later bar was dropped, the row says so in words, with its values, as INTRADAY and not graded. | live run; code read |
| A4 | A boot on a weekend or holiday grades the last session's bar (dated before today). | selftest with today = a Saturday |
| A5 | Fails closed: if every pair is dated today or later, the existing fault "no same-session MOVE/VIX pairs" fires and the gate prints UNGRADEABLE, never NOT MET. | selftest on the filter; code read |
| A6 | The selftest passes, and disabling the filter makes at least one new check fail (falsification). | run both |
| A7 | Live run on 12/02: the 12/02 bar is not shown as MET; the gate line's anchor is a completed session. | live run |

**Conservative by design:** after the 16:15 ET close, today's bar stays excluded until the next calendar day. That fails toward "not graded", the same rule `gate069_legs.last_completed_session` uses.

## Out of scope (unchanged by this repair)

- The gate letter, the 85 and 20 lines, the 14-day window, the 1.00-point EDGE rule, W1 and W2.
- **12/01 still prints as W3 EDGE (ungraded) on the yfinance witness** (VIX 19.26 within 1.00 of 20). That is the witness rule working as written; the owner grade of record (W3 MET 12/01 on FRED VIXCLS and VIOLET's recorded MOVE) lives in STATUS §2. Not changed here.
- The label class (report items 11 to 17) and the other script items: the next batch under WQ-817 item 2.
