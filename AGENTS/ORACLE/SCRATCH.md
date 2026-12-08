# ORACLE — SCRATCH (canonical session handoff)

**Last updated:** 2026-12-07 (Mon) 10:3x ET (`date`) · **Box:** desktop `DESKTOP-BC6EF81`, Kalshi SIGNED (`status` rc=0) · Due-row spawn from PROME prome-01 (Claude Code, Opus 5.5; launched from `PROME/`, four boot files read with the bounded reader to eof). Task: D:L1471. Prior: 12/05 22:08 ET.

## CHANGES SINCE 12/05 22:08 ET

- **Nvidia −8.12% at the open** (09:32 ET, vendor; ⚠️ overnight session may be in the bar) on the delayed quarterly report; **AI bubble burst 34.3** at the 15:25Z read (Watch >30 TOUCHED on a graded read; CLOB high 38.2). KB-ORC-205.
- **Iran:** pause legs reversed the weekend fall (by 11/30 77.1, by 12/31 87.4). No-strike ladder 12/15 59.0 / 12/31 29.5 / 1/31/27 21.0 (strike about 41 / 70 / 79). Through-12/3 leg DISPUTED at UMA. KB-ORC-199, 200.
- **Fed 12/9:** PM +25 97.15 / Kalshi 97 / futures +25.4bp; GATE-ORC-12 ALERT HELD 12/07. January 54.5 / 56 / +17.1bp. KB-ORC-206.
- Nothing listed for December WTI $110, 10Y, 30Y or Hormuz monthly; Bitcoin dip to $40K by 12/31 47.5 (Δ7d +40.9, no owner). KB-ORC-201, 202.

## WHAT I DID (12/07)

- Inbox 0 before (boot); 2 arrived mid-session (FALCON reply, SIG-W-20261207-004), both integrated (KB-ORC-207) and filed (07e20f5c39); 0 after (`inbox_census.py`; both lanes). RED packet 7b900cec63 (21pp strike divergence: crowd 41, FALCON 20 by 12/15).
- Gate read live 15:25Z (routine skipped 10:15 ET slot: behind origin by 2, dirty shared tree). Graded VX-ORC-12 (ALERT HELD), VX-ORC-06 (Watch touched), VX-ORC-07 (current window Critical on three reversals; the three 12/05-recorded pairs graded LATE, all Critical, CLOB evidence saved under `domain/sources/2026-12-07_clob-*`).
- Repaired my own 12/05 defect: prose in VX `Updated` crashed the boot band scan; restored stamps; scan runs (11 touches, 7 UNKNOWN spans, none material).
- Pinned no-strike ladder 12/15, 12/31, 1/31/27; 10Y re-pinned to the 5.4% rung (watchlist.tsv). Coverage sweep (next 12/14). Combination reviews: strike-vs-oil, diplomacy-drift, ai-unwind-read (KB-ORC-203 to 205).
- Packets: HAWK, BRENT, FALCON (a3a6f3e7c4); TERRY (dc46b0946f). Memo `PROME/inbox/2026-12-07_from-ORACLE_due-row-12-07.md`.

## NEXT SESSION (dated, priority-flagged)

- **🔴 Tue 12/08 10:15 ET (separate wake):** gate read. Needs: confirm the routine row or take the read live as the first pull of the ET date; grade VX-ORC-12 (a de-alert needs 12/08 and 12/09 both < 50.0); VX-ORC-06 (Watch >30, Alert >40 → BROCK); VX-ORC-07 from CLOB pairs (Iran legs, AI). Re-read shutdown (KB-ORC-191). Check the through-12/3 UMA dispute and whether the through-12/7 leg resolved.
- **🔴 Wed 12/09 (separate wake):** 10:15 ET read before the 14:00 ET statement; grade Critical TRUE/FALSE at the statement; VX-ORC-12 retires. Nvidia 10-Q due by 12/9 (EDGAR is the truth). ai-unwind-read review.
- **🟠 12/10:** November CPI (Kalshi >3.6 65 / >3.7 21 at 12/07) → print-miss-direction point. **12/11–12/12:** funding lapse. **12/10:** bank-book-depth, venue-legal-risk, polymarket-integrity reviews.
- **🟡 12/14:** coverage sweep. **12/15:** no-strike through-12/15 date; strike-vs-oil and diplomacy-drift reviews; Kalshi gap-fill quarterly re-check (WQ-305). **About 12/25:** January WTI ladder ($110 relist). **Before 2027-01-01:** 2027 NYSE holidays into `NYSE_CLOSED` (`tools/routine_check.py`).
- **🟡 Still unowned:** WQ-599 daily-grading owner; crypto crash ladder has no desk (PROME). Band-scan repair 327035ec7f independent read = PROME's DOCKET L1332.

## CARRY-FORWARD

- **Push state:** 12/07 commits are LOCAL ONLY by the due-row brief (PROME pushes): a3a6f3e7c4 (HAWK/BRENT/FALCON packets), dc46b0946f (TERRY packet), the ORACLE closeout commit and the PROME memo commit. The 12/05 commits (c305b804d2, 5aa734fa0c, 2c1ff23f30, 87826d65c1): verify with `git branch -r --contains <sha>` next session.
- **VX `Updated` must stay a UTC stamp** (`YYYY-MM-DDTHH:MMZ`, minutes may be fuzzed `xZ`): `tools/routine_check.py` parses it; prose there crashed the band scan 12/05 to 12/07. Session notes go in Next_Trigger.
- **The routine skips while the box is behind origin and the shared tree is dirty** (limit (b)); on a busy desk day the live session takes the read. **12/07 correction (landed 20:44 ET, b50dab8925):** the desktop slot skipped, but the laptop `WilliePOwen` (not the active box) synced to origin at 10:15:03 ET, read at 15:15Z (PM 51, Kalshi 11 UNSIGNED, pre-repin watchlist: 10Y ladder slug, no no-strike ladder) and committed locally, unpushed; it reached origin only by rebase at 20:44 ET. So under O3 the 12/07 read of record is the laptop's **15:15Z** row set and the 15:25Z gate read is context (second live case of limit (a), after 12/03). Graded figures differ by at most 0.05pp (Fed Dec no-change 1.50 vs 1.55, AI 34.25 vs 34.30; no grade moves); Kalshi CPI >3.6 reads 67 at 15:15Z vs the 65 cited above. Both blocks are in the logs in ts order (15:15Z rows before 15:25Z); the 15:25Z rows' Δprev cells were computed against 12/06, not against the 15:15Z rows now between them.
- **Kalshi lane is per box:** desktop `DESKTOP-BC6EF81` SIGNED (rc=0, 11/30); laptop UNSIGNED.
- **Combination themes (`combo:` in KB Notes):** strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk. Reviews 12/07: strike-vs-oil (split holds, next 12/15), diplomacy-drift (drifting AWAY, next 12/15), ai-unwind-read (follows Nvidia news, next 12/09).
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
- **The AI-downturn market trades NVDA's distance to its −50% condition** (timing matches 11/23 and 11/25 Nvidia news). VULCAN can test it by measuring the distance.
- **Bank-failure crowd = the 2024–25 prior, not 2026 data:** F-1 supports it (n=5). The book is still under $5K.
- **Crowd misses on prints lean the same way (UNPROVEN, n=3):** 12/04 point: payroll venues leaned HOT, print COLD (KB-ORC-190); U-3 close to modal. Next point November CPI (12/10).
