# Who cannot afford to refinance? The regional-bank leg (12/22/2026)

Commission: PROME 12/22 for BOND's thread (DOCKET line 1833). Lead packet: `AGENTS/BOND/inbox/2026-12-22_from-PROME_refinancing-thread-you-lead.md`. No score, trigger, threshold or registered odds moved. The readable account is the memo `PROME/inbox/2026-12-22_from-REGINALD_refinancing-leg-regional-banks.md`; this file is the evidence index.

## Method
- **Call Reports:** FFIEC CDR bulk files, six quarter-ends 6/30/2025 to 9/30/2026, retrieved about 18:04 ET 12/22 ("Call Updated 12/15/2026"). Scripts `refi_bulk.py`, `extra.py`; outputs `refi_bulk_out.txt`, `extra_out.txt`; ranking `rank_troubled_cre.tsv`.
- **Regional** = 140 bank charters with total assets of $10B to $250B at 9/30/2026, $6.37T of assets, followed back by charter. Mergers are not adjusted.
- **Troubled commercial property (the one ranking basis)** = nonaccrual + 90 days late and still accruing + modified in the last 12 months for a borrower in difficulty and paying as modified, divided by construction, multifamily and non-owner-occupied loans. The three parts do not overlap (RC-N against RC-C Memo 1).
- **The numerator includes held-for-sale loans; so does the Call Report's loan line.** Found on Banc of California: $510M on this basis against $97.2M of commercial-property nonaccruals held for investment in its 10-Q. The $413M gap fits its loan sale, completed 10/21 (inference; the 10-Q gives no held-for-sale nonaccrual figure that I found). HSBC, Santander, Citizens, Merchants and Stifel also carry large held-for-sale books; not adjusted, not checked one by one.
- **Wall:** RC-C Memo 2.b, every loan except first-lien 1-4 family: fixed-rate by maturity, floating by next reset. No commercial-property split exists.
- **Brokered deposits at 9/30/2026 are not comparable** with earlier quarters (reciprocal line blank).

## Filings read for this task
| Bank | Filing | Accession |
|---|---|---|
| Flagstar | 10-Q; Q3 release and deck | 0000910073-26-000084; 0000910073-26-000080 |
| Valley | 10-Q; Q3, Q2, Q1 2026 and Q2 2025 decks | 0000714310-26-000049; -26-000045, -26-000036, -26-000020, -25-000137 |
| EagleBank | 10-Q | 0001050441-26-000113 |
| BankUnited | 10-Q | 0001504008-26-000091 |
| Zions | 10-Q | 0000109380-26-000127 |
| Banc of California | 10-Q | 0001628280-26-071683 |

Keyword search only, no 2027 or 2028 table found: Western Alliance, SouthState, Amerant, Customers, Seacoast, Citizens, Huntington, M&T, Merchants, Beacon, Dime 10-Qs, and OZK's (its table has a one-year bucket, then one to five years). Their decks were not read.

`payoff_history.py` pulls the two payoff series. Flagstar substandard dollars are payoffs times the stated share, both rounded by the issuer.
