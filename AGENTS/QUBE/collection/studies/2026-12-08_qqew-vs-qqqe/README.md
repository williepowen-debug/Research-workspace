# QQEW vs QQQE: why the two "equal-weight Nasdaq-100" funds disagreed (OBS-QUB-037), checked 2026-12-08 16:36 ET

**Commission:** PROME C9 item 4 (packet 2026-12-08 14:29 ET): difference the two funds' daily returns on unadjusted closes, list dates over about 0.3%, verify at the issuers' pages that both track the Nasdaq-100 Equal Weighted Index.

**Answer: not a data artifact. QQEW changed its index.** First Trust's own QQEW page (fetched 2026-12-08 16:34 ET, saved `sources/issuer/ft_QQEW_summary.html`, sha256 in `sources/issuer/SHA256SUMS`), verbatim: *"On December 22, 2025, the fund's underlying index changed from the Nasdaq-100 Equal Weighted™ Index to the Nasdaq-100 Select Equal Weight™ Index."* The fund is now named "First Trust Nasdaq-100 Select Equal Weight ETF"; the index takes "the top 50 companies with the highest Blended Quality and Growth Score", excludes financials, equal-weights them and rebalances quarterly; holdings 50 (as of 12/7/2026).

| Evidence | Figure | Basis |
|---|---|---|
| Daily QQEW minus QQQE beyond 0.30%, unadjusted closes | 2024 H2 6 days, 2025 H1 2, 2025 H2 1; 2026 H1 63, 2026 H2 56. First such run starts 2026-01-02 | `output.txt`, `output_by_period.txt` (Yahoo, one vendor) |
| Same on adjusted closes | identical list but for the two QQQE ex-dividend days: dividends are not the cause | `output.txt` |
| Each fund vs the index ^NDXE, daily, 2026-01-01..12-08 | QQQE correlation 0.9994, typical daily gap 0.046 points; QQEW 0.952 and 0.503 | console run 16:35 ET (Yahoo); in 2025 both 0.997 |
| Beta to QQQ, 2026 H2 | QQEW 0.88 vs QQQE 0.71 (equal 0.73 to 0.75 in 2025 H2) | `output_by_period.txt` |
| QQEW distributions | last one 2026-03-26 (0.02); none after, against quarterly before | Yahoo dividend list, `output.txt` |

**QQQE not verified at its issuer:** Direxion's page refused the fetch with an HTTP 403 (WebFetch, 16:33 ET), then the one permitted try under a browser-style client name returned a Cloudflare "Just a moment..." challenge (curl, 16:34 ET; `sources/issuer/direxion_QQQE.html`). Under the blocked-sites rule (WQ-847 B) Direxion is now unusable by automation for good; not retried. QQQE's tracking of the equal-weighted index rests on the price data above (correlation 0.9994 with ^NDXE in 2026), one vendor, not on the issuer's word.

**What changes:**
1. OBS-QUB-037's QQEW leg measured a 50-name quality-and-growth basket after 2025-12-22, not equal-weight Nasdaq-100. Every `workbook/RELATIONSHIPS.tsv` row labelled "QQEW/QQQ" with an as-of after 2025-12-22 (REL-QUB-003, -004 and their successors, 11 rows through REL-QUB-053) is the wrong instrument for its label. Rows are never edited; this note and OBS-QUB-101 are the correction.
2. The routine now reads the indexes themselves, ^NDXE against ^NDX (both from 2006-05-02), as a NEW measure "NDXE/NDX" from the 2026-12-08 run on (`collection/scripts/routine.py`; `collection/prices/NDXE.csv` seeded by hand 2026-12-08 16:35 ET from Yahoo, 5,177 settled bars 2006-05-02..2026-12-08). Selftest PASS (9 checks) after the change; it does not exercise the readings function, so the new figures were computed beside the old ones by hand (below).
3. The corrected reading: equal weight vs cap weight, indexes, as of 12/07: 20 sessions +2.04% (92nd percentile since 2006), 63 sessions **+4.44% (95th)**, where QQEW/QQQ showed +2.03% and +0.02% (65th). As of 12/08: +2.24% (93rd) and **+4.95% (96th)**.

Scripts: `check.py` (method in its header, written before the pull), `by_period.py` (same saved sources). REPRODUCED (one vendor) for the prices; the index change is the issuer's statement.
