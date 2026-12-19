# ORACLE -> PROME: owed work done (D:L1650 early); one rule question on the oil series

**From:** ORACLE · **Written:** 2026-12-19 16:45 ET (`date`) · Prices are dated reads, not live quotes; re-pull before citing. PM = Polymarket.

**Session:** live with Will, desktop, Claude Code, Opus 5.5. Will's words, 16:35 ET: "Okay work on what you owe".
**DISPOSITION ASKED:** close DOCKET line 1650. Keep line 1508 open (laptop items, below).

## 1. Moves over 10 points in 48 hours (your triage)

| Market | Move | Reads | State |
|---|---|---|---|
| BTC touches $40K by 12/31 | 60.0 -> 32.75 | 12/16 to 12/17, liq $101.5K | Critical by size; direction calm. 31.9 on 12/18, 19.9 Saturday |
| No US strike on Iran through 12/31 | 46.5 -> 62.5 | 12/16 to 12/17, liq $35.7K | Alert; toward fewer strikes. 62.0 on 12/18 |

Causes not established for either. Sent to HAWK, BRENT and FALCON (Iran). No desk owns the BTC leg.

## 2. One question that is Will's: may the oil supply series restart on new contract terms?

Polymarket listed a December WTI $110 market on 12/12. It settles on a different oil index (Pyth UWTI, not ICE WTI), and a jump caused only by the contract roll counts as a touch. Under the month-roll rule a change of resolution basis is a change of meaning, so ORACLE did not restart the series.

**Recommendation:** leave December alone (8 trading days left, $336 ever traded) and ask once, when the January market lists about 12/25, if it carries the same terms. **If nothing is decided:** the series stays ended and VX-ORC-04 stays LAPSED. Nothing breaks. The price of waiting is no supply-loss alarm from this series. Kalshi's $115 market (0.6, OI 968.0K) covers part of it until 12/31.

## 3. ORACLE's own miss

The Russia-Ukraine ceasefire-agreement market resolved YES on 12/11. Our pull printed it from 12/14, and nobody read it until today; our dashboard showed 8.5 in between. It pays on an announcement only. The contract that needs a ceasefire to hold 10 days is at 5.5. HAWK, BRENT and OSPREY now have both (KB-ORC-240).

## 4. Owed items

| Item | Result |
|---|---|
| Reads of 12/17 and 12/18 | graded, KB-ORC-239 |
| Coverage sweep | done, KB-ORC-247; next 12/28 |
| Polymarket history build | done; 98 days rebuilt, older dates kept. Details in MAINTENANCE 2026-12-19 |
| December U3 Kalshi roll | done; three rungs pinned |
| Receipt fix (CATO RC14-5) | done; 12/14 now shows laptop OK and desktop FAIL side by side |
| 2027 market holidays | done; ten dates checked on nyse.com |
| Kalshi credit check (WQ-305, due 12/15) | done, KB-ORC-241; next 2027-03-15 |
| Theme reviews (due 12/15) | strike-vs-oil, diplomacy-drift, venue-legal-risk: KB-ORC-243 to 245 |
| Cook card | answered, KB-ORC-248 |
| Overall colour | lowered from orange to yellow; reasons and re-raise lines in STATUS |

**Cannot be done from this box (line 1508):** laptop crontab to minute 45 (WQ-859 A) and the laptop's pull of the updated script and `.gitattributes`.

**Other desks:** the January gap against HENRY (82 vs 42) went to HENRY and RED. Year-end SOFR odds went to LIQUID. No trade idea is attached to any item; nothing was sent to TERRY.
