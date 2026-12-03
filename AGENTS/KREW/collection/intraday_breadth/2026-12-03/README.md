# KRE holdings, intraday breadth snapshots, 2026-12-03

**Purpose:** to show whether KRE's 12/03 drop is broad or concentrated. It is descriptive, nothing is graded, and it makes no bank-condition claim (that is REGINALD's).
**Method:** `snap.py`, one batched Yahoo request for 1-minute bars of every holding plus KRE, KBWB and SPY. Change is measured against each name's 12/02 close (`../../rebalance/2026-12-18/source/px/`). Weights are State Street's as of 12/02. Each run saves its bars and a snapshot CSV stamped with the read time.
**Limits:** one vendor. Thin names may show stale first-minute quotes. The basket's weighted sum is an estimate, not State Street's NAV.

| Read (ET) | KRE | Basket (weighted) | Down / total | Median | Down 3%+ | Down 5%+ |
|---|---|---|---|---|---|---|
| 09:42 | −2.97% | −2.57% | 166 / 166 | −2.55% | 28 | 0 |
