# QUBE odds lines: chosen BEFORE any anchor is computed

**Authority:** Will, 2026-12-07 13:15 ET in QUBE's window, verbatim: *"I think QUBE should have predictions and track QQQ's price action.  Take a look at how KREW handles KRE?"* QUBE follows KREW's pattern (`AGENTS/KREW/THESIS.md`, `AGENTS/KREW/collection/odds/base_odds.py`).

**Written 2026-12-07 13:2x ET, before `base_odds.py` exists or has printed any rate. This file's commit is the timing receipt.** The levels below come from the chart read and the instrument view (12/04), not from any odds.

**Horizon:** to Thu 2026-12-31, the last regular session of 2026. Base: the settled 12/07 close, read after 16:00 ET tonight. Series: QQQ regular-session closes, Yahoo daily bar Close, unadjusted (`collection/prices/QQQ.csv`). "Reaches" = at least one regular-session close from 2026-12-08 through 2026-12-31 at or beyond the level (inclusive, two decimals).

| Line | Level | Why this level (from the record before 12/07) |
|---|---|---|
| A | close at or under **$633.93** | the 11/25 higher-low close; under it the higher low is erased (chart board 12/04, `STATUS.md`) |
| B | close at or under **$608.45** | the 11/20 selloff-low close; under it the range view is wrong (`INSTRUMENT_VIEW.md` 12/04, "Would invalidate it") |
| C | close at or above **$672.16** | the 12/03 close, the bounce's best close; over it the bounce has recovered all of 12/04–12/07 |
| QUB-01 (existing) | close at or above **$650.00** on 2027-01-15 | already registered 2026-12-02 at 65%; its anchor is computed by the same script as a point-in-time close (not a touch) |

If the 12/07 close is itself at or beyond a level, that line is registered anyway with the base noted (a line already met at the base is not registered: it would grade itself).

Anchor (rung 0) = QQQ's own rate since 2004-01-01 (the charter's default excludes 1999–2003, `collection/RESEARCH.md` § 1), with a volatility-matched rate beside it (21-session realized volatility within ±25% of today's), as KREW's. ^NDX since 1987 ex 1999–2003 printed as a longer check only.

## Line D (added 2026-12-09 00:5x ET, before its anchor is computed; overnight round 1, Q-B)

| Line | Level | Why this level |
|---|---|---|
| D | close at or under **$608.45** from 2026-12-09 through the 63rd session after 2026-11-23 | P12 (Q14): today's HIGH-VOL rebound episode began 11/23 with its low at QQQ 608.45; P12's outcome is a close under that low within 63 sessions. Same level as line B over P12's longer window. Definition: `collection/studies/2026-12-09_R1_positioning-census/README.md` § Q-B |

## Line E (added 2026-12-13 20:45 EST, before its anchor is computed; TERRY's ask of 2026-12-11)

| Line | Level | Why this level |
|---|---|---|
| E | the Fri **2027-02-19** regular-session close at or under **$620.00** (a point-in-time close, not a touch; 46 NYSE sessions after the 12/11 base) | TERRY asked 2026-12-11 (`AGENTS/TERRY/research/2026-12-11_close/NOTE.md` s2c, packet `inbox/processed/2026-12-11_from-TERRY_qqq-history-row-89-and-recut-read.md`): a February put spread pays on the 2/19 close, not on a touch of 608.45 by 2/25 (line D), so D prices the wrong event. 620.00 is TERRY's "about 620". Computed as 1 minus the script's `--at 46 620.005` (close at or above 620.005), exact for two-decimal closes. Not registered by this entry; a THESIS line or a PREDICTIONS row is a separate act |
