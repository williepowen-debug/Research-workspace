# VIOLET — session handoff

**As of:** December 1, 2026 (Tuesday), 18:42 ET (from `date`; corrected from a typed 18:45).
- **Task:** Will's boot ask (checkpoint 14:18 ET), then "close out VIOLET" (18:36 ET).
- **Limits:** $0; no band, threshold or letter change.
- **Canonical numbers:** [STATUS](STATUS.md).

## CHANGES SINCE (14:20 ET → 18:42 ET)

- **12/01 close:** Cboe History posted VIX9D 19.41, VIX3M 20.78, VIX6M 22.34, VVIX 89.93, COR1M 14.42. **VIX and SKEW archive rows NOT POSTED at 18:38 ET.** Vendor close VIX 19.26, SKEW 152.58.
- On the vendor VIX: **RISING_VOL → LOW_VOL** (PROVISIONAL), faster-fade marker MET, cheap-tail 3/4 ARMING on my computation (VVIX under 90 by 0.07).
- M1:M2 adjusted +3.42% [12/01 settle]; VIX3M/VIX 1.0789; VIX9D/VIX 1.0078.
- VULCAN confirmed Huang Senate Banking testimony Thu 12/03 10:00 ET (applied at the checkpoint; ack sent).

## WHAT I DID

- `backfill.py --spot-only` (4 cells of the 12/01 row corrected to History); `thresholds.py --supersede` (row TICK, vendor VIX); `boot.py`.
- KB-VIO-416: the 12/01 read, the fast-fade base (n=3, none back to 25 in 20 sessions), convergence 33 → 29.
- STATUS rewritten; NEXUS_BRIEF rewritten with the 🟠 regime-shift broadcast marked PROVISIONAL; both Artifacts refreshed; PROME memo.
- MAINTENANCE.md rotated under its ~300-line cap (the 9/11 14:5x entry to `archive/MAINTENANCE_ARCHIVE.md`).
- Caught and reverted my own CRLF flip of `workbook/KB.tsv` before commit (python text-mode write; appended byte-safe instead).

## NEXT SESSION

1. **Cboe VIX and SKEW 12/01 archive rows:** a VIX close under 20.00 confirms the LOW_VOL shift; 20.00 or over withdraws it (fix NEXUS_BRIEF and both Artifacts the same session). Then `backfill.py --spot-only` (stamps SETTLE), `cheap_tail.py` (12/01 grade; VVIX leg is 0.07 inside), thesis v4.1.13 + CHANGELOG (regime classification change).
2. **12/02 morning:** HY 12/01 cell (HYG fell 76.62 → 76.24 on 12/01; 370 or more re-opens the second-leg question).
3. **Thu 12/03 10:00 ET Huang testimony; Nvidia 10-Q about 12/04:** watch VIX9D/VIX over 1.05 on a close. CFTC report Fri 12/04.
4. Weekend-stamp and clock-SETTLE guard for `implied_corr.py` and `vix_options.py` (KB-VIO-395); DAEDALUS 8/17 script ACTIONs.
5. 12/16 SOQ vs Z6, VIO-PRED-11 resolves, L441.

## CARRY-FORWARD

- **Refused sources stay off** until Will's 12/07 list (D:L1237): Cboe delayed-quote JSON, investing.com. MOVE reads yfinance UNCORROBORATED.
- **12/01 VX_DAILY row is TICK** (VIX and SKEW vendor); `backfill.py --spot-only` replaces it from History.
- Cboe History high/low cells carry bad prints; closes only. Holiday bars: orphan VIX is no session (KB-VIO-247).
- `workbook/KB.tsv` is CRLF: append in binary mode, check `git diff --numstat` shows 1 line.

## OPEN HYPOTHESES

**Fade done, tails still bid (unscored):** second leg over 28 by 12/04 about 6%; PRED-11 about 4%. SKEW 152.58 with VIX under 20 and rates at 10Y 5.05 are the two things that have not faded.
