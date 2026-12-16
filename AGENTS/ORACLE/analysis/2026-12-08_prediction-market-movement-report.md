# Prediction-market movement report, Tue 2026-12-08

**Author:** ORACLE · **Asked by:** Will, 14:29 ET · **Data:** Polymarket and Kalshi context pull at about 19:25Z (14:25 ET), plus the day's 15:15Z graded read. Stock and crypto prices are Yahoo last trades.
**Evidence:** `domain/sources/2026-12-08_movement-report-evidence.txt` (every tracked market's 4-hour, 3-day, 7-day and 30-day move) · `domain/sources/2026-12-08_sweep-movers-coverage-btc-ladder.txt` (the untracked-market sweep).
**Status of these figures:** under letter O3 the 10:15 ET pull is today's read. Everything later is context, and tomorrow's 10:15 ET read is the next graded one.

> ⚠️ **CORRECTED 2026-12-16 (KB-ORC-236, KB-ORC-237): do not use section 1's rule reading.** The contract lists SIX conditions, not eight (the five suppliers are one); the peak is Nasdaq's daily HIGH, so the lines are NVDA 121.685 and SOXX 131.19; SMCI counts (venue clarification, 12/11). SOXX had already closed under its line on 11/20. The contract RESOLVED YES on 12/16. The text below is kept as written on 12/08.

## The story in five lines

1. **Markets are pricing a crash in AI stocks and in crypto, but no credit accident.** The AI-downturn market is 35.9, up 24.7 points in a week. Bitcoin below $40,000 is 36.0. Strategy (MicroStrategy) bankruptcy is 2.1, a stablecoin break 1.1 to 3.5, a bank bailout 3.0, and a 2026 recession 1.9.
2. **No Fed rescue is priced.** A December hike is 98, a January hike 53.5 to 56, and a January cut of any size about 2.5 (25bp 1.4, 50bp or more 1.1). The crowd sees inflation (November CPI is priced around 3.6% year on year) beating the market selloff.
3. **The AI-downturn market's price depends on how its rules are read, not on news.** Its three-of-eight trigger list is closer to firing than the price suggests under one reading, and far further under the other. Details below. This is today's most important finding.
4. **Iran odds are internally consistent.** Every date ladder is in order. The crowd expects a political end to the blockade (38.5 by 3/31/27) well before ships move normally through Hormuz (15.0 by 6/30/27).
5. **Most inconsistencies I found turn out to have explanations.** The real ones are a deep Bitcoin tail that looks expensive, one broken thin market, and the AI rules question.

## 1. AI downturn: two condition closes away, or a long way off (most important)

Polymarket "AI bubble burst in 2026?" (`ai-industry-downturn-by-december-31-2026-857`) resolves YES once **three of eight listed events** occur "within 90 days of" the market's timeframe.

| Moment | Price | Basis |
|---|---|---|
| 12/06 19:20Z | 16.85 | CLOB (KB-ORC-209) |
| 12/07 14:40Z, Nvidia's −7% open | 45.95 high | CLOB |
| **12/08 15:15Z, the graded read** | **26.3** | first pull of the ET date |
| 12/08 17:00Z (noon ET) | 35.5 | CLOB hourly; Nvidia flat, 129 to 131 all day |
| 12/08 19:25Z | 35.9 | context pull; liquidity $31.2K, $30.5K traded in 24h |

Distance of each stock trigger, Yahoo daily closes (all-time high taken from the full Yahoo history), 12/08 about 14:30 ET:

| Trigger in the rules | Now | All-time-high close | Drawdown | Trigger level | Still needed |
|---|---|---|---|---|---|
| NVDA down 50% | 130.64 | 239.24 (10/06/26) | −45.4% | 119.62 | **−8.4%** |
| SOXX down 40% | 131.16 | 218.34 (6/22/26) | −39.9% | 131.00 | **−0.1%** (printed 130.99 intraday) |
| SMCI down 50% (one of the five "hardware supplier" names) | 22.15 | 118.81 (3/13/24) | **−81.4%** | 59.40 | **already met, under one reading** |
| TSM / ASML / AVGO / ANET down 50% | — | — | −30% / −33% / −36% / −11% | — | −28% / −26% / −22% / −44% |
| OpenAI or Anthropic bankrupt, OpenAI acquired, H100 rental at $1 for 5 days | — | — | — | — | not met; OpenAI acquired before 2027 is 0.1 |

**The inconsistency.** Suppose SMCI's 2024 collapse counts (it "is down 50%" today). Then SOXX is at its line, and YES needs one more Nvidia close below $119.62 by year-end. A plain volatility model gives that about 75%: 16 sessions, Nvidia's 30-day realized volatility at 107%, a touch not a close, so this is an upper bound. Now suppose SMCI's drop happened outside the 90-day window and doesn't count. Then a third trigger needs TSM, ASML or AVGO to fall another 22% to 28%, or an AI lab to fail, and YES is a few percent. **At 35.9 the crowd is pricing the rules question about as much as the market itself.** The noon jump came with Nvidia flat and SOXX touching its line. That fits traders working the rule mechanics, not news.

**Caveats (read before using):**
- ⚠️ **The rules are ambiguous.** "Within 90 days of this market's specified timeframe" can be read either way on SMCI. "All-time high" may mean the intraday high; if so the SOXX line is higher and already crossed. Polymarket's resolver (UMA) decides, not us.
- ⚠️ **I could not see who traded.** Polymarket's trades endpoint answered HTTP 410 (Gone) today, so I can't say whether one wallet made the noon move.
- ⚠️ **The volatility model is a sanity check, not a price.** It assumes normal moves and no drift.
- ⚠️ **This is a later pull (context).** The VX bands (VX-ORC-06/07) are graded on tomorrow's 10:15 ET read, not on 35.9.

So what: the AI-downturn line is no longer a sentiment gauge. It is a bet on how a resolver reads one sentence, plus Nvidia's next 8%. Desks citing it as "the crowd's AI-crash odds" should stop. Its useful content is the stock distances in the table above. Routed to TERRY for a tradeability read, and to BROCK and VULCAN as context.

## 2. Crypto: the crash is priced fairly, the deep tail looks rich, contagion isn't priced

| Market (Polymarket, touch by 12/31/26) | 12:20 ET | 14:25 ET | Simple model* | Read |
|---|---|---|---|---|
| Bitcoin dips to $40,000 | 44.8 | 36.0 | ~39% | fair; follows spot (BTC 46.5K to 47.5K) |
| Bitcoin dips to $30,000 | 10.0 | 10.0 | ~2% | **rich**: a fat-tail premium the model can't see |
| Strategy bankrupt before 2027 | 2.1 | 2.1 | — | flat while its stock fell 62% from its high |
| USDC depeg by 12/31 | 1.1 | — | — | flat |

\*30-day realized volatility 80% annualized, 23 days, zero drift, reflection formula. It understates jumps, so "rich" means "pays for jumps", not "wrong".

Already routed this morning (KB-ORC-212). TERRY answered NO CARD. The ownership question is Will's, as queue row 864.

## 3. Fed: hikes priced into a selloff, both venues agree

| Question | Polymarket | Kalshi | 30-day move |
|---|---|---|---|
| December hike of 25bp (decision tomorrow 14:00 ET) | 98.0 | 98 (>4.00%) | +21.6 |
| December hike of 50bp or more | 0.8 | 2 (>4.25%) | — |
| January 2027 hike of 25bp | 53.5 | 56 | +0.0 (7-day) |
| January 2027 no change | 43.5 | — | +2.0 (7-day) |
| January 2027 cut | ~1.4 to 2.5 total | — | — |
| 10-year Treasury yield reaches 5.4% before 2027 | 4.5 | — | 10-year at 5.00% |

The 30-day swing from hold to hike happened in November. This week the January leg is steady. **So what:** with AI stocks off 45% and Bitcoin off 43%, the crowd still gives a January cut about 1 in 40. Any credit wobble would hit a market with no rescue priced. That is a pattern to watch, not a forecast. The December read of record and the futures cross-check are this morning's (VX-ORC-12), graded at tomorrow's statement.

## 4. Iran: consistent ladders, politics ahead of ships

| Ladder | Values (14:25 ET) | Check |
|---|---|---|
| No US strike continues through 12/15, 12/31, 1/31/27 | 71.5 · 35.5 · 22.0 | falling with time ✔ |
| 14-day pause begins by 11/30 (end date passed, still open) and by 12/31 | 87.9 · 92.5 | 87.9 is above no-strike-through-12/15 (71.5), as it should be: its 14-day window ends by about 12/14 ✔ |
| US announces the blockade has ended, by 12/31 and by 3/31/27 | 7.4 · 38.5 | — |
| Hormuz traffic back to normal, by 12/31, 1/31/27, 6/30/27 | 1.1 · 3.5 · 15.0 (6/30 leg −5.5 in 7 days) | — |
| US diplomatic meeting with Iran by 12/31 | 5.5 (−5.0 in 7 days) | diplomacy drifting away (combo diplomacy-drift) |

**Pattern:** the crowd gives about 2-in-5 odds the blockade is declared over by March but only 15% that ships move normally by June. That is the disruption-not-supply split this desk tracks. Oil agrees: WTI at $82.08 and Kalshi WTI above $115 by year-end at 2.0. ⚠️ The derived disruption-versus-supply series has had no rows since 11/30. Its monthly $110 WTI leg ended, and the January leg is owed (SCRATCH, about 12/25).

## 5. Other moves worth a line

| Item | Read | Note |
|---|---|---|
| Government shutdown (funding lapses after midnight Fri 12/11) | Kalshi 26 (OI 1.1M) · Polymarket 27.5 by 12/12, 35.5 by 12/31 | venues agree within 1.5 points; 3 points off this morning's level |
| November CPI (12/10) | Kalshi YoY >3.6%: 61 · >3.7%: 15 | centre about 3.6%. The >3.7% leg fell 9 points in 3 days |
| Bank of Japan December hike | 98.6 (+24.1 in 30 days) | → SAM |
| November unemployment above 4.2% (Kalshi) | 19 (+11 in 7 days) | its 12/04 close date has passed and it has not settled; HENRY's 12/08 packet names a funding-lapse data gap |
| Russian military action against an EU country by year-end | 7.5 (−7.6 in 7 days) | → HAWK |
| Anthropic bankrupt by end of 2027 | 7.5 (+1.0 in 7 days, $3.2M traded) | combo:ai-unwind-read (KB-ORC-213) |

## 6. Inconsistency checks

| Check | Result | Verdict |
|---|---|---|
| AI-downturn price vs its own trigger distances | 35.9 vs about 75% (SMCI counts) or a few % (it doesn't) | **Real: rules ambiguity** (§1) |
| Bitcoin $30K tail vs volatility model | 10.0 vs about 2% | **Real but explainable** (jump premium) |
| Recession 2027: Polymarket 32.5 vs Kalshi 24 | Polymarket also pays on an NBER call and counts quarters back to Q2 2025; Kalshi pays only on two negative GDP quarters, Q4 2026 to Q4 2027 | Explained: the wider rule should price higher |
| "Democrats sweep & recession by 2027" book | sweep-and-recession 32.5 = recession alone 32.5; both no-sweep legs 0.0 | **Broken thin book** ($35.4K traded): ignore |
| Any US bank fails by 12/31: 34.5 (+14 in 7 days) vs named-bank event 2.2 | liquidity $134 | Thin print, not a signal. Different questions (any bank vs named banks) |
| Fed 50bp hike: Polymarket 0.8 vs Kalshi 2 | — | noise at the edge |
| Iran by-date ladders | all in order | ✔ |
| Fed January legs sum | 53.5 + 43.5 + ~3.6 ≈ 100.6 | ✔ |

## 7. Outside our domain, moved hard (named only)

Israel coalition markets: United Torah Judaism in the next government 86.5, +42.5 in a day. Canada by-elections resolved. Poilievre out as Conservative leader by 12/31: 16.5 (+12 in 7 days, $621 liquidity, thin). None routed.

## Owed and next

- Tomorrow, 10:15 ET: graded read. AI-downturn bands VX-ORC-06/07, the first 48h pair on the Bitcoin $40K leg, and the December Fed decision at 14:00 ET.
- Watch the SOXX close tonight against 131.00, and any Nvidia close under 119.62. Either moves §1 from "rules question" to "one condition left".
- Disruption-versus-supply series: January $110 WTI leg (about 12/25).
