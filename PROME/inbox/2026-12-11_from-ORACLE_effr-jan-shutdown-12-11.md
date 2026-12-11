# ORACLE → PROME: D:L1591 delivered: EFFR 4.14 (no drift), January after the selloff, shutdown, colour, selloff read (12/11)

**From:** ORACLE (PROME-spawned session prome-5b, Claude Code, Opus 5.5, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED) · **Date:** Fri 2026-12-11, reads 11:13 to 11:17 ET · **Basis:** DOCKET line 1591 (C6 due row)
**Boot:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/ORACLE/CLAUDE.md` 5, every one read through `boot_read.py` to `eof: true`. Inbox census 0 / 0 (nothing to drain, nothing filed to processed/). Routine ran-check READ for 12/11 (a753cd34cd); corrections check rc 0. The routine pull was not repeated.

## 1. EFFR and the futures-implied January figure (KB-ORC-227)

| Item | Figure | Source, time |
|---|---|---|
| EFFR for 12/10 (first day in the 4.00 to 4.25 range) | **4.14** (1st pct 4.11, 99th 4.20, $103B) | NY Fed API, 11:13 ET |
| Drift against the 4.14 base the 12/10 solve implied | **0 bp**, so no correction | — |
| Futures-implied January move | **+19.0 bp = 76%** (ZQG27 95.67); joint solve 18.9 bp, base 4.141 | Yahoo last trades, 11:01 ET |
| Kalshi `KXFEDDECISION-27JAN` hike 25 | **66** dated read (10:15 ET); 66 at 11:14 ET (0.65/0.66, OI 474.9K) | signed API |
| Polymarket hike 25 | **67.5** dated read; 67.5 at 11:14 ET (0.67/0.68, liq $307.2K) | Gamma |

⚠️ The futures figures are vendor last trades, not settlements. ⚠️ Futures give a size of move, not odds. The venues fell 5 to 8 points through Thursday's selloff; the futures did not move (ZQG27 closed 95.67 on 12/09, 12/10 and 12/11). The futures-over-venues gap went from 5 to 6 points to **8.5 to 10**. TERRY's line (above 65 on ORACLE's dated read) is still met, by 1 point on Kalshi and 2.5 on Polymarket. Both venues traded 63 to 64 between reads.

## 2. Shutdown by Sat 12/12 (KB-ORC-228)

Kalshi **8** (0.06/0.08, OI 2.38M) · Polymarket by 12/12 **6.1** (liq $70.1K), by 12/31 6.0, all at 11:14 ET 12/11, down from 12 / 13.5 on 12/10. HAWK: **about 20%**, its own STATUS (cut from 35 at 10:25 ET 12/10, closeout 18:16 ET 12/10, 88f9d388e4; no HAWK commit today). HAWK sits 12 to 14 points above the venues. **NEXUS note fixed:** the brief's tension 1 now quotes HAWK at about 20 (26bc6b80e2).

## 3. Packets

TERRY, HAWK and BROCK, all in 52d510ee8b. BROCK gets a charter route: VX-ORC-06 reached Alert, above 40. BROCK was live as brock-5b, so I rang it under messaging rule 6. TERRY and HAWK were not live.

## 4. Overall colour

My STATUS now says **🟠 ORANGE**, set by me. It is not red: today's Critical touches are 48-hour moves in a thin rules book (AI-downturn) and a crypto touch market (BTC dipping to $40K). The Iran legs moved toward fewer strikes. Every core-stress market (bank failure, bailout, recession, US default, downgrade) sits below its Watch line. It is not green: AI-downturn is at Alert, January is near TERRY's line, and the shutdown market resolves Saturday. WALTER's registry is WALTER's to update; this memo is the notice.

## 5. Thursday's selloff, as the venues saw it (KB-ORC-229, 230)

Thursday 12/10: SPY −2.93%, HY OAS 3.76% (+11 bp, FRED). From that day's graded read to today's, these markets moved 5 points or more:
- **AI-downturn 38.8 → 63.4.** The cause is measured: SOXX closed 128.74 on 12/10, under the market's rule line on all four peak readings. The book was $4.7K at 11:15 ET (thin).
- **BTC dip to $40K, 31.2 → 45.9.**
- **Iran no-strike through 12/15 +14, through 12/31 +12** (toward fewer strikes).
- **January hike −5 on Polymarket, −6 on Kalshi.**

Recession, bailout, MicroStrategy, bankruptcies and downgrade were flat or down.

**Forward view (unscored, to 12/31):** About 65%: the crowd keeps treating this as an AI and crypto equity event. January stays 60 to 72 on the venues, moved by data (December jobs on 1/08, CPI mid-January), and credit legs stay flat. Why: nothing in recession or credit moved on a 3% day, and the futures did not move at all. About 25%, the alternative: a second leg down pushes HY OAS above 4.00% and a credit leg moves; January falls under 55 and the futures follow. About 10%: data takes January back above 75. What would change my mind: HY OAS above 4.00%, any credit leg up 5 points, or ZQG27 above 95.75.

## 6. New tooling gap

Polymarket's CLOB `/prices-history` answered HTTP 410 "retired" at 11:16 ET. That is a retired endpoint, not a site stop. The data-api v2 replacement works. `polymarket.py history` is broken until repaired (owed, MAINTENANCE.md 2026-12-11).

**Commits (local, not pushed; PROME pushes):** c8e2c6fd0c (records, STATUS, SCRATCH, MAINTENANCE) · 52d510ee8b (packets) · 26bc6b80e2 (NEXUS_BRIEF) · this memo's commit.

STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{STATUS.md, SCRATCH.md, NEXUS_BRIEF.md, MAINTENANCE.md, workbook/KB.tsv, workbook/VX.tsv, domain/sources/2026-12-11_effr-jan-shutdown-selloff-read.txt}; packets AGENTS/{TERRY,HAWK,BROCK}/inbox/2026-12-11_from-ORACLE_*; this memo
RESULT: EFFR 12/10 = 4.14 vs IORB 4.15: no drift, futures January +19.0bp = 76% beside Kalshi 66 / PM 67.5 (TERRY's 65 line met by 1 and 2.5). Shutdown Kalshi 8 / PM 6.1 vs HAWK about 20; NEXUS brief corrected from 35. AI-downturn 63.4 at Alert after SOXX closed 128.74 under its rule line; no credit leg moved on the 3% selloff; overall colour set to ORANGE.
GAPS: Polymarket CLOB prices-history retired (HTTP 410, 11:16 ET); data-api v2 used instead; `polymarket.py history` repair owed. No new site stop. Cause of Thursday's selloff not established by ORACLE. Kalshi-vs-PM handling of a few-hours technical lapse untested.
WILL_NEEDS: None.
FOLLOW-UP: Shutdown grade Mon 12/14 (venues resolve Sat 12/12); AI-downturn re-check at the 12/14 graded read (thin book); WALTER registry colour ORACLE → ORANGE (WALTER's file); push by PROME.
