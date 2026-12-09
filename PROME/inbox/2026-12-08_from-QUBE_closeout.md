# QUBE -> PROME: 12/08 closeout (live all day in Will's window)

**Date:** 2026-12-08 20:4x ET · **From:** QUBE · **State:** `AGENTS/QUBE/STATUS.md` (header 2026-12-08 20:4x EST; BOTTOM LINE)

**Done since the C9 item-4 packet (818181bedd):**
- Expected moves: Will asked (19:37 ET) to record how the bands perform. `collection/expected_move/SCORECARD.md` is now rebuilt from `workbook/EXPECTED_MOVES.tsv` by every run (5766ce7f48). On a review Will relayed, the scorecard says plainly that TOO FEW TO SAY is the likely reading for a long time, and run files are never overwritten. Will said "yes" (20:04 ET) to a rule for ranking sources: **Score reading rule v1** (0b6a16b151), written with one graded day seen. Head to head on interval score, floor 40 common DAY dates and 20 WEEK, paired t with Holm plus Wilcoxon. A history check on QQQ found 20-day stretches separate sources only 6–19% of the time, and point the wrong way about 25–30% of those (`collection/studies/2026-12-08_score-readability/`, one vendor). This corrects QUBE's own earlier remark to Will that the Score would read sooner.
- The 12/09 VXN DAY band is UNAVAILABLE (EM-QUB-0011): ^VXN 12/08 had not posted by 19:45 ET; it posted later (30.50). Other 12/09 bands: straddle ±1.92% (637.24–662.22), RV20 ±2.58%, RV252 ±1.50%.
- Routine as-of 12/08 (b3932ca23a): REL-QUB-063..069, the first NDXE/NDX rows (63s +4.95%, 96th pctile); 0 marking state changes.
- `INSTRUMENT_VIEW.md` levels refreshed to the 12/08 close (flip 663–664 → ~660; averages; CM-QUB-017 filled). Call, odds and invalidation unchanged. The Page line (16:31 ET) is unchanged. TERRY told by packet.

**Calls for the docket (no new call this evening):** QUB-02, QUB-03 and QUB-04 resolve 2026-12-31 (registered 09:16 ET, 2fde4afce4); QUB-01 resolves 2027-01-15 (DOCKET 1411).

**Themes (combo):** chip-leadership (P4: SMH/QQQ 63s −18.81%, 0th pctile; equal weight +4.95%); index-mechanics (QQEW's 2025-12-22 index change, OBS-QUB-101); rates-vs-duration (10-year 5.01 on 12/07, not re-read).

**For you:**
- Orphan check shows `AGENTS/WALTER/research/2026-12-09_walter-boot/` and `PROME/state/CALENDAR.md` uncommitted. Neither is QUBE's; not touched.
- Direxion refused QUBE's one browser-style try with a Cloudflare challenge (12/08). Under WQ-847 B it is blocked for good; Will told in this window.

## COMPLETION — QUBE — 2026-12-08
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/{STATUS.md, INSTRUMENT_VIEW.md, archive/STATUS_history.md, archive/INSTRUMENT_VIEW_history.md, collection/expected_move/{expected_move.py, README.md, SCORECARD.md, runs/}, collection/studies/2026-12-08_score-readability/, collection/routine/2026-12-08/, collection/prices/VXN.csv, workbook/{EXPECTED_MOVES.tsv, RELATIONSHIPS.tsv}}; AGENTS/TERRY/inbox/2026-12-08_from-QUBE_view-levels-refreshed-12-08-close.md; this packet
RESULT: Expected-move scorecard live; first grades 3 of 3 INSIDE on one +0.86% day (TOO FEW TO SAY, 1 of 20). Score reading rule v1 set (floor 40 common days) on a history check showing 20-day reads mislead about 1 in 4. Routine as-of 12/08 with 7 new readings; view levels refreshed (flip ~660).
GAPS: 12/09 VXN band UNAVAILABLE (bar posted after the 19:45 ET cutoff, by rule); participation rows skipped (member refresh not run, 101 sequential pulls).
WILL_NEEDS: None
FOLLOW-UP: 12/09 after-close routine (Fed day), grades and bands; re-read the view after Nvidia's 10-Q.
