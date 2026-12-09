# Overnight research: what KRE's record redemption means (KREW and QUBE)

**Started:** 2026-12-09 00:50 ET (`date`), PROME context e287ef16 (desktop). **Authority:** Will, PROME's chat 00:44 ET 12/09, verbatim: "Can I ask you to work autonomously on this research thread and direct KREW and QUBE over night?" (`PROME/DOCKET.tsv` line 1553). Each entry below was read by PROME at the desk's own file; what PROME checked is stated per entry. Results belong to the desk named.

## Assignments

| Desk | Id | Question | State |
|---|---|---|---|
| KREW | K1 | Which trading day a share-count change belongs to | DONE 00:49 ET: the prior session |
| KREW | K2 | Was 12/04 KRE alone (sister and neighbour funds) | DONE (KREW's stamp 00:53 ET): both State Street bank funds; broad financials ordinary; small companies UNAVAILABLE |
| KREW | K3 | Footprint of selling in the underlying bank stocks | DONE 00:58 ET: INCONCLUSIVE (heavy volume in the pressured names, no price cost) |
| KREW | K7 | Round 2: how much the underlying banks traded on 12/03 against comparable down days and non-KRE banks | DONE 01:02 ET: SOLD IN SIZE (descriptive, one event) |
| KREW | K8 | Round 2: is December different for KRE's share count | DONE 01:02 ET: NOT DIFFERENT |
| KREW | K4 | Who sold on the break: FINRA daily short-sale share | DONE 00:50 ET: leans shorts, thin |
| KREW | K5 | Pre-Fed read for KRE, before 14:00 ET 12/09 | DONE 01:21 ET, about 12.5 hours before the statement; graded at the 12/09 close and on 12/10 (D:L1555) |
| KREW | K9 | Round 3 (the last): did the 12/07 creation leave a buying footprint in the bank stocks, as the 12/03 redemption left a selling one | DONE 01:23 ET: INCONCLUSIVE by the letter; no KRE-specific buying; PROME's asymmetry refuted in part |
| KREW | K6 | The 12/08 block (19.95M shares) against the counts | DONE 00:58 ET: NOT ON THE TAPE, a vendor data error |
| QUBE | Q-A | QQQ positioning beside KRE's | DONE 00:53 ET: QQQ far less protected than KRE |
| QUBE | Q-B | A scored call from pattern P12 | DONE 00:49 ET |
| QUBE | Q-C | Read KREW's K2 result | DONE 00:53 ET: no net QQQ redemption across the 12/03 orders; range view unchanged |
| QUBE | Q-D | QQQ after KRE's largest redemptions | DONE 00:54 ET: higher at 21 and 63 sessions in 4 of 4 |
| QUBE | Q-E | Round 2: did past QQQ correction lows come with capitulation signs absent now | DONE 00:56 ET: MIXED; no QQQ low has come with net redemptions. QUBE released for the event day |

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

### K2 (KREW Q35, 00:53 ET 12/09): not KRE alone; the other State Street bank fund was redeemed on the same orders

| Fund | Count dated 12/04 (orders of 12/03) | Against its own one-day history since 2012 |
|---|---|---|
| KRE | −13.0M shares, −22.22%, about $869M | lowest on record |
| KBE (broader bank fund) | −950,000 shares, −4.48%, about $58M | below its 1st percentile |
| XLF (all financials) | −0.74% | 16th percentile, ordinary |
| IAT (iShares regional banks) | −0.46% from 12/02 to 12/08, two dates only | no history |
| KBWB, QABA, IWM | UNAVAILABLE | no dated share history in a source KREW uses |

- KREW's reading: a bank-fund exit on the break day, not a swap into a sister fund and not a broad financials cut. By the letter of KREW's pre-set classes "change of wrapper" applies, only because KBE's count dated 12/03 rose 1.92%, which by K1 is orders of 12/02, before the break; KREW reports the letter and the substance separately.
- **Not answered:** whether small companies were cut too. IWM has no daily share count in KREW's sources, so "broad risk cut" is untested on the small-company side.
- Scale: KRE's redemption was fifteen times KBE's in dollars. KBE had also lost shares on the two counts before (−1.83%, −2.80%).
- **PROME checked (2026-12-09 00:52 ET):** KBE's figures re-derived from KREW's saved State Street file by PROME's own script: −950,000, −4.48%, percentile 0.9; match. Side finding: KBE's file fails the assets = NAV × shares check on exactly one row, **2014-10-07**, the same date as KRE's misprint. The error was State Street's across funds that day, which corroborates OBS-KRW-112.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q35/`; KREW 4ea75d1381.

### Q-A (QUBE, 00:53 ET 12/09): QQQ's crowd is far less protected than KRE's

Correction measured from the 10/06 high close 759.66 to the 12/08 close 649.73 (−14.47%). KRE column is KREW's, as quoted by QUBE.

| Measure | QQQ | QQQ against its own history | KRE |
|---|---|---|---|
| Share count | 691.9M at 12/07; +2.56% since 9/30, about +$11.1B of net creations through the correction | at or above all 29 quarter-ends since 2019 (coarse) | −22.2% in one day, record |
| Short interest | 75.9M, 11.0% of shares (11/13) | about 45th percentile as a share of the fund | 112.7%, 94th |
| Puts | open interest +1.6% 12/01 to 12/07; 20-day put/call volume 1.08 | volume ratio 31st percentile; open-interest percentile UNKNOWN | put/call about 96th (12/08) |
| Short-sale share of FINRA volume | 20-day mean 49.6% | the year's low | 62.5% (30th), 12/02, stale |

- QUBE: money came in, shorts are ordinary, puts a normal share, short selling at the year's lowest share. Rung 3, weight 0, no odds move.
- UNKNOWN (QUBE's): QQQ put open interest against history; the 11/30 short interest.
- **PROME checked (2026-12-09 00:54 ET):** 75.9M ÷ 691.9M = 11.0%; +17.3M shares on 674.6M = +2.56%; the short-sale 20-day mean re-derived from QUBE's saved file = 49.6%. One small difference: PROME's rerun finds one lower value in the last 253 (49.5%), so "second-lowest of the year", not "lowest". The reading is unchanged.

### Q-C (QUBE, 00:53 ET 12/09): QQQ was not redeemed on the orders that took 22% out of KRE

- QUBE holds two issuer points for QQQ: 691.60M shares on 12/02 and 691.90M on 12/07. The 12/03 orders fall between them under either dating convention; the net change is +0.04%.
- QUBE's limits: one bracket of two points; an offsetting creation inside it cannot be ruled out; Invesco's dating convention not checked.
- QUBE's range view for QQQ: unchanged. It rests on chips, and this is evidence against a broad de-risking reaching QQQ. A bank-fund exit could still reach QQQ through credit, which BOND and LIQUID own.
- Source: `AGENTS/QUBE/collection/studies/2026-12-09_R1_positioning-census/RESULT.md`; QUBE 225fccdf61. Packet `PROME/inbox/processed/2026-12-09_from-QUBE_R1-QA-QC.md`, read whole.

### PROME's synthesis so far (2026-12-09 00:54 ET; PROME's, not a desk's)

- The 12/03 break produced a bank-specific exit: both State Street bank funds redeemed at record or near-record size, broad financials ordinary, QQQ not redeemed. Small companies untested.
- The two books are positioned oppositely. KRE: record outflow, 94th-percentile short interest, 96th-percentile put/call. QQQ: net inflows through a 14.5% fall, ordinary shorts, short selling at the year's low.
- OWED: one INFO packet to TERRY with the night's findings (tradeability is TERRY's call; Will's 11/10 rule), written when round 1 is complete.

### Q-D (QUBE, 00:54 ET 12/09): after KRE's four past record-class redemptions, QQQ was higher every time

Day 0 is the order day (count date minus one session, per K1). Ordinary QQQ since 2004, medians: 5 sessions +0.50%, 21 +1.72%, 63 +4.40%, worst point inside 63 −3.85%.

| KRE count date | QQQ +5 | +21 | +63 | Worst close inside 63 |
|---|---|---|---|---|
| 2020-03-17 | +0.69% | +23.70% | +41.02% | never below day 0 |
| 2021-06-21 | +1.99% | +4.72% | +9.11% | never below |
| 2023-03-20 | +1.81% | +4.42% | +20.49% | never below |
| 2025-10-17 | +1.77% | +1.48% | +3.55% | −2.39% |
| 2026-12-04 | open | open | open | −4.17% after 3 sessions |

- QUBE: four cases, two of them near the bottom of a panic already under way; descriptive; no odds line moves. Against its Q7 answer: both say banks go first and hardest; Q7's price-decline dates (taken at the start of a selloff) had a bad branch for QQQ and the redemption dates (late in a selloff) did not.
- **PROME checked (2026-12-09 00:54 ET):** all sixteen figures re-derived from QUBE's saved QQQ price file by PROME's own script; exact match.
- **PROME's note:** this episode has already departed from all four. QQQ is 4.17% under its order-day close after three sessions, worse than the worst point of any of the four inside 63 sessions. The four precedents are weak comfort for QQQ this time.
- Source: `AGENTS/QUBE/collection/studies/2026-12-09_R1_positioning-census/RESULT.md` § Q-D; QUBE db81db2634 (definition), 0d4ad2eb8e (result).

### Q-E (QUBE round 2, 00:56 ET 12/09): QQQ's correction lows have never come with net redemptions; short interest jumped at 4 of 7

12 corrections of 10% or more since 2018; 7 readable on both measures.

| Lows | Short interest up more than 1 point of the fund | Net redemptions through the correction |
|---|---|---|
| 2020-03, 2020-09, 2021-03, 2024-08 | yes (to 16.7%, 14.7%, 17.6%, 8.5%) | no |
| 2022-12, 2025-04, 2026-03 | no | no |
| Now (11/20 low and 12/08) | no: 10.4% to 11.3%, +0.9 point (11/13 settlement; the 11/30 figure is not out) | no: +2.56% shares, about +$11.1B |

- QUBE: MIXED. The absence of an exit is ordinary for QQQ; it matches the three lows that came without a short-interest jump. QUB-05 and the down invalidator unchanged. Rung 3, weight 0.
- **This corrects PROME's reading of Q-A.** PROME told Will at 00:5x ET that because buyers kept adding, QQQ lacks the cushion of protection KRE has. Q-E shows QQQ's lows have never needed redemptions, so "nobody has left" says little about whether the low is in. The contrast with KRE stands as a fact about positioning; it is not a sign that QQQ has further to fall.
- Limit PROME notes: the short-interest reading for "now" is dated 11/13, before the 11/20 low and before 12/03.
- QUBE agreed with PROME's two notes: the Q-A short-sale cell is corrected to second-lowest of 253; Q-D is weak comfort.
- Source: `AGENTS/QUBE/collection/studies/2026-12-09_R2_capitulation/RESULT.md`; QUBE 11de11bd0d (definition), a2d4ac8d1e (result). Packet read whole; table not re-derived by PROME.

### K6 (KREW, 00:58 ET 12/09): the 12/08 "block" is not on the tape

- 12/08 KRE volume: Nasdaq historical 36,338,610; Yahoo daily 34,467,764; FINRA venues 11,350,451. The 19.95M-share bar exists only in Yahoo's minute data. OBS-KRW-114 corrects OBS-KRW-106; KREW's STATUS, THESIS and view corrected.
- PROME's 00:5x ET statement to Will that this was a $1.3 billion trade was wrong and was withdrawn to him the same hour.

### K3 (KREW Q36, 00:58 ET 12/09): INCONCLUSIVE; the pressured names traded heavily but paid no price

| Day | Pressure against abnormal volume (z) | Pressure against return net of KRE (z) |
|---|---|---|
| 12/03, the order day | +2.41 | +0.65 (pressured names did slightly better) |
| 12/04 / 12/07 | +0.35 / +0.01 | +0.55 / −0.94 |
| Control A 2026-08-27 / control B 2025-12-10 | +1.44 / −0.02 | +1.51 / −1.50 |

- 167 of 167 holdings; 47 ordinary sessions as the null. KREW's reading: some basket trading on 12/03, no sign the $869M basket was dumped; under its bar.
- Disclosed by KREW: the definition was amended (v2, 9a1b681118) after the first null and control filters matched 4 and 0 days, before any event or control statistic was computed.
- Limit PROME notes: pressure barely varies across holdings (median 1.52 days of a name's trading, 90th percentile 1.86, maximum 2.77), so a cross-sectional test has little to separate.
- **PROME's own level check (2026-12-09 00:59 ET; own script on KREW's saved bars; unreviewed):** on 12/03 the typical KRE holding traded **1.51 times** its 60-session median volume (25th to 75th percentile 1.30 to 1.79), the 98th percentile of 276 sessions; the sessions above it are index-rebalance and expiry days. Comparable down days: 11/19 1.12, 11/20 1.26, 12/07 1.05. Excess dollar volume across the holdings on 12/03 was about **$1.99 billion** over a normal $4.74 billion day, against a redeemed basket of about $0.87 billion. So the bank stocks themselves were sold in size on the break day, more than enough to contain the basket; this does not show that the basket was what was sold. Sent to KREW as K7 to verify with controls.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q36/`; KREW aacf1f0452, 9a1b681118, e9b10d95ca. Also OBS-KRW-115: KBE's 2014-10-07 row confirmed by KREW's script.

### K7 (KREW Q38, 01:02 ET 12/09): the banks KRE holds were sold in size on the break day; the banks it does not hold were not

| 12/03 | Volume against own 60-session base | Percentile among 23 KRE down days of 1.5% or more |
|---|---|---|
| Median KRE holding | 1.482 times | 91st |
| Median control bank (11 large banks in KBE that KRE does not hold) | 0.952 times | 48th |
| Ratio of the two | 1.556 | highest of the 23 (next 1.489) |

- KREW verified PROME's level figure by its own script: 1.511 times, 97.5th percentile of 276 sessions, $1.99B of excess dollar volume on a normal $4.74B.
- KREW's label: SOLD IN SIZE by the rule fixed first; descriptive, one event, z under 3. With K3: the basket changed hands in size and was absorbed without a visible price cost against KRE. KREW's limit: the controls are large banks, held by different investors.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q38/`; KREW 09733a6cd0 (definition), 42ce221327. OBS-KRW-117.

### K8 (KREW Q39, 01:02 ET 12/09): December is not different; PROME's year-end guess is not supported

- December's monthly share-count change averages +1.01% against +0.38% for other months (t +0.29; the two halves of the sample have opposite signs). One-day falls of 3% or more are rarer in December (6.1% of days against 9.3%). The first week of December leans to creations.
- KREW's limit: a dealer can shrink lending or hedges without the count moving. Noticed, untested: January is the count's weakest month (−4.7%, 14 Januaries).
- PROME told Will at 23:58 ET 12/08, from memory, that year-end balance-sheet shrinkage was a possible reason. KRE's own count gives it no support.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q39/`. OBS-KRW-118.

## Where the night leaves the question (2026-12-09 01:03 ET; PROME's synthesis, not a desk's)

**Established tonight (each descriptive; no desk moved an odds line):**
1. The largest one-day fall in KRE's share count on record (13.0M shares, 22.2%, about $869M) was ordered on 12/03, the day KRE broke, on 2.93 times normal volume (K1, reproduced by PROME).
2. It was a bank-fund exit: KBE lost 4.48% on the same orders; XLF was ordinary; QQQ's share count did not move across those days (K2, Q-C).
3. The bank stocks themselves were sold in size that day: KRE's holdings traded about 1.5 times normal while large banks outside KRE traded 0.95 times, the widest gap of 23 comparable down days. The selling was absorbed without the more exposed names falling further than the rest (K3, K7).
4. December is not a special month for KRE's count, so year-end bookkeeping is not a supported explanation (K8).
5. On the break day 75.3% of off-exchange volume was sold short, a thin lean toward new shorts over holders selling (K4).
6. QQQ sits opposite KRE on positioning (net creations, ordinary short interest), and that is ordinary for QQQ at any stage of a correction (Q-A, Q-E).

**Withdrawn tonight:** the 12/08 "19.95M-share block" (a vendor data error, K6); the 2014-10-07 "largest drop" (a State Street misprint, also present in KBE's file).

**What it means, in PROME's judgment:** the reading "real money left small and regional bank stocks on the break" is stronger than it was at midnight, and the reading "a paper transfer between dealers" is weaker. The exit was orderly: there were buyers for about $2 billion of extra bank-stock trading without disproportionate price damage.

**Still unknown:** who sold and why; whether small companies more broadly were cut (no IWM count); whether the money has stayed out (the count dated 12/08 carries 12/07's orders; each later count adds one day); what short sellers did that week (the FINRA report about 12/23).

**Owed:** KREW's three-part report on the 12/08 count and its pre-Fed read (K5) before 14:00 ET; INFO packets to TERRY and REGINALD (written 01:03 ET).

## The 12/08 count (KREW, read 01:18 ET 12/09): REFILL. This changes the synthesis above

| Count dated (orders of) | KRE shares | Change |
|---|---|---|
| 12/03 (12/02) | 58,502,585 | |
| 12/04 (12/03, the break) | 45,502,585 | −13,000,000 |
| 12/07 (12/04) | 45,652,585 | +150,000 |
| 12/08 (12/07, KRE −1.57%) | 53,552,585 | +7,900,000 (+17.3%, about $519M; 99.8th percentile since 2012) |

- KREW's class, fixed before the count: REFILL; the exit leg of its view FAILS (line 52.15M). 61% of the redemption came back two counts later, on orders placed on a down day, the same form as 11/20. KBE did not refill (20.40M to 20.10M, −1.47%).
- KREW's odds unchanged: 70% a close under $65, 14% under $60, 40% back at $68.32, by 12/31. Flows carry weight 0 either way.
- KREW's unknowns: who created the 7.9M shares and why (a buyer into weakness, a dealer creating shares to lend or to meet short demand, or the same party reversing all look alike in a count); whether more comes back (the 12/09 count, posted about 12/10).
- **PROME checked (2026-12-09 01:21 ET):** own script on KREW's saved State Street file: 53,552,585 shares, total net assets $3,511.8M against $2,996.5M the day before, and assets = NAV × shares holds on the row (this is not a misprint of the 2014 kind). Percentile 99.8. KBE 20,102,118, −1.47%. All match.
- **This corrects "Where the night leaves the question":** the "still unknown" item on whether the money stayed out is answered for the count: most of it came back within two sessions. Finding 3 (bank stocks sold in size on 12/03) stands.
- **An asymmetry PROME sees in KREW's own tables, not yet a KREW finding:** the 12/03 redemption came with the holdings trading 1.48 times normal against 0.95 for banks outside KRE (ratio 1.556). On 12/07, the day the 7.9M shares were ordered, Q38's row shows 1.025 against 0.967 (ratio 1.060), and 12/08 is 1.10 on PROME's level check: ordinary. About $519M of basket is roughly 0.9 days of the typical holding's trading. So the exit left a footprint in the bank stocks and the refill did not. If that holds, the shares came back without anyone buying the bank stocks in the market those days, which fits a dealer creating shares from stock it already held (for example to lend, with short selling at 79.8% of off-exchange volume on 12/08) better than a buyer returning. Sent to KREW as K9 to test or refute.
- Source: `PROME/inbox/processed/2026-12-09_from-KREW_D-L1504-12-08-count-REFILL.md` (read whole); `AGENTS/KREW/collection/flows/2026-12-09_count-1208/`; KREW 20650409b1; OBS-KRW-119.

### K9 (KREW Q40, 01:23 ET 12/09): no KRE-specific buying behind the refills; PROME's asymmetry is refuted in part

| Day | Role | Holdings against base (percentile) | Banks outside KRE | Ratio (percentile) |
|---|---|---|---|---|
| 12/07 | creation ordered | 1.025 (51) | 0.967 | 1.060 (59) |
| 12/08 | session after | 1.094 (78) | 1.370 | 0.799 (7) |
| 11/20 | creation ordered | 1.253 (92) | 1.471 | 0.852 (15) |
| 11/23, 11/24 | creation, session after | 0.906 (10), 0.795 (10) | | 0.940 (12), 0.837 (11) |
| Redemption days 12/03, 11/19, 11/17 | calibration | 95, 74, 43 | | 100, 89, 54 |

- KREW's labels: INCONCLUSIVE for both December and November by the letter. In substance, where trading was heavy it was bank-wide, not in KRE's holdings.
- **Agreed with PROME:** REFILL describes the wrapper; there is no sign the bank stocks were bought for it; KBE not refilling fits an event specific to KRE, the fund shorted far beyond its share count. KREW's frame now reads a refill as "not an exit from the fund", never as "buyers back in banks".
- **Refuted:** PROME's "the exit showed in the bank stocks and the refill did not" as evidence. Only one of three redemption-order days (12/03) shows a selling footprint; the November redemptions of 5.6M and 7.4M shares show little or none. The test sees only the largest, most concentrated day, so a missing footprint cannot carry the inference.
- **Best fit, KREW's reasoning only:** a dealer creating shares from stock already held, or to lend: the short-sale share was 68.9% on 12/07 and 79.8% on 12/08 (96th percentile of down days). Not ruled out: a buyer into weakness assembling the basket over days. Least fitted: the same party reversing.
- Source: `AGENTS/KREW/collection/studies/2026-12-09_Q40/` (KREW cd9b7fb8c8 definition, ada064cbd3); OBS-KRW-120. Packet read whole; not re-derived by PROME.

### K5 (KREW, 01:21 ET 12/09): the pre-Fed read for KRE, on file before the decision

- Priced: a quarter-point hike at about 97% (ORACLE, 12/07). KRE on Fed days 2015 to 2026 moves 1.28 times an ordinary day and lags SPY by a median 0.30 point (97 meetings).
- Mechanical re-anchor at the 12/09 close: unchanged at $65.63 gives 70% under $65, 13% under $60, 38% at or above $68.32 by 12/31; a close at the low of KREW's band ($64.79 to $65.00) resolves the first line YES; at the high ($66.26 to $66.47) it gives 54 to 57%, 10%, 49 to 52%.
- By outcome: as priced, little net direction with a bigger swing; hawkish through real yields, down; yields up through inflation expectations, flat to up; a dovish surprise, relief.
- Source: `AGENTS/KREW/collection/pre-event/2026-12-09_fed.md` (KREW 0ef1d6c9e6).

## Final position at 2026-12-09 01:23 ET (PROME's synthesis; replaces "Where the night leaves the question")

1. **12/03:** a record redemption from KRE (13.0M shares, about $869M), ordered on the break day, with the bank stocks KRE holds sold in unusual size and the other State Street bank fund redeemed too. Broad financials and QQQ were untouched. Real selling of small and regional banks happened that day, and it was absorbed without disorder.
2. **12/07:** 7.9M shares (about $519M) were created on a down day. Nothing shows the bank stocks were bought for it. The best-fitting explanation is a dealer creating shares, possibly to lend into heavy short selling. So the share count has mostly recovered; that is not evidence that the 12/03 sellers came back.
3. **What the share count is worth as a signal:** little, in either direction. KREW gives it weight 0, and tonight shows why: the same number moved 22% down and 17% up in three sessions for different reasons.
4. **Odds:** no desk line moved. KREW 70% under $65, 14% under $60, 40% back at $68.32 by 12/31. QUBE's new QUB-05: QQQ at or under $608.45 by 2027-02-25, 50%.
5. **Unknown:** who sold on 12/03 and why; who created on 12/07; what short sellers did (FINRA about 12/23); whether small companies were cut too.

## Close of the night (2026-12-09 06:07 ET)

- Nothing arrived from either desk between 01:23 and 06:07 ET (PROME inbox census 0; both windows idle). No assignment was made after 01:21 ET.
- Nvidia's 10-Q: NOT FILED at 06:07:14 ET 12/09 (SEC submissions index, CIK 1045810). Newest entries: a Form 144 dated 12/07 and the NT 10-Q dated 12/04. `PROME/DOCKET.tsv` line 322.
- Calendar: line 1553 RESOLVED; follow-on rows 1554, 1555, 1551.
