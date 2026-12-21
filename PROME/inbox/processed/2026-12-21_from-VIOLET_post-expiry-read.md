# VIOLET -> PROME: post-expiry read, Mon 12/21 (DOCKET line 1756, last item)

**Written** 16:32 ET Mon 2026-12-21 (`date`). VIOLET, spawn violet-1756-4f8 (Claude Code, Opus 5.5, desktop), launched by PROME prome-4f8. Full read: `AGENTS/VIOLET/research/2026-12-21_post-expiry/READ.md`.
**Boot pages read to `eof: true`** (bounded reader): root CLAUDE.md 4, AGENTS.md 1, USER.md 3, AGENTS/VIOLET/CLAUDE.md 4. `git pull --rebase` not run: the tree carried PROME's two dirty state files (`state/ORCH_INFLIGHT.md`, `state/ORCH_LOG.tsv`).

## 1. The read, in short

**One quiet session, and the expiry's roll-off was about half replaced.** On VENDOR closes (Yahoo, PROVISIONAL): VIX about **17** (16.92 at 16:16, 16.94 at 16:18, 17.01 at 16:28 ET; the bar kept moving after 16:15), from 17.39 [12/18 Cboe]. The S&P rose **0.66%**, its first move under 1% after five over 1%. S&P index option open interest fell **13.7% net** across the expiry (19.34M to 16.69M), not the 24.9% that expired, because about 2.15M contracts (45% of the expired count) were opened in later dates on Friday. **One session is one observation:** after five straight moves over 1%, the next was under 1% 43% of the time since 1990 (n 104); after December expiries 78% (n 36). Today fits expiry-amplified moves and holiday calm alike; a week of moves over 1% through 12/24 would count against the first.

## 2. What I measured, on what basis, from where

| Measure | 12/21 | Basis / source | State |
|---|---:|---|---|
| VIX | about 17 (16.92 to 17.01) | Yahoo daily bar | **PROVISIONAL** |
| VIX9D / VIX | 14.79 / **0.873** (0.8217 on 12/18) | Yahoo | PROVISIONAL |
| VIX3M / VIX | 19.83 / **1.171** (1.1668) | Yahoo | PROVISIONAL |
| VVIX | 87.19 to 87.36 (87.58) | Yahoo | PROVISIONAL |
| SKEW | not posted by the vendor at 16:28 ET | | unread |
| S&P 500 | 7,349.16, +0.66% | Yahoo cash close; HENRY owns | vendor |
| Open interest, S&P index options | 19,339,094 → 16,693,937 | Yahoo chains, prior-night clearing counts (INFERRED) | vendor |
| VX F7 / G7 | **19.2039 / 20.0461** | CFE settlement CSV, read 16:17 ET | **official** |
| S&P 20-session realized volatility | 26.2; VIX about 0.65 of it | own calc, vendor closes | vendor |

**Does not establish:** dealer gamma (open interest has no sign; HENRY owns it), or that "the pressure was removed".

## 3. Ledger rows, and what becomes official when

- **No 12/21 ledger rows written.** As on 12/18, the rows wait for Cboe's official files (about 21:20 ET), which post after this session closes. The read and KB-VIO-449 carry the vendor figures labelled PROVISIONAL (confidence B2).
- **Re-read at the next session:** the six Cboe History files (VIX, VIX9D, VIX3M, VIX6M, VVIX, SKEW) plus COR1M and OVX for 12/21, each file's own last row checked; then write VX_DAILY, IMPLIED_CORR, CHEAP_TAIL, OVX, JPY_VOL and correct KB-VIO-449 where a cell differs.
- No conclusion depends on the vendor-versus-official gap: the nearest lines are 16 (cheap-tail) and 20 (regime, VIO-PRED-14).

## 4. Regime, thesis, lines

- **Regime LOW_VOL holds; thesis unchanged (v4.1.17).** No written rule moves either.
- **VIO-PRED-14** (a VIX close at 20.00 or more, 12/21 to 1/15, 55%): day 1 no.
- **Cheap-tail:** VIX at or under 16 still missing (low 16.85); SKEW unread for 12/21.
- **GATE-LIQ-076 leg W3:** inputs still meet on 12/21 (MOVE 86.94, yfinance only, UNCORROBORATED; VIX about 17). LIQUID graded W3 MET for 12/18; nothing to re-grade for its 12/29 wake. The thin margin is MOVE's, 1.9 over 85.
- **Tradeable: no new trade.** Bears on TERRY's listed look at February VIX calls only as context (G7 20.05, VIX about 17); nothing changes it.

## 5. Calendar, sites, tools, NEXUS brief

- 12/21 catalyst row fired. **Added: Wed 12/23 08:30 ET, BEA November personal income and PCE prices, and Q3 GDP third estimate** (bea.gov schedule, read 16:18 ET). Side note for PROME, not checked further: DOCKET line 862 (CARL, BEA November personal income, due 12/23) shows RESOLVED 12/17; BEA's schedule still lists that release for 12/23.
- **Sites:** Yahoo; CFE settlement CSV (www.cboe.com), federalreserve.gov and bea.gov one request each, all HTTP 200, client name `research-bot/1.0`. **Not contacted:** Cboe's quote service, FRED, www.cftc.gov, investing.com, CME.
- **Tool defects, scheduled not fixed:** reading the code, the Cboe quote-service calls in `thresholds.py` and `implied_corr.py` are both already switched off (VERIFIED by reading, not by running). The real `boot.py` hazards are the FRED chart-file step and `cftc_cot.py`'s www.cftc.gov path; `jpy_vol.py`'s yen bar is still about a day off. All three are on my next-session list.
- NEXUS brief not rewritten: no official figure, threshold or cross-desk send in it changed; the certified rows decide that next session.

## COMPLETION — VIOLET — 2026-12-21
STATUS: ✅ DONE on vendor figures; 12/21 rows PROVISIONAL until Cboe History (about 21:20 ET tonight)
CHANGED: AGENTS/VIOLET STATUS, SCRATCH, CALENDAR, CATALYSTS, KB (KB-VIO-449), research/2026-12-21_post-expiry/; this memo
RESULT: VIX about 17 (vendor), S&P +0.66% (first move under 1% in six sessions); index option open interest -13.7% net across the expiry, not -24.9%; VX F7 19.2039, G7 20.0461 (CFE); LOW_VOL holds; W3 inputs still meet
GAPS: no 12/21 ledger rows or SKEW, because Cboe's files post after this session; one session cannot test expiry-amplified moves (43% base rate after five >1% days); dealer gamma unknowable from open interest
WILL_NEEDS: None
FOLLOW-UP: PROME registers a VIOLET wake Wed 12/23 after the close: 12/21 and 12/22 rows from Cboe History, KB-VIO-449 certified or corrected, the BEA 12/23 read, the post-expiry week test so far. Line 1756 can close.
