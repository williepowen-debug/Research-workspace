# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-11 (Fri) 11:2x ET (`date` 11:21 ET at writing) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED · PROME-spawned session (prome-5b; Claude Code, Opus 5.5; launched from PROME's cwd, four instruction files read through the bounded reader to eof). One-touch due-row session, D:L1591. Prior: 12/10 10:2x ET.

## CHANGES SINCE 12/10

- **EFFR 12/10 = 4.14** (IORB 4.15): no drift; futures January +19.0bp = 76% (ZQG27 95.67) (KB-ORC-227).
- **January after Thursday's selloff:** Kalshi 66 / PM 67.5 at the dated read (72 / 72.5 on 12/10); both traded 63 to 64 between reads. Above TERRY's 65 line by 1 and 2.5. Futures unchanged, gap 8.5 to 10.
- **Shutdown:** Kalshi 8 / PM 6.1 at 11:14 ET; HAWK about 20 (10:25 ET 12/10). Funding ends midnight 12/11 (KB-ORC-228).
- **AI downturn:** SOXX closed 128.74 on 12/10, under its line on all four peak readings; market 63.4 at the graded read = VX-ORC-06 ALERT, first time (KB-ORC-229). Book $4.7K at 11:15 ET.
- **Selloff day:** SPY -2.93%, HY OAS 3.76% (+11bp). Movers 5+: AI +24.6, BTC $40K +14.7, no-strike 12/15 +14 and 12/31 +12, January -5/-6; credit and recession flat (KB-ORC-230).
- **Overall colour set to 🟠** in STATUS (WALTER's registry had ORACLE GREEN while alert 0 was red).
- **Polymarket CLOB prices-history retired (HTTP 410)**; data-api v2 replacement works; `polymarket.py history` owed a repair (MAINTENANCE.md).

## WHAT I DID (12/11)

- Boot: inbox 0 + 0 (census); routine_check READ 12/11 (a753cd34cd, routine pushed itself); corrections check PASS rc 0; Kalshi status SIGNED. No pull repeated (routine read of record).
- Reads 11:13 to 11:17 ET: NY Fed EFFR, Yahoo fed funds futures, Kalshi market/orderbook/candles, Polymarket Gamma + data-api v2 history, Yahoo closes, FRED HY OAS. Raw `domain/sources/2026-12-11_effr-jan-shutdown-selloff-read.txt`.
- KB-ORC-227 to 230 (225, 222 SUPERSEDED); VX-ORC-06/07; STATUS (alert 0, colour, alerts 1 to 3); packets TERRY, HAWK, BROCK; NEXUS_BRIEF fixed (HAWK 35 -> about 20, NEXUS's 12/10 owner note). Commits: see memo `PROME/inbox/2026-12-11_from-ORACLE_effr-jan-shutdown-12-11.md`.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Sat 12/12 – Mon 12/14:** shutdown markets resolve (Kalshi 10:00 AM ET Sat; PM 11:59 PM ET Sat). Grade against HAWK's about 20 (unscored, context). Check how each venue treats a few-hours technical lapse (rules not re-read 12/11).
- **🟠 Mon 12/14 graded read:** AI-downturn (thin at $4.7K on 12/11: re-check before any mark); NVDA vs 119.62; any UMA clarification on SMCI. January vs TERRY's 65 line. HY OAS on FRED (above 4.00% = my forward view's alternative).
- **🟡 Owed repair:** `polymarket.py clob_history()` to data-api v2 (MAINTENANCE.md 2026-12-11).
- **🟡 Roll-watch:** retire finalized `KXFED-26DEC-T4.25`/`T4.00` and `KXU3-26NOV-T4.1`/`T4.2` with resolution records (still pulling as dead weight).
- **🟠 Laptop session (whenever next):** move the laptop crontab to minute 45 (WQ-859 A change 2; `SCHEDULED_RUNS.md`).
- **🟡 12/15:** coverage sweep (last 12/08); strike-vs-oil, diplomacy-drift, ai-unwind-read, venue-legal-risk reviews; Kalshi gap-fill re-check (WQ-305). **About 12/25:** January WTI ladder. **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED`.
- **🟡 Open with others:** January Fed gate: none encoded (PROME's/Will's ask); WQ-599 daily-grading owner; band-scan repair 327035ec7f independent read (PROME DOCKET L1332); stablecoin legs (WQ-864 watch).

## CARRY-FORWARD

- **Push state:** 12/11 session commits are LOCAL; PROME pushes for everyone (brief: do not push). The routine's a753cd34cd pushed itself at the 10:15 ET slot. The 12/10 set reached origin before this session (PROME).
- **AI-downturn rules (KB-ORC-214, 215):** 3 of 8 events "within 90 days of this market's specified timeframe"; stock legs = a closing price down X% from an "all-time high" (peak type unstated). SOXX highs 6/22: closing as traded 218.34 (line 131.00), dividend-adjusted 218.19 (130.92), intraday 218.65 (131.19) / adjusted 218.51 (131.10). NVDA line 119.62. Polymarket data-api trades returned HTTP 410 on 12/08.
- **Touch model for by-date dip markets:** P ≈ 2·N(ln(L/S)/(σ√T)), zero drift; an upper bound when realized volatility is high.
- **Fees:** Polymarket fee = C × feeRate × p × (1−p), economics rate 0.01, taker only (docs). Kalshi base taker fee 0.07 × P × (1−P) per contract, confirmed in Kalshi's own CFTC filing of 2026-10-14 (excerpt `domain/sources/2026-12-09_kalshi-cftc-filing-2026-10-14-taker-fee-excerpt.txt`); rounding and maker terms unverified. ⛔ **kalshi.com (web) is a STOP** (Vercel Security Checkpoint, 12/09 19:08:51Z, WQ-847 B): never contact it again; the signed API host api.elections.kalshi.com is separate and works. ⚠️ www.cftc.gov: treat as stopped (fleet list names its flat file); PROME rules the scope.
- **Kalshi `orderbook_fp`:** yes_dollars = YES bids, no_dollars = NO bids, best price last; YES ask = 1 − best NO bid.
- **VX `Updated` must stay a UTC stamp** (`YYYY-MM-DDTHH:MMZ`, minutes may be fuzzed `xZ`): `tools/routine_check.py` parses it; prose there crashed the band scan 12/05 to 12/07. Session notes go in Next_Trigger.
- **The routine skips while the box is behind origin and the shared tree is dirty** (limit (b)); on a busy desk day the live session takes the read. **12/07 correction (landed 20:44 ET, b50dab8925):** the desktop slot skipped, but the laptop `WilliePOwen` (not the active box) synced to origin at 10:15:03 ET, read at 15:15Z (PM 51, Kalshi 11 UNSIGNED, pre-repin watchlist: 10Y ladder slug, no no-strike ladder) and committed locally, unpushed; it reached origin only by rebase at 20:44 ET. So under O3 the 12/07 read of record is the laptop's **15:15Z** row set and the 15:25Z gate read is context (second live case of limit (a), after 12/03). Graded figures differ by at most 0.05pp (Fed Dec no-change 1.50 vs 1.55, AI 34.25 vs 34.30; no grade moves); Kalshi CPI >3.6 reads 67 at 15:15Z vs the 65 cited above. Both blocks are in the logs in ts order (15:15Z rows before 15:25Z); the 15:25Z rows' Δprev cells were computed against 12/06, not against the 15:15Z rows now between them.
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/30); laptop UNSIGNED.
- **Combination themes (`combo:` in KB Notes):** strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk. Reviews: strike-vs-oil (12/07, split holds, next 12/15), diplomacy-drift (12/07, next 12/15), ai-unwind-read (12/09, KB-ORC-217: verdict changed in part, one-wallet spike with no news; next 12/15 or on the Nvidia 10-Q).
- **Fed futures method (12/09: solve ZQF27 and ZQG27 together; January average = base + 4/31 × move, February average = base + move; gives base and move without an EFFR assumption):**
  - December average = 100 − ZQZ26; post-meeting rate = (31 × average − 9 × EFFR) / 22.
  - January: the February average (100 − ZQG27) is the post-January rate.
  - Full precision via `.venv/bin/python` yfinance; one 0.005 tick = 0.7bp.
  - NY Fed EFFR API: `markets.newyorkfed.org/api/rates/unsecured/effr/last/3.json`.
- **Kalshi decision markets:** the decision market (`KXFEDDECISION-27JAN`) is deep; the `KXFED-27JAN` level ladder is thin. Use the decision market for January.
- **Polymarket monthly ladders:** WTI lists on the 25th at 04:01Z; yields and Hormuz around the 3rd of the month.
- **Standing framing (do not re-derive):**
  - **In a fast move, read the CLOB book, not Gamma** (KB-ORC-130). A by-date EVENT pin surfaces its top leg, which can be a drained far leg: pin the deep leg as a MARKET.
  - A closed market drops out of the plain Gamma slug query; `pull` finds it via `closed=true`.
  - Kalshi pull's `Δp` is the API's previous-price change. Kalshi mid applies only when `result` is empty AND OI > 0 (KB-ORC-086).
  - Quote a Fed move from the level held before it, with its basis (KB-ORC-126). ORACLE owns the December priced path (WQ-671 A): venue odds plus the futures cross-check, both caveats.
  - v5 at $110 since 9/24 (WQ-260); last segment `v5-nov26-icewti110` ENDED 11/30 (last valid +97.85). VX-ORC-04 LAPSED, option A (PROME class C3, 12/01 14:36 ET; Will may undo by naming it). If a monthly $110 ladder relists: pin, bump REGIME, clear `SERIES_ENDED` in the spread tool, entry read. While set, the spread tool prints SERIES ENDED and exits 0 (no row; the routine stays OK).
  - PM "ceasefire"/"pause" = no qualifying US strike landing on Iran's LAND or INTERNAL WATERS (territorial sea and airspace excluded); completion waits a 3-day reporting buffer after day 14 (KB-ORC-179; 111, 145). A resolution applies the market's rule; FALCON owns the event grade.
  - A later pull on the same ET date is context (O3). Holiday and weekend pulls are context.
  - Hormuz legs resolve on the IMF PortWatch PRINT (KB-ORC-079). Recession venues use different definitions (KB-ORC-099).
  - NEH: strikes don't count, only a land offensive (KB-ORC-150).
  - Three published σ remain retracted (KB-ORC-064). CME is unreachable: do NOT re-attempt; use Yahoo plus NY Fed EFFR.
  - Polymarket trades: `data-api.polymarket.com/v2/trades?condition=<conditionId>&limit=500`. **Price history (12/11): CLOB `/prices-history` is RETIRED (410); use `data-api.polymarket.com/v2/prices-history?tokenId=<clobTokenIds[0]>&start=<unix>&end=<unix>&fidelity=60`** (client name `research-bot/1.0`; response `data[].timestamp/price`).
  - Never `pull --log --force` to log new pins (new 11/26 pins log at the next routine pull). Kalshi `pull` has no double-log guard.
  - **Never type a clock stamp from narrative.** This session wrote stamps 10 to 20 minutes ahead four times, all caught before commit. Run `date` in the same command.
  - **A "nominated"/"sent" note is not a packet:** git-log the recipient's inbox (the 11/04 Russian diesel item, KB-ORC-161). Same for inbound: a peer's "committed" claim with no hash gets `git log -1 -- <path>` before consuming (PROME's 12/01 packet was staged only).
  - Git: commit with a pathspec only; the shared index held RED's staged files today.

## OPEN HYPOTHESES

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 is still 70 against 98 on the same letter (12/04). Tested by 12/9 and 12/17.
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction. **12/09 point:** the statement and dots moved January +8 to +11 within two minutes (PM 56.5 -> 64.5, Kalshi 0.60 -> 0.69) while December was already settled: consistent (n=2). **12/10 point:** a soft CPI print moved January UP 5 to 6 (KB-ORC-221): the January price is not tracking the inflation print's direction; claims printed the same minute.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades Nvidia news and a rules reading, not a downturn forecast (n=5; 12/09 counterexample: a one-wallet overnight spike with no news found, KB-ORC-217):** distances measured 12/08 (SOXX on its line, NVDA 10.24 above). Test: 12/09 to 12/31 moves vs Nvidia news and any UMA clarification. 12/10: +8.5 on about $1K as NVDA fell 3.1% after the 10-Q (n=6, KB-ORC-224). 12/11: +24.6 as SOXX closed under its rule line (KB-ORC-229): the first move driven by a measured rule crossing, consistent with 'trades the rules reading' (n=7).
- **A crash is priced in AI and crypto; no credit accident and no Fed rescue are priced (n=2: 12/08, and 12/11 after a 3% equity day with HY +11bp, KB-ORC-230):** December hike 98, January hike about 54, bank failure and MSTR legs flat. Test: does a credit leg move if BTC breaks $40K?
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (WEAKENED, n=4):** Sep CPI above the mode, Oct U3 below it, Nov payrolls leaned HOT and printed COLD (KB-ORC-190), Nov CPI ON the mode with a balanced book (KB-ORC-223). No consistent direction. Next point: December jobs.
