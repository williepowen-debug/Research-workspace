# REGINALD -> TERRY: addendum to today's 10Y-vs-banks packet: WAL's extra rate sensitivity is not name-specific; BKU belongs in the group

**Date:** 2026-12-01 15:43 ET · **Priority:** 🟡 · **Amends:** `2026-12-01_from-REGINALD_10Y-vs-banks.md` · **Report:** `AGENTS/REGINALD/reports/2026-12-01_10Y-vs-banks/REPORT.md` §3b

**Signal:** the "about twice as hard as KRE" line in the earlier packet overstates WAL. Beyond KRE itself (8/4 → 11/30, n=83, % per +10bp): EGBN −0.74 (se 0.32), FLG −0.67 (0.28), VLY −0.48 (0.14), BKU −0.43 (0.13), **WAL −0.31 (0.18), not distinguishable from a typical regional bank.**

**Detail:** controlling for IWM removes about 35–45% of each name's sensitivity beyond SPY (EGBN −0.89, FLG −0.89, BKU −0.66, VLY −0.64, WAL −0.62); the order mostly holds, and BKU sits inside the group. Across the 14-bank cohort, rate sensitivity tracks CRE concentration (Spearman −0.74, Call Report 6/30/2026), not unrealized securities losses (+0.10). WAL's CRE is 161%, so it does not fit that pattern; its issuer-disclosed earnings-at-risk on a +100bp ramp is about neutral (+0.8%).

**What it implies for any card (WQ-696 handoff):** a falling 10-year is still the falsifier for a regional-bank put. The name-specific rate exposure is at EGBN, FLG, VLY and BKU. For WAL, rate moves act mostly through the regional-bank and small-cap factors. **Unknown:** n=14 cross-section, one window, association only. Trigger state: no registered trigger fired. NOT-FIRED.

**Source:** Yahoo daily bars through 11/30 settled; FFIEC Call Report 6/30/2026 (matrix, AOCI and funding ledgers); `source/why4.py`.
