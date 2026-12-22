# VIOLET — session handoff

**As of:** December 22, 2026 (Tuesday), after the close. Will's own window (laptop, Claude Code, Opus 5.6). Session may still be open.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-449 to 451.

## CHANGES SINCE (12/21 16:31 ET → 12/22 after the close)

- 12/21 official (Cboe History): VIX 17.00, VIX3M/VIX 1.1700, VVIX 87.38, SKEW 150.70, COR1M 12.38.
- 12/22 vendor: S&P -0.42%, Nasdaq-100 -1.33%, SMH -4.74%, VIX 17.27 (+0.27), in line.

## WHAT I DID

- Coiled spring STRICT met on 12/21; base rate added, no edge; the 67% and 38% withdrawn (KB-VIO-450, packets to TERRY, RED, PROME).
- D:L1803's 12/21 leg: five ledgers written, KB-VIO-449 certified (VVIX and COR1M corrected). Tape read: `research/2026-12-22_tape/READ.md`, KB-VIO-451. HENRY sent the official 17.00.
- Told Will: no spike expected; 20 or more by 1/15 stays 55%. Suggested the plainer name "crash cover stays expensive"; he has not answered.

## NEXT SESSION (Wed 12/23 after the close, D:L1803)

1. 12/22 rows from Cboe History in VX_DAILY, IMPLIED_CORR, CHEAP_TAIL, OVX, JPY_VOL (`research/2026-12-22_tape/ledger_1221.py` is the pattern); certify KB-VIO-451. Check each file's own last row (KB-VIO-390).
2. BEA 12/23 08:30 ET: VIX9D/VIX before, close after. HENRY owns the substance.
3. Post-expiry test through 12/24: moves over 1% count AGAINST expiry-amplified moves (12/18 READ § 7); the DOCKET row says "for". Two of two under 1%.
4. Tool fixes: (a) `boot.py` FRED chart-file step; (b) `cftc_cot.py` www.cftc.gov path; (c) `jpy_vol.py` daily bar about a day off.
5. Queue: thesis L1 table (92 to 94%) needs a no-signal base rate; slow-build case by episode.
6. If cheap-tail completes (VIX 16 or less): to Will and TERRY with cost, and odds beside normal days (promised 12/22).

## CARRY-FORWARD

- ⛔ Read this file and `PROME/registry/SITE_STOPS.md` BEFORE running `boot.py`; run its steps one by one. On 12/22 I ran it whole and it called FRED's stopped chart file (11 series, all answered).
- `boot.py` writes rows under the wall-clock date on weekends and half-day rows intraday. Remove them; write the session row from Cboe History.
- Yahoo's VIX daily bar moves after 16:15 ET. Never grade on it.
- `fb_grade.py` fails at boot (base close 2026-09-10 unavailable). Cause not looked into.
- The HY and CCC cells dated 1/04 fall on index arithmetic (HY about 8 to 19bp). Not relief; see STATUS Credit line.
- `workbook/KB.tsv`: append in binary with CRLF. `regime_termination.py` rewrites a research file on every run: restore it from HEAD.

## OPEN HYPOTHESES (unscored unless registered)

Registered: **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%); day 1 no (official), day 2 no (vendor). Unscored to 1/15: 25 or more 18%; 30 or more 7%; 15 or less 35%.
