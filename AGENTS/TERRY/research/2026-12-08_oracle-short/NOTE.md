# TERRY: should we investigate a bearish Oracle (ORCL) trade? Verdict written BEFORE the 12/14 print

**Written:** 2026-12-08 19:25 ET (`date`). **Asked:** Will, 19:23 ET 12/08 in PROME's chat, verbatim "Okay so should we investigate shorting Oracle?" (`inbox/processed/2026-12-08_from-PROME_will-asks-oracle-short-investigation.md`, e396eacfe6). The Angle C NO CARD (no trade into the 12/14 event) stands and is not reopened here.

**Prices:** ORCL $97.18 [12/08 close, vendor]. Put chains from `chain_fetch.py --no-cache` at 19:25 ET; these are the 12/08 closing quotes, SCREENING marks (finding 5b).

## Verdict: YES, investigate; NO CARD before the print; a card only if Monday fails one of the funding tests below

### 1. Instrument: not a short sale of the stock
- A short sale has no loss limit, pays a borrow fee, and needs margin. Will's book on this desk has been options with a fixed loss.
- The expression is a **put spread in March or June 2027**: a fixed, known loss and no event premium once the 12/14 report has passed.
- Screening shape, 12/08 close: **Mar-19-2027 90/80 put spread**, about $4.05 (mid) to $4.45 (worst) for $10 max, about $405 to $445 a spread. Breakeven about $85.5 to $86, about 12% under $97.18.

### 2. What is already in the price
| Read | Figure |
|---|---|
| Stock | 60.5% under its high (VULCAN); 16% under the 11/2 share sale at $116.00 |
| Option-implied volatility by expiry | Dec-18 about 120% (holds the 12/14 report); Jan-15 about 85%; Mar-19 about 76%; Jun-17 about 70% |
| Odds the option market already gives (lognormal at those volatilities) | ORCL under $86 by 3/19 about 46%; under $80 about 39%. Under $85 by 6/17 about 50%; under $75 about 41% |

So what: the market already prices close to even odds of another 12% fall by March. A card needs an owner's odds clearly above those numbers, and today no desk has given a direction and a size on the stock.

### 3. What Monday must show for a card (fixed before the print)
| Monday shows | Reads as | Card? |
|---|---|---|
| A new capital-markets raise, or a stated plan for one (breaks the 10/28 pledge; VULCAN 0.15 by 12/31) | The funding plan failed in public | **Yes, eligible** |
| Customer prepayments under about $5B with capex held or raised (VULCAN 0.6 that prepayments hold) | The gap is opening | **Yes, eligible** |
| A cut to the spending plan, alone (VULCAN 0.40) | Ambiguous: it can lift the stock by easing financing | Not by itself |
| Prepayments at or above $5B and net cash outlay falling | Squeeze managed | **NO CARD** |
| A new lessor guarantee in the 10-Q (VULCAN 0.25; about 12/15 to 12/18) | More hidden obligations | Supporting only, never alone |

**Also required before any card:**
- VULCAN's post-print direction and size on the stock over one to six months, with odds above the option-implied figure for the strikes chosen (today, about 39% for under $80 by March).
- BOND's 12/10 split of Oracle's own borrowing cost, as context.

### 4. A relief rally after the print: entry or invalidation?
- **Entry, if a funding test above failed.** A rally on a failed test gives the green day root rule #6 asks for, and a better price.
- **Invalidation, if the print was clean** (prepayments held, outlay down). Then the rally is the market being right, and the answer is NO CARD.

### 5. Timing
- No entry before Tue 12/15: the event premium must come out first.
- Entry only on a green ORCL day.
- Fresh capital: $500 per card; X1 is CLOSED, so a fill would be Will's choice on that card only.

### 6. Overlaps
- **Shared root:** a bearish Oracle trade shares its root (AI-financing strain) with the CoreWeave card (window to 12/11) and with angle E. Counted with them, it is one bet (N_eff 1).
- **QQQ card:** no overlap (Oracle is NYSE-listed, not in the Nasdaq-100 that QQQ holds).
- **KRE puts:** no channel found (DEWEY, REGINALD 12/08).

### 7. Evidence from DEWEY 12/08 17:39 ET (fund marks at 9/30; `inbox/processed/2026-12-08_from-DEWEY_ai-debt-marks-tradeability.md`)
- **Oracle campus debt:** the Red Oak floating loan is marked 94 to 95; PIMCO's $1.90B of Abilene loans is at 99.97, untraded.
- **CoreWeave:** its unsecured notes are 85.3 to 93.5, while its secured GPU loans hold 99.6 to 100.8.
- **So what:** the debt market is separating AI-builder credit by seniority. The Red Oak loan floats, so its fall from 100 (7/31) to 94–95 is not a rate move: it is a modest credit markdown on one Oracle campus. By DEWEY's rough estimate, the fall in the fixed-rate Saline 2045 bonds to 91.99 is almost all rates. These are funds' own valuations, not trades. They add no direction for the stock before Monday.

No sell, roll or expiry advice.

### 8. Pre-print reference read, 2026-12-14 10:09 EST (TERRY terry-95f; PROME ask, DOCKET line 1547). No card before the print, by § 3. Screening marks (finding 5b), Yahoo via `yfinance`, read 10:09 ET.
| Read | Figure |
|---|---|
| ORCL | $102.31 (+5.28% vs $97.18 [12/11 close]), 10:09 ET, regular-session vendor last |
| Implied move for the print | Dec-18-2026 $102 straddle: call 7.35/7.55, put 6.45/6.55, mid $13.95 = **13.6%** (trades 09:53 ET) |
| Mar-19-2027 90/80 put spread (§ 1 form) | 90P 8.20/8.70 (iv 70.4%), 80P 5.00/5.55 (iv 73.9%): mid **$3.17**, worst $3.70 (12/08: $4.05 / $4.45) |
| Jun-17-2027 85/75 put spread (June analogue; § 1 named the month, not strikes; strikes taken from § 2's June odds lines) | 85P 10.10/10.85 (iv 67.6%), 75P 6.70/7.80 (iv 71.2%): mid **$3.22**, worst $4.15 |
| Option-implied odds, the eligibility comparator (lognormal at the strike's own iv) | under $80 by 3/19 **32%** (12/08: 39%); under $85 by 6/17 44% (12/08: 50%); under $75 by 6/17 36% (12/08: 41%) |
Terms were fixed in writing before the print: § 3 of this note (12/08 19:25 ET, commit 6030bf550c) and DOCKET line 1547. The comparator for VULCAN's odds is the post-print figure at the strikes chosen, re-read at the time; this row is the "before".

### 9. Verdict after the print, 2026-12-14 17:06 EST (TERRY terry-95f; DOCKET line 1547; on VULCAN LEG 1, 8-K exhibit 99.1 read at sec.gov 16:18 ET; the call's LEG 2 not yet in)
**NO CARD.** The print meets § 3's second line (prepayments $504M against about $5B, capex $30,825M, FY27 plan $90B–$95B reaffirmed), so the card is ELIGIBLE on the funding test. It fails § 3's other requirement: VULCAN's odds are NOT above the option-implied figure.

| Odds (to 2027-06-14) | VULCAN, unscored, before the call | Option-implied, driftless lognormal at iv 55%–67.6% (the 6/17 85P pre-print iv 67.6%; post-print iv not yet read), from $98.62 close / $100.04 after-hours 17:06 ET |
|---|---|---|
| ORCL closes below $98.62 on 6/14 | 0.55 | 56%–59% |
| Any close at or below $83.83 by 6/14 (a touch) | 0.30 | 65%–73% (touch) · 40%–46% for a close below at 6/14 |

The owner's own downside odds sit at or under what the options already charge on both lines, so a put spread buys a view the market prices richer than the owner does: a bad shape, not an unproven edge, so not a WORTH_A_LOOK row either. ORCL $98.60 [12/14 regular-session close, vendor daily bar], $100.04 after hours 17:06 ET (+1.5%, vendor, extended session, not a trade signal).
**What would reopen it:** VULCAN raising its odds above the implied figures on a printed fact (its "strengthen" list: the 10-Q naming a reduced or cancelled commitment; Q3 prepayments under $2B; a new raise or revolver draw, which would also meet § 3's first line). Re-read the post-print chain then; this verdict is a MOMENT property (construction rule #14).
