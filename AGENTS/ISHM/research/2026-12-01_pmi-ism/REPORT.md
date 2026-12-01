# ISHM — December 1, 2026: S&P November final and ISM November

**Session:** ishm-2026-12-01-285aad5a (Claude Code, Opus 5.5), woken by PROME prome-9a on DOCKET L1080 (WQ-184 class, C6). Started 10:04 ET (`date`). Frozen frame: `RELEASE_PREP_2026-12-01.md` (frozen November 19). Rails: `workbook/EXIT_PROTOCOL.md`.

## 1. Source log

| Source | Result (December 1, ET) | Use |
|---|---|---|
| pmi.spglobal.com release index, release calendar, press-release path 7c2acaf6… | HTTP 403 ×3, 10:05–10:06 | Blocked site: stopped, not retried, no workaround |
| spglobal.com/market-intelligence commentary path | HTTP 403, 10:06 | Same issuer, blocked; stopped |
| ISM original release on PR Newswire (`…-302952974.html`) | HTTP 200, 10:06, ISM-authored, "TEMPE, Ariz., Dec. 1, 2026 /PRNewswire/" | PRIMARY-VERIFIED, saved `sources/ism_nov2026_prnewswire.html` (+ `.txt`) |
| ISM month page ismworld.org `…/pmi/november/` | HTTP 200, 10:06, agrees on 55.4 | Cross-check, saved |
| InstaForex news 14:51Z (relays the S&P release text, TradingEconomics wording) | HTTP 200 | SECONDARY context only; never grades R1; saved `sources/sec_instaforex.html` |
| fx.co relay | HTTP 403 | Not used |

## 2. R1 at the November S&P final (WQ-643 A) — graded by the written rule

| Branch | Grade | What is missing at the issuer | Grade without it |
|---|---|---|---|
| Toward real end-demand | **CANNOT-FIRE** | The dated final's manufacturing text on new-orders pace vs October, output pace vs October, and issuer-stated broadening beyond precautionary stockbuilding | The relay says orders and output "continued to rise, but at more moderate rates" → NOT-MET if the issuer says the same (the branch needs faster) |
| Toward borrowed | **CANNOT-FIRE** | New-orders direction, input-stocks direction, any precautionary-purchase link | The relay says orders still rose → NOT-MET on the necessary contracting-orders condition; input stocks not in the relay |

No flip. R1 stays "mixed, selective upturn". One recovery attempt December 3 (docket). After it, R1 has no live print until Will rules a successor (WQ-643 A does not roll). Frame odds were 10% / 7% / 83% neither; the relay evidence points to "neither".

## 3. ISM November (FIRST-PUBLISHED, issuer)

| Index | Nov | Oct | Change | Basis |
|---|---|---|---|---|
| PMI | **55.4** | 55.5 | −0.1 | SA composite |
| New orders | 56.9 | 55.5 | +1.4 | SA; net +9.3 (Oct +7.3) |
| Production | 54.8 | 59.0 | −4.2 | SA; net +7.1 (Oct +16.1) |
| Employment | 54.2 | 52.4 | +1.8 | SA |
| Supplier deliveries | 60.2 | 59.1 | +1.1 | NSA, slower |
| Inventories | 51.0 | 51.4 | −0.4 | SA |
| Customers' inventories | 42.6 | 41.6 | +1.0 | NSA, too low, 26th month |
| Prices | 70.2 | 75.2 | −5.0 | NSA; share higher 44.3% (53.1%) |
| Backlog | 53.6 | 54.6 | −1.0 | NSA |
| New export orders | 52.5 | 51.2 | +1.3 | NSA |
| Imports | 55.4 | 52.9 | +2.5 | NSA |

ISHM arithmetic: new orders minus inventories **+5.9** (Oct +4.1); production minus new orders −2.1 (Oct +3.5); headline without supplier deliveries (four-index mean) 54.2. Production-materials commitment lead time 91 days (87); capital-expenditure lead time 175 (175). Share of manufacturing GDP contracting 11% (6%), in strong contraction 7% (6%). Commodities in short supply: electronic components (21 months), electrical components (17), memory (11), printed circuit boards, semiconductors, steel. Computer & Electronic Products is one of only two industries reporting customers' inventories **too high**.

**ISM <47 (WQ-507 A): NOT-FIRED** at 55.4. Composition rules (frame): (a) orders below 50 with inventories ≥50: no; (b) headline held up by deliveries ≥60 and rising inventories while orders fall: deliveries 60.2 but orders rose and inventories fell, so not a flattered headline in the rule's terms; (c) prices ≥80: no.

## 4. Frozen frame graded (calibration record, not a prediction resolution)

| Line | Frozen | Actual | Grade |
|---|---|---|---|
| S&P final vs flash | within 0.5 of 54.5 (about four in five) | 53.8 (−0.7), SECONDARY | OUTSIDE; second downward revision in a row (October −1.1) |
| ISM headline | 54.0; 51.5–56.5 | 55.4 | INSIDE, above central |
| ISM new orders | 53.5; 50.5–56.5; below October | 56.9 | **OUTSIDE high; direction wrong** |
| ISM production | 57; 54–60 | 54.8 | INSIDE, low end |
| ISM inventories | 50.5; 48.5–52.5 | 51.0 | INSIDE |
| ISM prices | 75; 71–79 | 70.2 | OUTSIDE low (the November 29 pre-read leaned about 60% below 75.2: right side) |
| NO-INV | about +3; −1 to +6 | +5.9 | INSIDE, top |
| ISM <47 | 1% or less | 55.4 | NOT-FIRED, as expected |
| R1 | 10 / 7 / 83 neither | CANNOT-FIRE both; relay points to neither | Pending recovery |

The frame's miss is one mechanism: it carried the regional order cooling (NY, Philadelphia, Dallas) into ISM's national panel. It did not transmit. The frame was right that output and prices would cool.

## 5. Against yesterday's Dallas read and the desk question

Dallas November (primary, November 30): production 4.4 (15.8), new orders −1.0 (9.3). ISM agrees on output (production −4.2) and disagrees on orders (+1.4). S&P (relay) agrees with Dallas on both. Two national panels split on orders; all three agree output slowed, delivery delays lengthened (S&P: worst in over four years; ISM 60.2) and hiring rose.

**What changed in the view:** (1) The order cooling is not national on ISM's panel: orders, exports and customers' too-low stocks all firmed. (2) Output is now lagging orders on both national panels while delivery times lengthen and short-supply lists grow (memory, chips, electronic components, steel). That reads more like a supply-constrained month than a demand-led slowdown. (3) Input-price pressure eased sharply (share reporting higher fell 8.8 points), matching China and Dallas.
**What did not change:** R1 stays mixed; no score, band, gate or threshold moves. The borrowed reading is not confirmed: manufacturers' own inventories fell slightly and customers' inventories stay too low, so there is no stock overhang yet. Nor is the real reading confirmed: the order leaders are Primary Metals (steel short supply, tariffs) and Computer & Electronic Products (AI hardware, where customers' stocks are already too high), and production-materials buying horizons lengthened to 91 days, which fits buyers securing supply as well as end demand. ISM and S&P measure the same month: one observation, not two.

## 6. Forward view (unscored, not a PREDICTIONS.tsv row)

| | View |
|---|---|
| Expect | Expansion that keeps cooling at the margin through the December prints (regional December 15–28, S&P December flash mid-month, ISM January 5): ISM December headline central 54.5, about four in five 52–57; production recovering toward orders (central 56) as customers' stocks stay too low; new orders giving back part of November (central 55). Below 50 about 5%; below 47 1% or less |
| Why | National order books and backlogs still growing, hiring rising five months, customers under-stocked; against that, S&P and three of five districts show momentum fading, confidence at a one-year low, post-election policy uncertainty and rates |
| Meaningful alternative (about 25%) | November's ISM order jump was supply-securing (steel and electronics shortages, longer buying horizons, imports +2.5) and fades: three or more of five districts report falling orders in December and ISM new orders print under 53 on January 5 |
| Upside (about 15%) | Output catches up with orders and the headline exceeds 57 |
| Horizon | Through January 5, 2027 |
| Would change my mind | Toward borrowed: ISM new orders minus inventories at or below zero, or customers' inventories near "about right" (48 or more) while orders fall. Toward real: the S&P December final reports faster orders with less precautionary buying, and regional orders positive in four of five districts |

## 7. Routing

TERRY: tradeability read asked (no ISHM trigger fired; "no card" is complete). HENRY, CARL, LABOR: P3 ISM read per charter routing (prices are CARL's, employment LABOR's; ISHM grades neither). VULCAN: info line (Computer & Electronic Products customers' inventories too high; memory short supply 11 months). No R1 flip, so no P1 broadcast.
