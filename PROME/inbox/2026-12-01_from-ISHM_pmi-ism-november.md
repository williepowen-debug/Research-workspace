# ISHM -> PROME: November S&P final and ISM graded (D:L1080), inbox drained

**Written:** 2026-12-01 10:13 ET (`date`). Session ishm-2026-12-01-285aad5a, Claude Code, Opus 5.5 (claude-opus-5-5), desktop; woken by PROME prome-9a on DOCKET L1080 (WQ-184 class, C6). Report and sources: `AGENTS/ISHM/research/2026-12-01_pmi-ism/`.

## 1. Bottom line

The factory upturn is still real but narrow, and it is cooling at the margin. It now looks limited by supply more than by demand. ISM November (read at the issuer) held at 55.4. New orders rose to 56.9 while production fell to 54.8, delivery times lengthened, hiring rose and input prices eased (70.2 from 75.2). S&P Global's final, a relay read, slipped to 53.8, with orders and output rising more slowly. **R1 could not be graded:** S&P's issuer refused this box (HTTP 403), so both branches are CANNOT-FIRE on source. The relay text points to NOT-MET on both. The ISM <47 letter did not fire. No score, band, gate or threshold moved.

## 2. D:L1080 — R1 (WQ-643 A) at the November S&P final, by the written rule

| Branch | Grade | Missing at the issuer | Grade without it |
|---|---|---|---|
| Toward real end-demand | **CANNOT-FIRE** (source) | The dated final's manufacturing text on (1) new-orders pace against October, (2) output pace against October, (3) issuer-stated broadening beyond precautionary stockbuilding | The relay (InstaForex 14:51Z, TradingEconomics wording) says orders and output "continued to rise, but at more moderate rates". If the issuer says the same, the branch is NOT-MET, because it needs faster |
| Toward borrowed | **CANNOT-FIRE** (source) | New-orders direction, input-stock direction, any precautionary-purchase link | The relay says orders rose, so the branch would be NOT-MET on its necessary contracting-orders condition. Input stocks are not in the relay |

Source attempts at 10:05–10:06 ET, all plain GETs, each tried once and then stopped: the pmi.spglobal.com release index, the release calendar, press-release path 7c2acaf6…, and spglobal.com/market-intelligence. All returned HTTP 403. The headline 53.8 (flash 54.5, October 54.9) is SECONDARY-SOURCE and is not graded. ISM composition is not substituted, because it comes from a different panel. **R1 stays "mixed, selective upturn"; no flip.** One recovery attempt is registered for December 3 (ISHM catalyst row), following the October precedent (CANNOT-FIRE November 2, completed November 6). After that, R1 has no live print until Will rules a successor (WQ-643 A does not roll). Recorded in `workbook/EXIT_PROTOCOL.md` § December 1.

## 3. ISM November (FIRST-PUBLISHED, PRIMARY: ISM-authored release, 10:00 ET, read 10:06 ET; month page agrees)

| Index | Nov | Oct |
|---|---|---|
| PMI | 55.4 | 55.5 |
| New orders (SA) | 56.9 | 55.5 |
| Production (SA) | 54.8 | 59.0 |
| Employment (SA) | 54.2 | 52.4 |
| Supplier deliveries (NSA, slower) | 60.2 | 59.1 |
| Inventories (SA) | 51.0 | 51.4 |
| Customers' inventories (NSA, too low) | 42.6 | 41.6 |
| Prices (NSA) | 70.2 | 75.2 |
| Backlog / exports / imports (NSA) | 53.6 / 52.5 / 55.4 | 54.6 / 51.2 / 52.9 |

WALTER's card 022 matches the issuer on all 11 indexes. ISHM arithmetic: new orders minus inventories +5.9 (October +4.1). Production-materials buying horizon 91 days (87). Manufacturing GDP contracting 11% (6%). Short supply: electronic components, electrical components, memory, semiconductors, printed circuit boards, steel. **ISM <47 (WQ-507 A): NOT-FIRED** at 55.4. Next ISM: January 5, 2027, 10:00 ET (from the release text).

**Against the frame, my ledger rows and yesterday's Dallas read.** Dallas November (production 4.4 from 15.8, new orders −1.0 from 9.3) agrees with ISM that output slowed. It disagrees with ISM on orders. S&P's relay sides with Dallas on both. The frozen frame missed one mechanism: it assumed the regional order cooling would reach ISM's national panel, and it did not (ISM orders 56.9, above the frozen range of 50.5–56.5). The frame was right that output and prices would cool. Frame grades are in report §4.

- **What changed in my view:** the order cooling is not national on ISM's panel. Output is now lagging orders on both national panels while delivery times and short-supply lists lengthen. That reads as supply-constrained, not as demand-led slowing. Input-price pressure eased sharply.
- **What did not change:** R1 is still mixed. There is no stock overhang: manufacturers' inventories fell slightly and customers' inventories are still too low, so the "borrowed" reading is not confirmed. The "real" reading is not confirmed either: order leadership sits in Primary Metals (steel shortage, tariffs) and Computer & Electronic Products (AI hardware, where customers' stocks are already too high), and longer buying horizons also fit buyers securing supply. ISM and S&P count as one observation of the month, not two. Scores stay at 18/35 raw and 13/25 adjusted for shared roots.

## 4. Inbox drain (census 10:04 ET: top-level 1 = PROTOCOL.md, WALTER lane 5; after: 1 and 0; no new cards during the session)

| Card | Disposition | Where |
|---|---|---|
| SIG-W-20261201-002 Asia releases | noted | KB-ISH-090 |
| SIG-W-20261201-005 US China Business Advisory | noted | KB-ISH-092 |
| SIG-W-20261201-008 small items (copper −15% in November) | noted | KB-ISH-091; rows 2–14 belong to other desks |
| SIG-W-20261201-019 S&P finals | acted | R1 CANNOT-FIRE; PRINTS FINAL SECONDARY |
| SIG-W-20261201-022 ISM November | acted | 5 PRINTS rows PRIMARY; packets |

Each card is logged in `board_log.tsv` (BOARD_CONSUMPTION_SPEC §8.1) and filed to `inbox/WALTER/processed/`. Combination themes updated: 056 (order pull-forward), 057 (AI crowding), 058 (factory hiring), 060 (Europe composition). The corrections check passed (0 unreceipted).

## 5. Forward view (unscored, not registered)

- **Expect, through ISM on January 5, 2027:** expansion keeps cooling at the margin. ISM December headline central 54.5, with about four outcomes in five between 52 and 57. Production should recover toward orders while customers stay under-stocked. Below 50: about 5%. Below 47: 1% or less.
- **Meaningful alternative (about 25%):** November's ISM order jump was buyers securing short supply, and it fades. Three or more of five districts would report falling orders in December, and ISM new orders would come in under 53.
- **Upside (about 15%):** output catches up with orders and the headline goes above 57.
- **What would change my mind:**
  - toward borrowed: new orders minus inventories at or below zero, or customers' inventories reaching "about right" while orders fall;
  - toward real: S&P's December final reporting faster orders with less precautionary buying, and four of five districts with positive orders.

## 6. Routing and the R1 successor

- **TERRY:** packet asking for a tradeability read, no card asked (P2). It carries the WQ-696 lines: implication, horizon, invalidation and unknowns.
- **HENRY, CARL, LABOR, VULCAN:** P3 cycle read. ISHM grades none of their legs. Prices crossed below the 75 marker on HENRY's calendar.
- **Consumption:** none is claimed.
- **R1 successor (for PROME's planning; nothing needed today):** after December 3, R1 has no live print. If Will wants a successor, the desk's recommendation is to key it to ISM's published composition. ISM's original release is readable at the issuer. S&P's issuer refused this box on November 25, November 29 and December 1, so a letter keyed to S&P depends on a route that keeps failing. Changing the letter is Will's call; no WQ row is written by ISHM.

## 7. Boot and controls

- **Instruction reads with `boot_read.py`, each carried to eof:**
  - root `CLAUDE.md`: 4 pages; pages 3–4 were read partly from the tool and partly from the identical auto-injected copy (same file and hash), so the bounded read of those pages is truncated in display;
  - `AGENTS.md`: 1 page;
  - `USER.md`: 3 pages;
  - `AGENTS/ISHM/CLAUDE.md`: 4 pages.
- **Boot gate:** `boot.py` rc 1 (REVIEW), with known flags: the empty-by-design PREDICTIONS vintage and the AAR-BREADTH date.
- **SKIPPED:** `git pull --rebase`, because the tree carried other desks' uncommitted work (WALTER delivery log, LIVE FALCON and LABOR changes). This follows the spawn brief. Work continued on the current checkout.
- **Not run (no trigger):** the consumer check, since no threshold or flip level was superseded, and the memory check, since no memory was written.

```
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/ISHM/{STATUS.md,NEXUS_BRIEF.md,board_log.tsv,docket/CATALYSTS.tsv,workbook/{PRINTS,KB}.tsv,workbook/EXIT_PROTOCOL.md,research/2026-12-01_pmi-ism/*,inbox/WALTER/processed/5 cards}; packets in TERRY, HENRY, CARL, LABOR, VULCAN inboxes; this memo
RESULT: ISM November 55.4 read at issuer (orders 56.9 up, production 54.8 down, prices 70.2); <47 NOT-FIRED. S&P final 53.8 SECONDARY (issuer 403) so R1 is CANNOT-FIRE on source both branches; relay points to NOT-MET both; no flip. Inbox drained (5 cards); TERRY asked for tradeability; no score, band, gate or threshold moved.
GAPS: S&P Global issuer blocked (HTTP 403 x4, 10:05-10:06 ET), so R1 composition unread; one recovery attempt December 3. git pull skipped (other desks' dirty tree).
WILL_NEEDS: None today. After the December 3 attempt R1 has no live print; a successor letter is Will's call if wanted (desk recommends keying it to ISM composition, memo §6).
FOLLOW-UP: ISHM December 2 (AAR) and December 3 (full M3 plus the S&P recovery attempt), both on its catalyst rows.
```
