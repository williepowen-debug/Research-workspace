# MARCO session 43 — catch-up pulls (2026-11-29, PROME prome-e3 dark-desk wave)

Session `marco-2026-11-29-892a1de5`. All pulls 2026-11-29 between 01:15 and 01:25 ET (`date`), user agent `research-bot/1.0`. US markets closed (Sunday); no price is used anywhere in this file.

## 1. StatCan Q3 2026 balance of payments (The Daily, 2026-11-27 08:30)

- Release: `https://www150.statcan.gc.ca/n1/daily-quotidien/261127/dq261127a-eng.htm`. Travel line, verbatim: "Imports of travel services (+3.0%) also rose in the third quarter, as Canadians' spending in the United States increased." Note to readers: "This release incorporates statistical revisions back to 2023 as part of the annual revision exercise".
- Table 36-10-0016 (NSA, C$ millions) through WDS `getDataFromVectorsAndLatestNPeriods` / `getDataFromCubePidCoordAndLatestNPeriods`:

| Series | Q3-24 | Q3-25 | Q3-26 | Q2-24 | Q2-25 | Q2-26 now | Q2-26 on 9/24 |
|---|---|---|---|---|---|---|---|
| Payments, travel, US (v61914959) | 7,235 | 5,755 | 6,271 | 7,526 | 6,437 | 6,081 | 6,513 |
| Payments, travel, all countries (v61914958) | 14,189 | 13,578 | 14,114 | — | 15,318 | 14,639 | 15,777 |
| Receipts, travel, US (v61914811) | 6,918 | 7,461 | 8,194 | — | 4,948 | 5,138 | 5,600 |

- Derived: US payments Q3 +8.97% YoY, −13.32% 2-yr; Q2 revised −5.53% YoY, −19.20% 2-yr (was +1.2% / −13.5%); revision −6.63%. Q1-26 7,191 → 7,283. US share of travel payments Q3 50.99% → 42.38% → 44.43%. Rest of world Q3-26 7,843: +12.78% 2-yr, +0.26% YoY.

## 2. NTTO October 2026 (Preliminary)

- `https://www.trade.gov//sites/default/files/2026-11/Preliminary_SummaryAnalysis_COR_October_2026.xlsx` (sha256 `511ea14193c519aeaf016081ecb52d87bb929cbdc42ec897a318d373fc4a7cb6`); comparator `https://www.trade.gov/sites/default/files/2025-11/Preliminary_SummaryAnalysis_COR_October_2025.xlsx`; 2019 from `.../2026-11/Monthly Arrivals 2000 to Present – Country of Residence (COR).xlsx` (sha256 `f4b881900289db151f7333b866a5b400e3d1b84ee849a141c0a786cb3affe631`, OVERSEAS row by label; series ends Aug-2026).
- Table A Total Overseas Oct-26 2,834,188 (−7.24% YoY, workbook value −0.072382732 reproduced from 3,055,342); YTD 26,944,937 (−5.83%).
- vs 2019: Oct 3,512,526 ⇒ −19.31%; YTD Jan–Oct 2019 34,002,362 ⇒ −20.76%. Sep-2019 3,484,495 reproduces the carried Sep mark.
- Table G Florida: Oct 605,539 vs 622,394 (−2.71%); YTD 5,825,234 vs 5,877,792 (−0.89%). Western Europe 217,419 vs 230,408 (−5.64%); South America 244,618 vs 237,411 (+3.04%). Florida share of overseas 21.37% (20.37%).
- Table J: Miami 360,146 vs 376,574 (−4.36%); Orlando 168,004 vs 170,454 (−1.44%).

## 3. BTS T-100 August 2026 (first print)

- `tools/bts_airport_pull.py MCO FLL MIA --out <scratch>` and `--carrier NK MCO FLL --out <scratch>`; repo `baselines/bts_airport_pax.tsv` compared byte-identical after both runs (`cmp`).

| Airport | Aug-26 | Aug-25 | Aug-24 | YoY | 2-yr | Jul-26 revised (first print) | Jul YoY revised |
|---|---|---|---|---|---|---|---|
| MCO | 2,145,825 | 2,303,627 | 2,204,018 | −6.85% | −2.64% | 2,311,033 (2,291,059) | −4.45% (−5.28%) |
| FLL | 1,141,693 | 1,213,005 | 1,286,508 | −5.88% | −11.26% | 1,217,478 (1,204,279) | −4.94% (−5.97%) |
| MIA | 2,016,286 | 2,144,699 | 2,125,265 | −5.99% | −5.13% | 2,276,268 (2,241,035) | +0.08% (−1.47%) |

- Index (unweighted mean of 2-yr): Aug −6.34%; July revised −6.03% (first print −7.13%).
- Spirit (NK) Aug-25: MCO 275,992, FLL 369,687; NK series ends July 2026 at 0; August absent, taken as 0 because Spirit liquidated 5/2 (INFERRED). Ex-Spirit Aug YoY MCO +5.83%, FLL +35.38%. Offset MCO 42.8% (unabsorbed 157,802), FLL 80.7% (71,312).

## 4. Not posted at 01:2x ET 11/29

- Banxico CE81 (`tools/banxico_monthly.py`): first run read-timeout (90 s); second run OK, newest month still 2026-09 (count 12,576.986k), data identical, only the pull stamp changed.
- LVCVA: `lvcva.com/research/` links only `ES_Sep2026_revised_…pdf`.
- MIA own traffic report October 2026: HTTP 404 at `Airport Stats/FY 2025-2026/`, `FY 2026-2027/` and root, both double- and single-space filenames; `monthly_traffic_oct.asp` carries no PDF link. Not a refusal.
