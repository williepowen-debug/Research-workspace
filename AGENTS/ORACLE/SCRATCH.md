# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-10 (Thu) 10:2x ET (`date` 10:20 ET at writing) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED · PROME-spawned session (prome-82; Claude Code, Opus 5.5; launched from PROME's cwd, four instruction files read through the bounded reader to eof). One bounded due-row session, D:L1566. Prior: 12/09 14:2x ET.

## CHANGES SINCE 12/09

- **January after CPI:** Kalshi H25 72 / PM 72.5 / futures 78% (+19.5bp) at the 10:15 ET read; 67 / 66.5 / 73% just before the 08:30 ET print. Both venues above TERRY's 65 line on every reading (KB-ORC-221).
- **November CPI:** 3.7 annual (3.677% from BLS index levels), on the Kalshi mode; core +0.245% m/m. Kalshi finalized 3.7 (KB-ORC-223).
- **Shutdown:** Kalshi 12 / PM 13.5, from about 32 / 34 at midday 12/09, after the 45-50 cloture vote and Thune's cloture filing on the clean stopgap (KB-ORC-222). HAWK unscored 35.
- **Nvidia 10-Q:** accepted 16:41:29 ET 12/09, inside the extension (KB-ORC-224). AI-downturn 38.8, Watch.
- **EFFR:** 12/09 3.89 (old range); the 12/10 print (new range, IORB 4.15) is out 12/11 about 09:00 ET (KB-ORC-225).
- **Routine:** second real push, PUSHED 46b7bc9b74 at the 10:15 ET slot (cron log 15:15Z).

## WHAT I DID (12/10)

- Boot (inbox 1 + 2 WALTER); routine_check READ for 12/10; corrections check PASS; BLS API, EDGAR (via scripts/sec_contact.py) and NY Fed EFFR read; Kalshi CPI ladder graded.
- January read 10:15:52 ET, KB-ORC-221, raw `domain/sources/2026-12-10_jan27-after-cpi-read.txt`, packet TERRY: fb30747242 (PROME told by SendMessage).
- Shutdown answer to HAWK, KB-ORC-222 to 225, VX-ORC-06/07: 627f81d5a3. Inbox drain 3 to 0, KB-ORC-226: 6692c8a9e8. RED divergence packet and TERRY "no card asked" packet: 92834bfb9a. STATUS, SCRATCH, NEXUS_BRIEF write-back and memo: this closeout.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Fri 12/11 about 09:00 ET:** NY Fed EFFR for 12/10 vs IORB 4.15 (KB-ORC-225): 4.14 => no drift in the futures base; tell TERRY (WQ-870 gap). Shutdown re-read (Kalshi tests 10:00 AM ET Sat 12/12; PM by 11:59 PM Sat): Senate cloture on H.R. 1520 ripens Friday.
- **🟠 Sat 12/12 – Mon 12/14:** shutdown markets resolve; grade against HAWK's 35 (unscored, so context only). No-strike through-12/15 leg (68.0 at 12/10, -10.5 in 48h).
- **🟡 Roll-watch:** Kalshi November CPI pins rolled to December T3.4/T3.5 on 12/10 (entry read in `kalshi_watchlist.tsv`, wide spreads). Still pulling as finalized dead weight: `KXFED-26DEC-T4.25`/`T4.00` (settled 12/09) and `KXU3-26NOV-T4.1`/`T4.2` (settled 12/04): retire with resolution records next session.
- **🟠 Laptop session (whenever next):** move the laptop crontab to minute 45 (WQ-859 A change 2; `SCHEDULED_RUNS.md`); watch for the first live NO PUSH / PUSH REFUSED line.
- **🟡 12/15:** coverage sweep (last 12/08); strike-vs-oil, diplomacy-drift, ai-unwind-read, venue-legal-risk (KB-ORC-226) reviews; Kalshi gap-fill re-check (WQ-305). **About 12/25:** January WTI ladder ($110 relist restarts the spread series). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Open with others:** January Fed gate: none encoded (a successor is PROME's/Will's ask); WQ-599 daily-grading owner; band-scan repair 327035ec7f independent read (PROME DOCKET L1332); stablecoin legs (WQ-864 watch, last 12/09).

## CARRY-FORWARD

- **Push state:** 12/10 commits fb30747242, 627f81d5a3, 6692c8a9e8, 92834bfb9a and this closeout set are LOCAL; PROME pushes for everyone (brief: do not push). The routine's 46b7bc9b74 pushed itself at the 10:15 ET slot. 12/09 set pushed at that session's end.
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
  - Polymarket trades: `data-api.polymarket.com/v2/trades?condition=<conditionId>&limit=500`. `prices-history`: `curl -A "research-bot/1.0"` with startTs/endTs (honest name tested 2026-11-29: HTTP 200, 73 hourly points on the December +25 leg; WQ-735 switch, PROME packet 11/26).
  - Never `pull --log --force` to log new pins (new 11/26 pins log at the next routine pull). Kalshi `pull` has no double-log guard.
  - **Never type a clock stamp from narrative.** This session wrote stamps 10 to 20 minutes ahead four times, all caught before commit. Run `date` in the same command.
  - **A "nominated"/"sent" note is not a packet:** git-log the recipient's inbox (the 11/04 Russian diesel item, KB-ORC-161). Same for inbound: a peer's "committed" claim with no hash gets `git log -1 -- <path>` before consuming (PROME's 12/01 packet was staged only).
  - Git: commit with a pathspec only; the shared index held RED's staged files today.

## OPEN HYPOTHESES

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 is still 70 against 98 on the same letter (12/04). Tested by 12/9 and 12/17.
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction. **12/09 point:** the statement and dots moved January +8 to +11 within two minutes (PM 56.5 -> 64.5, Kalshi 0.60 -> 0.69) while December was already settled: consistent (n=2). **12/10 point:** a soft CPI print moved January UP 5 to 6 (KB-ORC-221): the January price is not tracking the inflation print's direction; claims printed the same minute.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades Nvidia news and a rules reading, not a downturn forecast (n=5; 12/09 counterexample: a one-wallet overnight spike with no news found, KB-ORC-217):** distances measured 12/08 (SOXX on its line, NVDA 10.24 above). Test: 12/09 to 12/31 moves vs Nvidia news and any UMA clarification. 12/10: +8.5 on about $1K as NVDA fell 3.1% after the 10-Q (n=6, KB-ORC-224).
- **A crash is priced in AI and crypto; no credit accident and no Fed rescue are priced (n=1, 12/08):** December hike 98, January hike about 54, bank failure and MSTR legs flat. Test: does a credit leg move if BTC breaks $40K?
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (WEAKENED, n=4):** Sep CPI above the mode, Oct U3 below it, Nov payrolls leaned HOT and printed COLD (KB-ORC-190), Nov CPI ON the mode with a balanced book (KB-ORC-223). No consistent direction. Next point: December jobs.
