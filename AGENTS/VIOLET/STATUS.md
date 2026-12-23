# VIOLET STATUS

**As of:** December 22, 2026 (Tuesday), after the close (Will's own window, laptop, Claude Code, Opus 5.6). **Official levels below are the 12/21 close, on Cboe History** (read 16:10 ET 12/22). 12/22 levels are vendor and PROVISIONAL. Prior text: `git log -p -- AGENTS/VIOLET/STATUS.md`.
- **Close basis:** 12/16 to 12/21 are Cboe History, all six closes. VX settles 12/21 from the CFE file.
- **Credit:** HY **357 [12/21]**, 365 [12/18]; CCC 13.42 [12/21] (FRED, read 12/22) [LIQUID owns]. **Index step ahead:** the first HY reading on the January basket (dated 1/04, published about 1/05) should fall about 8 to 19bp and CCC about 60 to 230bp because Optimum and others leave the index (LIQUID via SIG-W-20261218-012; the CCC range is wide because ICE's pricing of a defaulted bond is unverified). That is arithmetic, not relief: leave it out of the credit score, the VIX +30% / HY 25bp row and the HY 389 mind-changer from 1/04. No letter changed.
- **Sources, repaired 12/22:** FRED by its keyed host, CFTC by its public reporting service, official closes from Cboe History by `settle_ledgers.py`. Not used: FRED's chart file, www.cftc.gov, Cboe's quote service, investing.com. MOVE is **yfinance only, UNCORROBORATED**.
- **Last real data refresh:** 2026-12-22 (Cboe History, CFE settles, FRED HY and CCC through 12/21; CFTC report 12/16; vendor rows for 12/22). Thesis **v4.2.1**. Last KB-VIO-454.

## BOTTOM LINE

**12/22: the coiled spring has no measured edge, and thesis v4.2 withdraws it as a signal.** VIX rises 15% or more within 60 sessions after 88% of 32 past fires, against 85 to 91% of comparable periods with none. The thesis had quoted 92 to 94% for six months with no comparison; the REAL-MONEY label and the 2% size line that rested on it are gone. It was met on the 12/21 close (SKEW 150.70, +11.86 over 20 sessions). Small samples: no evidence of an edge, not proof of none. No trade follows. [Read](research/2026-12-22_L1-retest/READ.md), KB-VIO-452.

**12/22: the cheap-tail alert has no measured edge either.** VIX rises 50% or more within 60 sessions after 60% of 35 past alerts, against 51 to 55% of comparable calm days. A modelled 45-day VIX call spread lost 44% of its premium on average and won 23% of the time. **Will ruled 12/22 (18:32 ET): keep it as information, and stop bringing it to him as a decision.** Option prices are modelled, samples are small. [Read](research/2026-12-22_cheap-tail/READ.md), KB-VIO-453.

**12/22: none of seven tracked gauges passed our test for a stable added one-month relationship beyond VIX** (SKEW, VVIX, MOVE, both curve ratios, oil volatility, correlation). No standalone warning is established; that is not proof they cannot warn, and combinations are untested. High SKEW was not followed by more VIX jumps (26% v 27%). One fragile lead: options pricing very low correlation (COR1M). **The convergence total's forecasting value is UNASSESSED:** on its present form it has only about 3 separate one-month windows. [Read](research/2026-12-22_gauges/READ.md), KB-VIO-454.

**12/22, vendor and PROVISIONAL: an ordinary volatility day over a chip-stock drop.** S&P -0.42%, Nasdaq-100 -1.33%, SMH -4.74%; VIX +0.27 to 17.27, against a usual +0.38 for an S&P fall this size (-0.07 on all days). No signal. S&P 20-session realized volatility is down to 20.4, so VIX is no longer far under recent movement. [Read](research/2026-12-22_tape/READ.md), KB-VIO-451.

**12/21, first session after the expiry (CERTIFIED on Cboe History 12/22):** VIX 17.00, VIX9D/VIX 0.8724, VIX3M/VIX 1.1700, VVIX 87.38, COR1M 12.38; S&P +0.66% (vendor), its first move under 1% after five over 1%. Index option open interest fell **13.7% net** across the expiry (vendor), not 24.9%. LOW_VOL holds. [Read](research/2026-12-21_post-expiry/READ.md), KB-VIO-449.

**The scare unwound in three sessions: VIX 25.40 [12/15] → 20.38 [12/17] → 17.39 [12/18], down 32%.** The S&P went from 6,893 to 7,301, junk spreads from 391 to 371, and the Bank of Japan, Micron and the quarterly expiry all passed without a shock. Regime **LOW_VOL, official on Cboe History** (status 🟡). Full read: [READ.md](research/2026-12-18_expiry-micron/READ.md).

- **On 12/18 VIX was far under recent movement:** 17.39 against 29.3 realized over 20 sessions, a ratio of 0.59. **By 12/22 that had mostly closed:** 17.27 (vendor) against 20.4, about 0.85, as large November moves left the window.
- **Micron:** options implied ±6.9%, the stock fell 6.2%. Nothing spread, and the index carried no event premium.
- **Expiry:** 24.9% of S&P index option contracts expired (vendor chain), 94% of them on Friday's open. Dealer gamma's sign and size cannot be established from any source I am allowed to use.
- **What did not calm: crash cover.** SKEW rose from 135.63 [12/15] to **147.39** as VIX fell, so tail cover got dearer relative to ordinary cover.
- **My 12/16 lean toward stress was wrong.** I gave a VIX close under 20 by 12/18 about 7%.

**Forward view, to Fri 1/15/2027 (18 sessions).** At least one VIX close at 20 or more **55%** (registered, VIO-PRED-14); 25 or more 18%; 30 or more 7%; 15 or less 35%. **Why:** the base rate is 52 to 59%, the February future is at 20.41, and holiday weeks pull the other way. **Alternative:** the rally was forced covering that fades once the expiry is gone. **Changes my mind:** VIX3M/VIX under 1.05, COR1M over 22 or HY over 389 (stress); two closes under 16 (calm).

**Tradeable: NO new trade from this desk;** the read went to TERRY. No Will decision, threshold or letter change; $0 moved.

## SIGNAL DASHBOARD

| Metric | Latest value | Basis / interpretation |
|---|---:|---|
| VIX | **17.00** [12/21]; 17.39 [12/18]; 20.38 [12/17] | [CONF Cboe History]. 17.27 [12/22 vendor]. |
| VIX9D / VIX3M / VIX6M | **14.83 / 19.89 / 22.18** [12/21]; 14.29 / 20.29 / 22.32 [12/18] | [CONF History]. 9D/VIX **0.8724**, 3M/VIX **1.1700**. |
| VX futures | F7 **19.2039**, G7 **20.0461** [12/21 settle] | [CONF CFE]. G7 over F7 **+4.39%**. F7 expires 1/20. |
| VVIX | **87.38** [12/21]; 87.58 [12/18] | [CONF History]. 120 not met. |
| SKEW | **150.70** [12/21]; 147.39 [12/18] | [CONF History]. RED owns FT-10. |
| MOVE | **86.89** [12/22], 87.04 [12/18], yfinance only | UNCORROBORATED. BOND owns rates. |
| OVX / OVX:VIX | 38.70 / **2.28** CALM [12/21]; 37.86 / 2.18 [12/18] | [CONF History]. |
| JPY RV10 / USD/JPY | RV10 **3.63%** [12/21], CALM; USD/JPY 161.65 | [EST] vendor, New York closes (dating repaired 12/22). SAM owns substance. |
| Implied correlation | COR1M **12.38** [12/21]; 12.70 [12/18]; 27.37 [12/15] | [CONF History]. |
| S&P 20-session realized volatility | **20.4** [12/22]; 26.2 [12/21]; 29.3 [12/18] | Own calculation, vendor closes. |
| Credit (owner refs) | HY **357** [12/21], 365 [12/18]; CCC 13.42 [12/21] | [CONF FRED; LIQUID owns]. |
| S&P 500 | 7,318.07 [12/22 vendor]; 7,349.16 [12/21 vendor] | HENRY owns the index. Context only. |
| CFTC VIX futures | Report **12/16**: lev-money net **−17,902**, p69.2; dealers +7,880 (p13.5); asset managers +17,367 (p83.3); NORMAL | [CONF CFTC public service]. Two report dates this week (12/14, 12/16). |

## GATE STATUS

| Instrument | State | Existing letter / limit |
|---|---|---|
| VIX regime line 30 (SETTLE) | FIRED 11/20 (35.89); **NOT re-fired** | |
| VIX regime line 40 | **NOT FIRED** | |
| VIX up more than 30% over 5 sessions, HY widening no more than 25bp | **NOT MET** [12/14 to 12/21]: VIX **-30.9%** (24.61 → 17.00), HY **-28bp** (385 → 357) | 🟠 HENRY, RED, through the NEXUS brief (WILL_QUEUE 961 A, Will 12/22). |
| VIX3M/VIX cash inversion | MET 12/10 only (0.9848); **1.1700** [12/21] | 🔴 LIQUID, HENRY as a peak-marker: sent 12/11. |
| VVIX 120 daily | **NOT MET** (87.38 [12/21]) | |
| Credit +50bp, VIX unmoved | **NOT MET** (HY 391 [12/15] → 357 [12/21], narrower) | |
| RED-FT-10 / FT-06 / RED-29; WL-01, WL-02 | **RED-owned** | SKEW 150.70 [12/21]. |
| Regime-shift outbound row | **RISING_VOL → LOW_VOL, CONFIRMED** on History for 12/18 | NEXUS brief 12/18 and 12/19. |
| Credit-vol WATCH (KB-VIO-328) | **CLOSED 11/17, not reopened** | |
| Path-A VIX<20 filter | No gate (WQ-611 A) | |
| OVX/VIX canary · JPY canary | **CALM / CALM** | Context only. |
| Cheap-tail alert | **ARMING 3/4** [12/21] | Only VIX 16 or less is missing (17.00). **No measured edge (KB-VIO-453):** VIX up 50%+ in 60 sessions after 60% of episodes v 51-55% of like calm days; modelled call spread -44% on average. Information only, by Will's word 12/22: an OPEN asks nothing of anyone. |
| DIET / STRICT coiled spring | **STRICT MET** [12/21, Cboe History]: SKEW +11.86, VIX -18.89, VVIX -50.65 | Context only: no measured edge, post-spike or slow build. KB-VIO-452. |
| GATE-LIQ-076 leg W3 | **Inputs meet 12/18: MOVE 87.04 (yfinance only, UNCORROBORATED), VIX 17.39 (Cboe official).** Not met 12/16, 12/17 | **LIQUID graded it MET 16:34 ET 12/19** on these figures; window 12/18 to 12/31. It met because VIX fell. 12/21 vendor: MOVE 86.94 (yfinance only), VIX about 17: inputs still meet; the thin margin is MOVE's (1.9 over 85). |
| **VIO-PRED-14** | **PENDING**: a VIX close at 20.00 or more, 12/21 to 1/15; 55%. Day 1 (12/21): no, 17.00 official. Day 2 (12/22): no, 17.27 (vendor) | [letter](research/2026-12-18_expiry-micron/LETTERS.md). |
| BIN-A / BIN-B | **STUCK / BLOCK ACTIVE** | CCC 13.42% [12/21]. |

## CONVERGENCE MATRIX

**Convergence Score: 26/50** (10 vectors × 5), scored on the 12/18 History closes and not re-scored since; the rows below keep their scoring dates. A description of conditions, **not a probability**, and not fully current: concentration was last read 11/27.

| Vector | Score | Dated basis |
|---|---|---|
| Rates vol | 🔴🔴 **5** | MOVE 87.04 [12/18 yfinance only], over the F1 line 72.41. |
| Credit | 🟠 **3** | HY 371 [12/17], back under the 377 that scored 4. |
| SKEW / tail pricing | 🟠 **3** | 150.70 [12/21], from 135.63 [12/15]. Not re-scored. |
| Oil vol | 🟡 **2** | OVX/VIX 2.18 CALM [12/18]. |
| Positioning | 🟡 **2** | CFTC 12/16 lev-money p69.2, NORMAL. |
| Implied correlation | 🟡 **2** | COR1M 12.70 [12/18] from 27.37 [12/15]. |
| Equity concentration | 🔴🔴 **5** | HENRY owns; not re-read by me since 11/27 (kept, stale). |
| VVIX | ⚪ **1** | 87.58 [12/18]. |
| Front curve | 🟡 **2** | VIX3M/VIX 1.1668; G7 over F7 +4.11%. |
| JPY carry | ⚪ **1** | RV10 3.86% CALM [12/18]. |

## REGIME STATUS AND DRIFT

**LOW_VOL on Cboe History for 12/18 and 12/21; RISING_VOL 12/04 to 12/17 (10 closes).** Path: 35.89 [11/20] → 18.21 [12/02] → 26.23 [12/10] → 25.40 [12/15] → 17.39 [12/18] → 17.00 [12/21].
- **Second-leg test:** HY 370 and COR1M 25 were met on 12/15 and both have reversed (HY 371, COR1M 12.70). VVIX 120 and an oil shock were never met.

## POSITIONS

Position truth is off-repo (Will and the broker), with the separately dated FORGE mirror and TERRY owning trade construction. No VIX-linked line in the mirror (read 12/22; Fidelity vintage 12/02, Robinhood 12/10). **$0 moved.**

## RESEARCH QUEUE AND OPERATING LIMITS

1. **Wed 12/23 after the close (D:L1803, what remains):** run `boot.py` (it writes the 12/22 official rows itself); certify KB-VIO-451; the BEA 08:30 ET release as it bears on volatility; the post-expiry test through 12/24 (two of two sessions under 1% so far). The three tool fixes are done.
2. **VIO-PRED-14** to 1/15, graded on History.
3. **Expiry base rates** now exist (`expiry_base.py`). Proposing a written rule from them needs more than n = 8 for December at this VIX level.
4. **Sources:** a second MOVE source is still missing (KB-VIO-432).
5. **Will's three studies from 12/03.** First: **index vs single-stock implied vol**, data check done 12/22 ([READ](research/2026-12-22_next-work/READ.md)): VIXEQ since 2014 supports a market-wide question, not a by-company one. Then MOVE vs VIX catch-up; VIX round trip with the S&P 5%+ under its high.
6. **Not queued:** a broad cheap-versus-expensive study (no TERRY decision it would change); a backtest of the VIX +30% / HY 25bp row (descriptive use); the convergence total (history too short).
6. **Known tool limits:** `backfill.py` run by hand intraday writes a blank-basis vendor row for today (the next boot settles it). JPY_VOL rows written live before 12/21 carry the vendor's one-session-late label; state CALM either way where checked. VIX_OPTIONS and MOVE have no official file, so missed sessions there stay missing.
7. **Will-facing pages:** both refreshed 12/22 on the 12/21 official close.
8. **Convergence re-score** on current closes: last done on 12/18.
9. **C2:** validator cannot check ledgers other than KB (known limitation).

**Done 12/22:** file and tool overhaul at Will's request (MAINTENANCE 2026-12-22); every session since mid-July now official in five ledgers; thesis v4.2 and v4.2.1 (cheap-tail test); both pages; the 12/21 leg of D:L1803.

**Done 12/21:** post-expiry read (KB-VIO-449); index open interest -13.7% net across the expiry.

**Done 12/19:** 12/18 ledger rows on Cboe History; LOW_VOL confirmed; thesis v4.1.17; both Will-facing pages; SIG-W-20261218-012 and COR-20261218-12 processed.

**Done 12/18:** both calendar rows graded; 12/16 and 12/17 ledger rows written from History; MOVE rows 12/10 to 12/18; CFTC 12/14 and 12/16; VIO-PRED-14 registered; inbox 2 → 0; packets to LIQUID and TERRY.
