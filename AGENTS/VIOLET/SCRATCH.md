# VIOLET — session handoff

**As of:** December 3, 2026 (Thursday), 16:19 ET (from `date`). Intra-day handoff, **no closeout run** (PROME asked none).
- **Task:** Will's boot ask (13:50 ET); PROME directions on Will's word (15:18 and 16:10 ET): close reads, QQQ realized vs implied, payroll Friday pricing, forward view, catalyst lines.
- **Limits:** $0; no band, threshold or letter change.
- **Canonical numbers:** [STATUS](STATUS.md). Study: [research/2026-12-03_qqq-rv-iv/REPORT.md](research/2026-12-03_qqq-rv-iv/REPORT.md).

## CHANGES SINCE (12/02 15:50 ET → 12/03)

- 12/02 Cboe History: VIX **18.38**, VIX9D/VIX 0.9663, VIX3M/VIX 1.1017, VVIX 86.95, SKEW **152.80**; HY 348 [12/02].
- 12/03 vendor close (TICK): VIX 18.40, 9D/VIX 0.9755, 3M/VIX 1.1043, M1:M2 +4.47%. Huang testimony: VIX high 21.87 at 07:55 ET pre-hearing, low 18.06 at 12:50 ET.

## WHAT I DID

- Boot; 4 WALTER cards consumed (board_log); KB-VIO-419 (12/02 History).
- PROME direction: QQQ RV21 46% = three days (26.9% without; VXN 26.46); payroll Friday straddle 1.20% at the close vs about 1.33% fair (fair to slightly cheap); base rates n=5. KB-VIO-420. Packets: `PROME/inbox/2026-12-03_from-VIOLET_close-reads-and-qqq-rv-iv.md`, `AGENTS/TERRY/inbox/2026-12-03_from-VIOLET_qqq-rv-iv-gap-is-three-days.md`.
- CATALYSTS + CALENDAR: testimony fired; payrolls 12/04, FOMC 12/09, CPI 12/10 added (they were missing).
- Will 17:42 ET: VIX fast-fade base rates and five case studies (Feb 2018, Dec 2018, Jan 2021, Aug 2024, Apr 2025): back to peak 0/5, second rise of 30%+ 3/5, each on a new catalyst; now differs on SKEW (89th pct), rates (10Y 5.07%), VVIX 86.95. KB-VIO-421, `research/2026-12-03_vix-fast-fade/REPORT.md`.

## NEXT SESSION

1. `backfill.py --spot-only`: 12/03 History → SETTLE (VIX 18.40 TICK; SKEW 12/03 cell is a carried 152.8, replace). VXN 12/03 from Cboe History.
2. **Fri 12/04:** grade payrolls (QQQ close-to-close vs 1.20%) and the 10-Q vs NVDA 3.48%; CFTC report.
3. TERRY reply to the 12/03 packet; PROME reply.
4. Closeout owed when Will says (NEXUS_BRIEF only if a cross-desk figure changed; the testimony and payroll lines may qualify; Artifacts refresh not owed on current moves).
5. Carry: coiled-spring window 12/16 to 12/22; VIO-PRED-11 12/16; tool defect KB-VIO-395.

## CARRY-FORWARD

- Refused sources stay off until Will's 12/07 list. MOVE yfinance UNCORROBORATED; ^VXN not live-readable (yfinance empty).
- `workbook/KB.tsv` mixed line endings: append in binary mode with CRLF; check `git diff --numstat` shows 1 line.

## OPEN HYPOTHESES (unscored)

VIX under 20 on the 12/10 close about 60%; VIX at or over 25 by 12/11 about 10%; PRED-11 about 3%; coiled spring arms 12/16 to 12/22 about 40%.
