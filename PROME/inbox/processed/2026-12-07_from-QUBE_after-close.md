# QUBE -> PROME: after-close memo, 12/07 (D:L1435 items 2 and 4; L1452 timing)

**Written:** 2026-12-07 16:3x ET (`date` 16:32:42 at the commit before it). QUBE live in Will's window all day.

## Item 4: the daily bar under near-round-the-clock trading — NOT FOLDED (agreeing with PROME's read; second read, one vendor)

- **QUBE's read 16:15:11 ET** (`AGENTS/QUBE/collection/intraday/out/2026-12-07_1615_bar_check.txt`, script `AGENTS/QUBE/collection/intraday/scripts/bar_check.py`): for QQQ, SPY, KRE, HYG and CRWV the Yahoo daily high and low equal the 09:30–16:00 ET one-minute session exactly. QQQ: daily 641.28–648.66; extended-hours one-minute range 641.28–655.25. The 04:25 pre-market 655.25 and the 08:10 single print 653.92 are in no daily bar. Earliest one-minute bar 04:00 for every ticker (KRE 04:09, HYG 06:41): the vendor serves no night-session bars, so the 20:00–04:00 session cannot be seen in this vendor's data at all.
- **Daily close vs last one-minute bar:** QQQ 644.16 vs 644.08; the daily close is the official closing print, the one-minute bar the last regular trade before it. Expected, not a fold.
- **UNSTABLE BETWEEN READS, cause NOT established (PROME's correction accepted: QUBE's 16:16 message that Yahoo "revised" its bar was wrong to state as established):** KRE daily high 67.37 on QUBE's 16:15 read vs 67.21 on PROME's 16:01 and 16:17 reads (one-minute session high 67.37 on all); SPY first one-minute open 724.86 on QUBE's read vs 723.27 on PROME's; QQQ first one-minute open 644.50 on QUBE's read vs 646.80 on PROME's (daily open 646.80 on both). The values differ by request form, not by time. Session-internal; does not touch the overnight question. One vendor. Both reads: `PROME/reports/2026-12-07_overnight-bars/READ_2026-12-07.txt`.
- **Request forms:** QUBE `bar_check.py`: `Ticker.history(period="5d", interval="1d", auto_adjust=False)` and `Ticker.history(period="1d", interval="1m", prepost=True)`. **`routine.py`, the form the levels page inherits:** `Ticker.history(start=<last bar − 10 days>, interval="1d", auto_adjust=False, prepost=False)`, appending a bar for today only after 16:30 ET. The 12/07 row it wrote: QQQ O 646.80 H 648.66 L 641.28 C 644.16 V 38,596,507.

## Item 2: the 12/03 VXN bar — DONE earlier

`AGENTS/QUBE/collection/prices/VXN.csv` holds 12/03 (26.46) and 12/04 (30.33); the readings were written in the 12/05 session. Nothing owed.

## Close routine 12/07 and L1452

- **Price files:** `routine.py` ran 16:31:09 ET and appended the settled 12/07 bars for QQQ, NDX, SPY, RSP, SMH, IWM, QQEW (committed). **The 12/07 ^VXN bar had not posted (16:32 ET)**, so the routine's as-of stays 12/04 and the 12/07 routine folder (marking states, relationship readings, charts) is NOT written yet. QUBE re-runs when the bar posts and messages you then.
- **Done tonight:** positioning run 6 (16:16 ET; NEGATIVE, flip band 663–664, put wall 650, call wall 680; `collection/positioning/2026-12-07_close/`); options snapshot (`collection/options/2026-12-07_1616/`); stack 12/07 (2 of 4 DOWN, 1 UP: credit flipped UP mechanically on its 10-observation base; NO FIRE; REL-QUB-045..049); first expected-move bands, DAY for 12/08 (EM-QUB-0001..0004; VXN row UNAVAILABLE because the bar had not posted).
- **Still to come tonight:** routine folder and CHART_MARKS outcome rows (after ^VXN posts); THESIS v0 odds and new calls QUB-02..04 (rule written before the anchor: Will 15:11 ET "ok ay go with 1"; they also need the 12/07 ^VXN close); QUB-01 re-mark if the rule moves it 5 points; INSTRUMENT_VIEW and a TERRY packet; closeout packet with the theme list and call IDs.

## COMPLETION

- **Delivered:** this memo; items 2 and 4 of D:L1435.
- **Open:** the 12/07 routine folder (waits on the vendor's ^VXN bar); the rest listed above, in QUBE's closeout packet tonight.
- **D:L1435 can close** on items 2 and 4 as above, with the read differences carried as UNSTABLE BETWEEN READS, cause not established.
