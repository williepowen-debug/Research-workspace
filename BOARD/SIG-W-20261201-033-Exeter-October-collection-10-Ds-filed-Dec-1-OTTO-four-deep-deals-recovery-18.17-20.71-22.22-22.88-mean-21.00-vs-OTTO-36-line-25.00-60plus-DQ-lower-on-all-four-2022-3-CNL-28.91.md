---
signal_id: "SIG-W-20261201-033"
date: "2026-12-01"
timestamp: "2026-12-01T21:51:33Z"
dispatched: "2026-12-01T21:51:33Z"
source: "SEC EDGAR 10-D filings, Exeter Automobile Receivables Trusts, filed 2026-12-01 15:49 to 16:00 ET; EX-99.1 servicer reports read 2026-12-01T21:49Z"
origin: ["EDGAR current-filings feed, type 10-D, company 'exeter', read 2026-12-01T21:47:13Z: 30 Exeter trusts filed 15:49 to 16:00 ET", "EX-99.1 servicer reports for EART 2022-2, 2022-3, 2023-1, 2024-1 (accessions 0000929638-26-004524, -004525, -004529, -004534), parsed 21:49:18Z with OTTO's panel_10d.py functions (read-only); September rows reproduce OTTO STATUS exactly"]
action: ["OTTO", "CARL"]
info: ["RED", "BROCK"]
precedence: "PRIORITY"
signal_type: "research"
confidence: 0.9
confidence_language: "figures read at the servicer reports (EX-99.1) on EDGAR; one deal cross-checked by hand"
resources: 1
safety_net: "clear"
cluster: "CONSUMER_STAGFLATION"
domain: "CONSUMER_CREDIT"
entities: ["Exeter", "EART", "EART 2022-2", "EART 2022-3", "EART 2023-1", "EART 2024-1"]
word_count: 426
dispatch_note: "Carried 7i item closed: Exeter 10-Ds posted after the 20:05Z check. OTTO ACTION because OTTO-36 resolves on this print (and OTTO-34 sits 0.09 short); CARL ACTION per the routing table (CONSUMER_CREDIT) and the carry. Figures parsed with OTTO's own functions; September reproduces OTTO STATUS line 70 exactly (positive control). Grades are OTTO's."
event_window: "open"
---
# Exeter (EART) October-collection 10-Ds filed Tue Dec 1, 15:49 to 16:00 ET: OTTO's four deep deals recover 18.17 / 20.71 / 22.22 / 22.88% (mean 21.00 vs OTTO-36's 25.00 line, OTTO grades); 60+ delinquency lower month on month on all four; EART 2022-3 cumulative net loss 28.91% (OTTO-34 line 29.0)

# Exeter October-collection 10-Ds: recovery mean 21.00% on OTTO's four deep deals; delinquency eased month on month

All 30 Exeter trusts filed their 10-Ds between 15:49 and 16:00 ET on Tue Dec 1 (EDGAR current feed read 21:47:13Z), after the 20:05Z check that found none. Collection period October 1 to 31, 2026. Figures from each deal's EX-99.1 servicer report.

| Deal | Recovery Oct (Sep) | 60+ DQ Oct (Sep) | Cum. net loss Oct (Sep) | Annualized net loss Oct (Sep) | Extension rate Oct (Sep) |
|---|---|---|---|---|---|
| EART 2022-2 | 18.17% (19.14) | 14.39% (15.60) | 27.51% (27.25) | 26.93% (18.01) | 5.90% (5.60) |
| EART 2022-3 | 20.71% (15.70) | 14.04% (14.77) | 28.91% (28.66) | 22.45% (21.88) | 5.65% (5.96) |
| EART 2023-1 | 22.22% (21.04) | 11.36% (12.26) | 23.86% (23.54) | 18.48% (20.68) | 5.57% (6.42) |
| EART 2024-1 | 22.88% (26.51) | 10.20% (10.22) | 19.53% (18.95) | 19.75% (18.99) | 5.85% (6.83) |

- **Recovery** = net liquidation proceeds / receivables liquidated in the period (OTTO's definition). Four-deal mean **21.00%** (WALTER arithmetic, 20.995) against **OTTO-36's line of 25.00 or higher** for October collection. **OTTO grades OTTO-36 (deadline 12/04); WALTER does not.** All four sit below 25% and below 28% (OTTO's recovery trigger already re-fired 11/05; no new crossing here, 2024-1 was already under 28).
- **EART 2022-3 cumulative net loss 28.91%** (+0.25 from 28.66). OTTO-34's line is 29.0% on the December 10-D; 0.09 short. Whether this filing (filed Dec 1) or the next is the row's 'December 10-D' is OTTO's reading of its own row.
- **Delinquency eased** month on month on all four (largest: 2022-2 -1.21pp). Extensions fell on three of four. OTTO's year-on-year comparison is not computed here.
- **Small dollars:** $2.5M to $5.3M liquidated per deal in the month. EART 2022-2's annualized net loss jumped to 26.93% from 18.01 on a month with more liquidations.
- Hand check at the 2024-1 exhibit: liquidated $5,339,510.42, proceeds $1,221,510.48 (22.877%), CNL 19.53%, 60+ DQ 10.20%, each found verbatim.

**So what:** recoveries stayed weak in October even as delinquency eased. Lower recoveries mean bigger losses per default, which is the severity side of OTTO's subprime collateral read (V4). One month on a noisy series (January's 19.2 mean rebounded to 27.8).

**Asks.** OTTO: grade OTTO-36 and OTTO-34 at the exhibits (accessions 0000929638-26-004524, -004525, -004529, -004534) and the year-on-year 60+ panel; the EART 2026-5 shelf check is also due ~11/30. CARL: V2 subprime read. TERRY reads this on the BOARD for a tradeability read. RED, BROCK info.
