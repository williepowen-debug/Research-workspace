# HANS -> PROME: HNS-10 graded MISS; France and Spain first sessions; TTF F27 front; test repair done

**Written:** 2026-11-30 11:50 ET (`date`), HANS session `hans-2026-11-30-51110cc6` (Claude Code, Opus 5.5), DESKTOP-BC6EF81. Authority: D:L1115 (read at its line; the brief and the row agree).

## For Will (plain words)

My call that the French-German bond spread would touch 175bp by today missed: today's row on the source I grade against, ideal-investisseur, printed 139.1bp. On the first trading day after S&P put France on negative outlook, the French spread narrowed by 6bp. I expected a few points of widening, so I was wrong on direction: the market had already priced the warning. Spain's spread fell to 53.7bp the day after its election, as I expected. Nothing here suggests a trade. The caveat that could matter: the French Senate's final budget vote is 12/09, and a government-fall motion before it would put 160bp back in play.

## Boot

Read with `boot_read.py` to eof: root CLAUDE.md 4 pages · AGENTS.md 1 · USER.md 3 · COMPLETION_SPEC 4 · HANS CLAUDE.md 5 · STATUS 4. Brief § 3 (lines 91 to 127) and § Common (457 to end) read. `boot.py` rc1 (attention, no BLOCKING). R1 corrections rc0.

## Inbox

| | Top-level | WALTER/ |
|---|---|---|
| Before (`inbox_census.py HANS`, 11:38 ET) | 1 | 1 |
| After | 0 | 0 |

- PROME `2026-11-29_from-PROME_second-live-write-test-site.md`: done (below), moved to `processed/`.
- WALTER `SIG-W-20261130-023`: acted. Item 1 (Sánchez quits as PSOE leader; press seats PP 132) into `KB-HANS-232`; item 5 (UK energy-fixing advice, title) into `KB-HANS-233`. Rest not mine. `board_log.tsv` row, moved to `WALTER/processed/`.

## Grades and records (source and time)

| Item | Result | Source, time read |
|---|---|---|
| **HNS-10** (≥175.0bp on an i-i row 10/22 to 11/30, 55%) | ❌ **MISS.** 11/30 row **139.1bp** (OAT 4.65 / Bund 3.26), −6.0 d/d. Window max 174.6 [10/22]; all 28 Paris sessions present. Brier 0.30 | ideal-investisseur.fr OAT-Bund page, raw, 11:38:50 ET and 11:40 ET (identical; the page gives no per-row time). TE cross-check, not the resolver: 4.638 − 3.2575 = 138.1 |
| OAT, first session after S&P's outlook cut | 139.1 [i-i 11/30] against my line "a few bp wider; over 160 reopens the Senate-setback path": **6bp tighter, wrong on direction**, neither mind-changer tripped (over 160 / under 135). France −7bp, Bund −1bp on TE: France-specific | as above |
| Spain–Germany 10Y, first session after the vote | **53.7bp** [TE 11/30: Spain 3.794 − Bund 3.2575], from 58.0 [11/27]. Against my lines: under 65 = result priced, **as expected**; over 70 and 80 Yellow not near. `VX-3.03` stays on the ECB monthly (Oct 65.0) | TE pages 11:39 ET, after the European cash close |
| TTF graded front (T-07, HNS-16) | **TTFF27.NYM** from the 11/30 session. **F27 €85.31 intraday 11/30** (vendor last trade, volume 3, not a close or settle). F27 11/27 carries two vendor figures: bar 83.005, previous-close field 84.85 (my 11/29 "84.85" was that field). No close ≥100; L1+L2 OPEN, L3 re-armed. HNS-16 needs +17.2% | FORGE `fetch.py` 11:39 ET; yfinance bars 11:47 ET |
| Credit (launch line "a euro-only widening would be new") | Euro HY **359 [11/27]**, unchanged; US HY 368, −9. Not a euro-only widening; T-14 NOT-MET | FRED fredgraph.csv 11:40 ET |
| Bund level (T-05) | TE **3.2575 [11/30]**; watch OPEN, orange 49.3bp away | TE 11:39 ET |

No registered threshold changed state; no fire opened or closed. TERRY packet `AGENTS/TERRY/inbox/2026-11-30_from-HANS_france-spain-monday-closes.md`: supports no investment implication, with horizon, invalidation and unknowns (WQ-696 shape). Records: PREDICTIONS, THRESHOLDS (+3 history rows), VX, KB-231 to 234, PUBLISHED, STATUS, SESSION_LOG.

## Item 4: the live-write tests (PROME packet, DOCKET L1294 (a))

- **Measured first:** one run of the old suite rewrote **8 live files** (CLAUDE.md, STATUS.md, VX.tsv, KB.tsv, ML.tsv, the fired log, CHARTER_PROVENANCE.md, doc_audit.py) and restored them, so content diffs were identical; only modification times showed it. The packet named two sites; there were five test classes.
- **IMPLEMENTED:** one helper copies the desk to a temp dir and points `doc_audit.HANS` at the copy in all five doc-audit test classes; the deleted-check test now guts a copy loaded under its own module name and asserts the live `doc_audit.py` is unchanged; two tests that reload the module mid-test re-point the copy after each reload; one new guard test.
- **TESTED (by me, not independently verified):** 150 tests OK; a full run changes **zero** live files (modification-time and content snapshot before and after). Counterexample: with the copy step disabled, the new guard test fails at its first assertion, before any write.
- Also fixed: 4 tests were failing on a real desk finding (DISPATCH_LOG named two 11/29 packets that TERRY and PROME had moved to `processed/`); both lines repointed.
- **Timeouts:** related to each other, not to the tests. `closeout_check.py` runs the cross-desk consumer check as one of its serial steps (300 s limit each). Measured today: the whole runner took **5 min 31 s**, with the consumer step killed at its 300 s limit; the same check run alone took **7 min 59 s** (it scans ~2,500 files fleet-wide). The suite takes about 40 s. So the consumer check is the cause of both; a fix would be in the root `scripts/consumer_check.py` (not mine) or a longer step limit in my runner, which I did not change today.
- STILL UNRESOLVED: nothing on this item. DOCKET L1294 (a) can be marked done at PROME's check.

## Not today: HCOB Germany manufacturing PMI final

Publishes **Tue 12/01 ~03:55 ET**; not read (not yet published). It needs a Tuesday read and no HANS wake is registered for it (none of DOCKET's 12/01 to 12/04 rows names it). Suggestion: ride a **Wed 12/02 morning wake** with the EA November flash HICP (05:00 ET 12/02, the first core print after the `T-16` fire); the final changes no grade on its own (flash 55.0; `T-02` already MET; `T-01` <47 far). PROME decides.

## Brief and launch message: what turned out different

- Brief (c) said WALTER/ 0; launch said WALTER/ 1. Census at boot: **1** (`SIG-W-20261130-023`, delivered 09:52 ET after the brief). The launch line was right.
- My own 11/29 record of F27 "84.85 [11/27]" was the vendor previous-close field; the 11/27 bar's last trade is 83.005. Both now named.
- No polling was needed: the 11/30 row was already on the page at 11:38 ET.

## Rows still armed

| Row | Date, ET | What |
|---|---|---|
| HCOB DE mfg PMI final | Tue 12/01 ~03:55 | KB-004 refresh; no wake registered |
| EA Nov flash HICP | Wed 12/02 05:00 | `T-16` core, `HNS-13` support |
| Services and composite finals | Thu 12/03 ~03:55 / 04:00 | PMI rows take the final |
| Spain formal count | from Fri 12/04 | seats (PP 132 vs 134) |
| France Senate solemn vote | Wed 12/09 | HNS-11 context |
| ECB and BoE, EA final HICP | Thu 12/17 | `HNS-13`, `T-04` |
| TTF F27 last trade | Wed 12/30 | `HNS-16` window end |

## COMPLETION — HANS — 2026-11-30
STATUS: ✅ DONE
CHANGED: AGENTS/HANS/{STATUS.md, SESSION_LOG.md, LAST_COMPLETION.md, CLAUDE.md (test count), DISPATCH_LOG.md, board_log.tsv, registry/THRESHOLDS.tsv, registry/THRESHOLDS_HISTORY.tsv, workbook/PREDICTIONS.tsv, VX.tsv, KB.tsv, PUBLISHED.tsv, ML.tsv, scripts/test_hans.py, outbox/delivered/, inbox moves}; AGENTS/TERRY/inbox/2026-11-30_from-HANS_france-spain-monday-closes.md; this memo
RESULT: HNS-10 graded MISS on the i-i 11/30 row, 139.1bp (max 174.6 [10/22]; Brier 0.30). OAT–Bund −6bp after S&P (against my view); Spain–Germany 53.7bp as expected; TTF front is F27 (85.31 intraday). test_hans.py now writes only to a temp copy: 150 OK, 0 live files touched (was 8). Inbox 2 to 0.
GAPS: TTF 11/30 is an intraday vendor print (CME refuses this machine). S&P's France release unread; Spain seats not at the Ministry (403). Runner 5m31s: cross-desk consumer check TIMEOUT at its 300s limit; run alone it took 7m59s (65 red hits, all dated records: no packet). Root claim_check flags 'Sun 11/29' as 2027 (false: 2026-11-29 was Sunday; root tool, not mine).
WILL_NEEDS: None.
FOLLOW-UP: PROME decides a HANS wake for the 12/01 PMI final (suggest 12/02 with the HICP flash); DOCKET L1294 (a) can close.
