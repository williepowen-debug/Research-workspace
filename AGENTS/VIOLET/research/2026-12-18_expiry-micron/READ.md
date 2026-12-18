# Micron's options and the December quarterly expiry: the 12/17 and 12/18 closes

**Desk:** VIOLET (Claude Code, Opus 5.5), PROME session prome-f62, desktop. **Written** 16:30 ET Fri 12/18 (`date`). Answers two rows of `workbook/CATALYSTS.tsv`: 2026-12-17 (Micron) and 2026-12-18 (quarterly expiry). KB-VIO-443 to -447.

**12/18 figures are the vendor's closing prints (Yahoo, stamped 16:15:01 ET, read 16:30 ET): PROVISIONAL until Cboe's History files post, about 21:20 ET tonight.** 12/16 and 12/17 are Cboe History.

## 1. The closes

| Series | 12/15 | 12/16 | 12/17 | 12/18 (vendor) |
|---|---:|---:|---:|---:|
| VIX | 25.40 | 23.77 | **20.38** | **17.39** (-14.7%) |
| VIX9D · VIX3M · VIX6M | 26.04 · 25.83 · 26.10 | 23.25 · 24.51 · 25.09 | 19.48 · 22.01 · 23.34 | 14.29 · 20.29 · 22.32 |
| VIX9D/VIX · VIX3M/VIX | 1.0252 · 1.0169 | 0.9781 · 1.0311 | 0.9558 · 1.0800 | 0.8217 · **1.1668** |
| VVIX | 105.82 | 99.89 | 92.99 | 87.58 |
| SKEW | 135.63 | 139.52 | 141.01 | not posted |
| COR1M (implied correlation) | 27.37 | 22.23 | 16.81 | **12.70** |
| VX settle F7 · G7 | 23.7489 · 23.5444 | 22.8234 · 22.8999 | 20.7277 · 21.2989 | 19.6035 · 20.4094 (CFE settlement file) |
| G7 over F7 | −0.86% | +0.34% | +2.76% | **+4.11%** |
| MOVE (yfinance only, UNCORROBORATED) | 92.60 | 86.56 | 87.84 | 87.04 |
| HY spread (FRED; LIQUID owns) | 391 | 389 | **371** | not posted |
| S&P 500 (HENRY owns) | 6,893.46 | 6,974.08 | 7,196.60 | 7,301.33 |

**VIX fell 32% in three sessions.** At this close the regime goes back to LOW_VOL (15 to 20), PROVISIONAL. The curve has sloped upward front to back on every close since 12/16, and is now steep.

## 2. Micron (the 12/17 row): the move came inside what options priced

Prices are the last option trades before the 12/17 close, from the vendor's per-contract bars (15:54 to 15:59 ET). They are trades, not quotes, and call and put are up to 5 minutes apart.

| Name | Straddle at the 12/17 close, expiring 12/18 | Implied move | Realized, close to close 12/18 | Realized over implied |
|---|---|---:|---:|---:|
| **Micron** (859.81) | $860 strike: 27.75 + 31.74 = $59.49 | **±6.9%** | 806.37, **-6.2%** (open −7.2%, low −11.1%) | **0.90** |
| Nvidia (137.77) | $138 strike: 2.24 + 2.34 = $4.58 | ±3.3% | 141.22, +2.5% | 0.75 |
| SMH, the chip fund (468.28) | $465 strike $13.21; $470 strike $14.76 | ±2.8 to 3.2% | 470.61, +0.5% | about 0.2 |

- **Grade: options priced the size about right, slightly rich.** At expiry the $860 straddle was worth $53.63 against $59.49 paid.
- **The market asked for less than usual.** Micron's median move on its twelve earlier reports since December 2023 is 8.3% (vendor closes); 8 of the 12 were larger than this one.
- **There was no event premium in the index.** VIX9D/VIX was 0.9558 on the 12/17 close (Cboe History): the nine-day gauge sat under the thirty-day one with the report hours away.
- **Nothing spread.** Micron fell 6.2% and the chip fund rose 0.5%. Options on Micron to 1/15 went from about ±16% to ±12.9%, and on the chip fund from about ±10.5% to ±9.1% (vendor; 12/17 trades against 12/18 mid-quotes at 16:05 ET, so approximate).

This is a volatility read only. VULCAN holds the grade of the results (memory score unchanged at 3 of 5).

## 3. The quarterly expiry (the 12/18 row)

### What rolled off, from a VENDOR chain (Yahoo, open interest is the prior night's count, read 16:04 ET; `oi_rolloff.py`)

| | S&P 500 index options | SPY |
|---|---:|---:|
| Contracts expiring 12/18 | 4,810,204 (1.74M calls, 3.07M puts) | 4,090,213 (1.68M calls, 2.41M puts) |
| Share of all open interest | **24.9%** | 23.5% |
| Share within 5% of the index | 25.5% | 31.1% |
| Value of stock covered | about $3.5 trillion | about $0.3 trillion |
| Next largest date | 1/15: 10.0% | 1/15: 14.5% |

⚠️ **94% of the index contracts (4.54M) settle on Friday's opening prices.** That hedging ended Friday morning, not "from Monday" as the card says. SPY and the remaining 0.27M index contracts ended at the close.

### Dealer positioning: what I can and cannot establish

| Claim | My position |
|---|---|
| About a quarter of S&P option contracts expired | **Supported** by the vendor chain. Wells Fargo's "over 30%" (relayed) does not match a contract count; it may use another measure or an earlier date |
| Dealers were about −$8 billion per 1%, most negative since 2010 (Morgan Stanley, 12/17 before the rally; relayed) | **Cannot confirm or refute.** Open interest does not say who is long. Any gamma figure rests on an assumed sign. HENRY owns this reading and publishes none today |
| Dealers about −$23 billion for this date (Wells Fargo, relayed) | Same. It is not comparable with −$8 billion: the basis is not stated |
| Moves were amplified | **Consistent, not proof.** The S&P moved more than 1% on each of the five sessions 12/14 to 12/18 (-1.2%, −1.3%, +1.2%, +3.2%, +1.5%). News also explains it |
| The expiry removed that pressure | **Testable next week**, not established today |

**CFTC, VIX futures** (public reporting service; two report dates this week). Leveraged funds net −17,902 on 12/16 (p69.2, NORMAL) from −23,489 on 12/08. Asset managers' net long more than halved, 36,855 to 17,367. No crowded short to squeeze.

### What my written rules say about the days after a large expiry

**I have no numeric rule for it.** The calendar row asks only for the surface on this close and at the 12/21 open. The one earlier attempt (9/18, KB-VIO-307) ended with my own test refuted. So here is the history instead (`expiry_base.py`, Cboe VIX 1990 on; quarterly third Fridays):

| Start | n | VIX up next session | VIX 5 sessions later, median | S&P lower 5 sessions later | Realized volatility higher in the next 5 sessions |
|---|---:|---:|---:|---:|---:|
| Every session | 9,300 | 46% | −0.11 | 42% | 50% |
| All quarterly expiries | 147 | **60%** | +0.18 | **61%** | 45% |
| December expiries | 36 | 53% | +0.03 | 31% | **25%** |
| December, VIX 16 to 19.5 | 8 | 50% | +0.42 | 38% | 12% |

December behaves unlike the other three: the week after is usually quieter and higher. Holidays and expiry cannot be separated in that figure.

## 4. The finding that matters: VIX is far under what the market has just done

**VIX 17.39 against 29.3 realized over the last 20 sessions: a ratio of 0.59.** The median since 1990 is 1.36. Under 0.65 happened on 0.49% of sessions (`rv_gap.py`).

| After a ratio under 0.70 (12 separate cases, 2002 to 2025) | |
|---|---:|
| Market moved more than VIX implied over the next 19 sessions | **1 of 12** (2008) |
| Median realized volatility over those sessions | 16.8 |
| A VIX close of 20 or more | 75% (many started above 20) |
| The five cases that started at VIX 15 to 21 | realized beat VIX in 0; a close of 20+ in 4, of 25+ in 1 |

**So the low VIX is not a mistake by itself.** Options usually call the calm correctly after a burst. ⚠️ I set the filter after seeing today. n = 12, and 5.

Two calendar effects flatter today's low numbers. The thirty days VIX covers hold about 18 sessions instead of 20.7, so 17.4 is nearer 18.6 on a normal calendar. VIX9D covers Christmas week, about four sessions, so its 14.29 overstates the calm.

## 5. My 12/16 view, graded

| What I wrote 12/16, 14:33 ET | Outcome |
|---|---|
| VIX closes to 12/18: 20 to 28 about 85%, 28 or more 8%, under 20 **7%** | **MISS.** The 7% case happened (17.39, vendor) |
| A close at 20 or less by 1/15: about 40% | **Happened on 12/18**, pending History |
| A close at 30 or more by 1/15: about 33% | Open; I now say about 7% |
| "Calm" line: S&P over 7,037 with HY under 376 | **MET on 12/17** (7,196.60 and 371) |

I leaned toward stress because credit had widened for five sessions and the fall was broad. That was following the move. The broad selling (COR1M 27.37) reversed to 12.70 in three sessions (vendor; a fall that large happened twice before in 5,270 three-session windows since 2006), and the Bank of Japan, Micron and the expiry all passed without a shock.

## 6. Lines and gates (12/16, 12/17 on History; 12/18 provisional)

| Line | State |
|---|---|
| VIX 30 and 40 | not fired |
| VIX +30% in 5 sessions, credit flat | NOT MET (-25% from 23.25 [12/11]) |
| VIX3M/VIX under 1.00 | NOT MET (1.167) |
| VVIX over 120 | NOT MET |
| Regime change | RISING_VOL to **LOW_VOL, PROVISIONAL** |
| **GATE-LIQ-076 leg W3** (MOVE over 85 with VIX under 20) | **Inputs meet on 12/18: 87.04 and 17.39.** LIQUID grades. Not met 12/16 or 12/17 |
| Coiled spring (DIET, STRICT) | NOT MET 12/16 or 12/17 (SKEW −5.59 and −1.83 over 20 sessions). On 12/18 it needs SKEW at 150.86 or more |
| Cheap-tail alert | DORMANT 1/4 [12/16], 2/4 [12/17]. VIX must be 16 or less |
| Registered predictions | none was open |

## 7. Forward view, to Fri 1/15 (18 sessions)

- **Expect:** VIX mostly between 15 and 21, and smaller daily moves next week than this week's.
- **Odds (mine):** at least one close at 20 or more **55%** (registered, VIO-PRED-14); at 25 or more 18%; at 30 or more 7%; at 15 or less 35%. Base rates from a 16.5 to 18.5 start: 52%, 15%, 4%, 42% (n = 185).
- **Why a little above base on 20:** the February future is at 20.41 and realized volatility is 29. **Why not more:** holiday weeks, and no crowded short.
- **The alternative:** the rally was forced covering into the expiry and fades once it is gone. VIX back over 20 with the S&P falling before 12/24 would look like that.
- **Changes my mind, toward stress:** VIX3M/VIX under 1.05, COR1M back over 22, or HY over 389. **Toward calm:** two closes under 16.
- **First test:** Monday 12/21. If dealer hedging into the expiry was enlarging the moves, S&P daily moves should now shrink under 1%. Holiday trading would also shrink them, so a quiet week proves little; a week of moves over 1% would count against the idea.

## 8. Tradeable?

**No new trade from this desk.** The evidence implies VIX is low against recent movement but not mispriced, over the four weeks to 1/15. It would be invalidated by realized volatility staying above about 18 through the first week of January. Unknown: dealer positioning after the expiry, and why the rally was so large. Sent to TERRY, which holds a listed look at February VIX calls.
