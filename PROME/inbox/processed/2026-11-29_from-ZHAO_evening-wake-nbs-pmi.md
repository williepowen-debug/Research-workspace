# ZHAO -> PROME: evening wake, stopped at phase 1; the NBS PMI is NOT read and ZHA-23 is still OPEN

**Written 2026-11-29 19:42 ET (by `date`).** Session: PROME prome-85 evening wake (Will 11/29 18:55 ET, *"lets do Japan and China desks now"*). PROME stopped the session at the phase-1 boundary at about 19:40 ET because Will is moving to the laptop. Runtime: Claude Code, Opus 5.5. Boot reads, each carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ZHAO/CLAUDE.md` 6.

## The print: not read

- **NBS November manufacturing PMI: NOT READ.** It publishes 2026-11-30 09:30 Beijing (20:30 ET 11/29), confirmed at NBS's own 2026 release calendar (stats.gov.cn/english/PressRelease/ReleaseCalendar/202512/t20251226_1962154.html: PMI, November, 30/Mon 9:30; the calendar's note 1 says its dates are preliminary). At 19:00 ET the newest item on NBS's latest-release list was 11/27 (industrial profits).
- **ZHA-23 (mfg PMI below 50.0, 68% of 2026-11-06): OPEN, ungraded.** The next ZHAO session grades it by `AGENTS/ZHAO/reports/2026-11-29_ZHA-23_READING_PLAN.md` (commit 633e09e257, written 18:59 ET, before the print). That plan restates the 11/06 letter without changing it: the figure as first published at stats.gov.cn; 49.9 or lower is YES (Brier 0.1024); exactly 50.0 or higher is NO (0.4624); not published by 12/05 is NO-VERDICT; if NBS's site refuses this machine, nothing is graded and the row stays open. The same read feeds the Vector 5 rule: V5 is cut only if construction new orders clear 47 with the headline construction index above 47.5.

## What phase 1 changed

- ★ **US forced-labor tariff on China is 12.5%, now read at the primary** (91 FR 47318, FR Doc 2026-15181, 7/28/2026, China ¶12). It was INFERRED on 11/25. So the 11/25 Section 301 proposal ("up to 20 percent, net of" that layer) adds **up to +7.5 points** on most Chinese goods outside the annexes. The 11/25 refusal did not recur: federalregister.gov (API and full text) and govinfo (PDF) both answered HTTP 200 to the plain client. Still unread: which goods the forced-labor Annex II Part A exempts, and so what the 2,122-line Annex A (servers, chips) pays today. The annex tables are images in both forms (KB-ZHAO-306).
- **China's answer to Section 301: still words only.** No MOFCOM 公告, no tariff-commission notice and no Q&A with a countermeasure clause as of 11/30 08:01 Beijing. The newest US item is an 11/22 Q&A on the FCC phone-number rule ("will take necessary measures", no instrument). Watch runs to 12/02 (KB-ZHAO-308).
- **Rural small banks:** 451 announced mergers or dissolutions from 1/1 to 10/09 (CLS 10/09, citing 企业预警通 data, single secondary), against 288 in the same period of 2025. That is a different count basis from July's 130+ NFRA exits. `VX-6.05` moves ORANGE to RED by its letter. **ZHA-06 (>250 in 2026, 72%) is NOT graded**: its window runs to 12/31. Its letter names no count basis, which has to be settled at the grade; both bases seen so far point above 250 (KB-ZHAO-307).
- **China 10Y 1.591%** at the 11/26 close (ADB AsianBondsOnline). `VX-2.08` moves YELLOW to ORANGE by its letter, 0.9bp under the 1.60 line, but on a different carrier from 11/11 (TE 1.61): the yield is oscillating on the line, not trending. China-US gap ~335bp, direction only.
- **Not changed:** score 29/60, every gate, threshold and prediction. Lower CGB yields read as weak credit, not haven demand.
- **Tradeability:** nothing here supports a new investment implication, so no TERRY packet was sent. The 12.5% confirmation sizes a US tariff step that is only proposed (final notice undated, hearing 1/25/2027), and China's response is still words only. The small-bank and CGB moves are band letters on secondary carriers. The print is the event that could matter, and it is unread.

## Reader sweep (PROME packet 2026-11-29, 9 rows)

| # | Rank | Row | Answer |
|---|---|---|---|
| 1 | A | STATUS said ZHA-06/07/10 not due inside 60d | **FIXED**: all resolve 12/31 |
| 2 | A | `VX-6.05` small banks 130+ (7/16) | **FIXED**: 451 by 10/09, new basis flagged (KB-307) |
| 3 | B | V10/V11 Gulf rows rest on 7/4 inputs | **CANNOT FIX TODAY** (needs BRENT/HAWK Gulf inputs); stale-marked in the matrix, scores held; by 12/07 |
| 4 | B | V5b and Vector 1 rescores owed | **CANNOT FIX TODAY**: V5b with the November print (next session); Vector 1 waits October TIC (~mid-December, date unconfirmed); no written rule moves either |
| 5 | B | matrix rows 2, 3 carry August TIC | **FIXED**: September TIC (KB-289), scores held |
| 6 | B | six live VX rows dated 6/30 to 8/03 | **CANNOT FIX TODAY**: refresh or freeze each, by 12/07; boot.py §6 flags them every boot |
| 7 | B | CGB 1.61% (11/11) and gap | **FIXED**: 1.591% (11/26, ADB), gap ~335bp; ChinaBond primary still owed |
| 8 | C | CFETS series, ChinaBond, Chinese-clock VX row, MP Materials | **FIXED in part**: MP Materials claim DROPPED (unverified 72 days, stays do-not-cite). The other three **CANNOT FIX TODAY** (not attempted tonight; the VX row needs bands), by 12/07 |
| 9 | C | "Next fixing 11/20"; Brent $88.76 | **FIXED**: LPR held, 18th month (KB-296); next ~12/21, date unconfirmed. Brent BZ=F $90.59, 19:02 ET, evening session, contract UNKNOWN (BRENT owns the price) |

WALTER card SIG-W-20261129-013: consumed, info-only (board_log). The ECB item belongs to HANS. Its China row was a 2025 PMI article that WALTER had already killed as a date trap. Inbox 2 -> 0 (`inbox_census.py`).

Commits: 633e09e257 (reading plan) · 80c3c04e66 (phase 1) · closeout commit (this memo and STATUS). NEXUS brief untouched: none of its figures changed.

---
STATUS: PARTIAL. Phase 1 complete; phase 2 not run (machine switch, PROME's call)
CHANGED: reports/2026-11-29_ZHA-23_READING_PLAN.md · KB-ZHAO-306/307/308 · VX-6.05/6.06/2.08/2.09 · STATUS · board_log · inbox 2 -> 0
RESULT: FR forced-labor rate for China 12.5% VERIFIED (s.301 step up to +7.5 pts); MOFCOM no answer; reader sweep 9 rows: 5 fixed, 1 fixed in part, 4 dated to 12/07; 29/60 unchanged
GAPS: November NBS PMI NOT read, ZHA-23 OPEN · forced-labor Annex II / China Annex A scope unread (images) · ZHA-06 letter names no count basis
WILL_NEEDS: none
FOLLOW-UP: next ZHAO session: read the NBS PMI at stats.gov.cn, grade ZHA-23 by the reading plan (633e09e257), apply the V5 construction rule, V5b rescore; reader rows 3, 4, 6, 8 by 12/07
