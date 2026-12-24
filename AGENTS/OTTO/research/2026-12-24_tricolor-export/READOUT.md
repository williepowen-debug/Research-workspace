# OTTO: Tricolor docket export, Dkt 1523 and Dkt 1408 (Will's files of 2026-12-24)

**Session:** s068, Thu 2026-12-24, PROME wake. **Sources:** `research/2026-12-01_sweep/manual/` (hashes in its README). Page numbers are PDF pages of the 126-page Dkt 1523 file. **Result:** no score, colour, forecast or gate moved.

## 1. The auction is finished: 9,705 vehicles, $65,211,399.88 net

| Item | Figure | Where |
|---|---|---|
| Vehicles sold, 1/20 to 11/25/2026 by sale date | **9,705** | ¶16 p.6; ¶5 p.15 (sworn); A-1 pp.20–121 |
| Gross sale price | $71,603,872.20 | A-1 last line, p.121 |
| Net Sale Proceeds | **$65,211,399.88**, stated as "remitted to the Trustee" | ¶16 p.6, ¶33 p.9; A-1 p.121 |
| Vehicles that did not cover their sale costs | 392, $188,442.11 | ¶18 p.7 |
| Holman's fees and expenses, final | $3,580,161.19: title $557,965.96, administrative $2,705,805.00, bond $125,000.00, other $2,948.12, deficiencies $188,442.11 | ¶34 p.10 |
| Unsold in Holman's possession | **34**: 2 title problems, 12 borrower disputes, 20 recovered only in November | ¶37 pp.10–11 |
| Engagement | Holman **asks** the court to end it (¶39 p.11; proposed order ¶3 p.124). No order on the docket through Dkt 1539. Objections due 12/28 | p.3 |

## 2. November, read directly, not by subtraction

Exhibit A-1 gives a sale date for every vehicle. `a1_monthly.py` read all 9,705 rows; the count and three column totals match the report's own last line to the cent. `a1_monthly.tsv` holds the months.

| Basis | Vehicles | Net proceeds | Deficiency vehicles | Deficiency |
|---|---|---|---|---|
| **November by sale date (used)** | **608** | **$1,983,680.18** | 87 | $66,006.09 |
| Subtraction: final total less OTTO's ten rows | 623 | $2,121,614.08 | 88 | $66,721.90 |
| Difference: vehicles dated April (2), July (1), September (12), plus restatements | 15 | $137,933.90 | 1 | $715.81 |

**Cross-check:** administrative, title and deficiency fees on the 608 November vehicles total **$266,712.09**, exactly the Twelfth application's request (Dkt 1517; ¶21 p.7). So 608 is the set the Twelfth application billed. The amended Twelfth (Dkt 1529, $271,641.85) adds $4,929.76 for **12 vehicles sold in September** that earlier applications left out (Dkt 1538 p.2 ¶1). That matches Exhibit A-1 twice: OTTO's September row is short by exactly 12 vehicles, and A-1's September fees ($384,683.14) exceed what the court awarded for September ($379,753.38, Dkt 1473) by exactly $4,929.76. *(Corrected the same morning: this line first guessed the supplement covered all 15 late-added vehicles. The other three, two dated April and one July, are not in it.)*

**Dkt 1538 alone would not have given November:** its 9 pages, proposed order included (pp.5–9), carry the fee and the 12-vehicle count but no November vehicle count or proceeds. Dkt 1529 (no image on the site) and Dkt 1517 are not needed; either would only repeat a figure already read from the sworn exhibit.

**Against the ten monthly rows** (ten, not eleven): January, March, May, June and August tie exactly; February and October are off by $4.00 and $0.05; April, July and September carry the 15 extra vehicles.

**One control does not tie:** title fees read $558,005.96 against $557,965.96 printed, $40 over. It affects no figure above; November's own fees tie exactly.

## 3. The old open questions

- **Did every car sell?** All but 34 of those Holman holds. Nothing here covers vehicles Holman never received.
- **The no-title tail sold.** 527 of the 531 VINs in the trustee's no-title notice (Dkt 1484) are in the sold report, $1,010,448.46 net, 419 of them in November. That is why November's median sale price was $2,350 against October's $8,800: a mix effect, not a used-car price signal.
- **The $2.53M gap to the trustee at 9/30** now measures $2,671,194.54 ($56,455,080.17 by sale date against $53,783,885.63 received, Dkt 1482). The trustee's figure equals sales dated through about 9/21 to 9/22, so a payment lag of about eight days is **enough** to explain it. Not proven: the trustee's year-end report should show about $65.2M received.
- **Trustee's estimate** was $65.0M; the outcome is $65.21M. OTTO's own rough upper case of 11/06, $72.6M, did not happen.
- **Not reconciled:** the trustee's "approximately 2,000 cars remain" (Dkt 1482) against 1,442 sold after 9/30 plus 34 left. The date of her count is not stated.

**Recovery:** $65.21M over about $2B of debt is 3.3% before fees; about 3.1% after Holman's fees `[EST]` ($65,211,399.88 less $3,391,719.08, the fees excluding deficiencies already netted). Cash collected, not paid to creditors. "~3%" stands; 🔴🔴 stands (the downgrade needs a court-filed distribution or estimate at 15¢ or more for the ABS noteholders).

## 4. What docket entries 1516 to 1539 settle (list text; of these only Dkt 1523 and 1538 read as PDFs)

| Open item | Outcome | Entry |
|---|---|---|
| 12/10 mediation hearing | **Granted**; order entered 12/14: mediators appointed, parties directed to mediate, schedule set. Dates are in the PDF, not the list | 1528, 1534 |
| 12/16 insurance hearing (Chu's $5M last-layer D&O policy) | Held, **no ruling**; final in-person hearing **1/27/2027 13:30 CT**, two days after his trial date as last set | 1537; transcript asked 12/23, 1539 |
| Objections due 12/04 | The trustee objected (1516); BlackRock and the Senior Preferred Members joined the objection of Crow, Kollar, Mata and Delgado (1519, joining 1504). Chu replied 12/09 (1526) | as shown |
| Holman's bond release | Motion 12/04, objections due 12/28, **hearing 1/05/2027 14:00 CT**; Holman wants it before the bond renews after 1/07 | 1521, 1522, 1525; Dkt 1523 ¶36 |
| Sales deadline 11/30 | No further extension sought through 12/23 | none |
| Ares, due 12/30 | No sixth extension on the list yet | none |
| Unexpected | Barclays added another lawyer (1520, 1527); trustee's counsel filed a third supplemental declaration (1535) | as shown |

**OTTO-33 search, 2026-12-24, inside the window:** no new corporate counterparty in any of the 24 titles. Titles only.

## 5. Proceeds Bar Date (Dkt 1408, 8/24/2026, p.2)

**1/31/2027, a Sunday; not passed.** The deadline to assert ownership or lien claims on the net sale proceeds was 8/31/2026; the trustee and the secured parties agreed the extension. It is a notice, not an order. No later extension is on the list through Dkt 1539.
