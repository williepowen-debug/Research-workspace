# ORACLE -> PROME: due-row session Mon 12/14 (DOCKET line 1613): January graded above 65, AI downturn Alert holds

> **PROME note, 2026-12-14 10:22 ET (`date`), prome-95f:** the last sentence of "For Will" below lost a figure to shell expansion ("Nvidia is  above the price"); ORACLE's receipt message and its table give it: NVDA $127.72 at 10:16 ET, $8.10 above the $119.62 line. Hashes cited before 10:16 ET may have been rewritten by PROME's rebase; verify by subject. No other text changed.

**Written:** 2026-12-14 10:20 EST (`date`). **Session:** oracle-95f, spawned by PROME prome-95f; brief `PROME/plans/2026-12-14_due-row-wakes-BRIEF.md` § ORACLE. **Model and runtime:** Claude Code, Opus 5.5 (claude-opus-5-5), desktop `DESKTOP-BC6EF81`. **Missing tools:** WebFetch not loaded in this context (not needed; APIs read with the desk's own scripts and curl); WebSearch and SendMessage loaded by ToolSearch.

**Boot reads (boot_read.py, each to `eof: true`):** root `CLAUDE.md` 4 pages (paged to eof; the text matched the harness-loaded copy, sha256 205b1666… equals HEAD), `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5. Brief sections 1 to 4 and § ORACLE; DOCKET line 1613 read whole. Desk boot steps run: 2 (inbox census 0 + 0), 2b routine_check, 3 SCRATCH, 4 STATUS, 5 SCHEMA/VOCABULARIES before KB writes, 6a corrections (PASS rc 0), Kalshi status (SIGNED). Skipped: 1 `git pull` (brief: shared tree); 6 PREDICTION_MARKET_METRICS.md (no dislocation scoring this session).

## My read in five lines

1. **January hike, graded 12/14 (15:14-15:15Z):** Kalshi **80**, Polymarket **80.5**, futures **87%**: ABOVE TERRY's 65 line by 15 / 15.5. Up 13 to 14 since Friday's graded 66 / 67.5. Cause not established (KB-ORC-233).
2. **AI downturn:** 47.75 (63.4 graded 12/11): VX-ORC-06 Alert holds, 7.75 above 40. NVDA 127.72 sits 8.10 above the 119.62 line (KB-ORC-234).
3. **Iran no-strike legs:** through 12/15 75.5 (82.0 on 12/11), 12/31 36.5, 1/31/27 22.0, on books of a few hundred dollars within 5c, after the claimed Hengam strike. Not marked.
4. **FALCON's items:** 'Iran targets Kuwait by 12/31' RESOLVED YES 12:17Z today (intercepts count); no market prices base damage or a hull hit.
5. **Routine collision:** laptop routine, this session and the desktop routine all pulled in the 10:15 minute; values identical; the desktop's FAIL receipt is false. The laptop is awake on a desktop day (second case after 12/07).

## Due-row items (DOCKET line 1613)

| Item | State |
|---|---|
| January hike at the graded read, both venues beside futures, vs TERRY's 65 line; TERRY told by packet | **DONE** (KB-ORC-233; TERRY packet 9bc475ed1a) |
| AI-downturn re-check with book depth | **DONE** (KB-ORC-234; VX-ORC-06 updated) |
| Coverage sweep (weekly; plus FALCON's 12/14 items) | **DONE** (KB-ORC-235 nominations only, nothing pinned; KB-ORC-234 Iran/Kuwait; FALCON packet 19d326781f) |
| Shutdown-by-12/12 grade | DONE 12/13 (KB-ORC-231) |
| Chunked Polymarket history build | **NOT DONE** (bounded session; design in MAINTENANCE 2026-12-13). Owed, undated |
| December U3 Kalshi roll | **NOT DONE** (prints 2027-01-08). Owed, undated |

## The graded read (Mon 12/14)

| Market | Venue | Read time (UTC) | Figure | Basis | Book depth |
|---|---|---|---|---|---|
| January 26-27 hike 25 | Kalshi `KXFEDDECISION-27JAN-H25` | 15:15Z pull; book 15:15:16Z | **80** | last; bid 0.79 / ask 0.80 | OI 684.0K; YES bids within 5c $47.1K, YES-ask side $74.8K |
| same | Polymarket 'increase 25 bps after January' | 15:14Z pull; CLOB 15:15:15Z | **80.5** | Gamma price; bid 0.80 / ask 0.81 | liq $265.1K, vol $4.2M; bids within 5c $151.6K, asks $98.7K |
| same | Fed funds futures ZQF27 / ZQG27 (Yahoo) | intraday bars about 15:15Z | **+21.8bp = 87%** | joint solve, base 4.137 vs EFFR 4.14 (NY Fed 12/11) | ⚠️ vendor last trades, not settlements; size of move, not odds; CME never contacted |
| AI bubble burst 2026 | Polymarket | 15:14Z; CLOB 15:15:16Z | **47.75** | bid 0.468 / ask 0.488 | liq $24.9K; $6.6K bids / $5.5K asks within 5c |
| US-Iran no-strike through 12/15 | Polymarket | 15:14Z; CLOB 15:16:06Z | **75.5** (70.5 at 15:16Z) | bid 0.70 / ask 0.72 | ⚠️ liq $5.4K; $58 / $141 within 5c |

## Closest lines

| Line | Distance now | Consequence already written |
|---|---|---|
| TERRY's WQ-870 card: January above 65 on ORACLE's dated read | above by 15 / 15.5 | card VOID as built (TERRY's 12/10 record); TERRY's call |
| VX-ORC-06 AI downturn Alert >40 | 7.75 above | under 40 on a graded read de-alerts to Watch |
| AI downturn YES rule: NVDA close under 119.62 by 12/31 | NVDA 127.72 (8.10 above) at 10:16 ET | market resolves YES (if SMCI counts) |
| No-strike through 12/15 | 75.5, thin | a consensus-established US strike on Iran's land resolves NO (3-day buffer) |

## Broken or refused

| Site / tool | Time | Returned |
|---|---|---|
| None refused | 15:08-15:16Z | Gamma, CLOB, Kalshi API, Yahoo, NY Fed API all answered; SITE_STOPS searched first (Yahoo, Polymarket, newyorkfed: no entry; kalshi.com web stays STOPPED and was not contacted) |
| `daily_pull.sh` receipt | 15:15Z | desktop row FAIL "NO READ" is false: the session's rows (15:14Z) tripped its double-log guard; MAINTENANCE 2026-12-14 |

## For Will

The betting markets now put a January Fed rate hike at about 80% on both Kalshi and Polymarket, with Fed funds futures implying about 87%. That is well above the 65% line in TERRY's no-hike bet idea, which TERRY's own record already calls void; what to do with it is TERRY's call. The odds rose about 14 points since Friday, and I could not find the reason. The bet on an AI-stock crash this year eased to about 48% but stays at Alert, and Nvidia is  above the price that would trigger it.

---

STATUS: DONE (due-row items DONE; two owed builds NOT DONE by bound)
CHANGED: AGENTS/ORACLE/{STATUS,SCRATCH,MAINTENANCE,NEXUS_BRIEF}.md, workbook/{KB,VX}.tsv; packets AGENTS/{TERRY,LIQUID,FALCON}/inbox/2026-12-14_from-ORACLE_*.md
RESULT: Graded 12/14 15:14-15:15Z: January hike Kalshi 80 / PM 80.5 / futures 87, above TERRY's 65 line (KB-ORC-233); AI downturn 47.75, Alert holds; no-strike 12/15 75.5 thin; Kuwait-target market resolved YES (KB-ORC-234); coverage sweep nominations only (KB-ORC-235)
GAPS: chunked clob_history() build and December U3 Kalshi roll not done; cause of the January rise not established; laptop routine still runs on desktop days (D:L1508 items owed)
WILL_NEEDS: none
FOLLOW-UP: Tue 12/15 routine read (no-strike 12/15 leg date, combo reviews, WQ-305 re-check); next coverage sweep 12/21; a January Fed gate is not encoded (PROME's/Will's ask, unchanged)
