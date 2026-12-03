# THRESHOLD SCAN — walter-e5 session end, Thu 2026-12-03 pre-open (written 2026-12-03T14:24:58Z)

Pulls: vendor 2026-12-03T14:24:02Z (09:24 ET, before the 09:30 open; equity daily bars dated 12/02 are the regular-session closes, flagged stale; futures BZG27, CLF27 are day-session bars in progress, not settles); FRED 14:24:42Z. Raw: scan-prices-session-end.txt, scan-fred-session-end.txt.

| Row | Read (date) | State |
|---|---|---|
| Safety net VIX >30 or +5 intraday | ^VIX 20.06 (+9.14%, +1.68 points vs 18.38 close) [12/03 pre-open, vendor] | not met |
| RED-FT-06 VIX <16 s5 | ^VIX 20.06 [12/03 pre-open]; VIXCLS 19.26 [12/01] | not near |
| REG-T-08 SOFR-IORB >15 x3 | SOFR 3.99 [12/02] - IORB 3.90 = +9 bp | UN-FIRED, not within 5% |
| RED-FT-05 claims >250, REG-T-05 >300 | FRED ICSA still 189K [w/e 11/21] at 14:24Z; the 12/3 08:30 ET print (w/e 11/28) not on FRED yet | UNKNOWN (owner read: HENRY, CARL) |
| RED-FT-01/-02/-12, REG-T-03/-04 HY | HY OAS 3.51 [12/01]; no 12/02 cell | unchanged from boot |
| RED-FT-03/-04, Boundary #1/#2 Brent | BZG27 93.37 (-2.06%) [12/03 day session, not a settle] | ARMED, far |
| REG-T-01 KRE <60, REG-T-02 WAL | 68.45, 68.73 [12/02 closes] | unchanged |
| HANS, CREED, Cushing, 3:2:1 | not re-pulled | as boot (Cushing next print 12/9) |

**Fires: none. Near-trigger watches: none.** Unexplained: VIX +9% and crude -2% before the open; cause not checked (closeout on Will's word). Resumption refresh: not required (09:22 ET resume, before market hours); read anyway.
