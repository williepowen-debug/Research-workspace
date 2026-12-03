# KRE holdings, intraday breadth snapshots, 2026-12-03

**Purpose:** to show whether KRE's 12/03 drop is broad or concentrated. It is descriptive, nothing is graded, and it makes no bank-condition claim (that is REGINALD's).
**Method:** `snap.py`, one batched Yahoo request for 1-minute bars of every holding plus KRE, KBWB and SPY. Change is measured against each name's 12/02 close (`../../rebalance/2026-12-18/source/px/`). Weights are State Street's as of 12/02. Each run saves its bars and a snapshot CSV stamped with the read time.
**Limits:** one vendor. Thin names may show stale first-minute quotes. The basket's weighted sum is an estimate, not State Street's NAV.

| Read (ET) | KRE | Basket (weighted) | Down / total | Median | Down 3%+ | Down 5%+ |
|---|---|---|---|---|---|---|
| 09:42 | −2.97% | −2.57% | 166 / 166 | −2.55% | 28 | 0 |
| 11:40 | −2.40% | −2.33% | 166 / 167 (CCB +0.24%) | −2.33% | 16 | 1 (CUBI −6.62%) |

**11:40 read:** KRE's gap to its basket closed from about −0.4 pt (09:42) to −0.07 pt. CUBI still leads (−6.62%); then FBNC −3.76%, MCB −3.38%, NIC −3.36%, TBBK −3.35%. Top-10 contributions −0.36 of −2.33 pts.

**Onset timeline** (`bars5m_prepost_2026-12-02_03_read1141.csv`; Yahoo 5-minute bars with pre- and post-market, read 11:41 ET; change against each ticker's 12/02 15:55 bar; pre- and post-market bars are thin and some names had no bar for hours, so the bar time is shown in the CSV):

| ET | IBIT | KRE | KBWB | FISV | JKHY | NCNO | CUBI | SPY |
|---|---|---|---|---|---|---|---|---|
| 12/02 19:55 | −1.23% | 0.00% (last bar 17:30) | no bar | +0.05% | no bar | no bar | no bar | −0.52% |
| 12/03 04:30 | −7.58% | −0.04% | no bar | −0.45% | no bar | no bar | no bar | −0.29% |
| 12/03 05:30 | −11.11% | −0.76% (05:25) | no bar | −1.12% | no bar | no bar | no bar | −0.59% |
| 12/03 07:00 | −12.09% | −1.62% | −1.43% (06:40) | −2.53% | −1.09% (06:55) | no bar | no bar | −1.04% |
| 12/03 08:00 | −12.98% | −2.43% | −2.51% | −3.15% | −1.09% (06:55) | −1.56% (07:10) | no bar | −1.06% |
| 12/03 09:25 | −11.55% | −2.67% | −2.63% | −3.39% | −1.09% (06:55) | −4.53% (09:25) | −1.91% (09:00) | −0.66% |
| 12/03 11:35 | −8.84% | −2.37% | −1.50% | −3.83% | −6.08% | −4.53% | −6.61% | −0.01% |

Read (descriptive): KRE did not move after the 12/02 close; the first KRE bar off the close is 05:25 ET 12/03, about an hour after bitcoin (IBIT) was already −7.6%. Since the open, bitcoin and the big banks have partly recovered while KRE has not, and Jack Henry and Customers Bancorp fell further. No cause is established here.

## Day context, read 12:11 to 12:12 ET (`day_context.py`, `options_intraday.py`; outputs `day_context_read1211.txt`, `options_intraday_read1212.txt`, `options_chain_read1212.csv`)

**Size of the move** (Yahoo unadjusted closes 2006-06-23 to 2026-12-01, 5,142 days): at 12:11 KRE was −2.12% ($67.00); the session low $66.01 (−3.56%, 09:45). A close at −2.12% would be worse than 90.5% of all days (8 such days in 2026 out of 230); at −3.56%, worse than 96.3% (2 such days in 2026). In standard moves: −1.6 times the last-21-day daily standard deviation (1.31%). The last five closes down 3% or more: 2025-10-16 −6.20%, 2025-11-17 −3.76%, 2026-01-23 −3.32%, 2026-02-23 −4.39%, 2026-02-27 −5.14%.

**Volume:** about 33.8M shares by 12:11 (vendor quote 33,804,550; 1-minute bars give 33.65M once the bad bar below is removed). Over the prior 59 sessions the median by the same clock time was 6.3M (the highest was 12.8M, on 11/17), so today is about 5x. A median day has done 49% of its volume by this time, so the pace projects roughly 69M for the session. That figure is rough; the one-year high for a full day is 44.6M (2026-02-27). KBE, the sister fund, has traded 3.31M against 1.21M on the whole of 12/02. IAT is flat in volume (0.83M against 0.80M).

⚠️ **Vendor artifact:** the Yahoo 1-minute bar at 11:39 ET reports 32,325,626 shares at a normal price (66.75 to 66.83). That equals the session's running total to 11:38 (32,237,463), so it is a running total booked as one bar, not a trade. The 5-minute series inherits it (the cumulative total jumps from 32.1M to 65.6M at 11:35). The quote volume does not include it. Any reader that sums Yahoo intraday bars for 12/03 overstates volume by about 2x.

**Options, volume so far** (Yahoo chain, 1,075 lines, 271 traded today; plain counts, partial session): calls 21,545, puts 185,515, put/call **8.61**. The two-year OCC history (502 full days to 12/02) puts the median full day at 41,398 puts and the median put/call at 1.70. By midday, put volume had already passed every full day but 11; the record is 284,171 (2026-03-11). A put/call of 8.6 or higher came on 21 of 502 days. The largest lines: Jan-15-2027 65P 32,665 (open interest 67,170); Mar-19-2027 60P 23,199 (open interest 21,448); Jan 60P 22,135; **Mar 50P 13,033 against open interest 83** (new); Jan 68P 12,123; Mar 55P 10,727; Dec-18 62P 9,277. Volume does not say whether a trade bought or sold, opened or closed. Tomorrow's OCC open-interest change shows which lines were opened. Implied volatility: not read (VIOLET's).

## By core software vendor, 13:17 ET (`vendor_join.py`; output `vendor_join_1317.txt`; snapshot `snapshot_1317.csv`)
Joins the 13:17 snapshot to DEWEY's map of KRE banks' core vendors (`AGENTS/DEWEY/output/2026-10-22_bank-legacy-technology_kre-tech-map.tsv`, built 10/22 from EDGAR filings; read, not edited). Median change today: FIS banks −2.34% (23), Fiserv −2.19% (22), Jack Henry −2.13% (11), vendor not public −2.01% (108); confirmed 2024–26 vendors only: FIS −2.46% (7), Fiserv −2.47% (9), Jack Henry −2.00% (4). Q2 digital-banking banks (9): −1.53% to −2.76%. **The market is not sorting banks by their software supplier today**: the gaps are 0.1 to 0.5 point on groups of 4 to 23, inside the day's noise. The ten worst names have no public vendor except EFSC (FIS) and FULT (Fiserv); CUBI −6.37% is the crypto-client outlier. Descriptive, one snapshot, intraday; DEWEY's map is thin (vendor not public for 108 of 167, many STALE).
