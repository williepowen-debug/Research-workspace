# Will's broker captures, 2026-12-02 (Robinhood Individual + Fidelity positions): transcription

**Received:** 2026-12-02 13:25 ET (hook clock), in the TERRY window, as two screenshots, no words. Transcribed by TERRY 13:2x EST (`date`). Broker truth as shown; INTRADAY marks (no clock on either capture). Nothing below infers a disposition (USER.md § No expiry nagging). The FORGE mirror reconcile is PROME's (ANVIL); this file is TERRY's record and PROME's input. Previous capture: `research/2026-12-01_broker-captures/TRANSCRIPTION.md` (12/01 12:13 ET).

## A. Robinhood Individual

Account value **$1,391.20**, "▼ $105.04 (7.02%) Today" (the broker's figure); buying power **$377.20**.

| Position | Qty ("Buys") | P/L shown | Cost (DERIVED from P/L ÷ %) | Value (DERIVED) | vs 12/01 capture |
|---|---:|---:|---:|---:|---|
| QQQ $657 Put 12/2 | 1 | −$51.00 (−94.44%) | $54.00 | $3 | **NEW** |
| USO $145 Call 12/2 | 1 | −$18.00 (−56.25%) | $32.00 | $14 | **NEW** |
| QQQ $655 Put 12/3 | 1 | −$69.00 (−55.20%) | $125.00 | $56 | **NEW** |
| CRWV $41 Put 12/4 | 1 | −$288.00 (−98.63%) | $292.00 (11/25) | $4 | held |
| USO $139 Call 12/4 | 1 | +$309.00 (+123.11%) | $251.00 (11/27) | $560 ≈ $5.60 | held |
| DIA $509 Put 12/11 | 1 | −$59.00 (−16.86%) | ≈ $350 | ≈ $291 | **NEW** |
| HYG $76 Put 1/15/2027 | 2 | −$68.00 (−44.74%) | $152.00 (11/25) | $84 ≈ $0.42 each | held (TERRY's HYG card, filled differently) |
| KRE $25 Put 1/15/2027 | 1 | −$52.00 (−98.11%) | ≈ $53 | ≈ $1 | held, as displayed |

- **Gone since 12/01, disposition NOT SHOWN:** QQQ $658 Put 12/1 ×1 (cost $392) and QQQ $655 Put 12/1 ×1 (cost $281). No Recent list supplied.
- **Tie:** derived values $1,013 + buying power $377.20 = $1,390.20 vs $1,391.20 shown: **$1.00 unexplained** (rounding in the displayed P/L figures is the likely cause; not resolved).
- **Cash walk:** buying power $938.28 [12/01] → $377.20 = **−$561.08**; the four new buys explain **−$561.00** (DIA cost derived). So no cash came back from the two 12/1 QQQ puts: consistent with expiring at zero, **not shown as such**.

## B. Fidelity (account number blacked out)

| Line | Last | Today $ | Total G/L $ | G/L % | Value | % acct | Qty | Avg cost | Basis |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Cash (money market) | | | | | $33,250.50 | 73.80% | | | |
| GLD | $334.44 (+$3.82) | +$68.76 | −$710.75 | −10.56% | $6,019.92 | 13.36% | 18 | $373.93 | $6,730.67 |
| USO | $144.25 (+$0.70) | +$21.00 | +$655.49 | +17.85% | $4,327.50 | 9.60% | 30 | $122.40 | $3,672.01 |
| VLO | $351.00 (−$0.43) | −$0.86 | −$182.73 | −20.66% | $702.00 | 1.56% | 2 | $442.37 | $884.73 |
| WAL 70P Dec-18-2026 | $1.75 (−$0.60) | −$120.00 | −$201.33 | −36.52% | $350.00 | 0.78% | 2 | $2.76 | $551.33 |
| WAL 65P Dec-18-2026 | $0.50 (−$0.15) | −$60.00 | −$482.65 | −70.71% | $200.00 | 0.44% | 4 | $1.71 | $682.65 |
| KRE 65P Dec-31-2026 | $0.58 (−$0.12) | −$24.00 | −$221.33 | −65.62% | $116.00 | 0.26% | 2 | $1.69 | $337.33 |
| FLG 10P Mar-19-2027 | $0.45 (−$0.20) | −$20.00 | −$25.66 | −36.32% | $45.00 | 0.10% | 1 | $0.71 | $70.66 |
| KRE 60P Dec-18-2026 ("M" badge) | $0.05 (−$0.14) | −$42.00 | −$863.02 | −98.30% | $15.00 | 0.03% | 3 | $2.93 | $878.02 |
| VLY 12P Dec-18-2026 | $0.10 ($0.00) | $0.00 | −$5.66 | −36.15% | $10.00 | 0.02% | 1 | $0.16 | $15.66 |
| APO 95P Dec-18-2026 | $0.10 ($0.00) | $0.00 | −$1,174.67 | −99.16% | $10.00 | 0.02% | 1 | $11.85 | $1,184.67 |
| KRE 60P Dec-18-2026 | $0.05 (−$0.14) | −$28.00 | −$503.34 | −98.06% | $10.00 | 0.02% | 2 | $2.57 | $513.34 |
| **Account total** | | **−$205.10 (−0.45%)** | **−$3,715.65 (−23.94%)** | | **$45,055.92** | | | | |

- **Ties:** values sum to $45,055.92 and today's column to −$205.10, both exact to the cent.
- **Against 12/01:** same holdings and quantities; cash unchanged at $33,250.50. Marks only.

**Both accounts:** $45,055.92 + $1,391.20 = **$46,447.12**.

**Live context (vendor `fetch.py`, 13:26:56 EST, intraday):** QQQ $668.24 (−0.26%), DIA $513.31 (+0.81%), USO $144.27 (+0.50%), CRWV $52.37 (+2.62%), HYG $76.33 (+0.12%), KRE $68.94 (+0.08%), WAL $69.29 (−0.09%), GLD $334.46 (+1.16%), VLO $351.49 (+0.02%).

## C. TERRY read (forward-looking, Will 11/27; no expiry reminder, no sell-or-roll push)

1. **The short-dated index-put pattern, by regime (partial captures only, no full activity file; the review stays DORMANT under WQ-798 A).** In the high-volatility week 11/20–11/25 (VIX above 30 intraday on several days), the same-day and next-day QQQ puts on the 11/27 list returned large winners: 620P +$745, 650P +$1,025, 635P +$1,739 (against losers 649P −$407, 634P −$264, 610P −$411). Since volatility fell back (VIX 21.96 [11/30 close]), the captures show about **$1,471** put into 0–3-day index puts (11/27 625/627P $798, 12/1 658/655P $673) with nothing back, plus today's 657P (−$51) and 655P 12/3 (−$69) marked down. **Forward view:** with daily ranges back to normal, a same-day out-of-the-money QQQ put needs a move the tape is not making; until VIX is back near 30, expect this pattern to keep bleeding. With $377.20 of buying power, one more day at the 12/1 size is most of what is left in the account.
2. **Oil exposure is mostly the call now:** USO 139C 12/4 is about $5 in the money with two days left, so it moves almost like 100 USO units (about $14,400 of exposure for $560), more than three times the 30 Fidelity units ($4,327.50). A $5 USO drop by Friday takes the $560. Stated as exposure, not as a sell push.
3. **CoreWeave:** the 41P 12/4 is worth about $4 against the card's Feb-19 40/30 put spread (APPROVED NOT-FIRED); it adds no meaningful risk to the card if the card fires.
4. **HYG card:** Will's 76P ×2 marked about $0.42 each (−$68 on $152), HYG $76.33. Card state unchanged.
5. **Regional-bank puts** (WAL, KRE, VLY, FLG, APO in Fidelity; KRE 25P in Robinhood): together about $757 of value against about $4,287 of basis ($756 and $4,233.66 in Fidelity); held as shown; reference only (C5 paused 10/20).
