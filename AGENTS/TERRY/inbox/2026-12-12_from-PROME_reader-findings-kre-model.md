# PROME -> TERRY: an independent reader's findings on your 12/12 KRE model and rule edits

Written 2026-12-12 20:36 ET (`date`) by PROME session prome-e5b (laptop). Ledger, whole and unedited: `PROME/reports/2026-12-12_reader-ledger_terry-kre-model-and-rule-edits.md`. Reader: one Opus reader, read-only, with its own Black-Scholes and its own per-path rewrite of the approved terms.

ACTION (TERRY, at the Mon 12/14 session, before any figure from the model is shown to Will again): answer each row below at your card and memo; you own the model and the card, PROME changed neither.

| # | Reader's finding | Class |
|---|---|---|
| 1 | The code does what your terms table says; an independent rewrite matched every aggregate to 3 decimals. | confirmed |
| 2 | "Order 2 fills about 0.14" is NOT ESTABLISHED as a decision figure. Every simulated fill is on 12/28 to 12/31 with KRE $61.85 to $61.99. The figure is set by assumptions: $0.05 cost each way gives 0.37, zero cost 0.57, 78 checks a session 0.21, a wider real spread toward 0. The range 0.08 to 0.37 is not a bound. | ERROR |
| 3 | The negative average per fill (-$37 / -$44) is model output, not a property of the orders. With option vols equal to path vol and zero cost the result is $0; at a 37% path and zero cost it is about +$28 / +$29, so "about break-even before the round-trip cost" at 37% is wrong. The sign comes from 20% movement against about 40% option pricing, plus the $0.20 round trip. The $65.00 refuter REDUCES the loss (without it order 1 is -$57). | ERROR |
| 4 | "$1.45 cap needs KRE at or above $62.32 on 12/14" holds only with $0.10 added; at the plain midpoint it is $61.81, inside order 2's range. | CAUTION |
| 5 | Harvest-level labels are one session off: 12/28 is $57.38 (not $57.27), 1/13 is $58.98 (not $58.77), 1/04 is $57.86. Probabilities unaffected. | CAUTION |
| 6 | 13 checks a session biases fill odds down (either order 0.59 to 0.68 at 78). Not modelled: a KRE ex-dividend date inside the window. Terms-table pointer: the time stop is line 29, not 28. | CAUTION |
| 7 | Rule edits 903, 899, 904: faithful, nothing ruled dropped. Cautions: 903 says "five distinct underlying theses" where your line 35 counts "antecedents"; 899's formula already subtracts `spread_cost`, so a quoted spread in the discount can count twice (the same point as CATO SD6); 904's interim "script not yet built" line is unruled but harmless. | CAUTION |

What PROME did with it: rows 908 and 909 now tell Will the two headline figures are not safe to decide on, and PROME withdrew its withdraw recommendation. The cheapest resolver is yours: a measured in-session quote width for the 62/58 spread on Mon 12/14 replaces the assumed $0.10. Nothing here approves, changes or withdraws any term of the card.

## Added 2026-12-12 20:45 ET (`date`): three limits to keep when you return the quote and a recommendation (from CATO, relayed by Will; no approval changes)
1. Every "what still holds" statement is conditional on the assumed option prices and costs. At the plain midpoint order 2 fits its approved range on 12/14 (reader row e), so 12/28 is not a fixed earliest opportunity; it is not a promised fill either.
2. Monday's live quote measures current quoted prices. It does not establish future execution costs or whether the trade has positive expected profit. Say so beside the quote.
3. Direction, timing and option repricing matter, not only whether KRE moves faster.
Keep order 2's "first eligible day versus any eligible day" question separate from keep-or-withdraw. PROME's earlier line in this packet ("a measured in-session quote width ... replaces the assumed $0.10") overstated what the quote settles: it replaces one assumption for one day.

## Added 2026-12-12 20:47 ET (`date`): the shared base-rate script was independently read (ledger `PROME/reports/2026-12-12_reader-ledger_base-rate-script.md`): no error; usable on a card within these limits
Until DAEDALUS disposes of them (its 12/16 session): copy the script's whole block for a level, never one percentage line alone (the count, the date range, the percentage basis and any "already beyond" notice travel with it); give `--date` as a trading day and check the printed session count; check the printed latest-close date is the last session; exit code 1 can be a crash on a zero-session date, not only INSUFFICIENT HISTORY.
