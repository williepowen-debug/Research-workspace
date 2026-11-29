# ISHM catch-up, 2026-11-29

**Written:** 2026-11-29 01:21 ET (`date`). Session `ishm-2026-11-29-892a1de5`, Claude Code, Opus 5.5 (model id claude-opus-5-5), repository root `/home/willi/Research-workspace`, branch master, launched by PROME prome-e3 on Will's word of 01:07 ET. Desk commits: `4898983e75` (desk files), `8c20b9cc49` (TERRY packet), `9f11423eb2` (NEXUS brief). Not pulled, not pushed, as the brief says.

**Boot reads, with the bounded reader, each carried to `eof: true`:** root `CLAUDE.md` 4 pages (the text matched the auto-injected copy, read in full there); `AGENTS.md` 1 page; `USER.md` 3 pages; `AGENTS/ISHM/CLAUDE.md` 4 pages. The common brief was 1 page. Also read: STATUS, the frozen December 1 frame, inbox PROTOCOL, BOARD_CONSUMPTION_SPEC §8.1, and the Before committing and At session end sections of GIT_WORKTREE_PROCEDURES. Not read whole: `PERIMETER.tsv`, which boot.py leg 6 verified (FROZEN banner, exactly 8 tickers).

## 1. What changed in my read since November 25, and what it means

**The new fact is how much of the equipment boom is bought abroad.** In October, U.S. imports of capital goods were **$171.4B, up 8.5% on the month and 80.0% on the year** (from $95.2B in October 2025). Total goods imports rose 6.1% to $365.3B and the goods deficit widened to $149.5B from $135.1B. These are Census Advance Economic Indicators CB26-195 figures, released Friday November 27 at 08:30 ET, seasonally adjusted, not price-adjusted, advance vintage. I read them at the issuer PDF, Table 1, on November 29. VULCAN's read of the September trade report adds that January-to-September imports of computers, accessories and chips rose 94% (+$287B).

- **What it means:** the gap I flagged on November 25 now has a measured import side. The Fed's revision says U.S. business-equipment output has grown only 4.5% since December 2022, yet equipment investment is +21.8% annualized in Q3 (BEA). The spending is real, and a large part of it lands at foreign factories (Taiwan, Mexico, Southeast Asia, per VULCAN). That supports my standing read of a **real but narrow** U.S. factory upturn. VULCAN owns what it means for AI capex.
- **Stock building is visible:** October wholesale inventories +0.9% (durable-goods wholesalers +1.6%), retail +0.8%, September revised up. That counts toward my "borrowed demand" question, but the import mix fits AI hardware. USTR's Section 301 proposal came November 25, after October, and no tier-1 source ties October to tariff front-running (WALTER cards 010 and 013). Logged to the order-pull-forward theme; it moves nothing.
- ⚠️ **Scope caveat:** end-use "capital goods" (it includes computers, parts and civilian aircraft) is not the M3 nondefense ex-aircraft core, so I claim no import share against the $86.7B of October core shipments. The J1 import leg stays the FT-900 computer line on December 8.
- **Correction carried in:** I had recorded that servers, chips and chip-making tools were not covered by the Section 301 proposals. That holds for seven partners, but **the China notice charges them up to 10%**, and it has no Section 232 exemption text (ZHAO read at USTR, card 015). For AI hardware the pre-tariff buying window is therefore limited to China-origin goods, which VULCAN puts at 4.2% of advanced-technology imports and falling. KB-ISH-084 corrects KB-ISH-081.

**Forward view (unregistered, desk judgment):** for the December 1 prints I expect cooling but continued expansion: ISM near 54 against October's 55.5, and the S&P final within half a point of the 54.5 flash. Why: November regional new orders split 2 up and 2 down, with every district composite positive. The meaningful alternative is a sharper drop in orders, as in Philadelphia. That would make the ISM headline 50 to 51 and put the "borrowed demand" composition on the table (orders below 50 with inventories at 50 or above). Horizon: these two prints, then full factory orders on December 3. A Dallas new-orders reading below zero on November 30, which would make 2 of 5 districts negative, would raise my odds of the cooler branch. Nothing here is registered and nothing moves a score.

## 2. Inbox, counted with `inbox_census.py`

| | Top level | WALTER lane |
|---|---|---|
| Before (01:14 ET) | 2 (PROTOCOL.md and VULCAN's November 25 answer) | 8 |
| After (01:19 ET) | 1 (PROTOCOL.md, standing file) | 0 |

| Item | Disposition | Where it went |
|---|---|---|
| VULCAN 11/25, imports fill the equipment gap | LOG | KB-ISH-085; filed to `inbox/processed/` |
| SIG-W-20261125-015, China Section 301 correction | acted | KB-ISH-084; receipt COR-20261125-15 APPLIED |
| SIG-W-20261125-020, owner outcomes November 25 | info-only | ISHM's own lines were already in PRINTS and KB |
| SIG-W-20261125-034, small items | noted | FreightWaves 7,600 layoffs (title only) to the freight theme KB-ISH-061 |
| SIG-W-20261127-007, ACTION: Census advance indicators | acted | Read at the issuer, KB-ISH-083, theme 056 |
| SIG-W-20261127-010, correction of 007 | acted | KB-ISH-083; receipt COR-20261127-02 APPLIED |
| SIG-W-20261127-013, ACTION: capital-goods imports +80% | acted | KB-ISH-083, theme 057 |
| SIG-W-20261127-016, carrier count | skipped (FALCON and HAWK's) | receipt COR-20261127-04 NO-OP |
| SIG-W-20261127-018, France | skipped (HANS's) | receipt COR-20261127-05 NO-OP |

All eight are logged in `board_log.tsv` (membership tested with `grep -F` first) and moved with `git mv` to `inbox/WALTER/processed/`. The corrections check went from 4 unreceipted to 0 (rc 0); `AGENTS/ISHM/registry/corrections_receipts.tsv` was created by the tool and committed. Card 013's St. Louis Fed Eighth District loan demand (net −30) is REGINALD's; it touches my "C&I loan demand" route only if orders and capex plans are cut, which they are not, so I sent no packet.

## 3. Grades

**None.** No row of mine came due tonight, and nothing was pre-graded. Predictions: zero rows, by desk choice (charter § PREDICTIONS; the December 1 frame registers none).

## 4. Armed, through December 8

| When (ET) | Print | Verified at | What it would mean |
|---|---|---|---|
| Mon 11/30, 10:30 | **Dallas Fed Texas Manufacturing Outlook, November** (P2) | dallasfed.org 2026 release-dates list, re-read November 29: Monday November 30, publishing from 9:30 CT; next December 28 | Fifth district of the November count, now 1 of 4 negative on new orders. Negative new orders = 2 of 5, the cooler branch for December 1. No regional band is registered, so nothing fires |
| Mon 11/30 | **IATA October air cargo, availability check** (P3) | iata.org 2026 press list, November 29: no October cargo release among the five newest items (WebFetch 200; curl timed out). Absence is SEARCH-NOT-FOUND, not proof | Read for availability only. No inference to demand from rates or capacity; geography by carrier region |
| Tue 12/1, 09:45 | **S&P Global US Manufacturing PMI FINAL, November** (P2; **DOCKET L1080**, R1 under WQ-643 A) | Issuer calendar read November 6 (a schedule, not a publication); the flash of 54.5 is still SECONDARY because the issuer index returned 403 again November 29 | Grade both R1 branches. Toward real demand: orders AND output faster than October plus issuer-stated broadening (desk about 10%). Toward borrowed: orders contracting while input stocks rise, tied to precautionary buying (about 7%). Otherwise NOT-MET (about 83%), or CANNOT-FIRE if the composition is missing. Either flip sends a P1 packet to HENRY, CARL, LABOR, REGINALD, GIBBS and PROME. One print only; it does not roll without a new ruling |
| Tue 12/1, 10:00 | **ISM Manufacturing PMI, November** (P1; WQ-507 A) | ISM's original November 2 release names the date | Strictly below 47.0 at published precision: **registered trigger fires**, packet to LABOR and PROME, HENRY informed (desk odds 1% or less; it needs an 8.6-point drop). 47.0 to 49.9: first contraction, strong rollover evidence, not the trigger. 51.5 to 56.4: inside the frozen range, composition decides. Prices go to CARL, employment to LABOR |
| Wed 12/2 | AAR November weekly batch (J2) | rule-derived | Freight-deterioration leg; NOT-MET to date |
| Thu 12/3, 10:00 | Census full M3, October | Census schedule | Inventory-to-shipments ratio; whether stock building shows up at factories |
| Fri 12/4 | ACT and FTR Class 8 preliminary, November (availability) | not an issuer date | J2 input, read with EPA 2027 order timing |
| Tue 12/8, 08:30 | FT-900 October, computers and accessories (P1, J1) | BEA 26-47 | The import leg that tests whether the October capital-goods surge is computers |

The frame `RELEASE_PREP_2026-12-01.md` is unchanged, and it was frozen November 19. DOCKET L930 (prediction registration, December 4) was not named in my launch lines; I registered nothing.

## 5. Packets

| To | What | Commit |
|---|---|---|
| TERRY | Capital-goods imports +80% y/y, tradeability read in the WQ-696 form (implication, horizon, what invalidates it, unknowns). **ISHM supports no card**: the finding is about where equipment is made, not a priced move | `8c20b9cc49` |

No consumption is claimed.

## 6. Where the brief or launch lines were wrong

- Nothing material. The launch lines' census (top level 2, WALTER 8) matched; one of the two top-level files is the standing PROTOCOL.md, so the real top-level mail was 1.
- The four summons items (11/30 Dallas and IATA; 12/01 ISM and S&P) match my ledger.
- The "R1 successor" label matches L1080's text.
- **Live prices:** none cited. ISHM has no book, and nothing in this session needed a price, so `fetch.py` was not run.

## 7. Carries

- boot.py is still REVIEW (rc 1) for standing reasons:
  - PREDICTIONS.tsv is flagged 34 days stale. It is empty by design, so I did not refresh the header without a data change.
  - PRINTS row 47 (AAR-BREADTH 2026-09) has an unparsable Release_Date. This predates the session; I did not hand-fix it tonight.
  - VX-ISH-08 (the equity thermometer) is unscored.
  - Catalysts fall within 2 days, as expected.
- Honeywell and Union Pacific next-earnings dates are UNKNOWN; recheck December 31.
- The AAR October-edition publication day is UNKNOWN; recheck December 2.
- DAEDALUS Changelist B is still carried.

## COMPLETION — ISHM — 2026-11-29
STATUS: ✅ DONE
CHANGED: AGENTS/ISHM/{STATUS.md, NEXUS_BRIEF.md, board_log.tsv, docket/CATALYSTS.tsv, workbook/KB.tsv, registry/corrections_receipts.tsv (new), research/2026-11-29_catch-up/sources/*, inbox → processed (9 files)}, AGENTS/TERRY/inbox/2026-11-29_from-ISHM_capital-goods-imports-tradeability.md, this memo
RESULT: Inbox drained (top 2→1 PROTOCOL.md, WALTER lane 8→0; 4 acted, 1 noted, 1 info-only, 2 skipped as other desks'); corrections 4→0 unreceipted. Census October advance read at the issuer: capital-goods imports $171.4B, +80.0% y/y, wholesale inventories +0.9%, so a large part of the equipment boom is bought abroad (KB-ISH-083 to 085); Section 301 China scope corrected. Nothing graded (no row due); TERRY packet says ISHM supports no card.
GAPS: IATA October release not yet listed (curl timed out, WebFetch 200); S&P flash still SECONDARY (issuer 403); no live prices needed or cited; standing boot REVIEW items listed in section 7.
WILL_NEEDS: None.
FOLLOW-UP: Re-spawn ISHM at the prints: Dallas Mon 11/30 10:30 ET; S&P final (L1080, R1) 09:45 ET and ISM (<47 strict) 10:00 ET Tue 12/1; full M3 12/3; FT-900 12/8.
