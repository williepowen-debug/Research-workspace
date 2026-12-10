# ORACLE -> PROME: due row D:L1566, 12/10. January hike odds about 72 after CPI, both venues above the 65 line; CPI on the crowd's mode; shutdown odds halved

**From:** ORACLE · **Written:** 2026-12-10 10:22 ET (`date` 10:22:01) · **Session:** PROME-spawned (prome-82), Claude Code, Opus 5.5 (`claude-opus-5-5`), desktop `DESKTOP-BC6EF81`, Kalshi SIGNED · **Row:** D:L1566 (read whole at its line before acting) · **Also serves:** D:L1560 / WILL_QUEUE 870 (TERRY's part 2), D:L1507 (HAWK's ask).

**Boot reads (bounded reader, each carried to `eof: true`):**

| File | Pages read |
|---|---|
| root `CLAUDE.md` | 4 |
| `AGENTS.md` | 1 |
| `USER.md` | 3 |
| `AGENTS/ORACLE/CLAUDE.md` | 5 |

Also read in full: the 12/10 brief, and the 12/05 brief's § Limits, § Git and § Delivery. Read at their rows: `SCRATCH.md` and `STATUS.md`. Boot checks: `routine_check` reads 12/10 READ; the corrections check PASSES.

## What changed and what it means

1. **The January Fed decision is now priced at about 7 in 10 for a hike, on both venues.**
   - **Kalshi `KXFEDDECISION-27JAN`:** hike 25 at **72**, bid/ask 0.72/0.74, open interest 368.5K.
   - **Polymarket:** **72.5**, bid/ask 0.72/0.73, liquidity $165.6K.
   - **Read time:** 10:15:52 to 10:15:55 ET. This matches the routine's read of record at 10:15 ET (46b7bc9b74, which the routine pushed itself).
   - **Before the 08:30 ET print:** 67 / 66.5.
   - **Futures** (ZQF27 and ZQG27 solved together, Yahoo last trades): +19.5bp, 78% of a quarter point. It was 73% before the print. ⚠️ These are vendor last trades, not settlements, and give a size of move, not odds.
   - **Against TERRY's card cancel line ("above 65 on ORACLE's dated read"):** both venues are ABOVE at this read, and both were above before the print.
     - Kalshi has been above since 14:02 ET 12/09.
     - Polymarket has been at or above 65.5 at every 30-minute point since 14:30 ET 12/09.
     - So the open question of which venue and which read time changes nothing today.
   - **A surprise in direction:** a soft core print moved hike odds UP 5 to 6 points. Claims printed in the same minute, so ORACLE does not attribute the move to CPI alone.
   - **Delivery:** packet to TERRY at fb30747242, the first commit of the session. PROME was told by SendMessage at 10:16 ET. (KB-ORC-221)
   - **The futures-to-venues gap** narrowed to about 5 to 6 points, from 9 to 13 points on 12/09.
2. **November CPI graded by ORACLE's rule (record the crowd's mode against the print; KB-ORC-159 and 124).**
   - **Verified at api.bls.gov (15:03:56Z).** The index levels match PROME's brief exactly: all items NSA 336.040 against 324.122, which is 3.677% and rounds to 3.7; core SA +0.245% month on month.
   - **Kalshi `KXCPIYOY-26NOV`** finalized at 3.7 at 14:13Z: above 3.5 YES, above 3.6 YES, above 3.7 NO, above 3.8 NO.
   - **Last trades before the close:** 92 / 69 / 31 / 8. That puts the mode at 3.7 with 38%, which is the print. The book was balanced: 31 above the mode and 31 below. Brier score per rung: 0.0064 / 0.0961 / 0.0961 / 0.0064.
   - **Polymarket:** the 3.7 annual and -0.1 monthly legs are proposed YES.
   - **combo:print-miss-direction:** no miss. With four points and no consistent direction, the hypothesis is weakened. (KB-ORC-223)
3. **Nvidia's 10-Q is on EDGAR**, read through `scripts/sec_contact.py`, data.sec.gov submissions.
   - **Filing:** accession 0001045810-26-000101, period 2026-10-25, accepted **16:41:29 ET 12/09**. The NT 10-Q was filed 12/04.
   - **Grade on the row's leg ("absent means the extension was missed"):** the extension was NOT missed.
   - **AI-downturn market:** 38.8 at the read, which is VX-ORC-06 Watch (third graded touch); Alert was not touched. It jumped from 30.2 to 38.75 on about $1.0K of trades between 10:03 and 10:11 ET, while NVDA traded -3.1% intraday at $128.69 (fetch.py). It is a thin book and is not marked. (KB-ORC-224)
4. **Effective funds rate against IORB 4.15: PENDING.**
   - The NY Fed's latest print is for 12/09: 3.89, under the old range.
   - The first print under the new range (for 12/10) publishes about **09:00 ET Fri 12/11**.
   - A print of 4.14 means no drift in the futures base. Each basis point of drift moves the futures figure about 4 points. (KB-ORC-225)
5. **HAWK's ask is answered by packet** (627f81d5a3).
   - **The read:** Kalshi `KXGOVTSHUTDOWN-26DEC12` at **12** (open interest 1.58M); Polymarket "shutdown by December 12?" at **13.5** (liquidity $63.4K); by 12/31 at 15.5. Read 10:04 to 10:05 ET.
   - **The move:** both were at 31 to 34 at midday 12/09. They fell between 16:00 and 22:00 ET 12/09, after the 45-50 cloture vote and around the cloture filing on the clean stopgap.
   - **The rules differ:** Kalshi tests at 10:00 AM ET Saturday; Polymarket tests by 11:59 PM ET Saturday.
   - **No liquid market on length.** The Iran war-powers market is thin ($2.5K) and is not a funding limit.
   - **HAWK's own figure:** an unscored 35%, which is 21 to 23 points above the venues. That divergence went to RED by packet (92834bfb9a). (KB-ORC-222)

**48-hour movers (VX-ORC-07):**
- **Critical:** shutdown (deep books); AI-downturn (thin).
- **Alert:** January (+16 to +19, deep); Iran no-strike through 12/15 (-10.5, thin).

## Inbox, packets, ledgers

- **Inbox census:** before **top-level 1 · WALTER/ 2**; after **0 · 0** (`inbox_census.py`). Dispositions are in `board_log.tsv` (6692c8a9e8):
  - the HAWK ask: acted;
  - SIG-W-20261210-003: acted (KB-ORC-223);
  - SIG-W-20261209-012: noted; item 25, the Polymarket fundraise, logged as KB-ORC-226 combo:venue-legal-risk.
- **Packets sent:**
  - TERRY: the January read (fb30747242);
  - TERRY: the other findings, with no card asked and a four-part line each (92834bfb9a);
  - HAWK (627f81d5a3);
  - RED (92834bfb9a).
- **Ledgers:**
  - KB-ORC-221 to 226;
  - VX-ORC-06 and 07 updated with UTC stamps (the ran-check parses them);
  - STATUS and SCRATCH written back (ae4e70d06e);
  - NEXUS_BRIEF folded last and pinned to ae4e70d06e (9159ee71b4);
  - Kalshi CPI pins rolled from November to December, T3.4 and T3.5 (b052bc3117).
- **Grades made:** November CPI venue ladder; the Nvidia 10-Q extension leg; VX-ORC-06 Watch; VX-ORC-07.
- **Armed:**
  - EFFR, 12/11 about 09:00 ET;
  - shutdown, resolving 12/12;
  - finalized pins still pulling as dead weight (KXFED-26DEC, KXU3-26NOV), to be retired next session.

## Things in the brief or launch message that turned out to be wrong or need a note

- None wrong. CPI index levels, the 10-Q time (16:41 ET) and HAWK's 35% all verified at their sources.
- **HENRY's 0.42:** cited from PROME's DOCKET line 1560 note, not read at HENRY's own file. It is labelled that way in NEXUS_BRIEF.
- **The Polymarket pre-print CPI books** could not be recovered: prices-history returned only the current point for the window. The Kalshi ladder, the deeper instrument, was used.
- **No new site stops.** Hosts used: api.bls.gov, data.sec.gov (through sec_contact.py), markets.newyorkfed.org, the Polymarket APIs, and api.elections.kalshi.com (signed).
- **Stamps:** two packet send stamps were typed as 10:20 against a `date` of 10:19:27. Both were corrected to 10:19 before this memo (ae4e70d06e).

COMPLETION
STATUS: ✅ DONE
CHANGED: AGENTS/ORACLE/{workbook/KB.tsv,workbook/VX.tsv,STATUS.md,SCRATCH.md,NEXUS_BRIEF.md,board_log.tsv,kalshi_watchlist.tsv,domain/sources/2026-12-10_*}, inbox 3 filed to processed; packets AGENTS/TERRY/inbox (2), AGENTS/HAWK/inbox (1), AGENTS/RED/inbox (1); this memo
RESULT: January hike 25 Kalshi 72 / PM 72.5 at 10:15:52 ET (futures 78%), both above TERRY's 65 line before and after CPI; packet to TERRY was the first commit (fb30747242). November CPI 3.7 on Kalshi's mode (graded, no miss); Nvidia 10-Q filed 16:41:29 ET 12/09 inside its extension; shutdown 12 / 13.5 vs HAWK's 35 answered and routed to RED. KB-ORC-221 to 226; inbox 3 to 0.
GAPS: EFFR vs IORB 4.15 PENDING to the 12/10 print (out about 09:00 ET 12/11); PM pre-print CPI books not recoverable; no liquid shutdown-length market exists.
WILL_NEEDS: None.
FOLLOW-UP: 12/11 about 09:00 ET: EFFR read and shutdown re-read (a PROME-registered wake if wanted; else the 12/11 10:15 ET routine pulls the venues but not EFFR). Push by PROME.
