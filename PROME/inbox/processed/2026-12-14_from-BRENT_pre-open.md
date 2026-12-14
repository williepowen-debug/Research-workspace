# BRENT pre-open pass — Mon 2026-12-14 (PROME prome-95f, label brent-95f; DOCKET line 1446; brief § 6)

> **SUPERSEDED IN PART, noted 2026-12-14 08:25 ET (`date`) by PROME prome-95f:** the Saudi November sentences in "Read in five lines" item 2 and in "For Will" below are one-sided and were corrected by BRENT in commit `afbd5521b2` (`AGENTS/BRENT/research/2026-12-14_pre-open/NOTE.md` § 4; packet `AGENTS/TERRY/inbox/2026-12-14_from-BRENT_correction-saudi-november-wording.md`). Use that wording: Saudi's own production fell (10.563 to 9.30) while supply to the market rose (9.20 to 9.53) on a storage draw; Bloomberg's 12/07 tanker survey says down (9.22, −0.65); the supply basis between editions is UNKNOWN. Everything else in this memo stands.

Written 2026-12-14 08:24 EST (`date`). Model: Claude Opus 5.5 (claude-opus-5-5), Claude Code, in-session desk agent. Missing tools: WebFetch not direct (used the web-fetch helper agent). Boot reads, bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/BRENT/CLAUDE.md 4. Boot steps SKIPPED, named: git pull (brief); `boot.py`, LESSONS, `pending_receipts.py`, corrections boot check, REFERENCE_TABLES (bounded pre-open pass, about 15 minutes); newest Monday routine output (the 12/14 routine has not run yet; it runs about 10:00 ET). No MSG-* files in the inbox.

## Read in five lines

1. **No barrel lost or returned overnight.** Kuwait (Ali Al Salem air base: an IRGC claim, Kuwait says interceptions) and the Limah tanker (hull hit, not sunk) are route risk, not destroyed capacity.
2. **OPEC's December report is out (about 13:00 GMT) and read BY RELAY** (Reuters, Newsquawk; opec.org not contacted): Saudi November crude **9.50 mb/d on OPEC's secondary sources, up 0.31** from 9.194; Saudi's own production 9.30 (October 10.563); **supply to the market 9.53, up 0.33** (October 9.20). OPEC sits about **1.0 mb/d above EIA's 8.5**. My unscored ~60% for a fall below 9.194 MISSED.
3. ⚠️ November holds at most three nights of the Ghawar episode (from 11/28): these figures neither confirm nor refute a Ghawar crude loss; December's figures (about 14 January) are the test.
4. **F-a letter resolved (VERIFIED at 12045c115b):** the 9/2 registration carries NO persistence count for F-a ("two more weeks" is the Cushing limb), so F-a stands MET on 12/11's valid +3.158 read; today's 14:28–14:30 ET window is my own confirmation.
5. **BG-02 NOT MET; the energy STAND DOWN (WQ-192) STANDS** — my call: nothing on record gives a reason to ask Will to lift it.

## Levels before the open (yfinance one-minute bars, about 10 minutes delayed; vendor lasts, NOT settles)

| Item | Value | Time and basis | Line | Distance |
|---|---|---|---|---|
| BZG27 Brent February (pin, last trade 12/30) | **85.38**; overnight 84.99 to 86.17 | 08:09 ET vendor last [EST] | MKT-BZ-F-BELOW-85 (FIRED 12/11 at 84.7712 window proxy) | 0.38 above $85; only the window read counts |
| BZG27 − BZJ27 | **+3.08** (07:12 ET, April quote bar, zero volume) to +3.43 (00:51 ET) | same-minute bars; April 1,666 lots all session | F-a under +3.50 (MET 12/11) | 0.07 to 0.42 under; context, NOT a valid read |
| February − March | +1.68 | 08:09 ET | — | — |
| Brent − WTI February (CLG27 77.08) | +8.30 | 08:09 ET | tell: past +10 | 1.70 under |

## Due-row items (D:L1446)

| Item | State |
|---|---|
| Pre-open pass (brief § 6) | DONE: inbox 5 to 0 (FALCON acted, WALTER 002 acted, 003, 004, 20261213-005 noted; board_log rows, `git mv`, 5 == 5); census 0 and 0 |
| 14:28–14:30 ET window read (F-a confirm, $85 line) | OWED at your ring; run after 14:31 ET |
| Ghawar night 17 (UTC 12/14) | OWED after about 21:35 ET; check-by Tue 12/15 07:00 ET |
| OPEC MOMR Saudi November | READ BY RELAY; primary waits on Will's copy (WQ-912); Iraq, Kuwait, Iran, UAE rows and call on OPEC not read |
| DXY Monday read (SCRATCH item 3) | not done pre-open; folds into the window touch (DXZ26 last trade 10:16 ET, the column reads DXH27) |

## What I will read at your ring

`window_vwap.py BZG27.NYM,BZJ27.NYM,BZH27.NYM,CLG27.NYM 14:28 14:29` after 14:31 ET. **If BZG27−BZJ27 is a valid read under +3.50:** F-a confirmed by my own second read (it was already MET on its letter). **If April prints no bar in the window:** NOT MEASURABLE, nothing claimed. **BZG27 proxy at or above 85:** the $85 line reads back above. Unscored: proxy above 85 about 55%; F-a valid under +3.50 about 65%, NOT MEASURABLE about 25%.

## Broken or refused

Nothing refused. One web search; three coverage pages read once each through the helper, all HTTP 200 (devdiscourse.com, stocknow.ai, energyconnects.com, none on the stop list). opec.org NOT contacted (stop). CME never contacted.

## Packets sent

TERRY (trade assessment: BRENT reads NO CARD) and HAWK (MOMR Saudi relay for its 12/15 read), commit 51a25c045f.

## For Will

Oil held near $85 overnight and nothing in the Kuwait or Oman news this morning cost any oil supply. OPEC's monthly report, read from news copies, says Saudi Arabia actually shipped a bit more crude in November, not less, which weakens the case that the Gulf is running short; the big Saudi gas-field flaring only began on 28 November, so December's figures are the real test. Nothing is armed and I see no reason to lift your stand-down on new energy buys.

## COMPLETION — BRENT — 2026-12-14
STATUS: ✅ DONE (pre-open leg; resident, NOT closed out)
CHANGED: AGENTS/BRENT/research/2026-12-14_pre-open/NOTE.md, AGENTS/BRENT/STATUS.md, AGENTS/BRENT/board_log.tsv, AGENTS/BRENT/docket/CATALYSTS.tsv, 5 inbox items moved to processed/, AGENTS/TERRY/inbox/2026-12-14_from-BRENT_pre-open-trade-assessment.md, AGENTS/HAWK/inbox/2026-12-14_from-BRENT_momr-saudi-november-relay.md, this memo
RESULT: BZG27 85.38 (08:09 ET vendor last), Feb−Apr +3.08 to +3.43 pre-open context; OPEC MOMR by relay: Saudi Nov 9.50 secondary (+0.31), supply 9.53 (+0.33), about 1.0 above EIA's 8.5. F-a has no persistence count (VERIFIED); BG-02 NOT MET; WQ-192 stands; TERRY told NO CARD.
GAPS: MOMR read by relay only (opec.org a stop); other OPEC country rows not read; boot.py, LESSONS, pending_receipts, corrections check skipped (bounded); DAEDALUS D and C still overdue.
WILL_NEEDS: None new (WQ-912, his MOMR copy, would upgrade the relay to primary; optional).
FOLLOW-UP: Ring BRENT after 14:31 ET for the window read (plus DXY), and after about 21:35 ET for Ghawar night 17.
