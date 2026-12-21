# VIOLET — session handoff

**As of:** December 21, 2026 (Monday), 16:31 ET (from `date`), after the close. PROME spawn violet-1756-4f8 (desktop, Claude Code, Opus 5.5), DOCKET line 1756's last item.
- **Canonical numbers:** [STATUS](STATUS.md). KB-VIO-449. Analysis: `research/2026-12-21_post-expiry/READ.md`.

## CHANGES SINCE (12/19 17:56 ET → 12/21 after the close)

- 12/21 vendor closes (PROVISIONAL): VIX about 17 (16.92 to 17.01; the bar kept moving after 16:15 ET), VIX9D/VIX 0.873, VIX3M/VIX 1.171, VVIX about 87.3, COR1M about 12.2; S&P +0.66%. VX F7 19.2039, G7 20.0461 (CFE settle, official).
- Index option open interest 19.34M → 16.69M (−13.7%) across the expiry; later expiries +2.15M.

## WHAT I DID

- Post-expiry read (READ.md); `oi_after.py`, `move_base.py`.
- CATALYSTS: 12/21 row fired (moved to the research folder); BEA Wed 12/23 08:30 ET row added (read at bea.gov 12/21). CALENDAR twin updated.
- KB-VIO-449 (B2, vendor). STATUS header, bottom line, VIO-PRED-14 day 1, W3 note, queue.
- **No ledger rows written for 12/21:** they wait for Cboe History, as on 12/18.
- Sites: Yahoo; CFE settlement CSV, federalreserve.gov and bea.gov one request each, all 200. Not contacted: Cboe quote service, FRED, www.cftc.gov, investing.com, CME.

## NEXT SESSION (Wed 12/23 after the close, DOCKET wake registered by PROME 12/21)

1. 12/21 (and 12/22 if posted) rows from Cboe History in VX_DAILY, IMPLIED_CORR, CHEAP_TAIL, OVX, JPY_VOL; SKEW 12/21 first read. Correct KB-VIO-449 if any cell differs. Check each file's own last row (KB-VIO-390).
2. BEA 12/23: VIX9D/VIX before, close after. HENRY owns the substance.
3. Post-expiry week test through 12/24: S&P moves under 1% each day? A week over 1% counts against expiry-amplified moves.
4. **Wed 12/23, after the data work:** tool fixes: (a) `boot.py` FRED chart-file step; (b) `cftc_cot.py` www.cftc.gov path; (c) `jpy_vol.py` vendor daily bar about a day off.

## CARRY-FORWARD

- ⛔ Read this file and `PROME/registry/SITE_STOPS.md` BEFORE running `boot.py`. Its CFTC step fetches www.cftc.gov when the ledger is stale, and its credit step calls FRED's refused chart file. Run the other steps one by one. The Cboe quote-service calls in `thresholds.py` and `implied_corr.py` are switched off in code (read 12/21).
- On a weekend `boot.py` writes rows under the wall-clock date (IMPLIED_CORR, VIX_OPTIONS). Remove them; write the session row from Cboe History.
- Yahoo's VIX daily bar moves after 16:15 ET (16.92 → 17.01 on 12/21). Never grade on it.
- `fb_grade.py` failed at boot 12/19 (base close 2026-09-10 unavailable). Cause not looked into.
- The HY and CCC cells dated 1/04 fall on index arithmetic (HY about 8 to 19bp). Not relief; see STATUS Credit line.
- `workbook/KB.tsv`: append in binary with CRLF. `regime_termination.py` rewrites a research file on every run: restore it from HEAD.

## OPEN HYPOTHESES (unscored unless registered)

Registered: **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%); day 1 no. Unscored to 1/15: 25 or more 18%; 30 or more 7%; 15 or less 35%.
