# Notes for nocard_census.tsv (TERRY entry-idea census, 2026-09-01 to 2026-12-11)

Built 2026-12-11. Read-only on the repo. Five helpers covered date ranges (9/1-10/31, 11/1-11/16, 11/17-11/25, 11/26-12/02, 12/03-12/11) under one spec; each cited and re-checked every file:line. The coordinator merged across ranges and spot-checked 10 random citations, all of which matched.

## Totals
- Distinct ideas (rows): 315. Before cross-range dedupe there were 380; 65 were merged into an earlier row. A merged row keeps the earliest verdict_date, and its reason cell gets "|| MERGED later judgment <date> [...]" with the later file:line added to source_file_line.
- By month: Sep 13, Oct 41, Nov 155, Dec 106. There is no TERRY verdict dated 12/11: no note, STATUS entry or commit that day.
- Direction: BEARISH 141, NONE 112, BULLISH 62.

## Count by verdict (first state TERRY gave; later fate is in the reason cell)
| verdict | n |
|---|---:|
| NO CARD (incl. "NO CARD (watch item)" and similar variants) | 279 |
| CARD-WRITTEN | 26 |
| WORTH_A_LOOK | 4 |
| NOT-FIRED CARD (TRY-FIRE-002 re-lock ask 9/02) | 1 |
| other | 5 |

The 5 "other" rows are: WQ-297 option B, offered 9/25 (Will chose A); three old July cards SHELVED on 12/01 (TRY-FIRE-003, TRY-BRENT-DIESEL, TRY-WAL-GRIND); and the QQQ 650/630P sketch of 12/02, which was never carded.

Blocking class on the 26 CARD-WRITTEN rows plus the NOT-FIRED row:

| blocking class | n |
|---|---:|
| FIRED-TRIGGER-RULE | 10 |
| OTHER (mostly Will declined or passed) | 7 |
| DEBIT-CAP | 5 |
| OWNER-VIEW | 2 |
| blank (filled) | 3 |

The 3 filled rows are VLO scale, QQQ put wall and HYG follow, which Will filled differently.

## Blocking class among DIRECTIONAL NO CARDs (BEARISH or BULLISH, verdict NO CARD; n = 169)
| class | n |
|---|---:|
| NO-EDGE | 68 |
| OWNER-VIEW | 23 |
| NO-INSTRUMENT | 18 |
| OTHER | 17 |
| CREDIT-EVIDENCE | 17 |
| FIRED-TRIGGER-RULE | 15 |
| DAY-COLOUR | 5 |
| BAD-SHAPE | 4 |
| DEBIT-CAP | 1 |
| LIQUIDITY | 1 |
| X1 | 0 |

X1 never appears as the first stated reason on a NO CARD row. It is the first reason on one card row: TRY-COND-KREADD, "NOT ARMED", 11/18. OTHER on directional rows is mostly "duplicates exposure the book already holds" or "no tradeable implication".

All 279 NO CARDs including direction NONE: NO-EDGE 110, OTHER 39, NO-INSTRUMENT 35, OWNER-VIEW 35, FIRED-TRIGGER-RULE 23, CREDIT-EVIDENCE 17, BAD-SHAPE 10, DAY-COLOUR 5, LIQUIDITY 3, DEBIT-CAP 2.

Caveat on classes: the class is the FIRST or decisive reason in TERRY's words. Root rule #6 (day colour) is usually a second reason and is under-counted, as TERRY's own 11/16 review also says (`AGENTS/TERRY/research/2026-11-16_no-card-review/REPORT.md` section 2). The USD/JPY 160 row is CREDIT-EVIDENCE only in the "needed proof of cause" sense ("cause unknown"). It has nothing to do with credit.

## Prices
138 of 315 rows carry an underlying price as written in the record, with its date and basis. None were fetched or computed. The other 177 are blank, and those need a vendor close for the audit.

## Excluded (counted, not rows)
- Management, sell-or-roll and exit cards or verdicts on held lines:
  - 9/1 to 10/31: about 40 distinct. These are the MGMT-*, TRY-EXIT-* and TRY-MGMT-* cards, the 9/3 seven-line expiry pass, TRY-WAL-ROLL70, the 10/7 WAL/OZK notes, the GATE-TERRY-007 exit counter, the GLD rails and the 10/24 regional-put cluster view.
  - 11/1 to 11/16: 6. These are the VLO exit on 11/05, Will's QQQ 690P close, the UNG Dec-24 call note, and the WAL 65P, OZK 40P and KRE 65P refuter lines.
  - 11/17 to 11/25: 1 card (MGMT-GLD-SHARES-OCT24) with 2 verdicts, plus state checks on the approved HYG card.
  - 11/26 to 12/02: about 12.
  - 12/03 to 12/11: 3 cards (MGMT-KRE-PUTS-DEC03, MGMT-OZK40P-NOV20 closed record, GLD), about 9 verdicts on the KRE puts card, and 5 bookings of Will's QQQ put captures.
  - Total: about 62 cards and verdicts, with about 45 distinct management cards.
- WILL-OWN rows in CARD_LEDGER.tsv (Will's own trades, not TERRY verdicts): 4. These are CRWV 41P 11/25, USO 139C 11/27, QQQ 658P and QQQ 655P on 12/01.
- Inputs marked "input-only" or "noted" with no verdict (for example the KREW open-interest datum) are excluded.

## Dedupe judgment calls
- Repeat reads of the same question were merged, with the earliest date kept. Examples are Cable One (4 judgments), Car-Mart (3), the yen (4), refiners on Russian diesel (5), VIX fade (3), MIDAS gold reads (4) and SoftBank (3).
- New findings on the same name were kept as separate rows, because each is a separate decision date with its own price. Examples are FLG on 9/11, 10/23, 11/05, 11/29 and 12/05, and the several bank-put questions.
- Separately registered IDs on one theme were also kept separate. Ghawar has three rows: the 11/30 NO CARD, LOOK-USO-GHAWAR-DEC04 and the IDEA-USO-GHAWAR-DEC05 card that Will declined. CRWV puts on 11/18 are a separate row from the IDEA-CRWV-AIFIN-NOV24 card.
- Two items are borderline entries and were kept as rows: the TRY-BRENT-REFINER scale (WQ-213, 1 of 3 filled at $412.00 on 9/18) and the TRY-FIRE-004 add line (9/03). TERRY's 11/16 review treated both as management.
- The VULCAN 10/23 ideas A and B have no filed TERRY reason beyond "PASS". Their class comes from VULCAN's own words.
- Principal (PFG) puts appear on both 12/05 and 12/08 (inside the CYPHER row). The overlap was not merged.

## Files not read
None. Every helper reported all assigned files readable. setups/INDEX.md has some non-UTF-8 bytes and was read with replacement characters. TERRY's own 11/16 review notes the September stretch (9/1 to 9/17) is thin; those rows come from the STATUS archives and TERRY->PROME packets.
