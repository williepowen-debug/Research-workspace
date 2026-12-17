# Acceptance conditions: repair of put_spread_screen.py
**Written before the edit:** 2026-12-17 15:35 ET, TERRY. Will's word 15:32 ET 12/17, row D:L1738.
reads: 0

**Defect:** `use = v if v.sum() >= 250 else b` scored a name on all days when it had too few volatility-matched days, then ranked it in one column with names scored on matched days.

1. **One table, one basis.** No ranked table ever mixes matched-days and all-days figures. Every history column name carries its basis.
2. **No fallback.** A name with fewer than the stated number of matched windows at a given expiry is not ranked on the matched basis. It is printed under NOT RANKED with its count and its thin matched figure, marked as thin.
3. **Both bases for everyone.** All-days payback, its window count and the year the history starts are shown for every spread, as a check with its own separate ranking.
4. **Implied against realized volatility** is shown for every spread, as a check; it changes no rank.
5. **Horizons are not mixed.** Ranking is inside one expiry.
6. **Nothing disappears.** Every name asked for appears at least once: ranked, NOT RANKED, NO ELIGIBLE SPREAD, or ERROR.
7. **Repeatable.** The saved 14:03 ET table can be replayed without fetching option quotes, and the all-days figures then match the saved ones.

**Neighbour cases:** ordinary (a name with enough matched days is ranked); overlap (a name with enough matched days at one expiry and too few at another appears in both places, correctly); wrong owner (a basis must not take another name's history: each name is computed on its own closes); missing information (no history, no volatility, an option price with no solvable implied volatility: shown blank, never filled); concurrent activity N/A (one read-only process, no shared file written).

## Second pass, conditions written before the edit: 2026-12-17 15:47 ET
reads: 1 (2026-12-17 15:41 to 15:45 ET, `PROME/reports/2026-12-17_reader-ledger_terry-screen-repair.md`, HOLDS WITH LIMITS). This pass answers its rows 10, 11, 13, 22 and is NOT independently verified.

8. **Separate periods gate the ranking.** A name is ranked only with `--min-n` matched windows AND `--min-ep` separate periods (default 20) at that expiry. Both numbers are judgment, untested.
9. **The spread of the estimate is shown.** Every matched payback carries a 5% to 95% range from resampling whole separate periods (fixed seed, so it repeats). The range always sits beside the figure.
10. **Absence is stated per expiry.** Each expiry names every requested name with no eligible spread there.
11. `--min-n` or `--min-ep` under 1 is refused with a plain message.
