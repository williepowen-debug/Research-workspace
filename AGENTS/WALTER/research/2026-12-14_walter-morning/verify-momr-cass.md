# Verify MOMR Dec 2026 and Cass Nov 2026 — clock Mon Dec 14 13:01:20 UTC 2026 (date -u)

Result: neither release was found. Both are S-only "not found", which is NOT evidence of non-publication.

| # | Fact | Period and basis | Source, pub date, P/S + URL |
|---|------|------------------|------------------------------|
| 1 | No December 2026 OPEC MOMR found in search; latest OPEC report found is the November 2026 MOMR | Search as of 12/14 ~13:00Z | S, search summary, https://www.iea.org/reports/oil-market-report-december-2026 (result list) |
| 2 | Nov 2026 MOMR (prior edition): 2026 world oil demand growth +180 kb/d to 105.72 mb/d; 2027 +2.55 mb/d to 108.28 mb/d; both unchanged vs Oct MOMR | Nov MOMR, published ~11/11-12; not the Dec edition | S, search summary of Argus/egyptoil-gas results (pub date not read), https://egyptoil-gas.com/news/opec-forecasts-global-oil-demand-growth-of-2-6-mmbbl-d-in-2027/ |
| 3 | OPEC+ Nov crude production (secondary sources), Saudi Nov secondary-source and direct-communication figures: NOT FOUND | Dec MOMR | not obtained; Argus page read refused (403), see below |
| 4 | IEA Dec 2026 OMR (not OPEC; context only): 2027 demand +2.2 mb/d to 104.4 mb/d; 2026 demand -2.7 mb/d; released ~3 days before search | IEA basis, differs from OPEC | S, https://www.iea.org/reports/oil-market-report-december-2026 |
| 5 | Cass Freight Index Nov 2026 report: not found; cassinfo page fetch returned 404 | Report normally mid-December | S-only not found; cassinfo URL 404 |
| 6 | Cass Oct 2026 (prior report, released 11/16): shipments +5.9% YoY, expenditures +26.5% YoY | Oct 2026, YoY; seasonal adjustment not stated | S, https://www.marketscale.com/industries/transportation/shippers-spent-265-more-on-freight-in-october-to-move-59-more-shipments |
| 7 | Cass projection for Nov 2026 (forecast, not a print): shipments about +3% YoY, expenditures about +24% YoY, if normal seasonal patterns hold | Nov 2026 forecast, YoY | S, search summary of Cass Oct report |

DATE TRAP: a Nov 2025 Cass report (shipments -7.6% YoY, expenditures -1.2% YoY) also appears in results; it is 2025, not usable.

## Sites refused
- https://www.argusmedia.com/en/news-and-insights/latest-market-news/2902942-opec-keeps-oil-demand-outlook-unchanged: HTTP 403, not retried (that article's month also unverified).
- https://www.cassinfo.com/transportation-market-analysis/cass-freight-index: HTTP 404 (wrong path, not a block). Not retried; no further cassinfo path guessed.
- opec.org and the other listed stopped hosts: not contacted.
