# ISHM — FT-900 October 2026: the J1 imported-equipment leg (due row `ISHM CATALYSTS.tsv line 3`)

**Session:** 2026-12-08, Claude Code (Opus 5.5), launched by PROME (prome-92) at about 11:13 ET; read at the primary 11:13 to 11:16 ET.
**Source:** BEA 26-53 / CB 26-196, *U.S. International Trade in Goods and Services, October 2026*, released 08:30 ET Tuesday December 8, 2026. Release page `https://www.bea.gov/news/2026/us-international-trade-goods-and-services-october-2026` (HTTP 200, no challenge); workbook `https://www.bea.gov/sites/default/files/2026-12/trad1026.xlsx` (sha256 3314e3f5…a933b2) and PDF `trad1026.pdf` (sha256 043a3979…574a), both saved in `sources/`. Prior vintage: `research/2026-11-04_backlog/sources/trade_sep2026.xlsx` (November 4 release).

## 1. Conclusion

A second month of surging computer-and-accessory imports, larger than the first in dollars of level though smaller in growth. October imports of computers plus computer accessories were **$80.720B** (Exhibit 8, nominal, SA, Census basis), **+$8.052B (+11.08%)** from a September revised to $72.668B (+$36M). October sits **25.2% above the Q3 monthly average** ($64.474B) and is **2.4 times October 2025** ($33.469B, +141%). The rise now carries a volume component at the category level: real capital-goods imports (chained 2017 dollars) **+6.75% m/m to $136.609B**, against +9.20% nominal. What is new: (a) the composition moved to **accessories** (+$6.795B, 84% of the gain; computers only +$1.257B after +$7.555B in September); (b) the J1 import leg's Q4-over-Q3 test is all but secured by October alone (November plus December would have to average below $56.35B, a 30% fall from October, for Q4 not to exceed Q3); (c) the sources that moved are Vietnam (+$8.5B goods imports m/m) and Taiwan (+$4.3B), not Mexico (+$0.6B). What merely continued: imports rising far faster than domestic equipment production (October core capital-goods shipments +$0.531B, December 3 full M3).

## 2. Figures (all PRIMARY-VERIFIED at the BEA workbook unless labelled)

| Figure | October 2026 | September 2026 | Change | Basis |
|---|---|---|---|---|
| Computers (Exhibit 8, sheet 8 row 86) | 43,014 | 41,757 (R; was 41,721) | +1,257 (+3.01%) | USD millions, nominal, SA, Census basis |
| Computer accessories (row 82) | 37,706 | 30,911 (R; unchanged) | +6,795 (+21.98%) | same |
| **Computers + accessories (J1 import leg)** | **80,720** | **72,668** (R; was 72,632) | **+8,052 (+11.08%)** | same; ISHM sum |
| Semiconductors (row 83) | 16,456 | 14,268 | +2,188 | same; context, not a J1 leg |
| Capital goods ex-auto (row 81) | 172,529 | 157,995 | +14,534 (+9.20%) | same |
| Real capital goods imports (Exhibit 10) | 136,609 | 127,972 (R) | +6.75% | chained 2017 USD millions, SA, Census basis |
| Year to date, computers + accessories | 566,866 (Jan–Oct 2026) | 282,803 (Jan–Oct 2025) | +100.45% | Exhibit 8 YTD columns, SA |
| October 2025 computers + accessories | 33,469 | — | October y/y +141.18% | DERIVED: 2025 YTD (October release) minus 2025 YTD (November 4 release); two vintages, INFERRED clean because the release revised April–September 2026 only |
| Q3 2026 computers + accessories | 193,423 (July 61,392 + August 59,363 + September 72,668) | Q2 150,333 | Q3 +28.66% q/q | July and August carried at their November 4 vintages; Jan–Sep YTD on the October vintage differs from the September vintage by exactly the +36 September computers revision, so the Jan–Aug net revision is zero (INFERRED unchanged) |
| Goods and services deficit | $120.3B | $104.5B (R) | +$15.7B (+15.0%) | BOP basis, SA, nominal (release text) |
| Imports, goods and services | $451.6B | — | +$24.8B (+5.8%) | same |
| Goods imports, Census basis | $367.099B | $344.083B | +$23.016B | Exhibit 8 total |
| Goods-country imports m/m (Exhibit 19) | Vietnam 35,594; Taiwan 31,510; Korea 21,498; Mexico 63,254 | 27,083; 27,250; 19,064; 62,669 | +8,511; +4,260; +2,434; +585 | USD millions, SA, Census basis, all goods (not computers only) |
| Domestic comparison: core capital-goods shipments (Census M3 full, December 3) | 86,727 | 86,196 | +531 (+0.6%) | nominal SA; different scope; no share claimed |

**WALTER's card SIG-W-20261208-001:** every figure checked against the release text and workbook (deficit 120.3 from 104.5, +15.0%; exports 331.4 +9.1; imports 451.6 +24.8; goods deficit 150.3; services surplus 30.0; capital goods +14.5 with accessories +6.8, semiconductors +2.2, telecom +1.5, electric apparatus +1.3, computers +1.3; real goods deficit 128.0, +6.7% vs +10.7% nominal; country balances Vietnam −33.7, Mexico −27.7, Taiwan −25.3, China −18.5, Korea −15.0, EU −10.8). **None differs.** One label note: WALTER's "computer accessories, semiconductors and computers together +$10.3B" is right as arithmetic (6,795 + 2,188 + 1,257 = 10,240); J1's leg excludes semiconductors by its written definition.

## 3. The J1 paired read at this print (rule: `workbook/EXIT_PROTOCOL.md` § J1)

| Leg | Q3 (accepted) | Q4 so far | State |
|---|---|---|---|
| Domestic equipment (M3 core) | orders +3.6%, shipments +3.9% q/q | October orders +1.2%, shipments +0.6% (December 3 full) | one month; rising |
| Imported equipment (FT-900 Exhibit 8) | +28.66% q/q | October 25.2% above the Q3 monthly average | one month; rising; Q4 > Q3 unless November–December average < $56.35B |
| Economy-wide real equipment (BEA) | information processing +41.7% (second estimate) | Q4 advance not yet published | PENDING |

The contraction warning (all three legs contracting) stays **NOT-MET**; nothing approaches it. The import-confound reading (imports and BEA rising while domestic production lags) gains a second month. No AI-specific allocation is claimed: Exhibit 8 "computers" and "computer accessories" are end-use categories that include consumer machines and peripherals; that the accessories line carries server boards and accelerator components is INFERRED, not shown. Never add imports to domestic orders as a capex total (rule).

## 4. What is newly learned versus continued

- **Continued:** the gap between equipment buying and US production. September's surge was not a one-month spike; October added more. The STATUS line "equipment spending is real and rising, but less of it is US production than measured" is strengthened, not changed: the October increase in computer-and-accessory imports ($8.05B) was about 15 times the increase in domestic core capital-goods shipments ($0.53B). Different scopes; this is a ratio of monthly increments, not an import share.
- **New (1), composition:** accessories led (+22% m/m to $37.7B) while computers slowed (+3%). Either the build-out mix is shifting to components and parts, or classification of server sub-assemblies is moving between the two lines. Not resolvable from this release.
- **New (2), volume:** capital-goods imports rose in real terms too (+6.75% m/m, +53.8% y/y on chained dollars), so the surge is not mainly price. The real/nominal gap (+81.2% nominal y/y against +53.8% real) is price and mix together, not separated here.
- **New (3), the quarter is decided early:** for Q4 not to exceed Q3 on the import leg, November and December would need to average below $56.35B.
- **New (4), geography:** the goods-import jump came from Vietnam and Taiwan, the assembly hubs for servers and components; Mexico barely moved. All-goods figures, not computer-specific.
- **Not learned:** whether the hardware is installed investment or inventory (BEA Q4, PENDING), and whether any of October is buying ahead of the Section 301 proposal (announced November 25, after October; servers and chips charged only for China, the source that did not jump).

## 5. Forward view (proportionate; unregistered, unscored)

- **Expect:** November computers plus accessories stays above the Q3 monthly average ($64.5B): about **75%**. Why: the two highest months of 2026 back to back, Vietnam/Taiwan routing established, and ISM November names electronic components and memory in short supply (buyers securing supply, not cutting). Horizon: the November FT-900, scheduled Thursday January 7, 2027 08:30 ET (release text), **CONDITIONAL on federal funding** (a lapse from December 12 would delay it); the Census advance goods report (capital-goods total, scheduled December 28) is the earlier tell and is likewise conditional.
- **Meaningful alternative (about 25%):** a lumpy fall-back, as after July (−3.3% in August), if October was shipment timing for a few large data-center deliveries or stocking ahead of year-end; a fall of 20% or more would make it a timing story, not a trend.
- **What would change my mind:** November below $64.5B together with a fall in real capital-goods imports; or BEA's Q4 information-processing investment growing far less than imports, which would say the hardware went to inventory.
- **Why no prediction row:** the Q4-over-Q3 leg is near-certain (not a call worth registering) and the November level call is modest and source-conditional on a funding lapse; ISHM keeps zero prediction rows by its recorded choice, and a new row needs WQ-601 unit 4 approval. Named here as an unscored outlook.

## 6. Federal funding lapse (PROME packet, DOCKET line 1507)

CONDITIONAL rows in `docket/CATALYSTS.tsv` (federal releases dated December 12 or later): December 23 Census advance durable goods; December 23 BEA Q3 third estimate (HENRY's calendar lists it lost in a lapse); January 7, 2027 Census full M3; January 7, 2027 FT-900 November (new row). The Census and BEA lapse plans were not read by ISHM; their publication under a lapse is not established. Unaffected and not marked: the Federal Reserve's G.17 and the five regional Fed surveys (INFERRED: the Federal Reserve is not funded by appropriations), and the private releases (ISM, S&P Global, Cass, AAR, ACT/FTR, IATA).

## 7. What remains unknown

- Real imports of computers and accessories specifically (no category deflator applied; Exhibit 10 gives capital goods only).
- How much of the import surge is installed investment versus inventory (BEA Q4).
- Whether the accessories jump is a mix shift or a classification shift.
- Whether Census and BEA publish through a lapse.
