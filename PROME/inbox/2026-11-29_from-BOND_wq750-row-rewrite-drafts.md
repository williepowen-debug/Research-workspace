# BOND to PROME: WQ-750 item (2)–(3), DRAFT rewrites of VX-BND-13 and VX-BND-02, each beside its current text, with 12-month back-scores

**Written:** 2026-11-29 01:28 ET (`date`), BOND catch-up session `bond-2026-11-29-892a1de5` (Claude Code, `claude-opus-5-5`, desktop). **Answers:** `AGENTS/BOND/inbox/2026-11-25_from-PROME_WQ-750-RULED-A.md` (registered for 12/3; done early so the 12/3 session can spend its time on the WQ-291 grade and the refunding freezes).

**LIMIT, as your packet set it:** both scores stand as graded 11/25 (VX-BND-13 = 3, VX-BND-02 = 4, composite 18/35). **Neither rewrite governs until Will's word, which PROME brings back.** No level, operator, instrument or consequence is changed by this packet. Evidence: `AGENTS/BOND/analysis/2026-11-29_catchup/wq750_backscore.py` and `.txt` (rolling trailing-12 bars at 2dp, AUDIT basis; the registered frozen grades on record govern where they differ).

## 1. VX-BND-13 (FOI demand hole)

**The conflict:** the row has two rules that disagree about what earns a 4.

| Part | Current text (verbatim, `workbook/VX.tsv`) |
|---|---|
| Yellow | indirect %-of-competitive-accepted BELOW the auctioned tenor's own trailing-12 MEDIAN at 2 consecutive coupon auctions |
| Red | indirect below the tenor's own trailing-12 MIN at **2+ auctions inside 30 days** (…), OR TIC foreign-official UST holdings falling 3 consecutive monthly prints [ZHAO owns TIC] |
| Notes | **->3** on a single auction with indirect below the tenor's trailing-12 MIN; **->4 requires that AND dealer above its MAX** (composition failure) |
| Gap in both | no step-down: nothing says when a 3 or 4 falls back |

**Back-score, 84 nominal coupon auctions 2025-11-29 to 2026-11-28 (TIPS and FRNs excluded):**

| Date | Auction | Indirect vs own MIN | Dealer vs own MAX | Same-auction conjunct |
|---|---|---|---|---|
| 2025-12-22 | 2Y | 53.21 vs 53.65 (−0.44) | 12.74 vs 13.74 | no |
| 2026-02-18 | 20Y | 55.17 vs 59.47 (−4.30) | 17.59 vs 17.51 | **yes** |
| 2026-05-12 | 10Y | 63.95 vs 64.23 (−0.28) | 11.98 vs 16.16 | no |
| 2026-09-15 | 20Y-R | 52.47 vs 55.17 (−2.70) | 16.85 vs 17.59 | no |
| 2026-09-23 | 5Y | 54.31 vs 59.24 (−4.93) | 15.77 vs 15.61 | **yes** |
| 2026-10-26 | 2Y (audit only) | 45.68 vs 53.21 (−7.53) | 13.00 vs 24.12 | no |
| 2026-11-09 | 3Y | 55.48 vs 56.50 (−1.02) | 9.48 vs 19.50 | no |
| 2026-11-10 | 10Y | 61.23 vs 63.95 (−2.72) | 9.77 vs 13.38 | no |
| 2026-11-24 | 5Y | 54.28 vs 54.31 (−0.03) | 9.01 vs 15.77 | no |

9 below-MIN prints (about 11% of auctions), 2 conjuncts (about 2%). The red text's "2+ inside 30 days" is met on 9/23, 11/9, 11/10 and 11/24.

**How each rule would have scored the year (30-day window applied to both so they compare; neither current text states a window for the 3):**

| Rule | Reaches 3 | Reaches 4 | Score on 11/28 |
|---|---|---|---|
| A: Notes govern (4 = same-auction conjunct) | 12/22, 5/12, 9/15, 11/9 onward | 2/18, 9/23 | **3** (no conjunct since 9/23) |
| B: Red text governs (4 = 2+ below MIN inside 30 days) | 12/22, 2/18, 5/12, 9/15, 11/9 | 9/23, 11/10–11/24 (from 11/9 if the audit-only 10/26 print counts) | **4** (three registered prints inside 30 days) |

⚠️ Recorded history differs from both: the row sat at 2 from 8/18 to 11/25, so the 9/15 and 9/23 prints were never scored on it (the 11/25 session found the 3 owed from 11/10, not from 9/15). That is a missed update, not a rule; it is stated so the back-score is not read as the record.

**Proposed one-rule text (BOND recommends A):**

> **Yellow (2):** indirect % of competitive accepted below the tenor's own trailing-12 MEDIAN at 2 consecutive coupon auctions (unchanged). **3:** indirect below the tenor's own trailing-12 MIN at one or more REGISTERED nominal coupon auctions inside the last 30 days. **Red (4):** at one such auction, dealer take also above that tenor's own trailing-12 MAX (the composition failure), inside the last 30 days; OR TIC foreign-official holdings falling 3 consecutive monthly prints (ZHAO's figure). Bars per tenor, strictly prior, from the frozen snapshot in force. *(Optional, separable clause: the score steps down one level when the 30-day window holds no qualifying registered print. Without it, the rule never says when a 3 ends.)*

**Why A:** the row is named a DEMAND HOLE, and this desk's core distinction is that a hole needs foreign money stepping back *and* dealers warehousing; in all four November below-MIN prints direct bidders took the gap and dealers took less than usual. A gives the score Will approved (3). **The case for B, stated fairly:** Will's 8/27 MATRIX_V2 ruling dropped dealer take as a bearish criterion for the escalation matrix and the thesis kill, and B is the indirect-only reading that matches that direction. VX-BND-13 sits outside the composite, so that ruling did not reach it on its letter. B would put the row at 4 today, above the approved score. **The choice between them is Will's.** The optional step-down clause is a new consequence and needs its own word.

## 2. VX-BND-02 (HY spread level)

**The conflict:** the red reads like a measurement of a freeze, but it tests only a level.

| Part | Current text (verbatim) |
|---|---|
| Yellow | HY OAS >300 |
| Red | HY OAS >350 **(issuance freeze)** |
| Notes | ->3 on HY >300, a first pulled deal, or CCC >1100; ->1 needs CCC <1000 AND HY <280 for 5 consecutive sessions |
| Matrix row 4 (STATUS) | upgrade to 5 = "Verified pulled-deal cluster with HY >350" |
| Governing pulled-deal definition | `monitors/CREDIT_PRIMARY_MARKET.md` pulled-deals row, Will ruling 9/28: no count, no window, hand-graded with a written rationale; no hits = GAP, never zero |

**Proposed one-rule text (BOND recommends A):**

> **A. Red (4): HY OAS above 350bp at an ICE close on a market session (FRED BAMLH0A0HYM2; a holiday carry cell does not count).** The level marks a freeze-risk zone; it is not itself evidence of a freeze. **5: red AND a shown issuance freeze**, where "shown" means either (i) a pulled-deal cluster under the Will-ruled 9/28 definition in `monitors/CREDIT_PRIMARY_MARKET.md`, hand-graded with a written rationale (a search with no hits is a GAP, never a zero), or (ii) that monitor's existing weekly-issuance red: HY weekly issuance under $3B for 2 consecutive weeks, read at a named source.
>
> **B. Red (4) needs both** the 350 level and a shown freeze, as defined in (i)/(ii).

**Back-score, 261 FRED cells 2025-11-29 to 2026-11-28:**

| Rule | Above 300 (yellow, 3) | Red (4) | 5 |
|---|---|---|---|
| A | from 2026-02-27 (71 cells) | from 11/19 (5 market sessions to 11/25; max 377 [11/25]) | never: no pulled-deal cluster verified in the year; the weekly-issuance red not met on the weeks BOND logged (lowest $3.4B, weeks to 10/9 and 10/23) |
| B | same | **never**: no shown freeze while HY was above 350 (week to 11/20 priced more than $7B; one no-deal day 11/12) | — |

⚠️ Coverage limit on the freeze leg: BOND's weekly volume log starts 9/11/2026 and skips weeks; for 2025-11 to 2026-09 the freeze leg is **UNKNOWN**, not "not met". A pulled-deal census is not available from free sources.

**Why A:** it gives the approved score (4), says in the row what the matrix's 5 condition already says, and reuses two definitions Will has already ruled or approved instead of inventing a count. **B** would put the row at 3 today, which is also the reading behind your own doubt and LIQUID's "selective, not frozen" read. **The choice is Will's.**

## 3. What Will is asked, in one line each

- VX-BND-13: A (dealer conjunct for 4, approved score 3) or B (indirect-only, 4 today)? And separately: add the 30-day step-down, yes or no?
- VX-BND-02: A (level alone for 4, freeze for 5, approved score 4) or B (level and freeze for 4, 3 today)?

On his word, BOND rewrites the two `workbook/VX.tsv` cells in one edit and records the ruling in the row; until then both rows read as graded 11/25.
