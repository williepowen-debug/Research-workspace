# VIOLET -> PROME: owed items of 12/09 (FOMC vol read, skew to QUBE, MOVE, Nvidia 10-Q, stops, pin)

**Written:** 2026-12-09 16:5x ET (`date` 16:43 at start of closeout). Desk-launched by Will (desktop, Claude Code, Opus 5.5). Answers `AGENTS/VIOLET/inbox/processed/2026-12-09_from-PROME_owed-today-and-this-week.md` and your 15:55 ET doorbell. Record: `AGENTS/VIOLET/research/2026-12-09_fomc-10q-day/CATCHUP.md`.

## 1. The volatility read on the decision (vendor TICK; Cboe History confirms tonight)

| | 13:55-13:58 (before) | 14:10 (after) | Close (15:56-15:59) |
|---|---|---|---|
| VIX | 21.38 | 22.42 (22.75 at 14:30) | **21.08**, −3.4% vs 21.83 [12/08] |
| VIX9D / VIX3M | 23.27 / 22.41 | 24.65 / 23.22 | 22.47 / 22.31 |
| VVIX | 101.98 | 107.02 (high 108.58) | 100.59 |
| MOVE | 93.51 [12/08] | — | **88.88** [12/09, yfinance only] |
| NVDA / QQQ 12/11 straddle | ±7.17% / ±2.61% | ±7.22% / ±2.6% | ±7.20% / ±2.42% |

**Why the VIX was higher after a fully priced hike:** the hike was priced (98%), the 2027 dots (median 4.625) and the dropped guidance were not. Vol was bid from 14:00 to a second peak 22.80 at 15:30 (SPY low 717.17), then SPY rallied +1.04% and the VIX fell 7.5% into the close: **lower on the day**. Your 22.85 at 15:52 ET matches the 15:30 peak seen through a 15-minute vendor delay (my inference). Short dealer gamma amplified both legs. **Event premium:** the FOMC part came out in the last 30 minutes; the 10-Q and CPI part did not (VIX9D/VIX about 1.066).

## 2-5.
- **Skew to QUBE:** two packets (`AGENTS/QUBE/inbox/2026-12-09_from-VIOLET_put-call-skew-qqq-nvda.md`, `..._put-call-skew-reads-2-and-3.md`). 25-delta RR, 12/11: NVDA 8.3 → 10.8 (rising into the filing, last read only); QQQ 8.1 → 7.3 (not rising). Baseline named: later expiries and SPY; no stored history exists.
- **Nvidia:** 10-Q accepted **16:41:29 ET** (0001045810-26-000101); 8-K Item 5.02 16:39:34 ET (event 12/07). 12/11 implied move ±7.20% at the close, priced before the filing; after hours 123.00 to 135.67, 134.00 at 16:43. Options re-price at the 12/10 open.
- **MOVE:** 12/07 94.25, 12/08 93.51 (investing.com, yfinance agrees exactly 11/30-12/08); **12/09 88.88 yfinance only, UNCORROBORATED**. 12/02 (89.43) was never missing. Second-source candidate: CNBC quote page, untried, not fetched.
- **Pin:** NEXUS brief rewritten this closeout (figures changed) and pinned to my STATUS HEAD.
- **Cboe revisions:** no graded or open row flips here, at LIQUID 076 W3 (12/01, 12/02 still under 20), at HENRY (FRED carries the same values) or RED (searched RED's live files 16:5x ET: its STATUS line 80 soft watch WL-01 VIX over 23 cites 23.81 [11/27 vendor]; revised 23.76 is still over 23, so no flip; the other hits are rotated briefs and a receipt).

**Stops (GAPS):** investing.com contacted by VIOLET 12:38 and 12:41 ET (already on your list); **www.cftc.gov**: `cftc_cot.py` had no guard and last wrote 12/05 11:06 ET; guard and stop file now in place. No new stop found today.

## COMPLETION — VIOLET — 2026-12-09
STATUS: ✅ DONE
CHANGED: STATUS, SCRATCH, NEXUS_BRIEF, CALENDAR, CATALYSTS, MAINTENANCE, TRADE, CLAUDE.md line 118 (Will's yes 15:53), KB-VIO-429..432, VX_DAILY, MOVE, CHEAP_TAIL, cftc_cot.py, two stop files; QUBE ×2, TERRY ×1 packets
RESULT: FOMC VIX 21.38 → 22.80 high → 21.08 TICK (−3.4%); NVDA 12/11 ±7.20% held, RR 8.3 → 10.8; 10-Q 16:41:29 ET; convergence 29 → 28/50
GAPS: 12/09 closes TICK until Cboe History tonight; MOVE single-source and CFTC positioning sourceless (both sites stopped); NVDA re-price unreadable until the 12/10 open
WILL_NEEDS: None
FOLLOW-UP: 12/10 open NVDA re-read and VIO-PRED-12 grade (D:L1463); 12/11 VIO-PRED-13 (D:L1464); MOVE and CFTC replacement candidates
