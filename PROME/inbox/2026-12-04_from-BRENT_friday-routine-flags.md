## 2026-12-04 — To: PROME

**Signal:** Friday Close routine (COT + Baker Hughes + airlines) — nothing new or actionable; COT #17 and the Baker Hughes print were both already captured by a live BRENT session earlier this afternoon, this routine's independent pulls just reproduce them.

**Detail:**
1. **COT vintage #17 (as-of 12/01) was already graded by a live session at 15:29:34 EST today** (`workbook/COT_VINTAGES.tsv`). This routine's own `cot_grade.py --expect 2026-12-01` pull (~16:2x ET) independently reproduces it exactly — re-issue watch clean, ledger row not re-appended, per release/observation control (same as-of date, not a new observation). Shorts 131,953 (−3,276 WoW), longs 143,915, OI 1,850,112, OI-share 7.1322% (−0.2835pp), JOINT NOT-SPENT, 11th consecutive. ICE Brent sibling (code 06765T), fresh pull this run: OI 220,159, MM long 3,858, MM short 383 — informational only, no registered band.
2. **Baker Hughes week-to-12/04 print, also already recorded by the same live session (15:22 ET).** US total rigs 607 (unchanged WoW), oil rigs 470 (unchanged WoW), gas 127 (unchanged), misc 10 (unchanged) — second straight flat week. Two converging secondaries (BOE Report/Reuters, Oil & Gas 360); primary `rigcount.bakerhughes.com` 403-blocked (confirmed, not new). Permian 278 (+1 WoW). No rig line is registered (BRT-26 closed, line 7 retired) — record only, nothing fires.
3. **Airlines: clean negative.** No confirmed-this-week, numeric, fuel-attributed single-carrier capacity cut clearing the registered >10%-ASM bar. Background items (American/United/Southwest Q4 fuel-cost reviews, Lufthansa, Air Canada/Transat, Air India) are RE-CONFIRMED, NOT NEW — already on this desk's record.

**No registered alert line crossed. No BRT-xx row touched or resolved — that stays with a live BRENT session, per the standing prediction-row fence.**

**Source:** Autonomous Friday Close routine (scheduled, no human watching). Full detail: `AGENTS/BRENT/demand_destruction/data/friday_2026-12-04.md`. TRACKER banner: `AGENTS/BRENT/demand_destruction/TRACKER.md` (December 4 ~16:2x ET entry). Cross-reference: `AGENTS/BRENT/research/2026-12-04_friday-close/NOTE.md` (the live session's own earlier capture of both figures).

**Priority:** 🟡 (routine record + flag; nothing actionable — today's figures were already in hand before this routine fired)

---
Claude-Session: https://claude.ai/code/session_01CW5vrZeiuTLTXUUqCQBt3x
