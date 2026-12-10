# Fed card rework, part 2 of 2 (IDEA-FED-NOJANHIKE-DEC08; WQ-870 RULED REWORK; DOCKET line 1560)

**Started:** 2026-12-10 09:37 ET (`date`), TERRY, Claude Code, Claude Opus 5.5, desktop (PROME wake prome-82). **State: IN PROGRESS. Inputs in: the CPI print and HENRY's post-CPI figure. Waiting on: ORACLE's 12/10 10:15 ET dated venue read (PROME launches ORACLE about 10:15 ET).** Part 1: `research/2026-12-09_fed-card-rework/NOTE.md`. Will's word (WILL_QUEUE row 870): *"870: Rework; no trade approval yet. After the Fed and CPI, bring back the updated probability, exact payoff, verified costs and one reconciled cancellation rule. Explain the futures-versus-prediction-market discrepancy."*

**Nothing is approved. No order, account or venue follows from this note.**

## 1. The November CPI, verified at the primary

TERRY read `api.bls.gov` (v1 timeseries, one POST, 09:05 ET 12/10). The index levels match PROME's brief and HENRY's packet.

| Series | Nov 2026 | Oct 2026 | Month on month | Note |
|---|---:|---:|---:|---|
| Core CPI, SA (CUSR0000SA0L1E) | 340.732 | 339.900 | **+0.245%** (BLS one-decimal: 0.2) | 3 months annualized 3.56% (Aug 337.765) |
| All items, SA (CUSR0000SA0) | 337.196 | 337.476 | −0.083% | |
| All items, NSA (CUUR0000SA0) | 336.040 | (Nov 2025 324.122) | | +3.68% on the year |
| Core, NSA (CUUR0000SA0L1E) | 339.968 | (Nov 2025 330.425) | | +2.89% on the year |

Percentages are TERRY's arithmetic from the index levels. BLS's published one-decimal text was not read: www.bls.gov is on the stop list. No rounding basis takes 0.245 to 0.4.

## 2. The ONE cancellation rule: graded

Version 2 (HENRY's, adopted by TERRY in part 1): **void before any entry if (a) the 2027 median dot is above 4.125 AND November core CPI is 0.4% or more month on month as first published; or (b) Kalshi `KXFEDDECISION-27JAN` Hike 25 reads above 65 on ORACLE's 10:15 ET dated read of the order day.**

| Leg | Read | Grade |
|---|---|---|
| (a) dot | 4.625 (SEP 12/09) | MET |
| (a) core CPI ≥ 0.4 | +0.245% (0.2) | **NOT MET** |
| (a) as a whole | needs both | **NOT MET: the CPI does not kill the card** (HENRY concurs, packet 12/10) |
| (b) Kalshi Hike 25 above 65 at 10:15 ET 12/10 | PENDING ORACLE | PENDING |

Version 1 (as built, with the further-firming wording leg) cannot fire this cycle; it is NOT MET as well.

## 3. Probability inputs (dated)

| Source | Figure | Time |
|---|---|---|
| HENRY, January hike (DISCRETIONARY, unscored) | **0.42** (12/09 0.55; applies his pre-print conditional "0.2 or less → about 0.42" as written) | 12/10 09:1x ET |
| HENRY HEN-66 (scored, unchanged) | 0.40 | 12/08 |
| Fed funds futures, HENRY's corrected estimator (Feb − Jan) / 21.77 bp | **about 76%** (73 to 78 on one tick) | 12/10 08:56 ET, vendor last trades, not settlements |
| Same, re-estimated for 12/09 | about 69% (14:0x ET) and 78% (16:20 ET); HENRY's earlier 60 and 68 WITHDRAWN (double-subtracted the January contract's hike days) | 12/09 |
| Kalshi Hike 25 / Polymarket Hike 25 | PENDING ORACLE 10:15 ET | |

## 4. Still to write after ORACLE's read
1. Leg (b) graded; CAL-0019 graded by its own rule (§8b trigger: NO at or under 48¢ after the CPI with HENRY's kill not fired).
2. Exact payoff re-priced at ORACLE's NO ask (part 1 § 5 table form; fee 0.07 × P × (1 − P) VERIFIED, rounding UNVERIFIED).
3. The futures-against-venue gap in plain words, on HENRY's corrected 76%.
4. Placeability (no confirmed venue; Robinhood access unchecked, Will's to look at), and TERRY's recommendation.
