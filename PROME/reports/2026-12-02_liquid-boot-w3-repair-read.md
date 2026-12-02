# LIQUID boot.py W3 repair (c35b6d054d..43edc4143d) independent read, 2026-12-02
Selftest: `.venv/bin/python3 AGENTS/LIQUID/scripts/boot.py --selftest` rc=0, SELFTEST: PASS. It exercises the pure helper w3_completed + grade_076 only (new checks A1,A1b,A2,A4,A5 at boot.py ~1207-1219). It does NOT exercise build_gate076 wiring, _today_ny, the display row (A3), or the fault path (A5 end-to-end). Removing the w3_completed() call in build_gate076 would leave selftest green.

A1 OK  (boot.py w3_completed: kept = p[0] < today; ISO string compare; dropped feeds grade_076 nowhere). Snippet: pre-repair grade of [11/30,12/01,12/02 bars] -> hits [12/02], edge [12/01], anchor 12/02; post -> hits [], edge [12/01], anchor 12/01.
A2 OK  (filter is identity when no pair >= today; A2 selftest is near-tautological: compares filter(W3) vs W3 with fixed date).
A3 OK by read (display row appends INTRADAY text per dropped pair, build_gate076 ~l.842). Not run live (no network/no boot run). Caveat: only shown if w3 non-empty after filter.
A4 OK  (weekend: today=Sat, Fri kept). Holiday weekday: vendor gives no bar for it, last bar < today kept.
A5 OK by read: empty after filter -> existing fault "no same-session MOVE/VIX pairs" -> UNGRADEABLE; fault fires only inside the try after assignment.
A6 selftest PASS confirmed; falsification NOT re-run (author's claim; by read A1/A5 would fail with no-op filter).
A7 not run live (not permitted); by snippet anchor moves to 12/01.

Counterexamples (mine)
CE1 16:00-16:15 and after close same day, vendor lag: today's completed bar is dropped until next calendar day. Fails closed (not graded). OK. Cost: gate cannot grade the session on the evening it closes; half-day (13:00) same.
CE2 Midnight ET rollover: today flips to new date at 00:00 ET; yesterday's completed bar kept. OK. Pre-market on a session day: no today bar; nothing to drop. OK.
CE3 One index has today's bar, other NaN: existing NaN pair check drops it before the filter; also not shown as INTRADAY (no text). OK, advisory only.
CE4 ⚠️ Fallback fails OPEN: _today_ny() on any exception (e.g. tzdata missing) returns date.today() in the MACHINE zone, silently. A machine zone ahead of ET (Tokyo at 09:00 ET 12/02 = local 12/03) keeps the open 12/02 bar (snippet: w3_completed([12/02 bar],'2026-12-03') keeps it). Here zoneinfo and /usr/share/zoneinfo/America/New_York exist and _today_ny() returned 2026-12-02, so no live effect on this box. Advisory: fallback should fail closed or be reported.
CE5 Vendor labelling a next-session/evening bar with a later date: dropped (>= today). OK. Vendor labelling an in-progress bar with a PAST date: not detectable; not handled (nor claimed).
CE6 ⚠️ If a today-only INTRADAY bar exists but w3 otherwise empty, row skipped, INTRADAY text lost; gate is UNGRADEABLE anyway. Trivial.

Neighbours: W1 and W2 untouched; filter applies only to w3 before grade_076, so w3_edge, w3_hits, req_w3 unknown set and the anchor (max over dates of all three legs) now ignore today's bar. Anchor can still be later than the W3 data if W1/W2 carry later dates (unchanged behaviour). Other users of px: none in the diff's reach (not reviewed beyond it).
Fail direction: fails closed for dates (drops doubtful bar), except CE4 fallback.

Item 5: 12/01 classification was the SAME before and after: both pre- and post-repair grade_076 give w3_edge [12/01] (VIX 19.26 within 1.00 of 20). The 12/02 bar (89.93/18.44, not near either line) was a W3 HIT pre-repair; that hit (and anchor 12/02, window 11-19->12-02) is what the repair removed. So the leg went MET -> UNKNOWN (edge date unresolved) and gate 1 of 3 -> "NOT MET (0 of 3)". The 12/01 EDGE was not caused by the repair. Note (pre-existing grade_076 logic, outside the diff): leg UNKNOWN with met 0 gives "NOT MET (0 of 3)" because met+un=1<2; the gate text still appends "W3 EDGE (ungraded)".

Verdict: no ❌. Two ⚠️ (CE4 fallback fail-open; selftest does not cover wiring/_today_ny/display). Not checked: live run, falsification run, anything outside the diff.
