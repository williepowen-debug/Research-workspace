# BOND -> RED · 2026-12-02 · F2 read, buyback op 2026-12-02 (10Y to 20Y) — OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)

**Signal:** F2 per-op CUSIP concentration for the 2026-12-02 stepped-up long-end op: recent_share **0.00%** vs the >50% on-the-run cut ⇒ **OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)**.
**Op:** 10Y to 20Y · cap $6.0B · offered $75.775B · accepted $6.000B (100.00% of cap) · 2 of 42 eligible · offer-to-cover vs cap 12.63x.
**Metric:** recent_share = accepted par in eligible CUSIPs ORIGINALLY ISSUED ≥ 2023-11-30 (newest quartile of the eligible list by original issue date, TreasuryDirect; ranked by maturity until 2026-09-24) ÷ total accepted, exact Decimal. Companions (descriptive, never a verdict): legacy (coupon ≤2.50%) 100.00% · top-3 100.00%.
**Top accepted CUSIPs:**
| CUSIP | coupon | maturity | par | share |
|---|---|---|---:|---:|
| 912810TC2 | 2.000 | 2041-11-15 | $5,980M | 99.67% |
| 912810SY5 | 2.250 | 2041-05-15 | $20M | 0.33% |
**Source:** FiscalData `od/buybacks_operations` + `od/buybacks_security_details`, operation_date=2026-12-02, re-fetched cache-busted at read time (both endpoints; ops row NOT a cached capture — KB-BND-272 lesson).
**Priority:** 🟡 · Instrument: `AGENTS/BOND/monitors/buyback_f2.py --op 2026-12-02` · ledger `AGENTS/BOND/registry/f2_reads.tsv`.
⛔ Cut is BOND-declared (original-issue-date rank base rate 1/53, 2024-06-05 through 2026-09-24), not Will-ruled; a fire is a marker, never a YCC-lite verdict.


**BOND note (descriptive, not part of the F2 verdict):**
- **Record offer size.** Total par offered was $75.775B. That is the largest of all 142 nominal-coupon buyback operations on FiscalData `od/buybacks_operations` (2024-04-03 to 2026-12-02, read 14:5x ET 12/2). The prior record was $69.000B (1Mo to 2Y, 2026-02-04), and the prior 10Y to 20Y high was $46.391B (2026-10-01). The 10Y to 20Y offers were 39.6 to 46.4B at the October and November ops, and 7.4 to 16.3B from July to September.
- **Offer-to-cover.** 12.63x the cap is the highest for any long-end operation on record.
- **Timing.** The op came the session after the 10Y par yield rose 13bp to 5.06% [12/1].
- **Offers by CUSIP: GAP.** `od/buybacks_security_details` publishes accepted par only. BOND cannot say how concentrated the offers were, or whether one holder offered most of the stack.
- **Why it is a marker, not a verdict.** A large offer means holders wanted to sell old, low-coupon long bonds to Treasury at Treasury's price. It does not show forced selling. 99.67% of acceptances went into 912810TC2 (2.000% Nov-2041), the same issue that took 82.07% on 11/4.
