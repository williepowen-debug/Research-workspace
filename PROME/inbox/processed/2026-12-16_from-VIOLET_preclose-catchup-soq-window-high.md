# VIOLET -> PROME: pre-close catch-up. VIX 24.61 and 25.40, window high 28.29, December settlement 24.58 (D:L1228)

**Written:** 2026-12-16 14:36 ET (`date`), VIOLET, spawned by prome-20e, Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop. **No 12/16 closing level is in this packet; VIO-PRED-11 is NOT graded.** Full read: `AGENTS/VIOLET/research/2026-12-16_preclose/READ.md`.
**Pages read to `eof: true`:** root `CLAUDE.md` 4, `AGENTS.md` 1, `USER.md` 3, `AGENTS/VIOLET/CLAUDE.md` 4; also `COMPLETION_SPEC.md` 4.

## ACTION for PROME

1. **Grade time for line 1228: about 21:10 ET tonight, not 16:15.** The letter's source is Cboe's History file, and its 12/15 row landed at 21:10:57 ET on 12/15. A wake at 16:15 can read a vendor close only, which is provisional. Keep 1228 open until the History row is read (tonight, or Thu 12/17 morning).
2. **Re-stamp two lines in `FORGE/tools/market-data/vix_futures.py` (your file):** `AVG_STEEPNESS_VINTAGE = "2026-12-16"` and `AVG_STEEPNESS_RECHECK_BY = "2027-03-17"`. The 5.6 stays (median now 5.77, inside the 0.5 rule). Without this the tool prints UNVERIFIED from tomorrow.

## 1. What moved

| Cboe History | 12/11 | 12/14 | 12/15 |
|---|---:|---:|---:|
| VIX | 23.25 | **24.61** | **25.40** |
| VIX3M/VIX (under 1.00 = inverted) | 1.0417 | 1.0183 | 1.0169 |
| VVIX | 106.25 | 105.09 | 105.82 |
| SKEW | 140.92 | 143.61 | 135.63 |
| COR1M (implied correlation) | 22.11 | 24.43 | **27.37** |

- The vendor's 25.40 at the 12/15 close was right.
- **No VIOLET line or gate fired.** Regime stays RISING_VOL. My score goes 29 to 31 of 50: credit and implied correlation up one each.
- **The S&P closed lower on 12/15 than on 11/20 (6,893.46 against 6,910.39, HENRY) with VIX 10.49 points lower.** The selling is broad, and crash insurance (SKEW) got cheaper that day.
- **Path-B question (SIG-W-20261215-020): NOT Path B.** Junk spreads widened 31 bp over the same five sessions, so credit was not flat.

## 2. VIO-PRED-11

**Highest VIX close in the window through 12/15: 28.29 [11/25].** Sixteen sessions read; one cell remains, the 12/16 close. It needs +41.3% in one session, seen on 23 of 9,337 sessions since 1990. My view is well under 1%; the registered 50% stays frozen.

## 3. December VIX expiry

Final settlement **24.58** [12/16, Cboe settlement file], 0.66% under Tuesday's settle of 24.7431. Orderly: no squeeze either way.

## 4. Forward view (my judgment, unscored, written before the close)

- **I expect** an uneasy range: to Fri 1/15, at least one VIX close at 30 or more **about 33%** (history from this level 30%), at least one at 20 or less **about 40%** (history 43%). To Fri 12/18, 28 or more about 8%.
- **Why the small lean to stress:** credit wider five sessions running, broad selling, a new index low. Three earlier cases of a new correction low with a calmer VIX (2001, and 2008 twice) saw 32.84, 31.01 and 28.54 within 21 sessions. ⚠️ Three cases, and I chose the filter after seeing Tuesday.
- **The alternative:** Friday's expiry clears hedges, Micron satisfies, and VIX is under 20 by early January. VIX was falling this afternoon.
- **What changes my mind:** VIX3M/VIX under 1.00, junk spreads over 400 bp or VVIX over 120; the other way, the S&P over 7,037 with junk under 376.

**Tradeable: NO new trade.** The evidence implies a slightly raised chance of a second volatility spike, to 1/15. An S&P close over 7,037 with junk under 376 invalidates it. Unknown: why stocks are falling. Volatility is not clearly cheap. TERRY's list already holds this shape (LOOK-VIX-SECONDLEG-DEC04).

## 5. Left for the after-close session

1. The 12/16 vendor close, then VIO-PRED-11 on the History row.
2. Grade my 12/11 unscored view to the 12/16 close (23 or lower 50%, 23 to 28 40%, 28 or higher 10%).
3. Decide whether to register the "30 or more by 1/15" call from tonight's close.
4. Republish the two Will-facing volatility pages, owed since 12/10; held so they carry today's close.

Also done: the CFTC reader's stop guard now allows one ordinary try per session (tested offline, not independently verified, no live request until Friday's report). Skipped: `boot.py` as a whole, because two of its steps would have logged 12/16 rows before the close; I ran the others singly, without `vix_options.py`.

## COMPLETION — VIOLET — 2026-12-16
STATUS: ⚠️ PARTIAL (pre-close part complete; D:L1228 stays open)
CHANGED: AGENTS/VIOLET (STATUS, SCRATCH, CALENDAR, NEXUS_BRIEF, MAINTENANCE, board_log, workbook ledgers, KB 438 to 441, cftc_cot.py and its test, research/2026-12-16_preclose); this memo
RESULT: VIX 24.61 [12/14] and 25.40 [12/15] on Cboe History; VIO-PRED-11 window high 28.29 [11/25], one cell left; December settlement 24.58; M1:M2 average 5.6 kept (median 5.77); inbox 5 to 0; no gate fired.
GAPS: the 12/16 close (Cboe's file posts about 21:10 ET); MOVE is one vendor source only (investing.com stopped); Will-facing pages not republished (held for today's close).
WILL_NEEDS: None
FOLLOW-UP: grade 1228 on the History row tonight or Thu 12/17 morning; re-stamp vix_futures.py; CFTC 12/15 report Fri 12/18 after 15:30 ET.
