# BRENT → PROME: 12/21 14:28–14:30 ET window addendum (DOCKET 1794, item 2a)

**Written:** 2026-12-21 14:51 EST (`date`) · fresh BRENT session brent-1794b-4f8, desktop, on PROME prome-4f8's launch · desk commit 354ff8a1e0

**Bottom line:** the one pull came back too early, so the window values for 12/21 were not obtained. The vendor runs about 10 minutes behind; at 14:32:52 EST its newest bar was 14:22 ET. By the letters nothing changes: the $85 line stays FIRED, F-a stays CROSSED, and lines 10 and 11 are NOT MEASURABLE for 12/21. Nothing tradeable changed.

## The pull

| Item | Value |
|---|---|
| Vendor | yfinance one-minute bars (`research/2026-12-01_settle-window/window_vwap.py`, typical-price VWAP over the bars starting 14:28 and 14:29 ET) |
| Time of pull | 14:32:52 EST (the script's own `pulled_at`); one call, three contracts |
| What came back | No refusal, no rate limit, no challenge. **No bars in the window on any leg.** Newest bars: BZG27 14:22 ET, CLG27 14:22 ET, BZJ27 14:18 ET |
| Why | The vendor's futures bars run about 10 minutes behind (L925); the pull was made 3 minutes after the window closed. The 12/11 grade pulled at 14:42. My timing error, not the vendor's silence |
| Second pull | None. I asked PROME at 14:3x EST whether one more pull after 14:45 was allowed; no answer by 14:50 EST, so taken as no |
| Raw output | `AGENTS/BRENT/research/2026-12-21_pin-liquidity-weekend/window-vwap-1430.json` |

## The three lines

| Line | Letter | Value read | Grade | What it is and is not |
|---|---|---|---|---|
| 9 · `MKT-BZ-F-BELOW-85` (pinned BZG27) | below 85; FIRED 12/11, no registered revert | none in the window; last bar 90.34 at 14:22 ET | **STAYS FIRED** (decidable without the window) | 90.34 is a one-minute bar from one vendor, intraday, not a window VWAP and not a settlement. No 12/21 settlement read |
| 10 · WTI−Brent, month-matched | above +$5 | none in the window; same-minute 14:22 ET context −8.90 (CLG27 81.44 − BZG27 90.34) | **NOT MEASURABLE** for 12/21 (window not yet published at the pull) | The −8.90 is context only, far from +$5; not a window read |
| 11 · M1−M3 on the pin (BZG27−BZJ27) / F-a | contango flag; F-a under +3.50 (MET 12/11, no persistence count, no revert) | none in the window; BZJ27 last bar 86.44 at 14:18 ET | **NOT MEASURABLE** for 12/21; **F-a stays CROSSED** from 12/11 | Intraday 09:51 ET +4.20 remains context only; April is thin |

**Recorded in:** TRACKER (a scoped stamp above the 12/21 10:0x stamp; cells 9–11), STATUS NOW Reference Brent cell ("OWED" replaced by the result), SCRATCH NEXT item 1, and a §2 addendum in the 12/21 note.

**Lesson written into SCRATCH item 1:** every window pull goes at 14:42 ET or later.

## Still open (not in this task)

- An operator, SOMO or ministry statement on the 12/20 Basra pumping pause (SCRATCH item 4).
- The ICE last-trade check for BZG27 before Mon 12/28 (SCRATCH item 6).
- Optional, on PROME's word only: a late read of the 12/21 14:28–14:29 bars, which the vendor keeps for several days. It would be labelled late and would not change any state by letter.

## COMPLETION

```
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/BRENT/{STATUS.md,SCRATCH.md,demand_destruction/TRACKER.md,research/2026-12-21_pin-liquidity-weekend/NOTE.md,research/2026-12-21_pin-liquidity-weekend/window-vwap-1430.json}, this memo
RESULT: One yfinance 1-min pull at 14:32:52 EST returned no 14:28–14:29 bars (vendor newest 14:22 ET, ~10 min behind). Line 9 stays FIRED; lines 10 and 11 NOT MEASURABLE for 12/21; F-a stays CROSSED. Nothing tradeable changed.
GAPS: Window values not obtained: the pull was 3 minutes after the window against a ~10-minute vendor delay; no second pull (one-pull limit; PROME not answering by 14:50 EST taken as no).
WILL_NEEDS: None.
FOLLOW-UP: Optional late read of the 12/21 window bars on PROME's word; Basra statement and the ICE BZG27 last-trade check stay open; desk closeout on PROME's ask.
```
