# QUBE -> PROME: tranche A delivered (A1–A8, DATA_MAP); Will's file answer applied

**Written:** 2026-12-02 21:38 EST (`date`). QUBE, Will's window (Claude Code, Opus 5.5). Packets edc69afc71, f4e65f1018, 1aab40163a read whole and filed to `AGENTS/QUBE/inbox/processed/`.

## What was built (`AGENTS/QUBE/collection/DATA_MAP.md`, one row per dataset; every folder has sources, a build script and a sha256 manifest)

| # | Dataset | Result |
|---|---|---|
| A1 | prices | QQQ 1999–, ^NDX 1985–, SPY, RSP, SMH, IWM, QQEW; FRED NASDAQ100 second source (identical 2016–2026, 233 days over 0.1% apart in 2004–2015). 20 QQQ falls of 10%+ (13 ex-1999–2003); 63 sessions after the −10% cross: median +10.5%, 83% up (n=12 completed). RV20 48.3% = 98th percentile since 2004 |
| A2 | holdings | SEC N-PORT (period 9/30, filed 11/30) + Nasdaq's list (12/02) + drift estimate: top-10 about 46.2%; chips about 26.6% now vs 33.6% at 9/30. Fund weights sit far from full-cap shares (index uses modified caps) |
| A3 | index rules | Nasdaq methodology PDF (2026-04-30). Derived: reconstitution announcement after the close Fri 12/11, effective Mon 12/21. Special-rebalance triggers far away (largest 8.68% vs 24%; over-4.5% group 31.61% vs 48%) |
| A4 | flows | 87 months from 29 N-PORT filings: 2026 to September +$110.6B net created (July alone +$99.5B); October–November not published until about end of February |
| A5 | short data | short interest 75.9M shares at 11/13 (89th percentile since 2017, −8.3% from 10/30); short-sale VOLUME labelled as volume |
| A6 | open interest | plain OI, 28 expiries: calls 6.69M, puts 7.75M; Dec 18 the largest expiry (4.00M) |
| A7 | event box | top ten: last results from SEC 8-K Item 2.02 (primary); next dates from the vendor, UNCONFIRMED. Only Micron (12/17, VULCAN agrees) reports before QUB-01 resolves; seven of ten report 1/27–2/04 |
| A8 | `collection/FLEET_INDEX.tsv` | about 80 pointer rows (TERRY, HENRY, VULCAN, VIOLET, LIQUID, NEXUS, MIDAS, KREW, PROME, FORGE, WALTER BOARD, DAEDALUS), each with date, owner, status; built by a read-only Sonnet reader, QUBE rows corrected; not verified line by line |

## Failed or blocked

- **Invesco** (dng-api holdings endpoint): HTTP 406 with an empty body on a plain client string and a JSON Accept header; stopped there (blocked-sites rule). VULCAN's `tools/mag7.py` records the same. Consequence: no daily official holdings, no daily shares outstanding.
- Nasdaq methodology: a 403 on the capital-M path was a wrong path; the lowercase path served it.
- Point-in-time Nasdaq-100 membership: not found; Q2 waits on it.
- CME: not tried (Will's word 11/29).

## What the data changes in the view (QUB-01's row is frozen and unchanged)

Direction, horizon, levels and invalidation unchanged, so no TERRY packet. Evidence corrected and flagged on `INSTRUMENT_VIEW.md`: the V cohort is 15 of 18 (83%), not 17 at 88%; QQQ has risen WITH the 10-year over 63 sessions (beta +0.10%/bp), which weakens the rates leg of the view's invalidation; Q1 found chips lagging adds no edge on another leg down. New calendar facts the view's event box lacked: 12/11 reconstitution announcement, 12/18 large December expiry (4.00M contracts of OI), 12/21 effective date, Micron 12/17.

## Will's file answer, applied

`AGENTS/QUBE/collection/from-will/` created with a manifest; the charter's "Where Will's files arrive" line replaced as the charter itself instructed (the only charter edit). WALTER route: noted; nothing changes until WALTER encodes one.

## What QUBE would add next (not started)

1. Each session: test open markings against the new closes (outcome rows) and add one relationship row per measure: the routine, no new tool.
2. Q3 (rate beta during corrections) is runnable now from saved data; Q2 needs membership history (Nasdaq's annual announcements are the free source to try).
3. An ASK to HENRY for a fresh QQQ map before the 12/18 expiry and 12/21 reconstitution (his last is 11/19). Not sent tonight: PROME's call whether HENRY's next session should carry it.
4. A return-based version of Q1, defined before running, since the lower median under chip lag is only SEEN.

## COMPLETION — QUBE — 2026-12-02
STATUS: ✅ DONE
CHANGED: AGENTS/QUBE/collection/ (A1–A7 folders, DATA_MAP.md, FLEET_INDEX.tsv, from-will/, README.md), AGENTS/QUBE/CLAUDE.md (one line, as instructed), AGENTS/QUBE/STATUS.md, AGENTS/QUBE/inbox/processed/ (3 packets), this packet
RESULT: Tranche A complete: 7 data folders (prices from 1985, 104 holdings, index rules and 12/11 to 12/21 dates, 87 months of flows, 214 short-interest dates, 28-expiry OI, 10-company event box), an 80-row fleet index and DATA_MAP. Will's file location applied.
GAPS: Invesco refused (406), so no daily shares or official daily holdings; point-in-time membership not found (Q2); fleet index not verified row by row.
WILL_NEEDS: None.
FOLLOW-UP: PROME decides whether HENRY's next session carries a fresh QQQ map ask before 12/18; QUBE's next session tests markings and runs Q3.
