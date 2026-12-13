# Curve test of the December residual (PROME follow-up, 12/12 night)

**Asked by:** PROME prome-e5b, message 12/12 about 22:06 ET, after GIBBS's packet (`inbox/processed/2026-12-12_from-GIBBS_december-fall-not-regional-only.md`). **Run:** 22:07 ET 12/12. Script `curve_test.py` (saved this time), output `curve_test_out.txt`.

**Hypothesis tested (PROME's, not a finding):** the 12/09 hike with a falling 10-year flattened the curve, so deposit costs rise against asset yields; that hits deposit lenders and spares GS and MS.

**Does the 12/11 three-factor sketch have a slope or short-rate term?** No. It has SPY, IWM minus SPY and the 10-year change (vendor ^TNX). Added here: the 2-year change (FRED DGS2; with d10 already in, this is the same as adding the 2s10s change), and as a second witness the 13-week bill (vendor ^IRX), which runs to 12/11.

**The curve moves themselves were small.** FRED: 2-year 4.74 [11/30] → 4.78 [12/10] (+4bp); 10-year 4.93 → 4.93; 2s10s 19 → 15bp (from 25bp [11/27]). Vendor: ^IRX 4.147 [11/30] → 4.245 [12/11] (+10bp); ^TNX 4.923 → 4.883. FRED has no 12/11 cell (read 22:07 ET 12/12), so the 2-year test stops at 12/10.

| Target (fit 8/04 to 11/30, daily) | Residual, base 3 factors | With the 2-year (12/01 to 12/10) | With ^IRX (12/01 to 12/11) |
|---|---|---|---|
| KRE | −6.41 (to 12/10); −8.08 (to 12/11) | −6.31: takes 0.10 point | −8.17: takes nothing (−0.09) |
| GIBBS's four, equal weight (TFC, USB, PNC, FITB) | −6.84; −8.39 | −6.76: takes 0.08 | −8.24: takes 0.15 |
| Control: GS and MS, equal weight | +2.11; +2.05 | +2.07 | +2.44 |

**Read:** a null. A short-rate or slope term takes at most about 0.15 point of an 8-point residual, for KRE and for the four. In the fit window the 2-year coefficient for KRE is even positive (a higher 2-year went with a higher KRE), the opposite sign from the squeeze story. GS and MS outperformed the model by about 2 points, so the split GIBBS found is real, but the curve does not explain it. ⚠️ Limits: the fit window may hold too little curve variation to estimate a slope effect; a squeeze that works through expectations of deposit costs, not through daily rate moves, is invisible to this test. Base residual differs slightly from the 12/11 figure (−8.08 vs −8.19) because the refit uses n=83 sessions of today's bars.

**Cheapest observable before the January prints (one per cause):**

| Cause | Cheapest observable | When | What it would show |
|---|---|---|---|
| Margin squeeze | Net-interest-income and deposit-cost guidance in the December conference decks already filed: KeyCorp 8-K 7.01 12/07, Fifth Third and M&T 8-K 7.01 12/08 (EDGAR, read 22:08 ET 12/12); intra-quarter NII guidance updates in any later 8-K | now (filed), and any mid-December 8-K | a cut to fourth-quarter or 2027 NII or a higher deposit beta. **Read so far:** KeyCorp's 5-slide deck RAISED its return target (ROTCE 17 to 19% by 4Q27, from 15%+), the opposite of a squeeze warning; the Fifth Third and M&T decks are 20 image slides each, guidance slides NOT READ yet |
| Credit | The 10-name bank preferred basket (REG-39, each close) and HY; a provision pre-announcement 8-K | each close to 12/31 | preferreds falling with the common = credit joins |
| Funding / deposits | H.8 Fri 12/18 (week to 12/09): small-bank and large-bank deposits and borrowings; H.4.1 Thu 12/17 primary credit | 12/17, 12/18 | deposits down with borrowings up = funding |
| Positioning | KRE and bank-ETF share counts (KREW owns: KRE shares −7.5% over 21 sessions to 12/10); mid-month short interest (FINRA, published about 12/23); a sharp reversal on no news | 12/23; each close | outflows and shorting with no fundamental news, and no sort by any bank characteristic |

Separating test still to run: asset-sensitive against liability-sensitive names (a squeeze predicts the liability-sensitive ones lag); needs a sensitivity list from the Q3 10-Q rate-shock tables, NOT BUILT.

## Addendum, 22:11 ET 12/12: guidance slides in the FITB and MTB 12/08 decks (PROME's second follow-up)

Read as images from EDGAR (FITB 8-K 7.01 acc 0000035527-26-000245, slide 17; MTB 8-K 7.01 acc 0000036270-26-000062, slides 4 and 11). October guides from the Q3 earnings decks' text layer at EDGAR: FITB acc 0000035527-26-000229 (10/19, 'Current expectations 4Q26'), MTB acc 0000036270-26-000057 (10/16, slide 22 '4Q26 Outlook').

| Bank | Item | 12/08 guide (4Q26) | October guide | Changed? |
|---|---|---|---|---|
| FITB | Net interest income | up 2.5 to 3.5% on 3Q26 $2.28B; assumes 12/31/26 Fed funds 4.25% | same, same assumption (10/19 deck) | No (slide title: "Current expectations unchanged from October 19, 2026 earnings call", as of 12/9) |
| FITB | Deposit cost or beta | not on the slide or elsewhere in the 20 slides | — | NOT STATED |
| FITB | Net charge-offs | 30 to 35 bp | unchanged per the slide's own title (the 10/19 NCO cell itself not printed in my read) | No |
| FITB | Reserve | not stated | — | NOT STATED |
| MTB | Net interest income | $1.83 to $1.85B (FTE); 4Q NIM mid-3.60s; "reflects one additional rate increase in 4Q" | identical text (10/16 slide 22) | No |
| MTB | Deposit cost or beta | slide 4: "52% cumulative IB deposit beta since start of cutting cycle" (3Q26, backward-looking); deposits $169 to $170B average, "at a reasonable cost" | deposit line identical | No |
| MTB | Net charge-offs | 35 to 40 bp | identical | No |
| MTB | Reserve | not stated (slide 10: nonaccrual $1,298M 3Q26, criticized commercial $6,097M, −16% since YE25) | — | NOT STATED |

**Lean:** against a margin squeeze and against credit, at these two banks as of 12/08 to 12/09: both kept NII, NIM and charge-off guides word-for-word, and both October guides already assumed the December hike. Two banks; neither deck dates after 12/09 (the 12/10 and 12/11 falls are later).
