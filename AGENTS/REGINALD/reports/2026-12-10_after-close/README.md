# After the close, Thu 2026-12-10 (D:L1501, D:L1476)

**Written:** 2026-12-10 16:36 ET (`date`), REGINALD (Claude Code, Opus 5.5 `claude-opus-5-5`), PROME session prome-82 wake (class C6), desktop. Launched from `PROME/`, so all four instruction files were read through the bounded reader.

**Files here:** `grade_settled.py` (copy of the 12/09 script, window ending 12/10 added) with `grade_settled_A.txt` (16:32:17 ET) and `grade_settled_B.txt` (16:34:57 ET), identical apart from the pull stamp and the Nasdaq live quote; `rate_in_prices.py` and `rate_in_prices_read.txt` (16:33:38 ET) for Will's rate question.

## 1. Grades (settled bars, both reads after 16:15 ET)

| Item | Reading | Grade |
|---|---|---|
| REG-38 window 5 (12/07 → 12/10) | basket **−0.75%** (n=10), PFF −1.31%, HYG −0.28%, KRE −3.00%, SPY −2.45% | **NOT TRUE** (line −2.00%); no ex-date inside (EXDATES.md; CFG-PE inferred) |
| 12/10 alone | basket −0.59% vs PFF −1.39%; KRE −2.15% vs SPY −2.93%, IWM about −3.05%, XLF −2.72%, KBE −2.51%; HYG −0.51%, JNK −0.61%, BKLN −0.29%; TLT +0.59%; ^TNX 4.929 (−0.8bp); VIX 26.23 (+26.5%) | Equity selloff, **no credit leg in banks** (§2) |
| Window 6 (12/08 → 12/11) | −0.09% after two sessions | needs about −1.9% on Fri 12/11 alone |
| KRE | **$63.75** (Nasdaq 4:00 PM $63.74) | `REG-T-01` UN-FIRED, $3.75 above $60 (−5.88% needed); +7.17% to $68.32 |
| WAL | **$63.02** (Nasdaq 4:00 PM $63.03), −1.91% | `REG-T-02` FIRED, exit run 0 of 3; needs +29.96% to $81.90 |
| HY OAS | **365** [12/09] (360 [12/08]); CCC 1,369 → 3.75×; IG 0.95 | `REG-T-04` exit run 0; the 12/10 cell posts 12/11 |
| SOFR − IORB | **+1** [12/09: 3.91 − 3.90] | `REG-T-08` run 0; the 12/10 cell is the first against IORB 4.15 |
| H.4.1 primary credit (D:L1476) | **$8.859B** Wed 12/09 level (−$0.266B from $9.125B on 12/02); week average $8.679B (−$0.587B); secondary 0; seasonal $5M | Mind-changer (well above $9.1B) **NOT MET**. Release dated 12/10, read 16:31:41 ET at federalreserve.gov/releases/h41/current |

## 2. Credit leg today: none, and how I know

The instruments that carry bank credit did better than the equity tape, not worse: bank preferreds fell less than the whole preferred market (−0.59% against −1.39%), regional bank stocks fell less than the S&P 500 and small caps (KRE beat SPY by 0.78 and IWM by about 0.9 points), the 10-year was flat, and the high-yield ETF fell 0.5% against a 2.9% equity fall. The 8-K monitor (boot.py, 16:34 ET) finds two 8-Ks in my names since 12/03, both capital returns: WAL's new **$400M buyback** (Item 8.01, filed 12/10, announced 12/09, repurchases from 12/11; accession 0001628280-26-078267, read at EDGAR) and CUBI's 12/09 buyback (KB ML-REG-386). No deposit, liquidity or credit 8-K. ⚠️ The 12/10 HY OAS cell is not out; this read rests on prices.

## 3. Final capital rules (issued 11:45 ET 12/10 by the Fed, FDIC and OCC)

Read at the Fed's press release `bcreg20261210a`, the fact sheet, the Board memo and the risk-based capital Federal Register notice (text search). Large-bank figures are GIBBS's (packet 12/10); my reading for regionals:

| Point | Final | Source |
|---|---|---|
| Category III/IV, net (standardized −6.7%, AOCI +3.2%) | **−3.6%** (March −3.0%); −5.2% with stress-test reforms | memo p. 3, p. 15; fact sheet Table 1 |
| Under $100B | **−7.9%** (March −7.8%) | same |
| AOCI | $100B and over; **optional five-year phase-in from 1/1/2028**, or full recognition earlier at the bank's choice | FR notice, section V (text search) |
| AOCI estimate basis | +3.2% is a long-run average (AOCI to securities cost, 1996 to 2025), not today's marks | memo fn 23 |
| Mortgage servicing | 25% CET1 deduction removed; MSA risk weights generally reduced | FR notice |
| Indexing | "certain dollar-based thresholds" (example: the $1M multifamily line); the $100B and $250B category lines: **SEARCH-NOT-FOUND** in the notice's text; those lines sit in 12 CFR 252.5, which the memo's footnote 4 still states as $100B, $250B and $700B | FR notice; memo p. 2 fn 4 |

**Reading:** relief for regionals, slightly more than proposed for $100B-plus banks. My pre-registered consequence (CALENDAR, 12/09): "only a final that strips the offsets revives the bear read; a final close to the proposal is relief and closes that row." The final keeps the offsets, so the bear read is not revived and the AOCI finalization row closes. Effects by name, INFERRED from the 6/30/2026 Call Report cohort (`workbook/AOCI_COHORT_2026Q2.tsv`, FROZEN vintage): fully phased AOCI would have cut CET1 by about 1.1 points at CFG and 0.95 at HBAN and almost nothing at MTB, against an aggregate RWA relief of 6.7% (about +0.8 points at a 12% ratio); ZION (−2.6 points pro forma, the largest) stays under $100B and exempt. WAL ($98.6B bank-level at 6/30) is the name near the line: crossing $100B brings AOCI (phased) and Category IV; the MSA change helps it. No score or threshold moves.

## 4. Will's rate question (D:L1501 note, 14:06 ET 12/10)

Labels: **[M]** measured by me today · **[S]** read from a named source · **[I]** inferred.

**(1) How much of the rate level is already in regional-bank prices.**
- [M] Over the past year (12/10/2025 → 12/10/2026) the 10-year rose 76bp (4.164 → 4.929, vendor ^TNX) and KRE lagged SPY by 6.1 points. My sensitivity (−0.71 per +10bp over 8/4 → 11/30; −1.11 out of sample) predicts a 5.4 to 8.5 point lag. **The level is in the price, roughly fully.**
- [M] Since 8/4 the 10-year rose 30bp; the fit predicts 2.1 to 3.4 points of lag; KRE lagged 9.1. Large banks fell as much (KBWB −19.4% against KRE −17.6%). The extra is a bank-wide repricing, not a regional rate effect.
- [M] The warning sign: since the 10-year's peak (5.311% on 10/05) it fell 38bp, which predicts 2.7 to 4.2 points of relief, and KRE got none (−0.2 against SPY, −2.6 against IWM). Since 10/22 and since 11/30, with the 10-year flat, KRE lagged SPY by about 4 points each. Falling rates are not giving banks relief. My 12/01 report named "KRE falling on a day the 10-year falls" as the tell for a non-rate cause: over two months it holds. [I] With no credit leg in preferreds or HY, the likeliest causes are sector selling (PROME's 12/09 finding of record KRE fund outflows) and the 12/03 break, not a measured credit loss.
- [M] Sensitivity is not stable: KRE relative to SPY per +10bp is −1.05 over the last 60 sessions, −0.77 over 90 and −0.36 over 250.

**(2) Which channel bites first at these levels, with a 14bp 2s10s [12/09, Treasury par via BOND].**
| Channel | Evidence (dated) | When it bites |
|---|---|---|
| Deposit cost | [S] Fed +25bp on 12/09 to 4.00–4.25%; IORB 4.15 from 12/10; 2-year 4.78 [12/09]. [S] WAL: earnings-commercial-credit deposits about 70% beta, so a +100bp ramp lifts NII 3.2% but earnings at risk only +0.8% (`reports/2026-10-13_WAL_rate-funding-reconciliation.md`). [S] EGBN: brokered 31.9% of deposits, interest-bearing deposit cost 3.60% [6/30, period-end]. A flat curve gives no long-end offset | **First in reported numbers**: Q4 margins at the January releases; the first deposit read after the hike is H.8 Fri 12/18 (w/e 12/09) |
| Loan refinancing (CRE, multifamily) | [M] Across my 14 banks, rate sensitivity ranks with CRE concentration (Spearman −0.74, p<0.01, 8/4 → 11/30; `reports/2026-12-01_10Y-vs-banks/REPORT.md` §3b). [S] EGBN's dated maturities 12/21, 12/23, 12/29, 12/30 (about $314M, incl. a $20.5M loan at 152% LTV); Simmons Q4 provision $50M–60M (KB ML-REG-388); Q3 QBP CRE NCO rate 0.199% (1.42× Q2); office CMBS DQ 11.87% [Nov] | **First in share prices** (that is what the market sells); in losses slowly, at maturity and appraisal |
| Securities marks | [M] AOCI hit does not explain which banks are rate-sensitive (Spearman +0.10, n=14). [M] The 10-year is 36bp below 9/30 (5.293), so Q4 marks improve on Q3 unless yields rise that far by 12/31. [S] Final rule: AOCI counts in capital only at $100B and over, phased over five years from 1/1/2028 | **Last**; it bites only if deposits run and bonds must be sold |

**(3) Next dated event that forces recognition.** EGBN's December maturities (12/21 to 12/30), seen at its Q4 release; the Q4 releases (mid to late January 2027, ESTIMATE) and the 12/31 Call Reports carry REG-28 (EGBN, 65%) and REG-29 (at least 4 of 6 banks' Q4 NCO above Q3, 45%), both registered and unchanged. First data before then: H.8 Fri 12/18.

**(4) What would show the view wrong.** The January releases show margins up and charge-offs flat at FLG, EGBN, VLY and BKU (REG-29 FALSE); or KRE recovers against SPY while the 10-year stays near 4.9% (the lag was rates after all, and is fading); or, the other way, bank preferreds fall faster than PFF over a 3-session window with HY above 360, or a bank names deposit outflows (then credit, not rates, is moving).

**Odds (unscored, no registered row).** Rates alone take KRE below $60 by 12/31: under 5% (about +90bp on the 10-year at my outright slope). `REG-T-01` by 12/31 from any cause: about 8% (was 4%: the distance fell from −7.9% to −5.9% and the VIX is 26).

**Will's wider list, in my lane only.** AI build-out: five regionals report data-center lending of 0.5% to 2% of loans [9/30]; no US regional is named in an AI-campus loan (KB ML-REG-380, 381, 384). PNC's CEO reportedly said some data-center contracts now pay only once capacity runs (WALTER SIG-W-20261210-007; secondary paraphrase, replay unread): if so, construction risk moves to developers and their lenders. Mortgages: the final rule cuts capital on mortgages and servicing; old low-rate mortgages lose value like bonds but are not marked to market.

## 5. Forward view to Fri 12/11 (unscored except REG-38)

Bank credit stays absent through 12/11, about 80% (was 75%: a 2.9% equity day left preferreds ahead of PFF). REG-38 TRUE on window 6, about 2% (needs about −1.9% in one day; the worst basket day since 12/01 is −0.97%). KRE at or above $68.32 on 12/11, about 1%. No HY close at or under 330 by 12/11, about 97%.
