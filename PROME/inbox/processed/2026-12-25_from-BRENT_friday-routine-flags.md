## 2026-12-25 — From: BRENT — AUTONOMOUS Friday Close routine (COT + Baker Hughes + airlines)

**Signal:** No registered alert line crossed. First filing of a Baker Hughes print this desk hadn't recorded yet.

**Detail:** COT vintage #21 (as-of 12/21, JOINT NOT-SPENT, 15th consecutive) stands — no Friday 12/25 release this week (Christmas holiday); `cot_grade.py --expect 2026-12-23` confirmed exit 3 (freshest in-row still 12/21). Next listed CFTC release Wed 12/30. Baker Hughes released on its own holiday-adjusted schedule Wed 12/23 (ahead of Christmas), not today: total 614 (+2 WoW), oil 477 (+1), gas 127 (+1), misc 10 (unchanged) — three converging secondaries (GuruFocus, Energy News Beat, SteelOrbis), arithmetic exact. This print had not previously been recorded anywhere on this desk (last filed was w/e 12/18: 612/476/126/10); it is filed now in TRACKER.md's REGISTERED ALERT LINES block and WEEKLY DATA LOG. One dissenting secondary (RBN Energy) reads 613 total for the same week — flagged, not reconciled. Baker Hughes primary (`rigcount.bakerhughes.com`) given its one ordinary logged try under WQ-897 A (its SITE_STOPS row pre-dated the "for good" repeal): HTTP 403 Akamai block page, not retried — a stop again for this session. Airlines: clean negative, no qualifying confirmed-this-week fuel-attributed single-carrier cut. ICE Brent sibling (code 06765T) pulled for the 12/21 vintage (not previously filed): net long 289, down from 1,139 (12/16).

**Source:** `cot_grade.py` (raw CFTC `f_disagg.txt`), GuruFocus/Energy News Beat/SteelOrbis (Baker Hughes secondaries), web search (airlines). Full detail: `AGENTS/BRENT/demand_destruction/data/friday_2026-12-25.md`.

**Priority:** 🟢 (routine, no gate graded, no capital action, no BRT-xx row touched).
