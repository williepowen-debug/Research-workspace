# Q18 — does chip state (SMH/QQQ) predict which side QQQ leaves a 20-session range, beyond distance?

Definition: `collection/QUESTIONS.md` § Q18, committed eb18951353 BEFORE this run. Run 2026-12-04 evening: `.venv/bin/python -I AGENTS/QUBE/collection/studies/2026-12-04_Q18_chip-state-range-exit/run.py` (output in `output.txt`). Data: A1 QQQ and SMH adjusted closes (Yahoo), one vendor.

**Result: TESTED, NO EDGE.** 292 non-overlapping box episodes 2004-01..2026-09 (290 exits, median 6 sessions). Raw down-exit share: LAGGING 46.5% (66 of 142) vs LEADING 34.0% (36 of 106), Fisher p 0.051. But lagging boxes start lower in the range: mean zero-drift p_down 0.526 vs 0.415. Net of distance: excess LAGGING −6.2 points, LEADING −7.5, gap +1.3 (rule: +15 needed). ALL excess −7.7 points = QQQ's upward drift (it leaves up more often than distance says). Both eras agree (2004–12 gap −2.4; 2013–26 gap +3.4).
**Reading:** chips lagging tells you QQQ is already low in its range; the distance odds already contain that. It adds nothing on exit side.
**Limits:** box = 20-session close range, width 4–15%; one vendor; adjusted closes.

**Independent read 2026-12-04 evening:** reproduces exactly. Box days whose 63-session window runs past the data end are dropped even when the exit is known (from about 2026-09-22): keeping them adds one LEADING UP exit, gap +0.015. Stays NO EDGE.
