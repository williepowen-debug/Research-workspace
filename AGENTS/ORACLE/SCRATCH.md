# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-08 (Tue) 19:3x ET (`date`) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED · Live session with Will (Claude Code, Opus 5.5; launched in `AGENTS/ORACLE/`, root and local instructions read explicitly). Closeout on Will's word ("lets close out"). Prior: 12/07 10:3x ET.

## CHANGES SINCE 12/07

- **Fed 12/9:** 12/08 read PM +25 97.75 / Kalshi 97 / futures +25.4bp; GATE-ORC-12 ALERT HELD (KB-ORC-208). January PM 53.5 / Kalshi 54 / +17.1bp.
- **AI downturn:** read 26.3 (back under Watch) after a CLOB high of 45.95 on 12/07; context 33.2 at 21:12Z. The market is a rules bet (KB-ORC-214). SOXX closed 130.95 on 12/08 against a 131.00 line: AMBIGUOUS, leaning MET (KB-ORC-215). NVDA 129.86 vs its 119.62 line.
- **Iran:** four Critical 48h CLOB moves (AI, no-strike 12/31 and 12/22, pause by 11/30) on small flow; cause not established (KB-ORC-210).
- **Shutdown:** Kalshi by 12/12 29 / PM 30.5 (KB-ORC-211). **Crypto:** BTC to $40K by 12/31 about 40; no owning desk → WQ-864 (KB-ORC-212). **2027 recession:** Kalshi 27 / PM 32.5 (KB-ORC-213).
- **WQ-859 A** (PROME 3d60b6e767, 12/07 23:24 ET): built and installed (801a7caae6). The routine pushes its own commit only when alone ahead of origin. Root CLAUDE.md amended the same day.

## WHAT I DID (12/08)

- Boot: inbox 0. Gate read graded from the 10:15 ET routine row set (c0ceb2aecb): 3a14771fce (VX-ORC-06, 07, 12; CLOB evidence in `domain/sources/2026-12-08_clob-*`). Packets HAWK, BRENT, FALCON, TERRY, RED (6d37f8e9d9). Memo to PROME (2f29af1666).
- WQ-859 A push step and extended live test installed (801a7caae6); `SCHEDULED_RUNS.md` carries the limits.
- Will: "sweep of the future markets" → movers plus coverage sweeps (6d1432b187); BTC dip ladder re-pinned ($40K T2, $30K T3), Kalshi 2027 recession pinned (T1). Crypto-owner packet to PROME (897295da90; filed as WQ-864) and TERRY (b71359f58d; NO CARD on the price leg).
- Will: "report of all notable movement" → `analysis/2026-12-08_prediction-market-movement-report.md` (8558730eeb); TERRY packet on the AI-downturn rules (66f75da1a9). Context pull about 19:25Z; the spread tool printed SERIES ENDED (no row, as designed).
- PROME asks: January Fed handoff to TERRY for WQ-868 angle A (c0ce14a3bc; rules, books, fees; no trade view); SOXX leg graded early (40a082f48c, KB-ORC-215; reply sent by SendMessage).
- Inbox: HENRY's CPI-basis question answered (60f70a19c1); RED's recession span applied to STATUS (6271e54d53); both filed. Inbox 0 at closeout (both lanes).
- All of the above reached origin before closeout (another desk's safe-push carried them; `git branch -r --contains` checked 19:27 ET).

## NEXT SESSION (dated, priority-flagged)

- **🔴 Wed 12/09 10:15 ET (separate wake):** gate read (routine row or live, first pull of the ET date). Grade GATE-ORC-12/VX-ORC-12, VX-ORC-06 (AI), VX-ORC-07 from CLOB pairs; first 48h pair on the BTC $40K leg; check whether the MSTR bankruptcy or stablecoin legs moved. **State the SOXX leg grade per KB-ORC-215 in the read memo** (PROME's ask: which peak and price type the rules use; met, not met or ambiguous). Name the cron-log line (PUSHED, NO PUSH with its ahead count, or PUSH REFUSED) in the 12/09 memo to PROME (DOCKET 1508). Nvidia 10-Q (EDGAR is the truth). ai-unwind-read review.
- **🔴 Wed 12/09 14:00 ET:** grade Critical TRUE/FALSE on the statement; VX-ORC-12 retires; January becomes the live Fed question.
- **🟠 12/10:** November CPI (">3.7" needs a published 3.8; HENRY answered) → print-miss-direction point; bank-book-depth, venue-legal-risk, polymarket-integrity reviews. **12/11–12/12:** funding lapse (Kalshi 29 at 12/08).
- **🟠 Laptop session (whenever next):** move the laptop crontab to minute 45 (WQ-859 A change 2; `SCHEDULED_RUNS.md`).
- **🟡 12/15:** coverage sweep (last 12/08); no-strike through-12/15 date; strike-vs-oil and diplomacy-drift reviews; Kalshi gap-fill re-check (WQ-305). **About 12/25:** January WTI ladder ($110 relist restarts the spread series). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Open with others:** WQ-864 crypto owner (Will's); WQ-599 daily-grading owner; band-scan repair 327035ec7f independent read (PROME DOCKET L1332). Offered to Will, unanswered: publish the movement report as a page; a futures-contract sweep.

## CARRY-FORWARD

- **Push state:** all ORACLE commits through 40a082f48c are on origin (checked 19:27 ET). This closeout commit is pushed by `scripts/safe-push.sh` at the end of this session; check its receipt line.
- **AI-downturn rules (KB-ORC-214, 215):** 3 of 8 events "within 90 days of this market's specified timeframe"; stock legs = a closing price down X% from an "all-time high" (peak type unstated). SOXX highs 6/22: closing as traded 218.34 (line 131.00), dividend-adjusted 218.19 (130.92), intraday 218.65 (131.19) / adjusted 218.51 (131.10). NVDA line 119.62. Polymarket data-api trades returned HTTP 410 on 12/08.
- **Touch model for by-date dip markets:** P ≈ 2·N(ln(L/S)/(σ√T)), zero drift; an upper bound when realized volatility is high.
- **Fees:** Polymarket fee = C × feeRate × p × (1−p), economics rate 0.01, taker only (docs); Kalshi quadratic_with_maker_fees, multiplier 1, formula unverified (schedule PDF returned 429: do not retry).
- **Kalshi `orderbook_fp`:** yes_dollars = YES bids, no_dollars = NO bids, best price last; YES ask = 1 − best NO bid.
- **VX `Updated` must stay a UTC stamp** (`YYYY-MM-DDTHH:MMZ`, minutes may be fuzzed `xZ`): `tools/routine_check.py` parses it; prose there crashed the band scan 12/05 to 12/07. Session notes go in Next_Trigger.
- **The routine skips while the box is behind origin and the shared tree is dirty** (limit (b)); on a busy desk day the live session takes the read. **12/07 correction (landed 20:44 ET, b50dab8925):** the desktop slot skipped, but the laptop `WilliePOwen` (not the active box) synced to origin at 10:15:03 ET, read at 15:15Z (PM 51, Kalshi 11 UNSIGNED, pre-repin watchlist: 10Y ladder slug, no no-strike ladder) and committed locally, unpushed; it reached origin only by rebase at 20:44 ET. So under O3 the 12/07 read of record is the laptop's **15:15Z** row set and the 15:25Z gate read is context (second live case of limit (a), after 12/03). Graded figures differ by at most 0.05pp (Fed Dec no-change 1.50 vs 1.55, AI 34.25 vs 34.30; no grade moves); Kalshi CPI >3.6 reads 67 at 15:15Z vs the 65 cited above. Both blocks are in the logs in ts order (15:15Z rows before 15:25Z); the 15:25Z rows' Δprev cells were computed against 12/06, not against the 15:15Z rows now between them.
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/30); laptop UNSIGNED.
- **Combination themes (`combo:` in KB Notes):** strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk. Reviews 12/07: strike-vs-oil (split holds, next 12/15), diplomacy-drift (drifting AWAY, next 12/15), ai-unwind-read (follows Nvidia news, next 12/09; 12/08 KB-ORC-209, 213).
- **Fed futures method:**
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
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades Nvidia news and a rules reading, not a downturn forecast (n=5):** distances measured 12/08 (SOXX on its line, NVDA 10.24 above). Test: 12/09 to 12/31 moves vs Nvidia news and any UMA clarification.
- **A crash is priced in AI and crypto; no credit accident and no Fed rescue are priced (n=1, 12/08):** December hike 98, January hike about 54, bank failure and MSTR legs flat. Test: does a credit leg move if BTC breaks $40K?
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=3):** 12/04 point: payroll venues leaned HOT, print COLD (KB-ORC-190); U-3 close to modal. Next point November CPI (12/10).
