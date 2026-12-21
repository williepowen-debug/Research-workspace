# BRENT → PROME: 12/21 14:28–14:30 ET window addendum (DOCKET 1794, item 2a)

**Written:** 2026-12-21 14:51 EST; **revised 2026-12-21 14:52 EST** (`date`) after pull 2 · fresh BRENT session brent-1794b-4f8, desktop, on PROME prome-4f8's launch · desk commits 354ff8a1e0 (pull 1), 5f20da1a6b (pull 2)

**Bottom line:** the window was read on the second of two pulls. The $85 line stays FIRED (February at 90.60). WTI−Brent is −8.95, nowhere near +$5. February minus April is +3.84, a valid read back above +3.50, but F-a stays CROSSED because its letter has no revert. Nothing tradeable changed.

## The two pulls (same script, client and request form)

| Pull | Time (script `pulled_at`) | Newest bar per leg | What it returned |
|---|---|---|---|
| 1 | 14:32:52 EST | BZG27 14:22 · CLG27 14:22 · BZJ27 14:18 ET | No refusal, rate limit or challenge; **no window bars on any leg**. The vendor runs about 10 minutes behind and the window was not yet published. My timing error. `window-vwap-1430.json` |
| 2 | 14:51:32 EST, on PROME's YES (two total, no third) | BZG27 14:40 · CLG27 14:41 · BZJ27 14:38 ET | Both window bars (14:28, 14:29) on all three legs. `window-vwap-1430-pull2.json` |

Vendor: yfinance one-minute bars, NYMEX `BZ`/`CL` contracts (`research/2026-12-01_settle-window/window_vwap.py`, volume-weighted typical price over the bars starting 14:28 and 14:29 ET). Files are under `AGENTS/BRENT/research/2026-12-21_pin-liquidity-weekend/`.

## The three lines

| Line | Letter | Value read (window VWAP, pull 2) | Grade | What it is and is not |
|---|---|---|---|---|
| 9 · `MKT-BZ-F-BELOW-85` (pinned BZG27) | below 85; FIRED 12/11, no registered revert | **90.5963**, 602 lots (bars 90.63 / 90.62 close) | **STAYS FIRED** | One vendor's one-minute VWAP, not an ICE settlement; no 12/21 settlement read. Thin: 602 lots in February, now in its last seven sessions |
| 10 · WTI−Brent, February | above +$5 | **−8.9515** = CLG27 81.6448 (9,094 lots) − 90.5963 | **NOT REACHED** | Same basis on both legs; not settles |
| 11 · M1−M3 on the pin (BZG27−BZJ27) / F-a | contango flag; F-a under +3.50 (MET 12/11, no persistence count, no revert) | **+3.8351** = 90.5963 − BZJ27 86.7612 (636 lots, both bars printed) | **Valid read.** Contango flag not fired (backwardated). Above +3.50, but **F-a stays CROSSED from 12/11** | The first valid window read since 12/16 (+3.10). A bar can be revised after the session (April's was on 12/16). Cannot tell whether these are exactly the settlement-window trades |

**Recorded in:** TRACKER (scoped stamp above the 12/21 10:0x stamp naming both pulls; cells 9–11), STATUS NOW Reference Brent cell ("OWED" replaced by the window values), SCRATCH NEXT item 1, and the §2 addendum in the 12/21 note. **Lesson in SCRATCH:** pull at 14:42 ET or later.

**Tradeable?** No change. F-a reading back above +3.50 on a valid window is not a revert under the 9/2 letter; whether F-a should get a revert or persistence rule is an open design question already listed as Will's call (SCRATCH item 13, "F-a on M1−M2 with a base rate"), not something this read moves.

## Still open (not in this task)

- An operator, SOMO or ministry statement on the 12/20 Basra pumping pause (SCRATCH item 4).
- The ICE last-trade check for BZG27 before Mon 12/28 (SCRATCH item 6).

## COMPLETION

```
STATUS: ✅ DONE
CHANGED: AGENTS/BRENT/{STATUS.md,SCRATCH.md,demand_destruction/TRACKER.md,research/2026-12-21_pin-liquidity-weekend/NOTE.md, window-vwap-1430.json, window-vwap-1430-pull2.json}, this memo
RESULT: Pull 1 (14:32:52 EST) came back before the vendor published the window; pull 2 (14:51:32 EST, on PROME's YES) read it: BZG27 90.5963 (line 9 STAYS FIRED), WTI−Brent −8.9515 (line 10 not reached), Feb−Apr +3.8351 (line 11 valid, above +3.50; F-a stays CROSSED). Nothing tradeable changed.
GAPS: No 12/21 settlement read (vendor VWAP proxy only; CME never contacted).
WILL_NEEDS: None.
FOLLOW-UP: Basra statement and the ICE BZG27 last-trade check stay open; daily windows 12/22–12/29 on BZG27; desk closeout on PROME's ask.
```
