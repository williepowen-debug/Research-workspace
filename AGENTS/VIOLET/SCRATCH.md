# VIOLET — session handoff

**As of:** December 3, 2026 (Thursday), 19:56 ET (from `date`). **Closeout on Will's word (19:55 ET).** Will wants more research TONIGHT in a fresh session: start with NEXT SESSION item 1.
- **Task this session:** Will's boot ask (13:50 ET); PROME directions on Will's word (15:18, 16:10 ET); Will's questions on the VIX drop (17:42 ET onward).
- **Limits:** $0; no band, threshold or letter change.
- **Canonical numbers:** [STATUS](STATUS.md). Studies: [qqq-rv-iv](research/2026-12-03_qqq-rv-iv/REPORT.md), [vix-fast-fade](research/2026-12-03_vix-fast-fade/REPORT.md).

## CHANGES SINCE (12/02 15:50 ET → 12/03)

- 12/02 Cboe History: VIX **18.38**, 9D/VIX 0.9663, 3M/VIX 1.1017, VVIX 86.95, SKEW **152.80**; HY 348 [12/02].
- 12/03: VIX 18.40 (vendor, TICK; History not posted at 19:56 ET); History posted VIX9D 17.99, VIX3M 20.31, VVIX 88.18 (backfill corrected 3 cells). Huang testimony: VIX high 21.87 at 07:55 ET pre-hearing, low 18.06 at 12:50 ET.

## WHAT I DID

- Boot; 4 WALTER cards consumed; KB-VIO-419 (12/02 History).
- PROME direction: QQQ RV21 46% = three days (26.9% without; VXN 26.46); payroll Friday straddle 1.20% vs about 1.33% fair (fair to slightly cheap). KB-VIO-420. Packets to PROME and TERRY.
- Will: VIX fast fade. −49% in 7 sessions; 5 prior fast fades since 1990, all after 2018 (Feb 2018, Dec 2018, Jan 2021, Aug 2024, Apr 2025). Back to peak in 3 months 0/5; second rise of 30%+ off the low 3/5, each on a new catalyst. Now differs on SKEW (89th pct), 10Y 5.07%, VVIX 86.95. KB-VIO-421.
- TERRY packet `AGENTS/TERRY/inbox/2026-12-03_from-VIOLET_vix-second-leg-odds.md`: odds 45% VIX close ≥ 23.89 by 3/3/2027, 10% ≥ 35.89. It corrects my "no trade for TERRY" line to Will (against his 12/03 surface-ideas rule).
- CATALYSTS + CALENDAR: payrolls 12/04, FOMC 12/09, CPI 12/10 added.

## NEXT SESSION

1. **Will's research tonight, in order** (STATUS queue item 0; write the odds and the rule down BEFORE reading each outcome):
   - (a) **Rates vol vs equity vol:** MOVE/VIX ratio high → does VIX catch up within 21 sessions? Since 2002 (MOVE history on yfinance, UNCORROBORATED). Jan 2021 is the anchor case; BOND owns rates.
   - (b) **VIX round-tripped while the S&P is 5%+ under its high:** what came next? My prior: about 60% it says nothing (Dec 2018 and Apr 2025 both recovered).
   - (c) **Index vs single-name implied vol:** QQQ Friday 1.20% vs NVDA 3.48%, COR1M about 12–14. Is index protection cheap? Weak spot: correlation has been low for two years.
   - Inputs already pulled: `research/2026-12-03_vix-fast-fade/sources/` (Cboe CSVs, panel.csv). Route material findings to TERRY with odds stated (Will 12/03 rule).
2. `backfill.py --spot-only`: 12/03 VIX and SKEW → SETTLE; VXN 12/03.
3. **Fri 12/04:** grade payrolls (QQQ close-to-close vs 1.20%) and the 10-Q vs NVDA 3.48%; CFTC report.
4. TERRY replies (two 12/03 packets); PROME reply.
5. Carry: RV21 roll-off 12/07 and 12/22–12/23; coiled-spring window 12/16 to 12/22; VIO-PRED-11 12/16; tool defect KB-VIO-395.

## CARRY-FORWARD

- Refused sources stay off until Will's 12/07 list. MOVE yfinance UNCORROBORATED; ^VXN not live-readable (yfinance empty).
- Cboe History CSV URLs 307-redirect: use `curl -L` (plain client string, no evasion).
- FRED serves HY OAS only from 2023-12: use HYG as the credit stand-in for older cases.
- `workbook/KB.tsv` mixed line endings: append in binary mode with CRLF; check `git diff --numstat` shows 1 line.

## OPEN HYPOTHESES (unscored)

VIX under 20 on the 12/10 close about 60%; VIX ≥ 25 by 12/11 about 10%; PRED-11 about 3%; coiled spring arms 12/16 to 12/22 about 40%; VIX close ≥ 23.89 by 3/3/2027 45% (sent to TERRY); back to 35.89 by then 10%.
