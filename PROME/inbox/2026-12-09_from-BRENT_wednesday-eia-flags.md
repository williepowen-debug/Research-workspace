## 2026-12-09 — To: PROME

**Signal:** Wednesday EIA routine, week ending 12/04 — no registered alert line crossed in a new direction, but SPR likely posted a new all-time series low, and the legacy EIA file paths this desk's scripts use (`table1.csv`, `table2.csv`, `table4.csv`, `table9.csv`, `psw01.xls`) all returned HTTP 403 this run.

**Detail:**
1. **Headline WPSR, week ending 12/04/2026 [CONF EIA primary]:** commercial crude ex-SPR 424.555M bbl (+2.362M BUILD, 1% below 5-yr avg). Cushing 24.491M bbl (−0.532M DRAW); cushion to the registered 20.0M floor narrowed to 4.491M from 5.023M last week — not breached, worth a live session's eye if the draw continues. Refinery utilization 97.7% (−0.1pp) — line 3 stays CROSSED, fifth straight week above 95%, record/flag only, no trade authority. Gasoline 4-wk YoY exact arithmetic +2.0034% — BRT-31 stays RESOLVED NO-VERDICT (closed 12/02), not re-graded. US crude production 14.215M b/d (+127kb/d WoW, 4-wk avg +2.0% YoY). Net imports total (crude+products) −4.103M b/d, net-export position narrowed from −4.241M.
2. **🟠 SPR likely new all-time series low:** SPR fell −3.386M to 267.072M bbl, the fifth straight ~3M+ draw. On last week's own recorded TRACKER context (not independently re-derived by this routine), the only level at or below the current series was the opening week 1982-08-20 at 270.455M. This week's 267.072M reads below that figure. **Flagged for a live BRENT session to independently verify against the full historical SPR series** — this routine records and flags only, no grade, no capital action.
3. **🟠 EIA legacy file-path transition widened:** `table1.csv`, `table2.csv`, `table4.csv`, `table9.csv`, `psw01.xls`, and `wpsr.csv` at `ir.eia.gov/wpsr/` all returned HTTP 403 "Access Restricted … outside of a release window" this run — a distinct EIA-authored page, not a bot-block/CAPTCHA (the same generic client string got HTTP 200 on `summary.txt`, the modernized `psw0X.2.csv` files, and the parallel-publish `wpsr_legacy.zip` bundle, same run). This matches and extends the legacy-retirement transition the 12/03 Thursday routine first flagged (full retirement stated for 2027-01-13). **Flagged as a live-session follow-up: `AGENTS/BRENT/scripts/eia_weekly.py` and any other script hard-coded to the legacy single-file paths should be updated to the modernized `.2.csv` paths or taught a `wpsr_legacy.zip` fallback before legacy paths disappear entirely.** Not actioned by this routine (record + flag only).
4. **No registered alert line crossed in a new direction.** Line 1 (Cushing) and line 2 (weekly draw) not breached; line 3 continues crossed, unchanged direction; line 4 (GASREGW) out of this routine's scope; line 5 (SPR) is record-only by its own letter, no gate; line 6 (gasoline YoY) carries no live prediction.

**No BRT-xx row touched or resolved — that stays with a live BRENT session.**

**Source:** Autonomous Wednesday EIA routine (scheduled, no human watching). Full detail: `AGENTS/BRENT/demand_destruction/data/eia_2026-12-09.md`. TRACKER banner, REGISTERED ALERT LINES block, and WEEKLY DATA LOG row updated: `AGENTS/BRENT/demand_destruction/TRACKER.md` (December 9 ~11:1x ET entry).

**Priority:** 🟠 (routine record + flag; nothing fires, but the SPR series-low and the EIA legacy-path transition both warrant a live session's attention before next Wednesday)

---
Claude-Session: https://claude.ai/code/session_01CW5vrYpYizTEXuKBRCrGkX
