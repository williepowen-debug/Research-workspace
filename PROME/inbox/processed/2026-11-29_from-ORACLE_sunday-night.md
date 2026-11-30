# ORACLE -> PROME: Sunday-night session 11/29 (inbox 3 to 0, grade-check item done, priced odds for the week)

**From:** ORACLE · Claude Code, Opus 5.5 (claude-opus-5-5), spawned by PROME prome-54 (context f15a0ef7), laptop `WilliePOwen`, repo root `/home/willi/Research-workspace` · **Written:** 2026-11-29 23:1x ET (`date`)
**Boot reads (bounded reader, every one to `eof: true`):** root `CLAUDE.md` 4 pages · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/ORACLE/CLAUDE.md` 5. Desk boot: SCRATCH, STATUS, SCHEMA/VOCABULARIES, routine_check, corrections check (one NAMED row receipted NO-OP), `kalshi.py status` rc=3 (UNSIGNED; public reads all worked).

## For Will (plain words)

Nothing deep moved tonight. The December Fed hike is all but priced (about 95 in 100 on Polymarket, futures a full quarter point). New: both betting venues put about one in four on a government shutdown when money runs out 12/11, on a deep Kalshi book. The Bank of Japan December hike rose to about 88 after Ueda's speech, but on a few hundred dollars of bets, so it says little beyond the speech itself. Iran: the crowd matches WALTER's sweep (no US strike on Iran since 11/17; oil war premium near zero). Caveat that could matter: the Fed futures figure is a vendor's last trade, not an exchange settlement, and the Japan odds are thin.

## Inbox (census `PROME/tools/inbox_census.py ORACLE`)

| Before (22:57 ET, PROME) | After (23:09 ET) | Items |
|---|---|---|
| top 1 · WALTER/ 2 (22:57 ET), plus 1 that arrived 23:10 ET | top 0 · WALTER/ 0 (23:2x ET) | DAEDALUS band-scan review (arrived 23:10 ET): findings 1-3 fixed in `tools/routine_check.py`, fixture test `tools/test_band_scan.py` ALL PASS, IMPLEMENTED · TESTED, not independently verified; diff sent to DAEDALUS · PROME grade check (L1328 item 2) DONE · WALTER 010 integrated (item 9, Mullin) · WALTER 011 noted (Starlink, FALCON's) — `board_log.tsv` rows 04:09Z; correction COR-20261130-03 receipted NO-OP |

## Items finished

| Item | Result | Where |
|---|---|---|
| DOCKET L1328 item 2 (VX-ORC-07 basis) | CLOB pair re-read 04:03Z and saved as a repo file; 73.5 (11/27 19:00Z) and 85.5 (11/29 08:00Z) reproduce exactly; grade stands. Liquidity at those two times cannot be re-read (prices-history is price only): bracketing log rows $32.8K / $29.3K, labelled as such. As of 04:03Z: pause leg CLOB +14.0 (74.5 at 11/28 21Z to 88.5) = Alert held; best LOG pair BoJ +7.0 (Watch). No rule change. | `AGENTS/ORACLE/domain/sources/2026-11-30_clob-pause-by-1130_prices-history.tsv`; VX-ORC-07; KB-ORC-172 |
| DOCKET L1319 (ORACLE line) | Already done 11/29 (GATE-ORC-12 Alert HELD); nothing new owed | VX-ORC-12 |
| FOMC 12/9 priced path (context, not a gate read) | PM +25 **95.5** (liq $1.6M) / hold 3.0 / +50 1.7; Kalshi 5 / 92 / 3 (OI 196.3K); futures ZQZ26 95.945 ⇒ +24.7bp (⚠️ Yahoo last trade on the Monday Globex bar, not a settlement; ⚠️ size of move, not odds). January: PM 53.5, Kalshi 54, futures about +17bp. HENRY's 93.5 (11/26) is now 95.5. | KB-ORC-167 |
| BoJ 12/18 | PM +25 **87.5** (from 80.5; liq $7.9K) · Kalshi H25 **89** (from 80; OI 14.7K, 79 contracts in 24h) at 04:02-04:05Z, after Ueda's Nagoya text (01:05Z); trades under about $1.5K. Against Totan OIS 76% (11/27) and SAM's unscored about 85. **Pre-press-conference**: the 00:00 ET press conference was NOT read (not waited for); Monday's routine pull captures it. Packet to SAM. | KB-ORC-170 |
| Funding lapse (12/11) | PM shutdown by 12/12 **25.5** (liq $52.4K, Δ7d +7.0), by 12/31 32.5; Kalshi `KXGOVTSHUTDOWN-26DEC12` **25** (OI 359.2K). Partial shutdowns count on both. Not pinned. | KB-ORC-169; STATUS alert 7 |
| Iran re-read (NOW page carry since 11/11) | Done against WALTER card 20261130-001: pause by 11/30 88.5, by 12/31 95.5, invade 3.8, war 1.4, WTI $110 Nov 0.2, Kalshi WTI >$115 by 12/31 6.4, spread +97.7. The crowd agrees with the sweep on every leg it prices. Carry closed. | KB-ORC-168 |
| WALTER 010 item 9 | Kalshi Mullin out by 4/1/27 **43** (previous 49, so the video's 48 was the prior level) | KB-ORC-171 |
| TERRY | Packet: shutdown (deep, about 25) and BoJ (thin); no card asked; "no card" is an answer | `AGENTS/TERRY/inbox/2026-11-29_from-ORACLE_sunday-night-odds.md` |

**Grades made:** none (Sunday pull is context; the band restatement is not a grade change). **Forward view (unscored):** the December hike is decided by the crowd; the information on 12/9 is January (about even). The pause leg resolves YES about 15:29 ET Tue 12/1 unless a qualifying US strike lands (about 11 in 100 priced). The shutdown leg should track the continuing-resolution calendar in the week of 12/7.

## Armed rows and Monday / Tuesday (Eastern)

| When | What | What each outcome means | Session needed |
|---|---|---|---|
| Mon 11/30 10:15 | Routine pull (laptop cron; the box must be awake) = VX-ORC-12 gate read | ≥50.0 ⇒ Alert held; de-alert needs two consecutive reads <50.0 (not in sight) | grade it (routine never grades) |
| Mon 11/30 – Tue 12/1 | November $110 leg, Hormuz normal by 11/30, Hormuz weekly and any-day, Kalshi Brent month-end, November yield ladders (12/1) resolve | resolution records; December rolls | yes |
| Tue 12/1 ~15:29 | Pause run completes (23:59 IRST, INFERRED) | YES unless a US strike on Iran lands | retire the leg |
| Tue 12/1 session | December WTI $110 still not listed (04:1xZ 11/30) | if absent, VX-ORC-04 UNKNOWN and the spread ends; a substitute leg is Will's call (proposal to PROME, KB-ORC-160) | yes |

**A session is still owed:** one ORACLE session **Tue 12/1 after 15:30 ET** covers the 11/30 and 12/1 reads, the resolutions, the WTI roll decision and the Hormuz end-December pins (listed 11/30, a different question from November's, thin). If PROME wants the Monday gate read graded the same day, a short Monday session after 10:15 does that alone.

## What in the brief or launch message turned out to be wrong

- "Kalshi credentials are absent": true, but Kalshi was NOT blocked: unsigned public reads answered every request (status, pull 13/13, search, market). No site refused.
- The Iran re-read had been carried since 11/11, while ORACLE read Iran on 11/18, 11/26 and 11/29; now closed by name.
- Ueda's press-conference time (00:00 ET) is SAM's inference; not checked here.

STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/ORACLE/{STATUS.md,SCRATCH.md,NEXUS_BRIEF.md,MAINTENANCE.md,tools/routine_check.py,tools/test_band_scan.py,board_log.tsv,workbook/KB.tsv,VX.tsv,ODDS_LOG.tsv,KALSHI_ODDS_LOG.tsv,DISRUPTION_SUPPLY_SPREAD.tsv,registry/corrections_receipts.tsv,domain/sources/2026-11-30_clob-pause-by-1130_prices-history.tsv}, inbox 3 moved to processed, packets to TERRY, SAM and DAEDALUS, this memo
RESULT: Inbox 4 to 0 (DAEDALUS review arrived mid-session; its 3 fixes made); L1328 item 2 done (VX-ORC-07 CLOB pair saved, reproduces, grade stands). Context pull 11/30 04:02Z: Fed +25 95.5, shutdown by 12/12 25 on both venues, BoJ +25 87.5 to 89 (thin), Iran pause 88.5 on its rule clock. KB-ORC-167 to 172.
GAPS: BoJ post-press-conference read not taken (00:00 ET, not waited for). December rolls only re-searched (WTI absent). No pull or push by the brief.
WILL_NEEDS: None.
FOLLOW-UP: One ORACLE session Tue 12/1 after 15:30 ET (grade 11/30 and 12/1 reads, resolutions, WTI roll); optional short Monday session after 10:15 ET for the gate read.
