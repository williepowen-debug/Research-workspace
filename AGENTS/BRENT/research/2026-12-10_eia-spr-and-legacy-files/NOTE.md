# EIA: SPR series-low check and the legacy weekly files (D:L1565, D:L1430), 2026-12-10

**Written:** 2026-12-10 09:09 EST (`date`), BRENT session woken by PROME (prome-82, desktop). Source of the flags: BRENT's unattended Wednesday routine packet (`PROME/inbox/processed/2026-12-09_from-BRENT_wednesday-eia-flags.md`) and Thursday 12/03 routine (`demand_destruction/data/thursday_2026-12-03_1415et.md`).

## 1. Is SPR 267.072M barrels an all-time low? (D:L1565 flag 1)

**Answer: it is the lowest reading in EIA's WEEKLY series (which starts 1982-08-20), VERIFIED; it is NOT an all-time low for the reserve. On EIA's MONTHLY series, which starts with the first fill in October 1977, the reserve last held less at end-June 1982 (264.141M). So: the lowest since mid-1982, about 44 years.**

| Series | Read | Result |
|---|---|---|
| Weekly SPR stocks `WCSSTUS1` | EIA v2 API, 2,306 weekly observations 1982-08-20 → 2026-12-04, read 14:06Z 12/10 | Minimum of the whole series = **267.072M on 2026-12-04**; the only week at or below it. First week 1982-08-20 270.455M; prior week 11/27 270.458M |
| Monthly SPR stocks `MCSSTUS1` | EIA v2 API, 588 monthly observations 1977-10 → 2026-09 | Below 267.072M in every month from 1977-10 (2.646M, first fill) to **1982-06 (264.141M)**; 1982-07 267.154M (just above); every month since 1983 higher (minimum since 1983: 283.388M, 2026-09) |

So the routine's "new all-time series low" is right for the weekly series and wrong as a statement about the reserve. Wording to use: **"lowest weekly SPR reading on record (series from August 1982); lowest level since mid-1982."** SPR is record-only by BRENT's own letter (TRACKER line 5): no gate, no grade. Next week (12/16 print, CONDITIONAL on the federal lapse) a draw of 2.931M or more takes it under the June 1982 month-end figure (264.141M).

## 2. The 403s on the legacy files: retirement or a stop? (D:L1565 flag 2)

**Answer: a path retirement in progress, NOT a stop under the blocked-sites rule.** Evidence (14:06–14:07Z 12/10, one request each):
- EIA's WPSR landing page (`www.eia.gov/petroleum/supply/weekly/`, HTTP 200) now lists the modernized files (`ir.eia.gov/wpsr/psw01.2.csv`, `psw02.2.csv`, `psw03.2.csv` and `.xlsx`) and one bundle `wpsr_legacy.zip`; the single legacy file links (`table2.csv`, `psw03.xls` and the rest) are **commented out in the page source**, each relabelled "formerly Table N in legacy WPSR". It links a "Legacy Files Crosswalk" (`crosswalk.xlsx`, HTTP 200).
- The routine's 403 carried an EIA-authored "Access Restricted … outside of a release window" page, while the same client got 200 on the modernized files in the same run. That is an access rule on retiring paths, not a CAPTCHA, challenge, address block or refusal of our client name. EIA's automated-retrieval policy (privacy/security page) prohibits only excessive robots and robots without contact information; our weekly reads are a handful of requests. No legacy single file was requested this session (no need, and no re-test of a refusal).

## 3. Crosswalk and what BRENT's tools actually fetch (D:L1430)

**The row's premise is partly wrong, in the desk's favour.** `scripts/eia_weekly.py` does NOT fetch `table1.csv`, `table2.csv`, `table4.csv`, `psw01.xls` or `summary.txt`: it reads the **EIA v2 API by series ID** (via FORGE `fetch.py eia_fetch()`), with a LOCAL fallback that parses the routine's own markdown. The four saved routine prompts (`audits/2026-11-01_WQ543-preamble-install/after_*.txt`) name no legacy file either; the Wednesday and Thursday prompts say only "try https://www.eia.gov/petroleum/supply/weekly/ and the highlights PDF", so the routine agent chose the legacy paths itself at run time.

**Crosswalk (EIA `crosswalk.xlsx`, 1,486 rows, keyed by Sourcekey):** every row maps a legacy file (psw01–psw09.xls) to one of three modernized files (`psw01.2`, `psw02.2`, `psw03.2`), and **the Sourcekey (series ID) is unchanged across the move**. Every series `eia_weekly.py` reads is in it ([`crosswalk_map.txt`](crosswalk_map.txt)):

| Script metric | Series ID | Legacy file(s) | Modernized file |
|---|---|---|---|
| commercial crude | WCESTUS1 | psw01, psw04, psw09 | psw01.2 / psw02.2 |
| SPR | WCSSTUS1 | psw01, psw04, psw09 | psw01.2 / psw02.2 |
| Cushing | W_EPC0_SAX_YCUOK_MBBL | psw04, psw09 | psw02.2 |
| gasoline stocks | WGTSTUS1 | psw01, psw04, psw05, psw05a, psw09 | psw01.2 / psw02.2 |
| distillate stocks | WDISTUS1 | psw01, psw04, psw06, psw09 | psw01.2 / psw02.2 |
| refinery utilization | WPULEUS3 | psw02, psw09 | psw02.2 |
| gasoline product supplied | WGFUPUS2 | psw01, psw09 | psw01.2 / psw02.2 |

**Live test 14:07Z 12/10:** `eia_weekly.py --live` returned rc 0, COMPLETE dated observations for week ending 12/04 (crude 424.555M, SPR 267.072M, Cushing 24.491M, gasoline 223.235M, distillate 112.703M, utilization 97.7%, gasoline 4-week YoY +2.004%), matching the routine's figures. **The 2027-01-13 file retirement does not touch it: no script change needed.**

**What remains (the row keeps its date unless PROME closes it on this):**
1. **Routine prompts (Wednesday, Thursday):** add one instruction so the run does not improvise legacy paths, e.g. *"Read the week with `.venv/bin/python3 AGENTS/BRENT/scripts/eia_weekly.py --live` (EIA v2 API) first; if a file is needed, use only `ir.eia.gov/wpsr/psw01.2.csv`, `psw02.2.csv` or `psw03.2.csv`; never the legacy `table*.csv` or `psw0N.xls` paths."* Installing it is a `RemoteTrigger update` of two live routines, which every earlier install did on Will's word (WQ-510 A, WQ-585 A). **Not installed this session**; returned to PROME to decide whether it is the next step of approved work (C11) or needs Will. Hard date 2027-01-13; until then the routines still get the modernized files (they did on 12/09).
2. **`eia_weekly.py --local` parser gap (pre-existing, not a retirement issue):** run about 14:07Z 12/10 on the routine's `eia_2026-12-09.md` it reports FINDINGS missing gasoline, util and gasoline_wow (the figures are in the file; the routine's table layout changed). LIVE mode is the primary and is complete; the LOCAL fallback needs a pattern fix at a full session.
