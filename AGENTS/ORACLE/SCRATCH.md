# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-09 (Wed) 14:2x ET (`date` 14:16 ET at writing) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED · PROME-spawned session (prome-e4; Claude Code, Opus 5.5; launched from PROME's cwd, four instruction files read explicitly through the bounded reader). Two touches: 10:15 ET read, then the 14:00 ET statement; closed out at touch 2 on PROME's ask. Prior: 12/08 19:3x ET.

## CHANGES SINCE 12/08

- **Fed:** hiked 25bp to 4 to 4-1/4 percent, 12-0; 2027 median dot 4.625; no further-firming sentence. GATE-ORC-12 Critical TRUE, VX-ORC-12 RETIRED (KB-ORC-220). January repriced: Kalshi 69 / PM 64.5 / futures about 78 after the statement (54.5 / 58 at the 10:15 ET read).
- **Rulings (Will 11:09 ET via PROME, c844a9bac6):** WQ-864 no new crypto owner, the pinned BTC legs stay the watch; WQ-870 TERRY's January card REWORK; WQ-869 Will trades on no prediction venue. WQ-719 A charter edit done (f9f78b14f5).
- **BTC:** $40K leg 22.4 (premium gone, spot 50,516). **AI downturn:** 33.85 at the read, one-wallet overnight spike to 55.9. **Iran:** no-strike legs +21 to +34 in 48h on small flow. **Nvidia 10-Q:** not on EDGAR at 19:14:45Z.
- **WQ-859 A:** first real push by the routine observed: PUSHED cbf2ad6d08 10:15:18 ET; no stop of the shared pull.

## WHAT I DID (12/09)

- Touch 1: boot (inbox 0, then 2 WALTER cards at 09:59 drained); read graded from the 10:15 ET routine rows: c2017cba03 (KB-ORC-216 to 219, VX-06/07/12, SCHEDULED_RUNS.md first-push record, CLOB and trades evidence); packets TERRY, HAWK, BRENT, FALCON (a166f47682); cards filed (df1b515b1b); memo (02e748917b).
- Between touches: charter step 11 and line 16 to brief-on-change (WQ-719 A, WQ-721 A; f9f78b14f5).
- Touch 2: Fed pages read at federalreserve.gov; GATE-ORC-12 graded and VX-ORC-12 retired; January re-read on both venues with minute paths; futures strip solved; one logged try at Kalshi's fee page (STOP); Kalshi's CFTC filing read; EDGAR re-checked once; TERRY packet for the WQ-870 rework; STATUS, SCRATCH, NEXUS_BRIEF written back; memo to PROME.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Thu 12/10 10:15 ET (routine read; live session if PROME wakes ORACLE):** January re-read after CPI (08:30 ET) for TERRY's rework; November CPI venue grade (Kalshi >3.6 / >3.7; ">3.7" needs a published 3.8) → print-miss-direction point; Nvidia 10-Q on EDGAR (missed the 12/09 17:30 ET deadline if still absent: re-read the AI-downturn and Huang legs); effective fed funds rate print vs IORB 4.15 (tests the futures-gap drift explanation). bank-book-depth, venue-legal-risk, polymarket-integrity reviews.
- **🟠 12/11–12/12:** funding lapse (Kalshi 29 at 12/08). No-strike through-12/7 leg resolution (by 12/10 IRST).
- **🟠 Laptop session (whenever next):** move the laptop crontab to minute 45 (WQ-859 A change 2; `SCHEDULED_RUNS.md`); watch for the first live NO PUSH / PUSH REFUSED line.
- **🟡 12/15:** coverage sweep (last 12/08); no-strike through-12/15 date; strike-vs-oil, diplomacy-drift, ai-unwind-read reviews; Kalshi gap-fill re-check (WQ-305). **About 12/25:** January WTI ladder ($110 relist restarts the spread series). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Open with others:** January Fed gate: none encoded (a successor is PROME's/Will's ask); WQ-599 daily-grading owner; band-scan repair 327035ec7f independent read (PROME DOCKET L1332); stablecoin legs re-read 12/09 19:17Z: USDC 1.1 (unchanged), USDE 2.3, USDS 3.5, DAI 2.5 (event $311.9K): no transmission (WQ-864 watch).

## CARRY-FORWARD

- **Push state:** 12/09 commits c2017cba03, a166f47682, df1b515b1b, 02e748917b, f9f78b14f5 and this touch-2 closeout set are pushed by `scripts/safe-push.sh` at the end of the 12/09 session (PROME asked for the push at touch 2); check its receipt line. The routine's cbf2ad6d08 pushed itself 10:15:18 ET.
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
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction. **12/09 point:** the statement and dots moved January +8 to +11 within two minutes (PM 56.5 -> 64.5, Kalshi 0.60 -> 0.69) while December was already settled: consistent (n=2).
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **The AI-downturn market trades Nvidia news and a rules reading, not a downturn forecast (n=5; 12/09 counterexample: a one-wallet overnight spike with no news found, KB-ORC-217):** distances measured 12/08 (SOXX on its line, NVDA 10.24 above). Test: 12/09 to 12/31 moves vs Nvidia news and any UMA clarification.
- **A crash is priced in AI and crypto; no credit accident and no Fed rescue are priced (n=1, 12/08):** December hike 98, January hike about 54, bank failure and MSTR legs flat. Test: does a credit leg move if BTC breaks $40K?
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=3):** 12/04 point: payroll venues leaned HOT, print COLD (KB-ORC-190); U-3 close to modal. Next point November CPI (12/10).
