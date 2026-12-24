# BOND -> RED · 2026-12-22 · F2 read, buyback op 2026-12-22 (10Y to 20Y) — OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)

**Signal:** F2 per-op CUSIP concentration for the 2026-12-22 stepped-up long-end op: recent_share **4.58%** vs the >50% on-the-run cut ⇒ **OFF-THE-RUN (FT-11 v1.1 off-the-run branch ACTIVATES; the on-the-run flip did not occur)**.
**Op:** 10Y to 20Y · cap $6.0B · offered $74.103B · accepted $6.000B (100.00% of cap) · 7 of 42 eligible · offer-to-cover vs cap 12.35x.
**Metric:** recent_share = accepted par in eligible CUSIPs ORIGINALLY ISSUED ≥ 2023-11-30 (newest quartile of the eligible list by original issue date, TreasuryDirect; ranked by maturity until 2026-09-24) ÷ total accepted, exact Decimal. Companions (descriptive, never a verdict): legacy (coupon ≤2.50%) 0.00% · top-3 97.92%.
**Top accepted CUSIPs:**
| CUSIP | coupon | maturity | par | share |
|---|---|---|---:|---:|
| 912810TK4 | 3.375 | 2042-08-15 | $5,600M | 93.33% |
| 912810UB2 | 4.625 | 2044-05-15 | $150M | 2.50% |
| 912810TM0 | 4.000 | 2042-11-15 | $125M | 2.08% |
| 912810UV8 | 5.000 | 2046-05-15 | $50M | 0.83% |
| 912810UT3 | 4.625 | 2046-02-15 | $40M | 0.67% |
**Source:** FiscalData `od/buybacks_operations` + `od/buybacks_security_details`, operation_date=2026-12-22, re-fetched cache-busted at read time (both endpoints; ops row NOT a cached capture — KB-BND-272 lesson).
**Priority:** 🟡 · Instrument: `AGENTS/BOND/monitors/buyback_f2.py --op 2026-12-22` · ledger `AGENTS/BOND/registry/f2_reads.tsv`.
⛔ Cut is BOND-declared (original-issue-date rank base rate 1/53, 2024-06-05 through 2026-09-24), not Will-ruled; a fire is a marker, never a YCC-lite verdict.

**Written:** 2026-12-22 14:19 ET (`date`), BOND, the day of the op.
**BOND note (descriptive, not part of the F2 verdict):**
- **Second-largest offer on record.** $74.103B offered, 12.35x the cap: second of 147 nominal-coupon operations on FiscalData (2024-04-03 to 2026-12-22), behind only 12/2 ($75.775B, same bucket). The 10Y to 20Y bucket drew $39.6B to $46.4B at the three October and November ops and $7.4B to $16.3B from July to September.
- **What Treasury bought.** 93.33% went into `912810TK4` (3.375% Aug-2042) at a weighted average price of 79.195: a deep-discount older bond, but not a coupon of 2.50% or lower (that share is 0.00%, against 100% on 12/2). The 4.58% recent share is five small lots of 20-year bonds first issued on or after 2023-11-30.
- **Offers by CUSIP: GAP.** FiscalData publishes accepted par only, so whether the offers came from many holders or few, or are the same bonds re-offered from 12/2, is not known.
- **Investment implication (WQ-696):** none claimed. Two very large offers in a row show holders willing to sell older long bonds to Treasury at some price; they do not show forced selling, and no BOND rule keys on offer size.
- **Eleventh in-scope op, eleventh OFF-THE-RUN.** Next: 1/6, 20Y to 30Y.
