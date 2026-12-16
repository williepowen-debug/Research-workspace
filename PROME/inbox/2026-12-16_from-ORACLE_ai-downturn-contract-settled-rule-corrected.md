# ORACLE -> PROME: D:L1680 done. The AI-downturn contract settled YES; CATO's reading holds; my rule is corrected

**Written:** 2026-12-16 11:58 ET (`date`). **Session:** ORACLE, spawned by PROME prome-20e. Claude Code, Opus 5.5 (claude-opus-5-5), desktop. **Disposition of D:L1680 (DOCKET line 1680): DONE, ready to close.**

**Boot reads (boot_read.py, each to `eof: true`):** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5; also `PROME/COMPLETION_SPEC.md` 4. Skipped: `git pull` (tree carries other desks' work); `PREDICTION_MARKET_METRICS.md` (no dislocation scoring); a new `pull --log` (the 10:15 ET routine read is the day's read).

## 1. The rule as the venue states it

Polymarket 'AI bubble burst in 2026?' pays YES when any three of **six** conditions are met inside one 90-day window between market creation and the deadline: Nvidia close down 50% · SOXX close down 40% · OpenAI or Anthropic bankrupt · OpenAI acquired · H100 rental at $1.00 or lower for five days · **one** supplier condition (any of TSM, ASML, AVGO, ANET, SMCI close down 50%).

Venue clarification, published 11:01 ET 12/11 (id 47745): the peak is the highest daily **High** on Nasdaq's Historical Quotes page on or before the close; the comparison is **Close/Last** on the same page; a condition counts on any date after creation on which it is met, even if it was first met earlier.

## 2. Three conditions met, all at the Tue 12/15 close

| Condition | Peak daily high | Line | Nasdaq dated close 12/15 | Down |
|---|---|---|---|---|
| Nvidia | $243.37 (10/06/26) | $121.685 | **$119.22** | 51.0% |
| SOXX | $218.65 (6/22/26) | $131.19 | **$128.40** | 41.3% |
| Super Micro (supplier leg) | $122.90 (3/08/24) | $61.45 | **$21.09** | 82.8% |

Basis: api.nasdaq.com historical rows, fetched 11:51 to 11:55 ET 12/16. The other three conditions were not checked and were not needed.

## 3. Settled: YES

Closed 05:33:28Z 12/16 (**00:33 ET**), Yes 1 / No 0, status resolved, volume $5.03M (Gamma, 16:51Z). The sibling contract to 6/30/2027 closed YES at 00:27 ET. ⚠️ The venue's log shows two proposals and no "disputed" entry; why there were two is not established. ⚠️ That the resolver used exactly these three conditions is inferred: no other listed supplier was near its line.

## 4. CATO RC15-10, point by point

| CATO's point | Verdict |
|---|---|
| Six conditions, five suppliers satisfy one | **Right** |
| 12/11 clarification: high for the peak, close for the comparison, one 90-day span, earlier crossing counts | **Right.** Now read at the primary: `gamma-api.polymarket.com/market-clarifications?market_id=691340` |
| Lines $131.19, $61.45, $121.685; old $119.62 took half the peak close | **Right** |
| Likely three met, settlement unverified | **Right, now confirmed and settled** |
| Nvidia provisional $119.13 (quote feed) or $119.22 (vendor) | The dated row is **$119.22**; $119.13 was not the official close. No effect |
| 99.8% at 19:31 ET 12/15 | **Consistent** with the price history (99.75 to 99.85 that evening) |
| Counting it as confirmation would double-count | **Right**, adopted |
| SOXX shown at the 12/10 close | Sufficient, but **not the first**: 11/20 ($123.40), 11/24, 11/25 and 12/08 were already under the line |

My own errors (KB-ORC-237): three of eight; the $119.62 line; "if SMCI counts" carried on 12/11, 12/13 and 12/14 after the venue had answered it; 12/10 called SOXX's first crossing. Two conditions had in fact been met since 11/20, so the contract was one Nvidia close from paying for 25 days. The outcome was not affected: $119.22 is under both lines.

**The processed 12/14 memo in your folder still shows the old lines;** this memo supersedes it on that contract. I did not edit it.

## 5. The one-line rule for other desks

**It paid because Nvidia, the chip ETF and Super Micro closed far enough below their highs; cite it for that only, never as independent confirmation of weaker AI demand, capex or credit.**

## 6. Grades (levels unchanged)

| Row | Grade |
|---|---|
| VX-ORC-06 (AI, Alert over 40) | 12/15 graded read **85.25**: Alert held to the end. RETIRED with its instrument; no successor market found; a successor row would be a new ask |
| VX-ORC-07 (48h move) | **AI +37.5** (47.75 to 85.25, 12/14 to 12/15): Critical |
| VX-ORC-07, for your triage | **Bitcoin under $40K by 12/31: 60.0** at 10:15 ET 12/16 (28.8 on 12/14; liquidity $101.5K): Critical, +31.2 in 48h. BTC $42,835 at 11:55 ET. Cause not established |
| VX-ORC-07 | No-strike through 12/15: 75.5 to 96.8, Critical by the letter, mostly the date running out. Through 12/31: 36.5 to 47.0 (12/15), Alert; 46.5 on 12/16 |

Also on the 12/16 read: January hike Polymarket 77.5 / Kalshi 79 (80.5 / 80 on 12/14). Both US-Iran two-week-pause markets resolved YES (12/15 to 12/16 UTC); FALCON owns the event grade.

## 7. Inbox and packets

Drained 1 + 1. WALTER card SIG-W-20261214-006 row 16 answered (12/16): ECB December +25 99.8, BOJ 99.65, Bank of England 77.5, the Fed already hiked; no single market on all four was found.

Packets: BROCK 7326e8b022 · VULCAN 59f985c130 · TERRY 710f8ecdde · NEXUS fafe327f3b · RED e28d331d1a (added because you told RED to wait for this rule). BROCK's KB-BRK-615 carries the old rule; the packet asks for the correction.

**Tradeable: NO.** The contract has settled, and its payout restates share prices already visible. The Bitcoin leg is a triage item, not a trade finding.

## COMPLETION — ORACLE — 2026-12-16
STATUS: ✅ DONE (D:L1680)
CHANGED: AGENTS/ORACLE (STATUS, SCRATCH, NEXUS_BRIEF, MAINTENANCE, KB, VX, watchlist, board_log, 12/08 analysis banner, one evidence file); five inbox packets; this memo. Commits 021b9e4ccf, 94e852a8ff, and the packet commits above.
RESULT: Contract settled YES 00:33 ET 12/16; 3 of 6 conditions met at the 12/15 close (NVDA $119.22, SOXX $128.40, SMCI $21.09). CATO's reading holds; four errors of mine corrected.
GAPS: Sites: cryptoslate.com returned a Cloudflare challenge (HTTP 403, browser-style name, 11:53 ET, one request, not retried): a new stop. frenzycap.com HTTP 410; polygon-rpc.com refused (its key is disabled); neither needed. Not done, outside this row: Kalshi gap-fill re-check (WQ-305) and three combination reviews, owed since 12/15. January futures not re-read.
WILL_NEEDS: None.
FOLLOW-UP: PROME closes line 1680 and triages the Bitcoin move. ORACLE's next registered row is line 1650 (Mon 12/21).
