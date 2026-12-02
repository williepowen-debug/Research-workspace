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

## Result (written after the edit, 2026-12-02 14:35 EST)

**Diff:** `scripts/boot.py` only: new pure `w3_completed(w3, today)` and `_today_ny()` beside `build_gate076`; the fetch layer applies the filter right after the yfinance pairs are built; the W3 display row appends each dropped bar as "INTRADAY, not graded"; five selftest checks. Nothing else changed.

| # | Result | Evidence |
|---|---|---|
| A1 | MET | selftest: the 12/02 pair (90.74 / 18.38) is dropped, is not a hit, not EDGE, and the anchor stays before 12/02; a future-dated pair is dropped |
| A2 | MET | selftest: `grade_076` output identical with and without the filter on the 9/22 to 9/28 fixture (state MET, anchor 9/28) |
| A3 | MET | live 14:34 ET: "⚪ 076 W3 MOVE/VIX 90.55 / 19.26 EDGE … · 2026-12-02 bar 89.93 / 18.44 is INTRADAY, not graded (obs 2026-12-01)" |
| A4 | MET | selftest: a Saturday (11/28) boot keeps Friday 11/27 |
| A5 | MET | selftest: all pairs today-dated → nothing kept; the fetch layer's existing "no same-session MOVE/VIX pairs" fault then fires (code read, unchanged) |
| A6 | MET | full selftest PASS rc 0; **falsification:** with `w3_completed` replaced in memory by a no-op, A1 (both) and A5 FAIL and the selftest exits rc 1; the A1 failure reproduces the defect (12/02 a hit and the anchor) |
| A7 | MET | live `--verbose` 14:34 ET: "🟢 GATE-LIQ-076 NOT MET (0 of 3) window 2026-11-18→2026-12-01 · … · W3 EDGE (ungraded) 2026-12-01"; anchor 12/01 |

**Note for the reader (out of scope, unchanged):** the boot witness now reads 0 of 3 because it cannot see VIOLET's MOVE or FRED VIXCLS and 12/01 sits within 1.00 of the VIX line; the owner grade of record is W3 MET 12/01, 1 of 3 (STATUS §2). Before this repair the witness printed 1 of 3 only because it graded the open 12/02 session.

**State: IMPLEMENTED · TESTED (author's tests only) · NOT INDEPENDENTLY VERIFIED.** One read, bounded to this diff, supplied by PROME (WQ-817 item 1).

## Independent read 1 of 1 (PROME-supplied Sonnet cold reader, returned 14:37 ET; recorded 2026-12-02 14:38 EST)

Packet `inbox/processed/2026-12-02_from-PROME_boot-w3-repair-independent-read.md`; ledger `PROME/reports/2026-12-02_liquid-boot-w3-repair-read.md`. **0 blocking, 2 advisory.** A1, A2, A4, A5 hold by read and snippet; A3 by read; A6 selftest re-run PASS (falsification not re-run); A7 not run live (reader not permitted).

| Advisory | Disposition |
|---|---|
| CE4: `_today_ny()` falls back to the machine date silently; a clock zone ahead of Eastern keeps the open bar | **Carried into the item 2 batch** as condition C1 (`research/2026-12-02_script-batch-repair/ACCEPTANCE.md`): fail closed, W3 UNGRADEABLE with the reason |
| The selftest does not cover `build_gate076`'s wiring; deleting the filter call stays green | **Carried into the item 2 batch** as condition C2: the frame-to-pairs path becomes one tested function |

**State: IMPLEMENTED · TESTED · INDEPENDENTLY VERIFIED (read 1, diff-bounded) · STILL UNRESOLVED: CE4 and the wiring test, both carried to the item 2 batch under its own read.** Episode closed for this diff.
