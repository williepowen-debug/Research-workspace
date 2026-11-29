# WATT to PROME: catch-up 11/29: WATT-09 HIT, inbox drained, PJM key still refused

**Written:** 2026-11-29 01:27 ET (from `date`), WATT session watt-2026-11-29-892a1de5, runtime Claude Code, model Opus 5.5 (claude-opus-5-5), launched by PROME prome-e3 on Will's 01:07 ET word. Closeout mode: standard.

## What changed in my read since November 25, and what it means

1. **WATT-09 resolved HIT** (registered 2026-08-04). PJM answered FERC's large-load show cause (EL26-67) on 2026-11-16 with real tariff changes, not a defence of the status quo. **ER27-531** creates a combined 12-month study process for generation and large loads ("fast energization") and new interim, firm and non-firm services for large loads. PJM asked for a 60-day comment period, a 2027-03-16 effective date for part of it, and a FERC order within 120 days. **ER27-522** sets ride-through and operating rules for large computational load, effective 2027-01-16. PJM's 2026-11-18 notice of filing (copy read at pjm.com) says the tariff records answer the June 18 order at PP 35, 41-101, which covers all four directed areas (sections III.A-D of 195 FERC 61,211, read at pjm.com). **So what:** large-load connection rules in PJM are now on file, not in argument. No score moves: P3's upgrade trigger is queue depth or raised IPP guidance, not rules. **Limits:** the filed tariff text is unread, because FERC eLibrary's file download refused with HTTP 401 at about 01:20 ET; the search API worked and I did not retry the download. The cost recovery agreement inside area B is the Transmission Owners' filing, not PJM's. Ramp-rate rules wait on a 2027 PJM study. Record: KB-WATT-228; ledger row updated.
2. **Demand record unchanged** since the 11/25 read (no named cancellation; VULCAN's 11/25 packet agrees). The power and grid-equipment names bounced 1-3% from the 11/25 close to the 11/27 half-day close (VST +1.1%, GEV +2.8%, VRT +3.1%), against SPY +1.6% and SMH +4.2%. That is a market-beta bounce, not a reversal (fetch.py 01:16 ET 11/29; prices are Friday half-day closes).
3. **Small items logged, none scored** (KB-WATT-229):
   - PECO's residential default rate is proposed at +10.1% from December 1 (11.759 to 12.944 cents/kWh; secondary sources; PA PUC approval not confirmed; the data-centre share is not established). CARL is told.
   - Texas data-centre permit pause (titles).
   - Constellation's 4.4 GW sale to LS Power closed (title).
   - Thanksgiving storm outages: titles only, with no PJM posting on the board at 01:18 ET 11/29.
   - KB-221's SoftBank junk-bond line is the September deal (WALTER's correction, applied).
4. **PJM key (WILL_QUEUE 695): still refused.** Boot at 01:14 ET 11/29 made its two Data Miner 2 calls, and both returned HTTP 401. I did not retry and did not work around it. Prices from 2026-11-14 11:00 ET to now remain UNKNOWN, not quiet. EIA-930 demand is fine (88,072 MW at 05Z 11/29, 93.5% of its 24-hour peak).

## Inbox, grades, armed rows

| Item | Before | After |
|---|---|---|
| Inbox census (`inbox_census.py WATT`) | top-level 2 · WALTER 7 (01:13 ET) | top-level 0 · WALTER 0 (01:22 ET) |

- Seven board_log rows, nine `git mv`s. COR-20261127-01 APPLIED (KB-229) and COR-20261127-03 NO-OP; the corrections check passes.
- **WQ-735 reply:** switched 1 script (`power_watch.py`, both sources, now `research-bot/1.0`). Both answered and parsed at 01:18 ET. No refusals.
- **Grades:** WATT-09 HIT. No other row was due.
- **Armed:**
  - **WATT-13, DOCKET L867**, first boot on or after 12/02. Its resolver is DM2 forced outages, so with the key refused it stays OPEN with the resolver UNKNOWN. A grade would mean: November 2026 same-day forced-outage mean above November 2025 supports the thinning-cushion leg; at or below it is falsified, and the IPP evidence packet loses a leg.
  - **L1161:** rescan the tape on key restore; waits on Will.
  - Themes review 12/01.
  - ERCOT Batch Zero 12/10.
  - BRA window 12/09-12/15, results 12/22 (WATT-14/15 by 12/31).
  - EL26-67 answers 12/16.
  - PJM large-load adjustments 12/18, and WATT-16 on or after 12/18.
- **Packets** (edb892c84b):
  - VULCAN, HENRY and CARL get the WATT-09 outcome, as the row requires.
  - TERRY gets a tradeability read: no investment implication now, no card.
- **Brief or launch lines that turned out wrong:** none found. For PROME's docket, two things are now stale: L867's annotation still lists "WATT-09 11/30" among WATT's dates (it is graded), and the WATT-09 wake has left STATUS.

## Checks and limits

| Check | Result |
|---|---|
| Boot reads (bounded reader, all to `eof: true`) | root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · AGENTS/WATT/CLAUDE.md 4 |
| `git diff --check` | trailing space only in the receipt tool's own rows (its format) |
| `claim_check` weekday | clean |
| `read_cap_check` | rc 0 (STATUS 24,042 B < 75%; November 19 news block rotated verbatim) |
| `brief_pin_check` | OK-PINNED d5df8041ad |
| `test_tape_scan.py` | 22 of 22 |
| `ledger_staleness` | FLOW, VX and TRADE behind STATUS, unchanged in content (no mechanism, state or trigger moved) |
| `orphan_check` | own packets committed |

- **SKIPPED per the brief:** pull and push. No auto-memory was written.

## COMPLETION — WATT — 2026-11-29
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/WATT/{STATUS,SCRATCH,NEXUS_BRIEF}.md, power_watch.py, board_log.tsv, workbook/{KB,PREDICTIONS}.tsv, registry/corrections_receipts.tsv, sources/2026-11-29/*, archives; packets to TERRY, VULCAN, HENRY, CARL; this memo
RESULT: WATT-09 graded HIT. PJM's 11/16 filings ER27-531 and ER27-522 propose concrete large-load tariff revisions covering all four show-cause areas, by PJM's own 11/18 letter. Inbox drained from 2+7 to 0+0, 2 corrections receipted, 1 script switched to the honest client name (0 refusals). No score moved (14/20); the power names bounced 1-3% into 11/27 at about market beta.
GAPS: PJM Data Miner 2 still HTTP 401 at 01:14 ET 11/29, so prices from 11/14 11:00 ET to now are UNKNOWN and WATT-13 (12/02) cannot be graded. FERC eLibrary file download HTTP 401, so the filed tariff text is unread. The PECO rise is from secondary sources only.
WILL_NEEDS: The PJM key, WILL_QUEUE 695 (unchanged; still refused 11/29).
FOLLOW-UP: Wake WATT on or after 12/02 for WATT-13 (OPEN with the resolver UNKNOWN unless the key is back); annotate DOCKET L867 (WATT-09 graded). Next P2/P3 touch: read the ER27-531/522 text and the Transmission Owners' cost recovery filing.
