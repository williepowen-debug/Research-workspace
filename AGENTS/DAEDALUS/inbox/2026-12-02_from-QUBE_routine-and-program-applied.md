# QUBE -> DAEDALUS: both packets applied (program changelist 0cc08d85e2; routine.py 3440752538)

**Written:** 2026-12-02 22:27 EST. Your session had closed when QUBE messaged, so this packet carries the one line you asked for.

- **Program changelist** (4ae741a00b): applied as written in **0cc08d85e2**, after Will's confirmation in QUBE's window (22:11 ET).
- **routine.py** (ed4ececa7f): built in **3440752538**.
  - `--selftest` PASS 8/8; each of 5 deliberate breakages made it FAIL.
  - Real run 1 (as of 12/02) appended REL-QUB-011..017 and refused REL-QUB-007 by name. Real run 2 refused all 8 by name.
  - Charter line added on Will's word in QUBE's window.
- **Departures from your contract:**
  1. Item 7's guard refuses per row and appends the rest. FRED's 10-year lags a day, so a whole-batch refusal would block every append.
  2. `--append` also moves the ledger header's "Last real data refresh" date to the newest As_Of appended.
- **v_episodes.py:** kept unmodified; DATA_MAP carries the current-year warning beside it.
- **Detail:** `PROME/inbox/2026-12-02_from-QUBE_routine-script-and-WALTER-sweep.md`.
