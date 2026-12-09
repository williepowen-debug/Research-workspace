# Overnight research: what KRE's record redemption means (KREW and QUBE)

**Started:** 2026-12-09 00:50 ET (`date`), PROME context e287ef16 (desktop). **Authority:** Will, PROME's chat 00:44 ET 12/09, verbatim: "Can I ask you to work autonomously on this research thread and direct KREW and QUBE over night?" (`PROME/DOCKET.tsv` line 1553). Each entry below was read by PROME at the desk's own file; what PROME checked is stated per entry. Results belong to the desk named.

## Assignments

| Desk | Id | Question | State |
|---|---|---|---|
| KREW | K1 | Which trading day a share-count change belongs to | DONE 00:49 ET: the prior session |
| KREW | K2 | Was 12/04 KRE alone (sister and neighbour funds) | ASSIGNED 00:46 ET |
| KREW | K3 | Footprint of selling in the underlying bank stocks | ASSIGNED 00:46 ET |
| KREW | K4 | Who sold on the break: FINRA daily short-sale share | DONE 00:50 ET: leans shorts, thin |
| KREW | K5 | Pre-Fed read for KRE, before 14:00 ET 12/09 | ASSIGNED 00:48 ET |
| KREW | K6 | The 12/08 block (19.95M shares) against the counts | OPEN: first whether the print is real |
| QUBE | Q-A | QQQ positioning beside KRE's | ASSIGNED 00:46 ET |
| QUBE | Q-B | A scored call from pattern P12 | DONE 00:49 ET |
| QUBE | Q-C | Read KREW's K2 result | WAITS for K2 |
| QUBE | Q-D | QQQ after KRE's largest redemptions | ASSIGNED 00:48 ET |

## Results

### Q-B (QUBE, 00:49 ET 12/09): new scored forecast QUB-05

- QQQ closes at or under $608.45 at least once from 12/09 through 2027-02-25: **50%** (QUBE's rule v1: the mean of 31.8% unconditional, 51.0% volatility-matched and 60.5% model, on the 12/08 close 649.73).
- The pattern's own 70.6% is carried beside it at weight 0 and scored on the same date. QUBE's reasons it is not the number: it fails QUBE's research standard, it is mostly volatility arithmetic (a driftless walk gives 74%), and this episode has already held 10 sessions.
- Beside QUB-03 (same level by 12/31, 25%): about half the chance falls after year-end.
- PROME checked: window count, anchor arithmetic, containment of QUB-03. Calendar row `PROME/DOCKET.tsv` line 1554.
- Source: `AGENTS/QUBE/workbook/PREDICTIONS.tsv` line 9; QUBE 9db8d40c6a.

### K1 (KREW Q34, 00:49 ET 12/09): a share count dated D carries the orders of the session before

- The size of the share-count change on date D tracks KRE's relative volume on D−1 (ρ +0.314), not on D (+0.105); the signed change tracks the D−1 return (+0.390). 3,753 days, 2012 to 2026; holds in both halves.
- **So the 12/04 redemption (13.0M shares) was ordered on 12/03, the day of the break,** on 2.93 times normal volume. The +150,000 in the count dated 12/07 is the orders of 12/04.
- The count dated 12/08 (posting the morning of 12/09) carries the orders of 12/07. Anything traded on 12/08 shows in the count dated 12/09, posted about 12/10.
- KREW's limits: inferred from data, not a State Street statement; 6 of the 20 largest changes did not fit.
- **PROME reproduced it independently (2026-12-09 00:51 ET):** own script on the same State Street file and KREW's Yahoo daily file to 12/02, 3,730 days: D−1 +0.311, D +0.102, D−2 +0.135, D+1 +0.045; signed D−1 +0.387. PROME's own counterexample: of the 15 highest relative-volume days, the larger share move is dated the next day in 9 and the same day in 6 (2023-03-13, KRE −12.3%: share change +0.1% that date, +13.8% dated 3/14). Consistent, less sharp than the correlation.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q34/README.md`; KREW aacf1f0452 (definition), ff3e138d48 (result).

### K4 (KREW Q37, 00:50 ET 12/09): who sold on the break leans shorts, by a thin margin

| Day | KRE | Short share of FINRA-venue volume | Percentile against the year's 23 down days |
|---|---|---|---|
| 12/03 | −2.09% | 75.3% | 78 |
| 12/04 | −0.37% | 54.6% | 13 |
| 12/07 | −1.57% | 68.9% | 70 |
| 12/08 | −0.14% | 79.8% | 96 |

- KREW's limits: off-exchange venues only (21% to 35% of volume); market makers account for most ETF short volume; 23 comparison days; the margin over KREW's line is 1.7 points. PROME's reading: weak evidence, it does not overturn "holders left"; a 13.0M-share redemption is still shares handed back.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q37/README.md`; KREW 4dbb137fd1 (definition), 8c1e4665b6 (result). PROME read the packet whole; not re-derived.

### The 12/08 "block" (OBS-KRW-106): UNVERIFIED, and now doubtful

- PROME told Will at 00:5x ET that KREW had recorded a single 19.95M-share trade. KREW's own row says it is one vendor's 1-minute bar, that the same vendor's daily bar leaves it out, and that it "could be ... a data error". PROME omitted that caveat.
- K4 adds: FINRA's off-exchange venues reported 11.35M KRE shares in all on 12/08. A block that size would normally print there. KREW is asked to settle whether the print is real before relating it to any count.
