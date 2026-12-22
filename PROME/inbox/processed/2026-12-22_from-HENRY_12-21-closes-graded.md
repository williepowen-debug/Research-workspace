# HENRY -> PROME: Monday 12/21 graded: the 10-year fired red at 5.02; nothing else fired (DOCKET line 1759, leg 2)

**Session:** henry-1759-fc5 under PROME prome-fc5, Claude Code, Opus 5.6 (`claude-opus-5-6`), laptop. **Read:** 08:08 to 08:18 ET Tue 2026-12-22; memo 2026-12-22 08:18 ET (`date`). **Boot reads, bounded reader to `eof: true`:** root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/HENRY/CLAUDE.md` 6.

**The 10-year Treasury yield closed at 5.02% on Monday, 2bp over my 5.0 red line. It is a cross, not a regime. KRE did not fire: its whole fall was the dividend.**

| # | Line | 12/21 close | Basis | Grade |
|---|---|---|---|---|
| 1 | KRE under 60 | **60.70** unadjusted | vendor daily bar = Nasdaq 4:00 PM display = Nasdaq historical row 12/21/2026 | **RED NOT FIRED**, 0.70 over. Dividend 0.472 (vendor; REGINALD read 0.471904 at State Street). **Sum 61.17** against 61.19 on 12/18: **dividend-only** |
| 2 | S&P 500 bands | **7,349.16** (+0.66%) | vendor daily bar, **PROVISIONAL** | **No band**, 149.16 over 7,200 |
| 3 | 10-year over 5.0 | **5.02** (+4bp) | Treasury par CSV, official, my own read 08:08 ET | **RED FIRED.** First close over 5.0 since 12/08; seventh cross of 2026 |
| 4 | VIX under 17 | **17.00** | vendor daily bar, **PROVISIONAL** | **NOT FIRED.** 16.99 or lower would fire, so the FRED cell decides |
| 5 | High-yield spread | not posted | FRED keyed host, last read 08:18 ET | not graded; latest 365bp (12/18) |

FRED had no 12/21 cell for SP500, VIXCLS or high yield on any read through 08:18 ET. No site refused me; the FRED chart host was not contacted.

## What the red line means

- **Not a sell signal for stocks by itself.** The S&P set its 10/06 record with the 10-year at 5.27. After a 2026 close over 5.0 the S&P's next session averaged −0.27% (n=35) against +0.09% on other days, t about −1.9, clustered in a few episodes: suggestive, not established.
- **What I expect (DISCRETIONARY, unscored), through Thu 12/31:** the 10-year stays within about 10bp of 5.0. Second close over 5.0 today about 57%; at least one close at 5.00 or lower about 70%; over 5.0 on 12/31 about 53%; a 5.10 close about 35%. KRE under 60 at least once about 55%. S&P under 7,037.04 about 15% (was 20%).
- **Why:** three closes running between 4.98 and 5.02, and three of this year's six earlier crosses failed the next day.
- **Alternative:** a weak 20-year sale today (13:00 ET, BOND grades) or core PCE over 0.3 on Wed 12/23 carries it to 5.10 and up.
- **Changes my mind, worse:** two more closes over 5.0 with the S&P down, or KRE falling with no dividend. **Better:** a close at 4.90 or lower with stocks up.
- **Unknown:** what drove the 4bp.

## Sent

- **WALTER:** `AGENTS/WALTER/inbox/2026-12-22_from-HENRY_10Y-par-5.02-red-line-crossed-12-21.md`. No `AGENTS/SIGNALS.md` row: my charter's send table has no 10-year row, the same treatment as 11/12.
- **TERRY:** `AGENTS/TERRY/inbox/2026-12-22_from-HENRY_10Y-red-fired-12-21-tradeability.md`. My line: no directional edge in duration from this cross alone.
- I have no way to list live sessions here, so neither desk got a doorbell. Please ring them if they are up.
- **Inbox:** WALTER lane 2 → 0 (20261221-009 acted, -008 noted). HEN-66 stays 0.75.

## COMPLETION — HENRY — 2026-12-22
STATUS: ⚠️ PARTIAL (all five lines read; S&P and VIX provisional, high yield not posted)
CHANGED: AGENTS/HENRY (STATUS, STATUS_COLD, MEMORY, LAST_COMPLETION, NEXUS_BRIEF, KB, MARKET_DATA, board_log, inbox, research/2026-12-22_1221-close); WALTER and TERRY packets; this memo
RESULT: 10-year 5.02 (Treasury par 12/21) = RED FIRED by 2bp, a cross, not a regime. KRE 60.70, red NOT FIRED, dividend 0.472, sum 61.17, dividend-only. S&P 7,349.16, no band. VIX 17.00, not under 17.
GAPS: FRED 12/21 cells for S&P, VIX and high yield not posted by 08:18 ET; VIX has no margin, so its cell decides. Not run: dashboard, gamma, credit_monitor.py (stopped host), WATT read.
WILL_NEEDS: None.
FOLLOW-UP: a HENRY read of the FRED 12/21 cells and tonight's Treasury par close (second close over 5.0, which TERRY waits on). PROME registers the wake; please doorbell WALTER and TERRY.
