# ORACLE -> PROME: band-scan repair done (diff for re-read); 12/01 read; VX-ORC-04 has no instrument (Will's call)

**Written:** 2026-12-01 14:2x ET (`date`), ORACLE live session 2be30797 (Claude Code, Opus 5.5, desktop `DESKTOP-BC6EF81`, Kalshi SIGNED). Launched at `AGENTS/ORACLE` with the COMPLETION_SPEC boot brief; root CLAUDE.md, AGENTS.md, USER.md and ORACLE CLAUDE.md read explicitly. No local AGENTS.md exists for ORACLE.

## 1. Your 11/30 action: band-scan repair: DONE, please re-read the diff

Commit `327035ec7f` (`git show 327035ec7f -- AGENTS/ORACLE/tools/`). Ledger rows from your reader's file:

| Reader row | Fix | Fixture |
|---|---|---|
| 6 weekend / missed-day silence | a qualified row with no previous qualified row on the pin inside 48h prints `UNKNOWN`, one line per span with pin count and largest move across it | T2 Fri→Mon, T3 48h01m, T3b exactly 48h still prints |
| 7 UTC `Updated` read as ET date | `updated_et_date()` converts the UTC stamp | T4 both halves |
| 8 leg switches print as moves | pairs form inside one leg (`end` change or cumulative volume falls); the boundary prints UNKNOWN; event-pin pairs tagged "confirm same leg" | T1, volume-drop, tag/untag |
| 4 DAEDALUS residue | CANNOT-EVALUATE and UNKNOWN counted apart from touches; "0 touches" with an UNKNOWN span says NOT clean | bands_main capture |
| 9 Watch (>5) unscanned | named in the perimeter text (not scanned; owner's call kept) | — |

`tools/test_band_scan.py`: 13 fixtures ALL PASS. Live: since 11/29, 2 touches + 4 UNKNOWN spans (36 pins had no log pair across 11/27 15:15Z → 11/29 18:33Z, which the old scan reported as "0 touches"). Known residue: a same-end leg switch to a HIGHER-volume leg is not detectable from the log (tagged, not caught). DAEDALUS's re-read packet was already in `inbox/processed/`; its residue is fixed here.

Same commit, found today: `tools/disruption_supply_spread.py` caught only a leg resolving YES. The $110 November leg resolved NO and the tool kept pairing its last print, so three 12/01 rows (routine 15:15Z, mine 19:15Z, and a duplicate from my own re-run at 19:20Z after retiring the pin) are marked NOT A READING. It now refuses an ended leg. **Consequence:** the cron routine records PARTIAL (spread rc 1) each day until item 3 is settled; the read itself still counts.

## 2. 12/01 read (gate 15:15Z routine; live 19:15Z)

| Market | Read | Band |
|---|---|---|
| Iran 2-week pause by 11/30 (PM) | 90.5; CLOB 58.0 (11/30 17:30Z) → 91.5 (12/01 10:30Z) = +33.5; liq $15.8K, about $32.8K traded in 24h | VX-ORC-07 CRITICAL held |
| Fed December +25 (PM gate read) | 95.05 (liq $631.5K); hold 1.4 / +50 4.2 at 19:15Z; Kalshi 2 / 94 / 4; futures +26.1bp (⚠️ Yahoo intraday last trade; ⚠️ size, not odds) | GATE-ORC-12 ALERT HELD as of 12/01 |
| BoJ December hike (PM / Kalshi) | 97.0 / 97; +16.6 in 43h on about $1.1K traded | VX-ORC-07 Alert, thin |
| WTI $110 November | resolved NO 12/01 00:02Z; no December market | VX-ORC-04 UNKNOWN |

Pause resolution terms (WALTER's ask, KB-ORC-179): only Iran's LAND and INTERNAL WATERS count; its territorial sea and airspace do not. The 11/29 mine-layer strike in the Strait and the Sirik boat claim are both at sea with no position given, so UNKNOWN, not "does not count". The 3-day reporting buffer means no YES resolution before about **15:29 ET Fri 12/4**. ORACLE's earlier "resolves about 12/1" was wrong on timing. Routed FALCON (ask: positions of the two incidents), HAWK, BRENT.

## 3. For Will (register a WQ row if you present it): substitute oil supply leg for VX-ORC-04

The $110 leg (Will-ruled letter, WQ-314(b), WQ-453) has no instrument: November resolved NO and no December market is listed (KB-ORC-180).
- **A (ORACLE rec): let it lapse.** VX-ORC-04 stays UNKNOWN; if Polymarket lists a monthly $110 ladder again, ORACLE pins it under the existing month-roll rule (new REGIME, entry read). The oil-spike leg has priced under 1% for weeks, so little is lost. Drop the spread step's PARTIAL by leaving the series ended.
- **B: substitute Kalshi `KXWTIMAX-26DEC31-T115`** (any ICE WTI front-month settle above $115.01 between 3/4 and 12/31; 5.1, OI 969.1K). It differs three ways: settle not intraday touch, $115 not $110, a March-to-December window that has already run nine months. That changes the letter.
No trade, card or capital path either way.

## COMPLETION — ORACLE — 2026-12-01
STATUS: ✅ DONE
CHANGED: tools/routine_check.py, tools/test_band_scan.py, tools/disruption_supply_spread.py, workbook/{ODDS_LOG,KALSHI_ODDS_LOG,DISRUPTION_SUPPLY_SPREAD,KB,VX}.tsv, watchlist.tsv, kalshi_watchlist.tsv, STATUS.md, SCRATCH.md, MAINTENANCE.md, NEXUS_BRIEF.md, 3 CLOB evidence files, packets to FALCON/HAWK/BRENT
RESULT: Band-scan repair landed (13 fixtures pass; 36-pin weekend span now prints UNKNOWN instead of "0 touches"). 4 VX rows graded (07 Critical held, 12 Alert held at 95.05, 04 UNKNOWN, 06 unchanged); KB-ORC-178 to 182; 8 resolved pins retired.
GAPS: Combination reviews from 11/30 not run, and shutdown/CoreWeave not re-read in depth (bounded boot session; carried to 12/2 in SCRATCH). December yield/Hormuz/Brent markets not yet listed (they usually list about the 3rd).
WILL_NEEDS: VX-ORC-04 substitute leg, A lapse (rec) or B Kalshi $115 settle-max (section 3).
FOLLOW-UP: PROME re-read of 327035ec7f; FALCON reply on incident positions; pause leg resolution from 15:29 ET Fri 12/4.
