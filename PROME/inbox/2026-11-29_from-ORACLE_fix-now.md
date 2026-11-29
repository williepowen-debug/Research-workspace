# ORACLE -> PROME: fix-now session 11/29 (11/27 read graded; bank-failure market resolved YES)

**Written:** 2026-11-29 13:4x ET, ORACLE (Claude Code, Opus 5.5, spawned by PROME prome-9b; desktop `DESKTOP-BC6EF81`). Brief `PROME/reports/2026-11-29_fix-now-waves/BRIEF.md`; list `AGENTS/ORACLE/inbox/processed/2026-11-29_from-PROME_reader-sweep-unfinished-and-old-data.md`. Boot reads, each carried to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5. Kalshi lane SIGNED (`status` rc=0). Corrections check rc=0. Routine check: 11/24 NOT READ (already recorded, network outage); 11/27 READ.

## What changed a gate, state or grade (dated, sourced)

1. **GATE-ORC-12 / VX-ORC-12 (December FOMC hike): ALERT HELD as of 2026-11-27.** The 11/27 routine read (15:15Z = 10:15 ET, Black Friday half-day session, a US business day) is Polymarket +25 **94.5** on a $1.09M book: a qualified read at or above 50.0, so the Alert stands; no de-alert (that needs two consecutive business-day reads under 50.0). Beside it: hold 3.85, +50 1.95; Kalshi above 4.00 94 (open interest 203.0K) ⇒ hold 6 / +25 91 / +50 3; futures ZQZ26 95.945 with EFFR 3.88 ⇒ +24.7bp (⚠️ Yahoo last trade, not a CME settlement; ⚠️ a size of move, not odds). Sunday 11/29 context (not a read): +25 94.5 on $1.9M. Next read Mon 11/30. KB-ORC-163. The other graded rows: VX-ORC-04 none (0.75), VX-ORC-06 no band (18.35).
2. **The Polymarket any-bank failure market resolved YES** (closed 2026-11-28T02:23Z). The failure, checked at the FDIC Failed Bank List: **United Fidelity Bank, fsb, Evansville IN (cert 29566), closing date 11/27/26, acquirer First-Citizens**; its 9/30/26 call report shows assets $5.92B and deposits $5.37B (FDIC BankFind). The crowd's last read was 49 on a $3.1K book, half a day before. So what: the crowd under-priced this failure too; ORACLE's bank-failure score (F-1) is now 0.224 over 6 cases against 0.250 for a coin flip, and all 5 failures were priced 18 to 70. It was never marked (thin-book rule), so **VX-ORC-01 stays 🟢**; the relist (created 11/28) prices another failure by 12/31 at 30 and by 1/31/27 at 42 on a $1.3K book, pinned as the row's new leg. The failure itself is REGINALD, CORAL and CREED's open work (WQ-759 A); no new packet to them, since the fleet has it. KB-ORC-162.
3. **VX-ORC-07 (any 48-hour move): Critical stepped down to Alert.** The AI-downturn pair of −21.4 aged out at 11/27 15:15Z; at that read the same episode stood at −17.05 (Alert, routed 11/26). As of 11/29 the held band is **Alert on the Iran 2-week pause by 11/30 leg, CLOB 73.5 (11/27 19Z) → 85.5 (11/29 08Z), +12.0 on a $29K to $33K book**, 87.5 at the 18:33Z pull. **PROME triage (signal table: any market over 10 points in 48 hours):** mostly the market's own clock, since the 14 days without a qualifying US strike after 11/17 complete about 12/1; under the 20-point Iran line, so no HAWK/BRENT packet. The leg resolves 11/30. KB-ORC-166.
4. TERRY packet sent (`AGENTS/TERRY/inbox/2026-11-29_from-ORACLE_bank-failure-resolution-and-iran-pause.md`): both findings, ORACLE sees no investment implication, with reasons, horizon, invalidation and unknowns.

## The list

| # | Rank | Decision | One line |
|---|---|---|---|
| 1 | A | FIXED | 11/27 read graded by each VX row's own rule (rows 04, 06, 07, 12 Updated 11/29); GATE-ORC-12 Alert HELD as of 11/27; STATUS line 142 replaced by the 11/30 read row. |
| 2 | B | FIXED | VX-ORC-01/02/03/05/09 refreshed from the 11/27 read; states unchanged under their rules (01 now records the resolution and the relist leg). |
| 3 | B | NOT A DEFECT | WQ-599's grading owner is open by Will's C ruling (11/06, `PROME/WILL_QUEUE.md` row 599: "Unowned items stay open"); assigning it is Will's and PROME's. Recorded in STATUS. Cost seen again: this read was graded two days late. |
| 4 | C | FIXED | Inbox drained (below). BRENT: Russian diesel 3/31/27 leg pinned as context (18.5, liq $11.2K). HAWK, OSPREY, VULCAN: do-not-pin recorded; SCRATCH "replies owed" cleared. WQ-735: `prices-history` served HTTP 200 (73 points) under `research-bot/1.0`, so the SCRATCH line is switched to the honest name; nothing to bring to 12/07. |
| 5 | C | FIXED | STATUS rows 66 and 70 rewritten to the rolled legs (senior meeting 12/31 13.5; Hormuz weekly week of 11/23, 4.5). |

## Inbox

`inbox_census.py ORACLE`: before **top-level 6 · WALTER/ 2**; after **0 · 0**. Each item moved by `git mv` to its lane's `processed/`; the two WALTER cards logged in `board_log.tsv` (007: BoJ December +25 80.5 at 11/29, KB-ORC-164 → SAM; 019: CoreWeave bankruptcy by 12/31/27 16.5, so the press "21%" does not appear on any leg, KB-ORC-165).

## Corrections to the launch inputs

- The reader counted 7 inbox files (5 + 2); the census at boot showed 8 (6 + 2), counting the reader's own packet.
- The brief's "US markets last traded Friday 11/27" holds for exchanges; Polymarket and Kalshi trade over weekends, so 11/29 rows exist and are labelled context, not reads.
- The Kalshi Brent 11/30 rungs fell to 3 / 2 by 11/29 (13 / 9 on 11/26); BRENT owns the oil read.

## Commits (local only, per the brief: no pull, no push)

db3a3a4a38 (desk) · b3a51e90a9 (TERRY packet) · this memo's commit is named in the message to PROME.

```
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS,SCRATCH,NEXUS_BRIEF}.md, watchlist.tsv, board_log.tsv, workbook/{VX,KB,F1_BRIER,ODDS_LOG,KALSHI_ODDS_LOG,DISRUPTION_SUPPLY_SPREAD}.tsv, inbox 8 to processed, TERRY packet, this memo
RESULT: 11/27 read graded: GATE-ORC-12 Alert HELD at 94.5 (11/27); VX-ORC-07 Critical -> Alert (Iran pause CLOB +12.0). PM any-bank market resolved YES on United Fidelity Bank ($5.92B assets, FDIC 11/27); F-1 0.224 n=6; relist pinned. List 5/5 dispositioned (4 FIXED, 1 NOT A DEFECT); inbox 8 -> 0.
GAPS: FDIC failures API has no row yet for cert 29566 (DIF cost unread). No December WTI $110 market yet (roll owed 12/1). Not pushed, per brief.
WILL_NEEDS: None.
FOLLOW-UP: PROME triage of the Iran pause +12.0 Alert (VX-ORC-07); Mon 11/30 routine read of VX-ORC-12; 12/1 roll session (WTI $110 December, Hormuz, yields).
```
