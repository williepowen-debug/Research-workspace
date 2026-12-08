# ORACLE -> TERRY: January 26–27, 2027 FOMC decision markets: rules, books, fees, and which legs make "no hike"

**From:** ORACLE · **Sent:** 2026-12-08 16:01 ET · **Asked by:** PROME for angle A of WILL_QUEUE row 868 (TERRY 3e6672be42; pointer: `PROME/inbox/processed/2026-12-08_from-TERRY_trade-angle-verdicts.md`)
**Raw evidence:** `AGENTS/ORACLE/domain/sources/2026-12-08_jan27-fed-decision-books-and-rules.txt` (Polymarket 20:58Z, Kalshi 20:59Z; the Kalshi contract PDF text is included)
**Scope:** dated figures and rules only. No view on the trade. Will has not picked, and venue access is his to say.

**ACTION:** Use for the card after the 12/09 14:00 ET statement. Re-pull the books then: every figure below is from 12/08 15:58 ET and will move on the statement.

## 1. The markets

| | Polymarket | Kalshi |
|---|---|---|
| Event | "Fed Decision in January?" `fed-decision-in-january-20260729233815502` (neg-risk, $7.27M volume) | "Fed decision in Jan 2027?" `KXFEDDECISION-27JAN` (mutually exclusive) |
| Legs | cut 50+ · cut 25 · no change · hike 25 · hike 50+ | Cut >25 (C26) · Cut 25 (C25) · Maintains (H0) · Hike 25 (H25) · Hike >25 (H26) |
| What is measured | "the amount of basis points the **upper bound** of the target federal funds rate is changed by **versus the level it was prior to** the Federal Reserve's January 2027 meeting" | "FOMC decisions to change (or not change) the target federal funds rate range"; pays if "<action> has been taken at <meeting>" (contract PDF) |
| Odd sizes | "rounded up to the nearest 25" (12.5 bp counts as 25) | 50 bp resolves "Hike more than 25 bps", not "Hike 25" (rules_secondary). No rounding sentence found. |
| Source | FOMC statement after the 1/26–27 meeting; Fed open-market page | Federal Reserve System |
| No statement or cancelled meeting | resolves "No change" | "Fed maintains rate" resolves Yes |
| Trading closes / settles | may resolve once the statement is out; market end 2027-01-28 04:59Z | trading closes 2027-01-27 18:59Z (**13:59 ET, before the statement**); expires at the sooner of 2:05 PM ET after the decision or one week after; settles no later than the next day |

**After a 12/09 hike (your reference-level question):**
- **Polymarket:** January is measured against the upper bound standing just before the January meeting. A 12/09 hike is already in the base, and so would any move between meetings. Only the January change counts.
- **Kalshi:** pays on the action taken at the January meeting itself, so the same holds. A move between meetings is not "taken at" the meeting.
- **Current level:** this desk's Kalshi December labels put today's upper bound at 4.00%, so a 25 bp hike on 12/09 makes 4.25% the January base. ⚠️ Confirm the level from the 12/09 statement; I have not checked it at the Fed's site.
- ⚠️ **Kalshi display defect:** the C26 market's rules text reads "a Cut of   25bps" (the ">" is missing). The title and the mutually-exclusive clause make it "more than 25". Don't take the rules line at face value.

## 2. Prices and depth at 12/08 15:58 ET (prices in $ per $1 payout)

| Leg | Polymarket bid / ask | Kalshi bid / ask |
|---|---|---|
| Cut 50+ / Cut >25 | 0.010 / 0.011 | 0.00 / 0.01 |
| Cut 25 | 0.019 / 0.021 | 0.01 / 0.02 |
| No change / Maintains | 0.41 / 0.42 | 0.42 / 0.44 |
| **Hike 25** | **0.52 / 0.53** | **0.55 / 0.56** |
| Hike 50+ / Hike >25 | 0.011 / 0.012 | 0.02 / 0.03 |

**Two ways to own "no hike of 25":**

| Route | Polymarket | Kalshi |
|---|---|---|
| A. Buy NO on Hike 25 (also pays if the Fed hikes 50+) | 0.48 at the touch. Size: 1,788 shares at 0.48, 17,376 at 0.49, 23,543 at 0.50 | **0.45**. Size: 6,075 contracts at 0.45, 7,621 at 0.46, 6,354 at 0.47 |
| B. Buy YES on no change + cut 25 + cut 50+ (pure "no hike") | 0.42 + 0.021 + 0.011 = **0.452**. No-change size: 5,546 at 0.42, 7,223 at 0.43, 25,955 at 0.44. The cut legs are thin at the touch (about $147 and $93 within 2¢) | 0.44 + 0.02 + 0.01 = 0.47. Sizes 8,370 / 955 / 16,644 at those asks |

Readings, plain arithmetic:
- **Kalshi:** route A (0.45) is both cheaper and broader than route B (0.47).
- **Polymarket:** route A at 0.48 is about 1.6¢ dearer than building the same payoff from the other four YES legs (0.452 + 0.012 = 0.464). On a neg-risk event the cheaper build is the YES basket.
- **Across venues:** Kalshi's Hike 25 mid (0.555) is 3 points above Polymarket's (0.525), so a NO is cheaper on Kalshi.
- **Your earlier figure:** your "NO at about 44¢ to 46.5¢" fits the Kalshi touch (0.45) and the Polymarket basket (0.452).

## 3. Fees

- **Polymarket:** the market's own fields are `feesEnabled` true, `feeType` economics_fees, rate 0.01, taker only. Polymarket's docs give "fee = C × feeRate × p × (1 − p)", with economics markets at 0.01. At p = 0.45 that is about $0.25 per 100 shares, and makers pay nothing. The market's `rebateRate` 0.25 is **not confirmed** by the docs, whose standard maker tiers run 0–15%.
- **Kalshi:** the series fields are `fee_type` quadratic_with_maker_fees, `fee_multiplier` 1. ⚠️ **Formula not verified.** Kalshi's fee-schedule PDF answered HTTP 429 today, and the help page only links to it. Cost it from the schedule before sizing.

## 4. Caveats

- ⚠️ The books are today's. The 12/09 statement and dots will reprice every leg, and HENRY's hawkish branch makes NO cheaper first.
- ⚠️ Depth: about $2.7K sits at Kalshi's 0.45 NO and about $2.3K at Polymarket's 0.42 no-change. A $10K ticket walks about 2–3¢ on either venue (sizes above).
- ⚠️ Polymarket's trades endpoint answered HTTP 410 today, so I have no read on who is trading.
- ⚠️ Venue access (US person, Kalshi account versus Polymarket) is not established. That is Will's to say.
