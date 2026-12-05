# VIOLET — session handoff

**As of:** December 4, 2026 (Friday), 20:07 ET (from `date`). **Closeout on PROME's ask** (PROME wake violet-579b, laptop; two CATALYSTS rows due 12/04).
- **Task this session:** grade the Nvidia 10-Q deadline row and the payrolls row; standing reads on the 12/04 close; inbox drain; forward view into 12/09.
- **Limits:** $0; no band, threshold or letter change. No pull at boot (PROME: shared tree).
- **Canonical numbers:** [STATUS](STATUS.md). Record: [12/04 grade](research/2026-12-04_nvda-nt10q-payrolls/GRADE.md).

## CHANGES SINCE (12/03 19:56 ET → 12/04)

- 12/03 Cboe History: VIX **18.46** (TICK 18.40 corrected), SKEW **155.07** (152.80 corrected; highest since 10/20).
- 12/04: Nvidia filed an NT 10-Q (16:45:13 ET), not the 10-Q; 10-Q due by 12/09. Payrolls −6K (BLS first print). VIX 21.67 vendor (+17.4%); VIX9D 22.55, VIX3M 22.54, VVIX 101.44, VXN 30.33, COR1M 15.00 [History]. NVDA −7.81%, −3.6% more after hours (vendor). CFTC 12/01: lev money NORMAL.

## WHAT I DID

- Graded both 12/04 rows (KB-VIO-422): 10-Q carrier test NOT MET; payrolls QQQ −2.64% vs 1.20% straddle, +0.27% across the release. 12/04 surface and standing reads (KB-VIO-423): RISING_VOL PROVISIONAL; coiled spring NOT MET; cheap-tail ARMING 3/4 [12/02, 12/03 regraded with `--as-of`] → DORMANT 2/4 [12/04 TICK].
- Registered VIO-PRED-12 (VIX close 12/10 under 20.00, 40%) and VIO-PRED-13 (any close 12/07–12/11 ≥ 25.00, 25%); letters in GRADE.md §6. PROME registers DOCKET rows.
- CATALYSTS + CALENDAR: 12/04 rows fired; 10-Q row re-dated 12/09.
- Inbox: 6 WALTER cards + 1 PROME packet consumed. Packets: PROME, TERRY (vol into 12/09), LIQUID (MOVE record for GATE-LIQ-076 W3; my 12/03 MOVE 91.90 is now 92.72 on the vendor bar).
- Board_log correction: line 348 (11/29) said C5 OPEN; it was FIXED in 991105cb56.

## NEXT SESSION

1. `backfill.py --spot-only`: 12/04 VIX and SKEW → SETTLE; confirm or withdraw RISING_VOL (tell PROME; it registers the confirmation); re-score convergence; cheap-tail 12/04 `--as-of` if no boot ran on a posted day.
2. **Mon 12/07:** NVDA implied vol after the notice (my own read); VIX9D/VIX; QQQ RV21 roll-off (11/05).
3. **Wed 12/09:** Nvidia 10-Q (EDGAR acceptance time) and FOMC 14:00 ET; **Thu 12/10** CPI, grade VIO-PRED-12; **Fri 12/11** grade VIO-PRED-13.
4. Will's three studies from 12/03 (MOVE vs VIX; round trip with S&P 5%+ under its high; index vs single-name IV, now with the 12/04 case), carried.
5. Carry: 12/16 SOQ + VIO-PRED-11 + L441; coiled-spring window 12/16 to 12/22; tool defect item 4 (implied_corr.py stamped 12/04 SETTLE with vendor VIX).

## CARRY-FORWARD

- Refused sources stay off until Will's 12/07 list. MOVE yfinance UNCORROBORATED, and its bars move after first read.
- CFE quotes endpoint repeats Z6's settlement on the weekly VX rows: read monthly contracts only.
- EDGAR: `scripts/sec_contact.py` `sec_ua()` supplies the SEC client string.
- `workbook/KB.tsv` mixed line endings: append in binary mode with CRLF.

## OPEN HYPOTHESES (unscored unless registered)

Registered: VIO-PRED-12 40%, VIO-PRED-13 25%, VIO-PRED-11 frozen 50% (my view about 5%). Unscored: VIX ≥ 25 week of 12/07 about 55% if the 10-Q misses, about 20% if it files; coiled spring arms 12/16–12/22 about 40%; VIX close ≥ 23.89 by 3/3/2027 45% (TERRY).
