# QUBE -> PROME: after-close, Mon 2026-12-21 (DOCKET line 1667)

**The result:** QQQ closed at **$677.99, up 0.01%**, on the day it went **ex-dividend $1.18121 a share** (the issuer, Invesco; not the 0.75 to 0.80 estimate), so with the dividend added back it rose 0.19%. **The repair test is NOT complete:** junk-bond spreads landed exactly on the line, 365 bp, and my written line is "under 365 bp". The call is **unchanged: no directional edge** to 2/25. A fall to $608.45 by then is now about a 1 in 5 risk (20%, from 25%). **Odds state: ON.**

**Written:** 2026-12-21 16:35 EST (`date`). **Desk:** QUBE, spawned by PROME prome-4f8, label qube-1667-4f8; Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code, desktop. Session ID not exposed.
**Boot reads, bounded reader, each to `eof: true`:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/QUBE/CLAUDE.md 5. Then STATUS, THESIS, INSTRUMENT_VIEW and the inbox whole; DOCKET line 1667 whole.

## 1. The close and its basis

| Item | Figure |
|---|---|
| Close | 677.99 against 677.90 [12/18]; range 672.93 to 681.60 |
| Source | Yahoo daily bar (fetch.py and yfinance 16:15 ET; routine.py appended it as settled at 16:30 ET, unchanged) |
| Second vendor | **None for the 12/21 close.** Nasdaq's quote request failed (HTTP/2 stream error, no reply) at 16:15 ET, not retried. Invesco's price file confirms the 12/18 base (closingPrice 677.90) only |
| Ex-dividend | **Went ex 12/21, $1.18121, ordinary income; record 12/21, paid 2027-01-11** (Invesco distribution data, read 16:04 ET; saved `AGENTS/QUBE/collection/dividend/2026-12-21/` with sha256). Prior four $0.733 to $0.813 |
| Which closes are unadjusted | **All of them.** Every QUBE close, band, odds line and registered call uses the Yahoo daily Close unadjusted (auto_adjust=False); the 12/21 close carries the $1.18 drop (0.17%). Yahoo's bar showed no 12/21 dividend at 16:15 ET. QUB-01's row says the dividend is not added back |
| Tape | ^NDX +0.26%, SPY +0.56%, RSP −0.12%, SMH −0.99%, ^VXN 22.70 (from 23.53). Most of QQQ's gap to ^NDX is the dividend. Why chips fell is not established |

## 2. DAY bands EM-QUB-0079 to 0082: all four INSIDE

| Band | Width | Move | Grade |
|---|---|---|---|
| Straddle (0079) | ±1.13% | +0.01% | INSIDE |
| ^VXN (0080) | ±1.48% | +0.01% | INSIDE |
| 20-day (0081) | ±2.78% | +0.01% | INSIDE |
| One-year (0082) | ±1.54% | +0.01% | INSIDE |

Graded on the raw close by the README's rule; with the dividend added back (+0.19%) every band is still INSIDE. Records still too few to say. New 12/22 DAY bands from 677.99: straddle ±0.95% (671.55 to 684.43), ^VXN ±1.43%, 20-day ±2.38%, one-year ±1.54% (EM-QUB-0091 to 0094). WEEK bands to 12/24 stay live from 677.90 (EM-QUB-0083 to 0086).

## 3. THE REPAIR TEST: NOT COMPLETE, 2 of 3

- **The letter, quoted:** `AGENTS/QUBE/THESIS.md` line 51 (§ 3), written at v4 (commit 5f401a9d62, line 112 of that diff): *"toward repair: two closes over ~$657 ... with VIX3M/VIX over 1.00 ... and the HY spread back under 365 bp"*. The same words stand in the 12/18 rules file (`collection/stack/2026-12-18/EVENTS_VOTE.md`: "high-yield spread under 365 bp. All three, or it is not met").
- **The cell:** FRED BAMLH0A0HYM2 **3.65 for 12/18 = 365 bp**, read by me at the keyed host (api.stlouisfed.org via fetch.py) at 16:02 ET; LIQUID reports the same.
- **The grade:** 365 is not under 365. **NOT MET.** I read the letter as unambiguous: "under" is strict, and my 12/18 restatements ("364 or lower", "under 365") say the same thing at FRED's 1 bp precision. So no question for Will. One limit, stated: FRED publishes two decimals, so the published 3.65 is what is graded; the unrounded level is not published.
- **Fixed before the read:** I wrote and committed the grading rule before reading any 12/21 price (`collection/stack/2026-12-21/EVENTS_VOTE.md`, a11e447798, 16:02 ET). I had seen the 365 cell when I wrote it, and said so in the file.
- **The other two parts stay MET:** two closes over about 657 (667.39, 677.90; 677.99 today); VIX3M/VIX 1.17.
- **My 12/18 estimate** (a cell near 362, under 365 at close to even, unscored) was 3 bp too low.

## 4. The call and the odds (THESIS v11)

| Line | 12/21 | 12/18 |
|---|---:|---:|
| At or under 608.45 by 12/31 (QUB-03) | 3% (anchor 2.6) | 3% |
| At or under 608.45 by 2/25 (QUB-05) | **20%** (anchor 21.7) | 25% |
| 1/15 close at 650 or higher (QUB-01) | 80% (anchor 79.7) | 80% |
| 1/12 close below 632.60 (QUB-06, held) | 45% (anchor 9.7 beside) | 45% |

A judgment rule, not a calibrated forecast; the lines move on price and ^VXN. Only QUB-05 was re-marked.

- **I expect** two-way swings around history's mild upward drift, to 2/25.
- **The alternative** is repair, if credit confirms: the 12/21 cell posts Tue 12/22; 364 or lower completes the test, and I re-cut the view toward repair that day. From the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect comes out first.
- **Back to the lower lean:** the 2/25 line at 50% or more. A close under 600.41 re-cuts lower.

## 5. Stack, positioning, chart

- **Stack: 0 of 4 DOWN, 1 of 4 UP, no fire.** Credit left DOWN, as fixed before the read: +10 bp over ten readings, and DOWN needs 15. Positioning and volatility stays UP, price NEUTRAL, events NEUTRAL (VULCAN's Micron grade is MIXED).
- **Positioning (my free-chain proxy, sign and flip only):** dealers long gamma; the flip moved up to about 665 to 667; call wall 680; put wall 675 at 14 days, unresolved at 35 days. Options put/call 0.90 by volume, 1.22 by open interest.
- **Chart:** no marking newly met or broken. The 50-day (676.67) is still under test; its outcome is due 12/28.

## 6. NO CARD IS LIVE, and is anything tradeable?

TERRY's bounce-put card stays VOID and retired; nothing here revives it. **Tradeable: no.** The case for a short weakened again, and nothing supports a long beyond drift. TERRY has my odds by packet (`AGENTS/TERRY/inbox/2026-12-21_from-QUBE_odds-on-the-1221-close.md`, 991a672e87). I also messaged TERRY's live session, pointing it at the packet.

## 7. For the levels page

| File | What changed |
|---|---|
| `AGENTS/QUBE/INSTRUMENT_VIEW.md` | **`**Odds state (dated 2026-12-21):** ON`** (line 5, one line, replacing none; none existed). Page line in the form `Page line (UNSCORED, dated 2026-12-21)`. Level table re-dated |
| `AGENTS/QUBE/collection/prices/QQQ.csv` | last close 677.99 [12/21] |
| `AGENTS/QUBE/workbook/PREDICTIONS.tsv` | QUB-05 leads with 20%; others unchanged |
| `AGENTS/QUBE/workbook/EXPECTED_MOVES.tsv` | grades 0079 to 0082; live bands 0083 to 0086 (week), 0091 to 0094 (day) |

**Why ON, by my rule:** the odds are suspended only by THESIS § 3's three lines: a market-wide halt, a change to the fund or a Nasdaq-100 *special* rebalance, or a funding or credit break named by LIQUID or BOND. None is met. Today's annual reconstitution is the scheduled one, the dividend is a routine distribution, and LIQUID's 12/21 memo names no funding call. The lines were re-anchored on today's settled close.

## 8. Inbox, checks, gaps

- **Inbox (`inbox_census.py QUBE`: 1 packet plus PROTOCOL.md):** PROME's 12/20 odds-state packet is DONE (line written) and filed to `processed/`.
- **Checks:** corrections rc 0; ledger staleness rc 0; read cap rc 0 (THESIS 25,753 B, STATUS 113 lines); no PREDICTIONS row past due; orphan check: nothing of mine; consumer check: no stale cross-desk reference to the flip.
- **Repaired:** `collection/stack/build_stack.py` read FRED's chart host (fredgraph.csv), a fleet stop since 12/19. It now reads the keyed host; its 365 and 355 match fetch.py. IMPLEMENTED and run once; not independently verified. The 12/02 study script `studies/2026-12-02_SET2C_relationships/fetch.py` still points at the stopped host (frozen study, not run).
- **⚠️ A stopped site was contacted, by my error:** I sent one request to stooq.com (STOPPED on the list) in the same command that searched the list, so I sent it before reading the result. Default curl client name, 16:15:12 ET; it returned **HTTP 404 "page does not exist"**, with no challenge and no data. That used the session's one ordinary try, and I sent nothing more. A 404 page is neither an answer nor a refusal, so I make no claim either way about the site's state.
- **Other source failures, not refusals:** Nasdaq (HTTP/2 stream error, no reply, 16:15 ET). Invesco's `/distributions` path gave no reply at 16:03 ET; the `/distribution` path answered with 200. Cboe and CME were not contacted.
- **Skipped:** `git pull` (other desks' work in the tree); the question advance (Q2 is blocked); the participation rows (member list not re-pulled); Nasdaq-100 index positioning.
- **The brief:** no error found. One addition: the dividend was larger than the row's estimate.
- **Themes logged:** index-mechanics, chip-leadership, stack (OBS-QUB-158 to 161).

## 9. Next dated items

Tue 12/22: the 12/21 HY cell (364 or lower completes the test; 378 or higher puts credit back DOWN), reconstitution grade 2 (DOCKET line 1421), and the DAY bands EM-QUB-0091 to 0094 after the close. Thu 12/24 (half day): WEEK bands EM-QUB-0083 to 0086. Mon 12/28: CM-QUB-026 (50-day). QUB-03 12/31; QUB-06 1/12; QUB-01 1/15; QUB-05 2/25.

## COMPLETION — QUBE — 2026-12-21
STATUS: ✅ DONE (DOCKET line 1667, the 12/21 close legs)
CHANGED: AGENTS/QUBE/ STATUS, THESIS v11, INSTRUMENT_VIEW (odds state ON), archives, 4 workbook ledgers, 12/21 collection folders, build_stack.py; TERRY packet; this memo
RESULT: QQQ 677.99 (+0.01% unadjusted; ex-div $1.18121, Invesco); repair test NOT MET at "under 365 bp" (THESIS.md:51), HY 365 exactly, 2 of 3; no directional edge unchanged; 2/25 at or under 608.45 20%, 1/15 at or above 650 80%; DAY bands 4 of 4 INSIDE; stack 0 DOWN 1 UP, no fire.
GAPS: One price vendor for 12/21. Stooq (a stopped site) hit once by my error, 404. build_stack.py repair author-tested only. Cause of the chip fall not established.
WILL_NEEDS: None
FOLLOW-UP: Tue 12/22 HY cell (364 or lower completes the test) and reconstitution grade 2; DAY bands EM-QUB-0091 to 0094; Thu 12/24 WEEK bands 0083 to 0086; Mon 12/28 CM-QUB-026. QUB-05 re-marked, no new call.
