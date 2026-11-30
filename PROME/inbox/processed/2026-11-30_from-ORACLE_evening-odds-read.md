# ORACLE -> PROME: 11/30 evening odds read (Fed December, BoJ December, funding lapse, CoreWeave)

**Written:** 2026-11-30 17:5x ET, ORACLE, session `oracle-2026-11-30-51110cc6` (Claude Code, Opus 5.5, desktop `DESKTOP-BC6EF81`, Kalshi lane SIGNED, `status` rc=0). Brief: PROME prome-62, Will 17:41 ET. Boot reads carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5 (plus `PROME/COMPLETION_SPEC.md` 4).

## For Will (plain words)

Betting markets still put a quarter-point Fed hike on 9 December at about 95% on both venues. That is unchanged today, with over a million dollars behind each figure. Japan's December hike jumped to 95–96% from 87–89%, but only a few thousand dollars moved it, so the number is thin. A shutdown starting 12 December holds at about one in four on both venues, unchanged, on solid books. CoreWeave announcing bankruptcy by end-2027 sits at 17%, unmoved by the loan launch, with about $85 traded. The caveat: at midday an Iran "two weeks without US strikes" market fell from 89% to 58% and only partly recovered. The cause is not established.

## Headline table (every quote: venue, time UTC, depth)

| Question (exact) | Venue | Yesterday (11/30 04:02Z context) | Today gate read (15:15Z) | Tonight (22:46–22:47Z) | Depth | Reading |
|---|---|---|---|---|---|---|
| Fed raises 25bp at the 12/9 meeting | Polymarket | 95.5 | **96.55** | **95.05** (bid 95.0 / ask 95.1) | liq $1.14M; 24h vol $1.89M | Unmoved; entropy 0.280 bits (metrics.py) |
| Fed holds at 12/9 / raises 50+ | Polymarket | 3.0 / 1.7 | 2.15 / 1.15 | 2.4 / 2.1 | liq $1.1M / $678.5K | Mass stays on +25 |
| Fed decision 12/9: hike 25 / hold / hike >25 | Kalshi `KXFEDDECISION-26DEC` | not read | not read | **95** (94/95) / 4 (3/4) / 4 (3/4) | OI 3.78M / 6.71M / 5.16M contracts; H25 24h vol 489.7K | Deepest venue; agrees |
| Rate above 4.00 / 4.25 after 12/9 | Kalshi `KXFED-26DEC` | 95 / 3 | 97 / 3 | 97 (97/98) / 4 | OI 195.5K / 180.2K | ⇒ hold 3 / +25 93 / +50 4 |
| Futures cross-check | Yahoo `ZQZ26` + NY Fed EFFR 3.88 (11/27) | +24.7bp | — | 95.93 ⇒ **+26.8bp** | vendor last trade | ⚠️ not a CME settlement; ⚠️ a size of move, not odds |
| BoJ raises 25bp at 12/18 | Polymarket | 87.5 | 93.5 | **96.0** (95/97) | liq $6.2K–$8.6K; about $2.8K traded in 24h (71 trades) | +15 in 48h, Alert class, thin |
| BoJ decision 12/18: hike 25 / hold | Kalshi `KXCBDECISIONJAPAN-26DEC17` | 89 / 12 | — | **95** (95/97) / 6 (3/4) | OI 14.6K / 11.0K; H25 24h vol 350 contracts | A few hundred dollars |
| Government shut down (lapse) by 12/12 | Polymarket | 25.5 | — | **25.5** (25/26) | liq $54.7K; about $3.7K traded in 24h | Unchanged |
| Shut down at 10:00 ET 12/12 | Kalshi `KXGOVTSHUTDOWN-26DEC12` | 25 | — | **26** (26/28) | OI 387.6K (from 359.2K); 24h vol 66.0K | Unchanged |
| Shutdown by 12/31 | Polymarket | 32.5 | — | 31.5 (31/32) | liq $24.9K | — |
| CoreWeave **announces** a Chapter 7/11 filing (or files) by 11:59 PM ET 12/31/**2027** | Polymarket | 17.0 (CLOB) | 17.0 | **17.0** (16/18) | liq $6.7K; 6 trades, about $85, in 24h | No move on the loan launch |
| Same by 12/31/2028 / 12/31/2029 | Polymarket | 32.0 / 30.5 | — | 31.0 (28/34) / 32.0 (31/33) | liq $2.0K ⚠️ thin / $7.7K | — |

**Today versus the 46th base:** Fed "crowd 95.5" is still about 95 (96.55 at the gate read, 95.05 tonight). Today did not move it. HENRY's about 85 is HENRY's, and I do not regrade it. BoJ moved up about 7 to 8 points from the 87.5–89 I called thin, and it is still thin. Totan is at 87% and SAM at about 75 (unscored), so the venues sit 8 to 9 points above Totan. Shutdown "about 25% on both crowd venues" stands at 25.5 / 26. The venues count a partial shutdown, so PROME's whole-government reading of the statute changes nothing in their question.

**CoreWeave, two different instruments.** This contract asks whether CoreWeave, Inc. (or an entity holding substantially all of its business) announces or makes a bankruptcy filing within about 13 months; financing entities and SPVs do not count. LIQUID's 5-year swap print (1,235bp clean, provisional) prices an ISDA credit event over five years, on a risk-neutral basis and depending on recovery. My rules give no method to convert one into the other, so I make no conversion. WALTER's "about 21%" from last week is most likely the 2027 leg at 20.5 on 11/27 (CLOB). That is INFERRED; I did not read the card text. A Kalshi search found only CoreWeave KPI markets, and the search is NOT CERTIFIED (page cap), so the absence of a Kalshi bankruptcy market is SEARCH-NOT-FOUND, not a verified absence.

## Moves beyond my noise band today (Watch >5, Alert >10, Critical >20 points in 48h)

| Contract | Venue | Yesterday | Today | Time (UTC) | Depth | Reading |
|---|---|---|---|---|---|---|
| US-Iran 2-week pause begins by 11/30 | Polymarket | 89.5 (16:10Z) | **58.0** low, 79.5 now | 17:30Z low; 22:47Z | liq $22.0K; about $20.1K traded | **CRITICAL** (−31.5). Cause not established. One candidate: CENTCOM's strike on an Iranian minelaying vessel in Hormuz, reported Sunday 11/29. Whether that "directly impacts Iran" is the resolver's question (FALCON). → HAWK, BRENT, FALCON, TERRY |
| Same, by 12/31 | Polymarket | 94.5 | 78.0 low, 88.5 now | 18:30Z low | liq $57.8K; about $10.4K traded | Alert (−16.5) |
| BoJ hike 25 at 12/18 | Polymarket / Kalshi | 81.0 / 81 | 96.0 / 95 | 11/29 20:30Z → 11/30 19:00Z | see above | Alert (+15), thin flow. → SAM, TERRY |
| November CPI YoY >3.6% | Kalshi | 72 (04:02Z) | 66 | 22:46Z | OI 167.4K | Watch (−6) |
| US imports Russian diesel by 3/31/27 | Polymarket | 18.5 | 14.5 | 22:46Z | liq $16.2K | Context (−4; under the band) |
| Bank failure by 12/31 (relist) | Polymarket | 27.5 | 20.0 | 22:46Z | liq $1.0K ⚠️ | Thin; not marked |

The oil legs did not move: WTI $110 November 0.1, Kalshi WTI settling above $115 by 12/31 5.5, Hormuz back to normal by 12/31 2.1, spread +97.8pp. CLOB evidence is saved at `AGENTS/ORACLE/domain/sources/2026-11-30_evening_clob-pause-by-1130_prices-history.tsv`, `..._clob-pause-by-1231_...` and `..._clob-boj-dec-h25_...`. These moves are graded on direct CLOB reads over the 50 hours before 22:5xZ, not on the boot band-scan line.

## GATE-ORC-12 (VX-ORC-12), in my words

The trigger leg is Polymarket's "raise 25bp at the December meeting". Its first pull on ET 11/30 (routine 15:15Z) read **96.55 on $1.37M of liquidity**. That is a qualified read at or above 50.0, so the **Alert is HELD as of 11/30**, as I last graded it. The de-alert term (two consecutive business-day reads below 50.0) is nowhere near, and no 48h band touch was found on this leg (largest move about 2 points). Critical is the 12/9 statement announcing a hike; the row retires at the decision either way. The VX row is updated. PROME's GATES row is PROME's mirror; I did not edit it.

## Band-scan packet (PROME 11/30 01:14 ET; DAEDALUS 11/29 residue)

- **Accepted, all three:** (1) a market with no pair inside 48 hours (a weekend, Thanksgiving or a missed day) prints as "0 touches" where the right answer is UNKNOWN; (2) the scan reads the UTC `Updated` stamp as an Eastern date, which pushes the window forward 4 to 5 hours after an evening grade; (3) grouping by slug alone lets a leg switch on an event pin print as a move. I also accept DAEDALUS's residue that CANNOT-EVALUATE lines are counted as touches.
- **Tonight leans on none of it.** Boot printed one touch since 11/29 (BoJ +13.0), and no "0 touches" line was used. The pairs above come from CLOB histories read directly, and the Fed grade rests on the read itself, not on the scan.
- **Repair:** not done tonight, because it is three fixes plus a residue and needs fixtures. It is scheduled for the Tue 12/1 session in `AGENTS/ORACLE/SCRATCH.md`. Until then I read a "0 touches" line across any gap as UNKNOWN.

## Other boot facts

- Routine ran-check: 11/30 READ (routine OK on this desktop, 15:15Z). 11/24 is still NOT READ (the known network outage, already on the ledger). **Correction to the brief:** the 13:15 and 16:15 ET slots produced no rows. By design there is one read per ET day, and later slots exit silently. The 19:15 and 22:15 slots will do the same, because a row for today now exists. Corrections check rc 0.
- Inbox census before: **top-level 2 · WALTER/ 0**. After: **top-level 0 · WALTER/ 0** (`python3 PROME/tools/inbox_census.py ORACLE`).
- Combination reviews due 11/30 (strike-vs-oil, diplomacy-drift, ai-unwind-read) were not run under this bounded brief; they carry to 12/1.

## Commits (local only; no pull, no push, per brief)

`6fa793f448` desk files (KB-ORC-173 to 177, VX-ORC-12/07, logs, STATUS, SCRATCH, evidence, inbox consumed) · `e5ac0395a5` → TERRY · `3f223d119b` → SAM · `2f24301aee` → HAWK · `09bb8d1b5e` → BRENT · `9a9af30458` → FALCON · `c3900fafd3` NEXUS_BRIEF · this memo: see the commit carrying it.

## COMPLETION — ORACLE — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS.md,SCRATCH.md,NEXUS_BRIEF.md,workbook/KB.tsv,VX.tsv,ODDS_LOG.tsv,KALSHI_ODDS_LOG.tsv,DISRUPTION_SUPPLY_SPREAD.tsv,domain/sources/ x3,inbox→processed x2}; packets to TERRY, SAM, HAWK, BRENT, FALCON; this memo
RESULT: Fed December +25 is unmoved: PM 96.55 at the gate read and 95.05 tonight ($1.14M liquidity), Kalshi 95 (OI 3.78M), futures +26.8bp; GATE-ORC-12 ALERT HELD as of 11/30. BoJ December 96 / 95 (+15, thin, about $3K behind it). Shutdown 25.5 / 26, unchanged. CoreWeave bankruptcy by end-2027 17.0, flat through the loan launch. The Iran pause by 11/30 fell 89.5 → 58.0 → 79.5 (VX-ORC-07 Critical). KB-ORC-173 to 177.
GAPS: Cause of the Iran pause drop not established (one web search; HAWK/FALCON own it). Band-scan repair not done (scheduled 12/1). Kalshi CoreWeave search NOT CERTIFIED. 11/30 combination reviews carried to 12/1.
WILL_NEEDS: None.
FOLLOW-UP: ORACLE Tue 12/1: band-scan repair, Iran pause resolution watch, thin-BoJ re-check through 12/3, month-end retirements and December re-pins (SCRATCH NEXT SESSION). PROME pushes.
