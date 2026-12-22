# Weekly pass 2026-12-22 (DOCKET L554, rollup #8 L1270): RECORD

Written 2026-12-22T08:28:08-05:00. NEXUS, PROME spawn prome-fc5, Claude Code, Opus 5.6 (claude-opus-5-6), laptop. Base: 12/15 pass and 12/16 correction.

## Method
- 31 briefs whole by three read-only readers (11 / 10 / 10), never more than two at once; digests in `digest/`. C also read the STATUS tops of CREED, FERT, HANS, OZK, CRUISE, QUBE.
- Read by NEXUS at the owner: HENRY, GIBBS, FALCON, SHADE, OSPREY, CYPHER, OTTO memos of 12/22; memos of 12/18 to 12/21 from REGINALD, LIQUID, KREW, BRENT, ORACLE, VIOLET, SHADE, RED, TERRY; STATUS lines of BROCK, REGINALD, SAM, VULCAN, HAWK, RED, BOND.
- Own pulls: FRED first-published HY and SOFR99 (08:20 ET), New York Fed SOFR99, Treasury par and real CSV for 12/21 (08:16 ET), one vendor for futures and shares.

## 1. The 12/15 view, read back (unscored): HELD
Statement: the bank and insurer fall does not join credit or funding, test windows ending by 12/18; about 85% as made, 70% on 12/16.

| Leg | 12/14 | 12/15 | 12/16 | 12/17 | 12/18 | Join line | Result |
|---|---:|---:|---:|---:|---:|---:|---|
| HY, first-published, bp | 385 | 391 | 389 | 371 | 365 | 400 | no; closest 9 bp |
| SOFR99 − IORB, bp | +7 | +12 | +10 | +9 | +9 | +30 | no (window 12/15 on) |
| REG-39 window ending, % | −0.79 | −1.04 | −0.85 | −0.17 | +0.99 | −2.00 | no |

Substance: held too. HY narrowed on every up day after 12/15 (LIQUID's sign was 391 or wider); small-bank deposits +$12.7B, borrowings −$2.1B [w/e 12/09], which does not cover 12/10 to 12/15. Limits: the short window favoured the view; HY came within 9 bp; one held view says little about calibration.

## 2. Do oil, yields and stocks join?
Scripts and outputs: `oil_yield_link.py`, `hourly_link.py`, `base_rates.py` and their `_output.txt`.

| Window | n | Brent Feb with 10Y | with breakeven part | with real 10Y | with S&P 500 |
|---|---:|---:|---:|---:|---:|
| 9/16 to 10/31 | 32 | 0.04 | 0.17 | −0.02 | −0.60 |
| 11/01 to 11/26 | 17 | 0.12 | 0.65 | −0.13 | −0.50 |
| 11/27 to 12/21 | 17 | **0.73** | 0.81 | 0.57 | +0.42 |
| same, without 12/01, 12/11, 12/16, 12/17 | 13 | 0.39 | 0.56 | 0.20 | +0.27 |

- With both in one regression (n = 17): 10-year +1.4 bp per +1% Brent (t 3.3), +1.1 bp per +1% S&P (t 1.4, not significant).
- 12/17: hourly Treasury futures followed stocks, not oil (0.64 against 0.10). 12/21: oil up 0.65% explains about 1 of 4 bp.
- 12/22 08:14 to 08:20 ET: Brent Feb about 93.95 (+3.7% on 90.61), S&P futures about 7,368 (−0.7%), 10-year futures 105.906 from 105.95: oil up, stocks down, yields nearly flat.
- Limits: the 11/27 start was chosen after seeing the bank fall; 17 days; one vendor for prices; correlation is not cause; a side check on the rolling front contract (BZ=F, roll jumps included, not in the scripts) had monthly correlations of 0.76 in May, 0.75 in August, 0.67 in September and about 0.1 in October and November 2026, so it comes and goes.

**Reading:** three things. (a) An oil-to-yields link through breakevens, real in the numbers, fragile. (b) A common swing in risk appetite, down to 12/15 and up after, which carries most of 12/17. (c) Today's ship attacks, a supply-fear pattern of a different sign for stocks. 12/17 and 12/21 have no established cause at any desk.

## 3. Rejoin of what moved
- The rebound left small banks behind: 12/14 to 12/21 money centers +5.21%, KRE −0.61% (GIBBS). KRE under $60 by 12/31 about 55% at three desks, one price history.
- The year-end blind spot: LIQUID's funding gate cannot arm 12/29 to 1/05, and the HY cell of 1/04 drops by index arithmetic. From 365 it lands about 346 to 357, across BOND's 350 step-down line (REGINALD's arithmetic; the pairing is mine).
- TeraWulf's $5.25B bond has no owner among VULCAN, BROCK and LIQUID.
- Florida migration: CORAL's brief carries +22,517 (V2025); MARCO has +63,565 (V2026). MARCO's packet is in CORAL's inbox.
- Optimum (12/16) and Brightspeed (12/15) filed one day apart; whether they share a cause was not tested.

## 4. Base rates behind the new views
HY at 385 or more by the 12/30 cell needs +20 bp in six or seven cells: happened in 18% of 777 windows since 12/2023, 23% from 330 to 400. An oil-up, stocks-down, yields-up day: 25 to 29% of seven-session windows had at least one. Judgment odds: 20% and 30%.

## 5. Residue and limits
- 12/10 memo, reader findings noted, not repaired: one basis per sentence; row 18's label.
- 12/15 digest A line 27 now carries a labelled note on FALCON's superseded gate pre-read.
- Deferred: OSPREY's and SHADE's rule questions are Will's through PROME; VX and KB ledgers not opened.
