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
