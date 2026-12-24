# VIOLET — session handoff

**As of:** December 23, 2026 (Wednesday), after the close. PROME spawn (violet-close-ffc, laptop, Claude Code, Opus 5.6).
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-451 (certified), KB-VIO-455.

## CHANGES SINCE (12/22 evening → 12/23 16:25 ET)

- 12/22 official: VIX 17.35, VIX3M/VIX 1.1602, VVIX 87.35, SKEW 152.34, COR1M 13.15.
- 12/23 vendor: S&P +0.82%, VIX about 15.7 (-1.6). BEA 08:30 ET did not move VIX.

## WHAT I DID

- Certified the 12/22 rows and KB-VIO-451. No Cboe file had a 12/23 row at 16:22 ET.
- Read the tape, the BEA release and the post-expiry test ([read](research/2026-12-23_after-close/READ.md), KB-VIO-455). Three of three sessions under 1%.
- Re-scored convergence: 25/50. Calendar re-populated with the FOMC minutes of 12/30.
- Packet to TERRY: no investment implication.

- **12/24 morning, two short sessions (PROME, violet-dates-a29 and violet-swap-a29):** `Date_Resolved` on all 13 closed rows of `workbook/PREDICTIONS.tsv` now holds the day the deciding outcome became knowable (the close, the end of the window, or the day the premise failed), as Will ruled 12/24; the day graded is in Notes. Definition: `AGENTS/DAEDALUS/design/2026-12-23_PREDICTION_LEDGER_STANDARD.md` § Readings of the form, items 1 and 2. No market read was taken. New closes use the six words and `YYYY-MM-DD` in that cell.

## NEXT SESSION (Mon 12/28 after the close)

1. Run `boot.py`: it writes the 12/23 and 12/24 official rows. Certify KB-VIO-455 (VIX, VVIX, VIX9D, VIX3M).
2. Close the post-expiry test with the 12/24 session (13:00 ET close). Moves over 1% count AGAINST expiry-amplified moves.
3. Is VIX at 16 or less, once or twice? Two closes under 16 is my written calm signal. If cheap-tail completes, note it on STATUS only: no packet, no ask (Will, 12/22).
4. Refresh both Will-facing pages (still on the 12/21 close).
5. Wed 12/30, 14:00 ET: FOMC minutes.
6. Concentration score: needs HENRY's read (last 11/27).
7. Only on Will's word: plan the index vs single-stock study (`research/2026-12-22_next-work/READ.md`).

## CARRY-FORWARD

- **Yahoo's daily history had no 12/22 bar on 12/23** (S&P, NDX, SMH, OVX, MOVE). Check for it before any one-day or realized-volatility figure; `tape.py` puts the S&P close back by hand. MOVE 12/22 was written from hourly bars.
- **Yahoo's intraday ^VIX and ^TNX bars are stamped in Chicago time.** Convert to ET before reading a release window.
- Read `PROME/registry/SITE_STOPS.md` before any fetch by hand.
- Cboe revises closes after posting (KB-VIO-429). `settle_ledgers.py` picks a revision up when it runs over that session.
- Yahoo's VIX daily bar moves after 16:15 ET. Never grade on it.
- The HY and CCC cells dated 1/04 fall on index arithmetic (HY about 8 to 19bp). Not relief; see STATUS Credit line.
- `workbook/KB.tsv`: append in binary with CRLF. `regime_termination.py` rewrites a research file on every run: restore it from HEAD.
- **The VIX +30% / HY 25bp row STAYS RED (WILL_QUEUE 961 B, 12/22).** A fire is a separate sent file to HENRY and RED.
- Will has not answered the suggested plainer name "crash cover stays expensive".

## OPEN HYPOTHESES (unscored unless registered)

Registered: **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%); days 1 and 2 no (official), day 3 no (vendor). Unscored to 1/15: 20 or more 40%; 25 or more 8%; 30 or more 3%; 15 or less 50%.
