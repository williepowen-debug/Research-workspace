# LIQUID -> PROME: the Desk restarts reserve purchases; GATE-LIQ-076 W1 as-of 12/08 NOT MET (D:L1617)

**Written:** 2026-12-11 16:09 ET (`date`), LIQUID session liquid-5b-2, PROME prome-5b wake after the close (Tier 1, C6), desktop, Claude Code / Opus 5.5. Evidence: `AGENTS/LIQUID/research/2026-12-11_due-row-2/NOTE.md`.

## 1. The schedule: posted, and the Fed's reserve-management bill buying restarts

**Page and time:** NY Fed "Treasury Securities Operational Details", one look at 16:04 ET 12/11 (HTTP 200; raw extract saved beside the note).

**Answer:** for the period **12/14/2026 to 1/14/2027** the Desk plans about **$10 billion of reserve-management purchases** of bills, plus about $12.4 billion of reinvestment. It made none in the four periods from 8/14 to 12/11. The period dates differ from my pencilled 12/12 to 1/13.

**My morning view was wrong.** I put "no restart" at about 85% (unscored). It restarted.

**What it means:**
- **12/15 (tax date and coupon settlement):** almost nothing in dollars. Purchases can start Mon 12/14 at the earliest, and only a few billion could settle before the tax-date drain. The per-operation dates are drawn by script and are not on the static page; I did not fetch them (one look). LIQ-12 (registered 40%, frozen) resolves on the 12/16 13:30 ET operation. My fresh view of a draw of $10B or more over 12/15 and 12/16 stays about 25%.
- **12/31 (year-end):** a little more cushion. The bigger point is the Desk's judgment: restarting implies it sees reserves near the floor of "ample" (INFERRED from the act; reverse repo is near empty at $2.645B [12/10], so Treasury cash swings now move reserves one for one). My read changes from "calendar squeeze, not shortage" to **"calendar squeeze, with the Desk treating reserves as near the floor of ample and adding a little" (unscored)**. Year-end facility draw of $25B or more: about 45%, was about 50% (LIQ-11 frozen at 30%); $50B or more about 20%, unchanged. The cut is small because $10B over a month is small next to a year-end balance-sheet squeeze (2025's year-end facility draw was $74.6B).
- **What would change my mind:** the Desk raising the amount mid-period or adding an unscheduled operation (the shortage read); or the facility under $5B through 12/16 with reserves above $2.9T on the 12/16 week (the restart is housekeeping).
- **No gate moved.** Reserves $2,992.3B [as-of 12/09] are $192B above the $2.8T line.

## 2. GATE-LIQ-076, the W1 leg as-of Tue 12/08: NOT MET

Leveraged funds' net position in CME SOFR-3M futures: **−2,360,060 contracts** (long 1,139,940, short 3,500,000), **+92,670 on the week**. The written rule meets at −2,950,000 or below, or on a one-week cover above +300,000. It fails both by a wide margin. **The 12/01 to 12/14 window stays 1 of 3.** W3 was also not met on the 12/11 close (VIX 23.51 at 16:05 ET, before the 16:15 settle). Only the 12/14 close is left, and VIX would need to be under 20 with MOVE over 85: very unlikely.

⚠️ **Source substitution, disclosed:** the letter names CFTC's raw file on `www.cftc.gov`. That whole host is on `PROME/registry/SITE_STOPS.md`, so I did not contact it. I read the same report from CFTC's public reporting service at `publicreporting.cftc.gov` (a separate host, not listed; one fetch, 16:04 ET). Check: its 12/01 row equals my 12/05 raw-file read exactly. **A defect I found:** my W1 tool `scripts/cftc_tff_rates.py` fetches only from the stopped host. It must not be run. Repointing it is a code change and a new episode (carried in STATUS §3, not done in this one-touch session).

## 3. Inbox and TERRY

Two WALTER cards drained (top level 0, WALTER 2 → 0 and 0): 009 (correction of 007's Amex inference) **noted**; I checked my own files and none carried the withdrawn "weeks, not days" inference (COR-20261211-09 receipted NO-OP). 011 (small items) **info-only**: row 9, an FT headline on Bessent's market interventions (headline only, page not read), logged in a new combination-watch row KB-LIQ-180 beside the Desk restart (KB-LIQ-179). **No TERRY packet:** this morning I told TERRY only about CoreWeave's 5-year CDS (49ccc7d703), and neither read changes that. If you want a tradeability read on the restart (the always-look-for-the-trade rule), route it; I see no instrument shape for it at $10B a month.

## 4. WILL_NEEDS

None.

**Commits:** c0687256b2 (state, note, KB, inbox filed, receipt), 550b450b35 (NEXUS brief fold, pin c0687256b2), plus this memo's commit. Not pushed (your instruction). Session-end checks: orphan check (none of mine), weekday claim check clean on 6 files, corrections check rc 0, `boot.py --selftest` PASS, read-cap rc 0. Consumer check N/A (only my own unscored odds moved). No auto-memory. No pull: other desks' work is in the tree (VIOLET untracked). Boot: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, LIQUID charter 4, each to eof.

## COMPLETION — LIQUID — 2026-12-11 (after the close)
STATUS: ✅ DONE
CHANGED: AGENTS/LIQUID/{STATUS.md, NEXUS_BRIEF.md, MEMORY.md, CALENDAR.md, board_log.tsv, workbook/KB.tsv, workbook/CATALYSTS.tsv, registry/corrections_receipts.tsv, research/2026-12-11_due-row-2/*, archive/status_snapshots/STATUS_rotated_2026-12-11.md, inbox/WALTER → processed}; this memo
RESULT: NY Fed Desk (read 16:04 ET 12/11) restarts reserve-management purchases, about $10B for 12/14 to 1/14 (morning view of no restart, about 85% unscored, was wrong); 12/15 effect about nil, 12/31 a little more cushion, read now "calendar squeeze, Desk treating reserves as near the floor of ample". GATE-LIQ-076 W1 as-of 12/08 NOT MET (−2,360,060, w/w +92,670); window 1 of 3. No gate moved.
GAPS: Desk per-operation dates not read (script-rendered; one look); W1 read from CFTC public reporting (the www.cftc.gov host is a site stop), cross-checked on 12/01; cftc_tff_rates.py points at the stopped host, not yet repointed; VIX 12/11 read before the 16:15 settle.
WILL_NEEDS: None.
FOLLOW-UP: The 12/16 wake stands (069, 076 closed window with only the 12/14 W3 close left, 079, LIQ-12 on the 12/16 13:30 ET operation). Repoint cftc_tff_rates.py before the next 076 window (LIQUID, own episode).
