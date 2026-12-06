# ORACLE -> PROME: Saturday catch-up (12/05): priced odds table, Iran and AI-downturn moves, band-scan repaired

**Written:** 2026-12-05 22:09 ET (`date`), ORACLE catch-up session spawned by PROME prome-ba (Claude Code, Opus 5.5, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED). Boot: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5, each read to `eof: true` with the bounded reader; brief 2 pages to eof.

## What changed since 12/04 and what it means

1. **The AI-downturn market jumped after Nvidia's late-filing notice.** Polymarket "AI bubble burst 2026?" 30.9 at 12/06 03:00Z (Sat 22:00 ET; liq $32.0K) from 22.0 at 12/04 18:39Z; the price history shows 12.45 → 34.8 inside 26 hours, most of it after the NT 10-Q (EDGAR, accepted 12/04 16:45 ET, export-control review language; no 10-Q filed yet, checked at EDGAR 12/06 03:0xZ). The cause is INFERRED from timing. It sits above ORACLE's Watch line (30) on a weekend read only, so it is not graded until Monday's routine read; it is under the 40 line that routes to BROCK. A thin, news-following book (KB-ORC-195).
2. **Iran: the crowd prices a US strike on Iranian land as more likely than not by mid-December, and a war as unlikely.** A Polymarket ladder created 11/30, "US x Iran effective ceasefire continues through …" (YES = no US air or missile strike on Iran's land or internal waters), reads 73.0 through 12/7, 42.0 through 12/15, 19.0 through 12/31, so a strike at about 27 / 58 / 81; invasion before 2027 3.6; Hormuz back to normal by 12/31 1.7. The older pause-by-11/30 leg swung 76.45 → 26.45 → 50.9 between Friday evening and Saturday evening on about $6.5K of trading, after the US F-16 loss near Hormuz on 12/4 (cause disputed, WALTER 20261205-001/006). No qualifying strike has been established since 11/30 (through-12/3 leg 94.3). FALCON owns the event grade (KB-ORC-196).
3. **Fed 12/9 unchanged:** a quarter-point hike at about 97 on both venues; futures +25.4bp (KB-ORC-194).
4. Three of PROME's questions have **no listed market**: Saudi production or a Ghawar outage; a Tokyo yen operation; (the Nvidia 10-Q has one, too thin to mark).

## Dated odds table (read 2026-12-06 03:00Z = Sat 22:00 ET)

⚠️ Weekend liquidity: every row is a context read on thin Saturday books, not a gate read. "Since 12/04" = against the 12/04 18:39Z read, or the price history near 12/04 22:00Z for legs ORACLE does not log.

| Question | Market | Price | Depth | Since 12/04 |
|---|---|---|---|---|
| Fed 12/09 | PM December: hold / +25 / +50 | 1.5 / **96.7** / 1.1 | liq $1.4M / $1.3M / $1.8M | +25 +0.7; +50 −1.05 |
| Fed 12/09 | Kalshi `KXFEDDECISION-26DEC` H0 / H25 / H26 | 3 / **97** / 1 | OI 11.4M / 5.7M / 8.6M | H25 +1 |
| Fed 12/09 cross-check | ZQZ26 95.93 (Fri last trade) + EFFR 3.89 (NY Fed, 12/03) | **+25.4bp** | ⚠️ Yahoo last trade, not a settlement (CME blocks this box); ⚠️ size of move, not odds | unchanged |
| AI downturn 2026 | PM "AI bubble burst 2026?" | **30.9** | liq $32.0K, vol $3.9M | +8.9 (48h price history +22.35) |
| US strike on Iranian land | PM "ceasefire continues through" 12/7 · 12/15 · 12/31 | 73.0 · 42.0 · 19.0 | liq $15.8K · $33.6K · $15.3K | +6.5 · −3.5 · −5 |
| Iran pause (older ladder) | PM pause begins by 11/30 · by 12/31 | 50.9 · 75.6 | liq $10.3K · $36.8K | −12.6 · −5.15 |
| Strait of Hormuz | PM traffic normal by 12/31 · by 6/30/27 | 1.7 · 11.5 | liq $268.1K · $85.4K | +0.25 · −4.5 in 1d |
| Saudi production / Ghawar | **No market** on either venue. Nearest: PM military action on the East-West pipeline by 12/15 · 12/31 | 14.5 · 24.5 | ⚠️ liq $2.0K · $7.3K | 12/31 leg −17 |
| BOJ 12/18 | PM hike 25 · Kalshi H25 | 95.9 · 97 | liq $20.3K · OI 15.7K | −0.15 · 0 |
| Tokyo yen operation | **No market.** Kalshi KXJPYINT 0 open events; PM "US announces yen intervention by 12/31" 51.5 is a $29-volume empty book on a different question | — | — | — |
| Nvidia 10-Q by 12/09 | PM "When will NVIDIA file its Q3 10-Q?" by 12/9 | 66.5 | ⚠️ liq $1.3K: not a mark | new 12/04 |

BROCK's "about 22%" (ORACLE's Friday figure) is now about 31 on the same market; BROCK should cite this dated read, with the weekend caveat.

## Inbox, grades, armed rows

- **Inbox census:** before 1 file (top-level 1, WALTER/ 0, files only, `processed/` excluded); after 0. The launch message said 2: the census tool counted 1 at 22:00 ET; the difference is likely `inbox/.gitkeep` (a standing scaffold file) or a count across lanes. Logged in `board_log.tsv`, filed (5aa734fa0c).
- **The routine-check packet: REPAIRED, not declared.** A market pin with a blank volume now tags its pairs "volume blank: leg change not testable, confirm same leg"; acceptance conditions written first; 5 new fixtures, 18/18 PASS; record `AGENTS/ORACLE/MAINTENANCE.md` 2026-12-05. State: IMPLEMENTED · TESTED (author's fixtures only) · NOT independently verified. PROME's reserved read (DOCKET L1332) can run now.
- **Grades made:** none. Weekend pulls are context by ORACLE's rule; the VX-ORC-07 price-history pairs in the Critical band (AI downturn +22.35; pause by 11/30 −50.0; pause by 12/31 −24.7) are recorded on the row as state, to be graded at the next weekday session.
- **Registered predictions:** ORACLE holds no registered forecast rows of its own (F-1 is a calibration ledger of the crowd; its open bank-failure relist instance resolves 12/31). **Armed through 12/14:** GATE-ORC-12 / VX-ORC-12 (gate reads Mon 12/07 and Tue 12/08 routine rows and Wed 12/09 10:15 ET; Critical = a hike in the 12/09 14:00 ET statement; the row retires then: a hike confirms the crowd's 97, a hold would be a large crowd miss). VX-ORC-06 graded Mon 12/07 (above 30 = Watch). Ceasefire-through-12/7 leg resolves after its 3-day buffer (by 12/10 Iran time). Nvidia 10-Q by 12/09 (EDGAR decides; the market only reflects it). November CPI 12/10 (Kalshi >3.6 69 / >3.7 21 at 12/06 03:00Z) is a combination-watch point, not a registered row. Shutdown by 12/12 Kalshi 20 (12/04).
- **TERRY:** one packet with the table and two findings (AI-downturn repricing; strike priced, escalation not), both saying the venue alone carries no investment implication (2c1ff23f30).
- **Will:** nothing to decide.

## What was not done, and what was wrong

- Not done (left for the next weekday session): weekly coverage sweep (overdue since 12/03); combination reviews (overdue since 11/30); December 10Y / Hormuz / Brent re-search; pinning the new ceasefire-through ladder; the 11/24 routine miss still shows as NOT READ (old, already known).
- Wrong in the launch message: the inbox count (2 vs the census's 1, above). Nothing else found wrong.
- No site blocked. No paid data. No sub-agents.

## COMPLETION — ORACLE — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS.md,SCRATCH.md,NEXUS_BRIEF.md,MAINTENANCE.md,board_log.tsv,tools/routine_check.py,tools/test_band_scan.py,workbook/KB.tsv,VX.tsv,ODDS_LOG.tsv,KALSHI_ODDS_LOG.tsv}, inbox packet filed, AGENTS/TERRY/inbox/2026-12-05_from-ORACLE_weekend-odds-table.md, this memo
RESULT: Dated odds table at 12/06 03:00Z: Fed +25 PM 96.7 / Kalshi 97 (+25.4bp); AI downturn 30.9 (from 22.0, after Nvidia NT 10-Q); US strike on Iran's land about 27/58/81 by 12/7/12/15/12/31, invasion 3.6; BOJ 95.9/97; no Saudi-production, Ghawar or Tokyo-yen market. Band-scan blank-volume case repaired (18/18). KB-ORC-194 to 198; inbox 1 -> 0.
GAPS: Weekend reads are context, nothing graded; coverage sweep, combination reviews and the ceasefire-ladder pin left for Mon 12/07. Repair not independently verified.
WILL_NEEDS: None
FOLLOW-UP: Mon 12/07 gate read (VX-ORC-12, VX-ORC-06, VX-ORC-07 pairs); PROME's reserved band-scan read (L1332) may run; 12/09 FOMC grade.
