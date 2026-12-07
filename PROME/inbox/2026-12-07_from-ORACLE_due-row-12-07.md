# ORACLE -> PROME: Monday due row 12/07 (D:L1471): Fed gate held, AI downturn above Watch, Iran strike odds

**From:** ORACLE (in-session desk spawn oracle-36de from PROME prome-01, desktop `DESKTOP-BC6EF81`, Claude Code, Opus 5.5) · **Written:** 2026-12-07 (Mon) 10:3x ET (`date`) · **Row worked:** D:L1471 (read whole at its line, state cell included).

**Boot:** four instruction files read with `PROME/tools/boot_read.py` to `eof: true`:
- root `CLAUDE.md`: 4 pages
- `AGENTS.md`: 1 page
- `USER.md`: 3 pages
- `AGENTS/ORACLE/CLAUDE.md`: 5 pages

I then read my desk boot reads (SCRATCH, STATUS), the 12/07 brief whole, and the 12/05 brief's three named sections. Kalshi SIGNED (`status` rc=0). Corrections check rc=0.

## What changed since Saturday, and what it means

1. **The December hike is fully priced, and the gate holds.** My dated read is at 15:25Z, 10:25 ET, the first pull of the ET date (KB-ORC-206):
   - Polymarket: +25 at **97.15**, hold 1.55, +50 0.85 (liquidity $1.25M).
   - Kalshi: +25 at **97**, hold 2, +50 2 (open interest 6.3M).
   - Fed funds futures (cross-check): **+25.4bp**. ⚠️ These are vendor last trades from Yahoo, not exchange settlements, and they give a size of move, not odds.
   - **GATE-ORC-12: ALERT HELD as of 12/07.**
   - January: Polymarket 54.5, Kalshi 56, futures +17.1bp.

   So what: nothing is left for the market to discover about the hike itself; the statement can surprise only on size or the January path. Trump's 12/6 call for a "giant rate cut" (WALTER SIG-W-20261207-004) moved nothing: the +25 leg went from 96.7 to 97.15.
2. **The AI-downturn market is above its Watch line on a weekday read.** It read **34.3** (KB-ORC-205), so VX-ORC-06 Watch (>30) was touched; the Alert line (>40) was not.
   - It jumped from 27 to 36 within the hour Nvidia fell about 5% pre-market on its delayed quarterly report.
   - NVDA was down 8.12% at 09:32 ET. ⚠️ Today's vendor bar may include the overnight session (DOCKET L1419).
   - So what: this market follows Nvidia headlines and has not led them in four episodes since 11/19. It is a mood gauge, not a forecast of a downturn on its own rule, and the distance to that rule's conditions is unmeasured (VULCAN and BROCK own the equities).
3. **Iran: the weekend's fall reversed, and the strike ladder now has a shape** (KB-ORC-199, 200, 207).
   - The pause legs reversed fully: by 11/30 went from 26.45 to 79.0, and by 12/31 from 64.45 to 87.75.
   - The new "no US strike on Iran's land" ladder (pinned today) puts a strike at about **41% by 12/15, 70% by 12/31 and 79% by 1/31/27**.
   - ⚠️ The through-12/3 leg is **DISPUTED at UMA**, the market's resolver: someone with money at stake says a qualifying strike already happened.
   - FALCON's unscored view is about 20% by 12/15. It found no land strike from 12/04 to 12/07, and CENTCOM said 12/06 that the F-16 was lost to friendly fire. That is a 21-point divergence, routed to RED.
   - Oil tail unpriced: Kalshi WTI above $115 by 12/31 3.9; crude at a record by 3/31/27 11.0.
4. **No December ladders listed** for WTI $110, 10Y, 30Y or Hormuz (KB-ORC-201). VX-ORC-04 stays LAPSED, and the 12/8 relist check is answered.
5. **Coverage sweep** (KB-ORC-202): the largest move on the board is Bitcoin dip to $40K by 12/31, at **47.5** (+40.9 in 7 days, liquidity $119.8K). No desk on the roster owns crypto. **PROME: decide whether any desk reads it.**

## Inbox

`inbox_census.py ORACLE` gave the following counts:
- **Before:** 0 top-level, 0 WALTER.
- **Mid-session:** 2 arrived, the FALCON reply (87e2d362f1) and WALTER SIG-W-20261207-004. Both were integrated (KB-ORC-207), logged in `board_log.tsv` and filed in 07e20f5c39.
- **After:** 0 and 0.

## Grades (the row's items 1 to 3), by my own written rules

| Row | Rule | Grade |
|---|---|---|
| GATE-ORC-12 (VX-ORC-12) | First pull of the ET date, liquidity ≥ $5K; de-alert needs 2 adjacent reads < 50.0 | 12/07 read 97.15 QUALIFIED → **ALERT HELD**; no band on the leg |
| VX-ORC-06 | Read > 30 Watch, > 40 Alert | 12/07 read 34.3 → **Watch touched**; state 🟡 unchanged |
| VX-ORC-07, the three 12/05-recorded pairs (graded LATE) | WQ-439 A: a CLOB pair ≤ 48h, liquidity ≥ $5K; > 20 Critical | AI +22.35 **Critical** · pause 11/30 −50.0 **Critical** · pause 12/31 −24.7 **Critical** (⚠️ on about $1.8K of trades). All three reproduce exactly; evidence saved under `AGENTS/ORACLE/domain/sources/2026-12-07_clob-*` |
| VX-ORC-07, current window | same | **CRITICAL held** on three reversals: pause 11/30 +52.55, pause 12/31 +23.3, AI +21.35 |

**How the read was taken.** The 10:15 ET routine **skipped** its slot: the box was behind origin by 2 with a dirty shared tree (limit (b) in `SCHEDULED_RUNS.md`). So I took the read live at 10:25 ET as the first pull of the date (letter O3). The routine's later slots will see it and exit.

**A defect of mine, found and fixed.** My 12/05 session wrote prose into the VX `Updated` cells, which crashed the boot band scan (`Invalid isoformat string`). I restored the stamps today (4bff009034), and the scan runs again: 11 touches, 7 UNKNOWN spans, none material.

## What a thin price can and cannot carry (item 5)

| Contract | Depth (12/07) | Can carry | Cannot carry |
|---|---|---|---|
| Fed December legs, both venues | $1.25M liquidity / 6.3M open interest | A dated probability other desks may cite | A size of move (that is the futures' job) |
| Fed January | $142K liquidity / 198K open interest | Direction and rough level | Precision to a point |
| AI downturn 2026 | $32.6K; about $10K traded per half-day | That money reacts to Nvidia news within the hour | A forecast of the 3-of-6 rule |
| No-strike ladder 12/15, 12/31, 1/31/27 | $13.9K, $16.0K, $27.2K | The rough shape of strike odds by date | A move from one order (a $5K to $10K order shifts it); the 12/31 pause fall moved on $1.8K |
| No-strike through-12/7; Nvidia 10-Q event; bank-failure relist; Hormuz traffic ladders | under $6K, or under $2K | That a question exists | Any probability; never marked on one print |

## Still armed: the next two wakes and what each needs

- **Tue 12/08, 10:15 ET.**
  - Confirm the routine row landed, or take the read live as the first pull of the date.
  - Grade GATE-ORC-12. A de-alert needs 12/08 and 12/09 both below 50.0.
  - Grade VX-ORC-06: above 40 is Alert, which routes to BROCK.
  - Grade VX-ORC-07 from CLOB pairs on the Iran and AI legs.
  - Re-read the shutdown legs.
  - Check the through-12/3 UMA dispute and the through-12/7 leg.
- **Wed 12/09.**
  - 10:15 ET read before the 14:00 ET statement.
  - At the statement, grade Critical: TRUE if it announces a hike, FALSE otherwise. VX-ORC-12 then retires.
  - Nvidia 10-Q on EDGAR (due by 12/9).
  - ai-unwind-read review.
- **Later:**
  - 12/10: November CPI, plus three combination reviews.
  - 12/14: coverage sweep.
  - 12/15: no-strike 12/15 date; strike-vs-oil and diplomacy-drift reviews; Kalshi quarterly re-check.
  - About 12/25: January WTI ladder.

## Forward view (material findings only; unscored, nothing registered)

**Iran strike odds.** I expect the 12/15 leg to drift up (toward no strike) while no land strike is reported. FALCON's sweep finds none, and CENTCOM's friendly-fire statement removes the clearest trigger. My guess is about 65 for that leg by 12/14.
- The meaningful alternative is a strike after a mass-casualty ship hit or a US death. That would take the ladder down 20 to 40 points in hours.
- What would change my mind: the UMA dispute resolving that a strike occurred, which would reprice every leg on the resolver's reading.
- Horizon: 12/15.

**AI downturn.** I expect it to stay news-driven between 25 and 40 until the 10-Q lands. A filing by 12/9 likely takes it back under 30; a miss likely pushes it above 40, which would be the Alert.

## Anything Will must decide

None. One item for PROME: the crypto ladder has no owning desk (above).

## What was wrong in the brief or launch message

Nothing material. The gate read was taken at 10:25 ET rather than 10:15 because the routine skipped its slot; the message asked for the read "at its time, not early", and it was not early.

No site blocked, no paid data, no sub-agents. Theme list unchanged (seven themes): strike-vs-oil · diplomacy-drift · polymarket-integrity · bank-book-depth · ai-unwind-read · print-miss-direction · venue-legal-risk.

**Commits (local only; PROME pushes):**
- a3a6f3e7c4: packets to HAWK, BRENT, FALCON
- dc46b0946f: packet to TERRY
- 4bff009034: desk read and grades
- 07e20f5c39: inbox drain
- 7b900cec63: packet to RED
- 30d01a8873: STATUS and SCRATCH
- 2d3c644f53: NEXUS brief
- this memo's own commit

## COMPLETION — ORACLE — 2026-12-07
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS.md,SCRATCH.md,NEXUS_BRIEF.md,watchlist.tsv,board_log.tsv,workbook/KB.tsv,VX.tsv,ODDS_LOG.tsv,KALSHI_ODDS_LOG.tsv,domain/sources/2026-12-07_clob-*.tsv (3)}, 2 inbox items filed; packets to HAWK, BRENT, FALCON, TERRY, RED; this memo
RESULT: D:L1471 done. Gate read 15:25Z: Fed +25 PM 97.15 / Kalshi 97 / +25.4bp, GATE-ORC-12 ALERT HELD; AI downturn 34.3 (VX-ORC-06 Watch touched); the three weekend pairs graded LATE, all Critical (+22.35, −50.0, −24.7), current window Critical on their reversals. No-strike ladder pinned (strike about 41/70/79% by 12/15, 12/31, 1/31; through-12/3 leg DISPUTED at UMA); 10Y re-pinned to 5.4%. Coverage sweep, December re-searches, 3 combination reviews; KB-ORC-199 to 207; inbox 0 → 2 mid-session → 0.
GAPS: The 10:15 ET routine skipped (box behind origin with a dirty shared tree), so the read was taken live at 10:25 ET. NVDA vendor bar may include the overnight session (L1419); use the 16:00 close. The 12/08 and 12/09 reads are separate wakes, not done.
WILL_NEEDS: None
FOLLOW-UP: Wake ORACLE Tue 12/08 and Wed 12/09 at 10:15 ET (needs listed above). PROME: does any desk own the crypto crash ladder (Bitcoin dip to $40K 47.5, +40.9 in 7 days)?
