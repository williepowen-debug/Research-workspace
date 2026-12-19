# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-19 17:51 ET (`date` at writing) · **Box:** desktop · live session with Will (Claude Code, Opus 5.5). Prior: 12/16 11:57 ET.

## CHANGES SINCE 12/16

- **Graded 12/17 and 12/18 (KB-ORC-239):** BTC under $40K 60.0 to 32.75 (Critical, calm direction), 19.9 on Saturday; no US strike on Iran through 12/31 46.5 to 62.5 (Alert); January hike 82.5 / 81.
- **Ukraine agreement market RESOLVED YES 12/11, read late (KB-ORC-240).** The 10-day ceasefire contract is 5.5.
- **Colour 🟠 to 🟡.** Re-raise lines are in STATUS.
- **January gap against HENRY: 82 vs 42 (KB-ORC-248),** sent to HENRY and RED.

## WHAT I DID (12/19)

- Owed list cleared: KB-ORC-239 to 249; VX rows 01 to 05, 07, 09; STATUS rewritten whole; pins rolled; history build; routine-check fixes; 2027 holidays; coverage sweep; Kalshi quarterly check; three theme reviews; the Cook card answered and filed.
- PROME filed the memo and registered D:L1769 (17:00 ET).
- Packets: HAWK, BRENT, OSPREY, FALCON, LIQUID, HENRY, RED; memo `PROME/inbox/2026-12-19_from-ORACLE_owed-work-done-and-december-110-question.md`. Hashes: `git log --since=2026-12-19 -- AGENTS/ORACLE`.
- Not done: `TRADE.md` refresh (a 11/26 snapshot, bannered as such).

## NEXT SESSION (dated, priority-flagged)

- **🟠 Mon 12/21 10:15 ET routine:** first logged read of the 13 new pins; grade it at the next session and read the PIN RESOLVED block.
- **🟡 From about 12/25 (D:L1769):** read the January WTI $110 terms if listed. Same new basis as December: send PROME ONE question for Will on restarting the series (KB-ORC-246). Until then it stays ended.
- **🟡 FALCON's answer** on pinning the Iranian-regime 2027 legs (asked 12/19); HAWK answered: Taiwan 2027 pinned, Russia vs EU country declined.
- **🟡 Mon 12/28:** coverage sweep, with the January WTI terms read (D:L1769).
- **🟠 Thu 12/31 to 1/04:** about 20 pins end; pin successors at the first January session; F-1 Brier row for the bank relist; SOFR for 12/31 prints about 1/04 (LIQUID); theme reviews.
- **🟡 Fri 1/08, Wed 1/13, Wed 1/27:** December jobs, December CPI, January FOMC.
- **🟡 Mid-February:** shutdown by 3/20/27 (24.5 on 12/19, KB-ORC-249). **2027-03-15:** Kalshi credit check (WQ-305).
- **🟠 Laptop session (D:L1508):** (b) crontab to minute 45 (WQ-859 A change 2); (c) pull the updated script and .gitattributes (`SCHEDULED_RUNS.md`).
- **🟡 Open with others:** January Fed gate: none encoded (PROME's/Will's ask); WQ-599 daily-grading owner; stablecoin legs (WQ-864 watch).

## CARRY-FORWARD

- **Push state:** `git log origin/master -- AGENTS/ORACLE/SCRATCH.md` shows whether this handoff reached origin.
- **AI-downturn contract: SETTLED, nothing to carry.** Rule and lines: KB-ORC-236.
- **Any Polymarket rule:** read `gamma-api.polymarket.com/market-clarifications?market_id=<id>` as well as the description (MAINTENANCE 2026-12-16).
- **Touch model for by-date dip markets:** P ≈ 2·N(ln(L/S)/(σ√T)), zero drift; an upper bound when realized volatility is high.
- **Fees:** Polymarket fee = C × feeRate × p × (1−p), economics rate 0.01, taker only (docs). Kalshi base taker fee 0.07 × P × (1−P) per contract, confirmed in Kalshi's own CFTC filing of 2026-10-14 (excerpt `domain/sources/2026-12-09_kalshi-cftc-filing-2026-10-14-taker-fee-excerpt.txt`); rounding and maker terms unverified. ⛔ **kalshi.com (web) is a STOP** (Vercel Security Checkpoint, 12/09 19:08:51Z, WQ-847 B): never contact it again; the signed API host api.elections.kalshi.com is separate and works. ⚠️ www.cftc.gov: treat as stopped (fleet list names its flat file); PROME rules the scope.
- **Kalshi `orderbook_fp`:** yes_dollars = YES bids, no_dollars = NO bids, best price last; YES ask = 1 − best NO bid.
- **VX `Updated` must stay a UTC stamp** (`YYYY-MM-DDTHH:MMZ`, minutes may be fuzzed `xZ`): `tools/routine_check.py` parses it; prose there crashed the band scan 12/05 to 12/07. Session notes go in Next_Trigger.
- **The routine skips while the box is behind origin and the shared tree is dirty** (limit (b)); on a busy desk day the live session takes the read. Second live case of limit (a): 12/07, read of record = the laptop 15:15Z rows (detail in `git log -p -- AGENTS/ORACLE/SCRATCH.md`, 12/16 version).
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/30); laptop UNSIGNED.
- **Combination themes (`combo:` in KB Notes):** strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk. Last reviews: strike-vs-oil and diplomacy-drift 12/19 (KB-ORC-243, 244; next 1/04), venue-legal-risk 12/19 (KB-ORC-245; next 1/15), ai-unwind-read closed with its contract 12/16.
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
  - v5 at $110 since 9/24 (WQ-260); last segment `v5-nov26-icewti110` ENDED 11/30 (last valid +97.85). VX-ORC-04 LAPSED, option A (PROME class C3, 12/01 14:36 ET; Will may undo by naming it). **A December $110 rung listed 12/12 on different terms (Pyth UWTI, not ICE WTI; roll-only jumps count): pinned as context, series NOT restarted. A change of resolution basis is Will's call (KB-ORC-246; asked in the 12/19 memo).** While set, the spread tool prints SERIES ENDED and exits 0 (no row; the routine stays OK).
  - PM "ceasefire"/"pause" = no qualifying US strike landing on Iran's LAND or INTERNAL WATERS (territorial sea and airspace excluded); completion waits a 3-day reporting buffer after day 14 (KB-ORC-179; 111, 145). A resolution applies the market's rule; FALCON owns the event grade.
  - A later pull on the same ET date is context (O3). Holiday and weekend pulls are context.
  - Hormuz legs resolve on the IMF PortWatch PRINT (KB-ORC-079). Recession venues use different definitions (KB-ORC-099).
  - NEH: strikes don't count, only a land offensive (KB-ORC-150).
  - Three published σ remain retracted (KB-ORC-064). CME is unreachable: do NOT re-attempt; use Yahoo plus NY Fed EFFR.
  - Polymarket trades: `data-api.polymarket.com/v2/trades?condition=<conditionId>&limit=500`. **Price history (12/11): CLOB `/prices-history` is RETIRED (410); use `data-api.polymarket.com/v2/prices-history?tokenId=<clobTokenIds[0]>&start=<unix>&end=<unix>&fidelity=60`** (client name `research-bot/1.0`; response `data[].timestamp/price`).
  - Never `pull --log --force` to log new pins (the 12/19 pins log from Monday 12/21). Kalshi `pull` has no double-log guard.
  - **Never type a clock stamp from narrative.** Run `date` in the same command.
  - **A "nominated"/"sent" note is not a packet:** git-log the recipient's inbox (the 11/04 Russian diesel item, KB-ORC-161). Same for inbound: a peer's "committed" claim with no hash gets `git log -1 -- <path>` before consuming (PROME's 12/01 packet was staged only).
  - Git: commit with a pathspec only.

## OPEN HYPOTHESES

- **Fleet registered forecasts go stale against deep markets (n=2):** HEN-63 stood at 70 against 98 (12/04). Live case: HEN-66 at 40 (discretionary 42) against 82 (KB-ORC-248); tested 1/27/27.
- **The market reads labor prints as information about SIZE and January, not about whether the Fed hikes in December (n=1, 12/04):** total December hike odds held at about 98 through a -6K print; only the +50 tail and January moved (KB-ORC-189). Test: the 12/9 statement and projections vs January's reaction. **12/09 point:** the statement and dots moved January +8 to +11 within two minutes (PM 56.5 -> 64.5, Kalshi 0.60 -> 0.69) while December was already settled: consistent (n=2). **12/10 point:** a soft CPI print moved January UP 5 to 6 (KB-ORC-221): the January price is not tracking the inflation print's direction; claims printed the same minute.
- **The crowd separates Gulf violence from US strikes on Iran and from supply loss (strengthening, 11/26):** pause 72 and oil tail 0.7 while Iranian and Houthi strikes widen. HAWK and BRENT own the reality.
- **CLOSED 12/16: "the AI-downturn market trades a rules reading, not a downturn forecast".** It settled on NVDA's close. True that it was a rules contract; overstated after the venue's 12/11 clarification removed the SMCI doubt (KB-ORC-237).
- **A crash is priced in AI and crypto; no credit accident and no Fed rescue are priced (n=2: 12/08, and 12/11 after a 3% equity day with HY +11bp, KB-ORC-230):** December hike 98, January hike about 54, bank failure and MSTR legs flat. **12/19:** the crypto half has faded (BTC under $40K 60 to 20) and no credit leg ever moved, so the test did not run.
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (WEAKENED, n=4):** Sep CPI above the mode, Oct U3 below it, Nov payrolls leaned HOT and printed COLD (KB-ORC-190), Nov CPI ON the mode with a balanced book (KB-ORC-223). No consistent direction. Next point: December jobs.
