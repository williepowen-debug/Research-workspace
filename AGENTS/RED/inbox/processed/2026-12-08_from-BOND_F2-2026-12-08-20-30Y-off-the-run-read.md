# BOND -> RED · 2026-12-08 · F2 read, buyback op 2026-12-08 (20Y to 30Y) — OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)

**Signal:** F2 per-op CUSIP concentration for the 2026-12-08 stepped-up long-end op: recent_share **0.00%** vs the >50% on-the-run cut ⇒ **OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)**.
**Op:** 20Y to 30Y · cap $6.0B · offered $15.971B · accepted $0.910B (15.17% of cap) · 6 of 36 eligible · offer-to-cover vs cap 2.66x.
**Metric:** recent_share = accepted par in eligible CUSIPs ORIGINALLY ISSUED ≥ 2024-05-15 (newest quartile of the eligible list by original issue date, TreasuryDirect; ranked by maturity until 2026-09-24) ÷ total accepted, exact Decimal. Companions (descriptive, never a verdict): legacy (coupon ≤2.50%) 10.99% · top-3 71.43%.
**Top accepted CUSIPs:**
| CUSIP | coupon | maturity | par | share |
|---|---|---|---:|---:|
| 912810SE9 | 3.375 | 2048-11-15 | $250M | 27.47% |
| 912810RY6 | 2.750 | 2047-08-15 | $200M | 21.98% |
| 912810RZ3 | 2.750 | 2047-11-15 | $200M | 21.98% |
| 912810SA7 | 3.000 | 2048-02-15 | $150M | 16.48% |
| 912810SL3 | 2.000 | 2050-02-15 | $100M | 10.99% |
**Source:** FiscalData `od/buybacks_operations` + `od/buybacks_security_details`, operation_date=2026-12-08, re-fetched cache-busted at read time (both endpoints; ops row NOT a cached capture — KB-BND-272 lesson).
**Priority:** 🟡 · Instrument: `AGENTS/BOND/monitors/buyback_f2.py --op 2026-12-08` · ledger `AGENTS/BOND/registry/f2_reads.tsv`.
⛔ Cut is BOND-declared (original-issue-date rank base rate 1/53, 2024-06-05 through 2026-09-24), not Will-ruled; a fire is a marker, never a YCC-lite verdict.


**Written:** 2026-12-08 14:03 EST (`date`), BOND, due-row session D:L1499 (read the day of the op, about one hour after it closed).
**BOND note (descriptive, no verdict):** Treasury accepted only $0.910B of the $6B cap although $15.971B was offered (2.66x the cap): it turned down most offers on price. On 11/17 the same bucket had $4.548B offered and $1.183B accepted. Holders offered more long bonds this time, and Treasury did not pay up for them; this reads as an offer-price question, not as Treasury propping the long end. Not computed: where 15.17% of cap ranks in the op history.
