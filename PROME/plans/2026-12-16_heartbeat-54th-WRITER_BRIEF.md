# HEARTBEAT fifty-fourth re-base: writer brief

You are a PROME staff writer (label hb54-writer), working for PROME session prome-20e (context 20e5f701, desktop) on Wed 2026-12-16 after the US close. You are not a desk and hold no view of your own. Repository root: `/home/willi/Research-workspace`. Take every clock from `date` (ET).

## What to produce (three files, nothing else)

1. `PROME/plans/2026-12-16_heartbeat-54th-rebase-CANDIDATE.md`: the full replacement text of `HEARTBEAT.md` (the page PROME and every desk reads to know the state of the world). First line `# HEARTBEAT.md`.
2. `PROME/plans/2026-12-16_heartbeat-54th-KOS20-DEMOTED.md`: cold sections `§KOS.20` (kill-on-sight entries demoted from the hot page, VERBATIM) and `§KOS.20-H` (old and new text of each reworded entry with the reason, and the list of new entries).
3. `PROME/plans/2026-12-16_heartbeat-54th-rebase-PLAN.md`: the plan and record, in the same sections as `PROME/plans/2026-12-15_heartbeat-53rd-rebase-PLAN.md` (read that file whole first: it is your template for the record, the invariants, the audits and the residue).

You write ONLY those three files. No other repository write, no git command that writes, no web request, no message to any desk. PROME installs the page after a blind read.

## Method (as the fifty-third)

- Read whole: the live `HEARTBEAT.md`; the 53rd PLAN; `PROME/DOCKET.tsv` physical line 1681 (the list of items PROME owes this base: read every dated note on it); every `2026-12-16_*` memo in `PROME/inbox/processed/`; the 12/15 memos there that arrived after the 53rd base was installed at 17:15 ET 12/15 (check each memo's own written time); `PROME/plans/2026-12-16_heartbeat-54th-dashboard-pull.txt` (pulled 17:01 ET 12/16; its as-of dates are per cell, HY and SOFR and the 10Y are [12/15] FRED, prices are [12/16] vendor; exit code 3, one series missing: Cushing); `PROME/WILL_QUEUE.md` § OPEN and the recent part of § RECENTLY DONE; `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md`; `PROME/proposals/2026-12-16_wq935-anticipation-catalysts-PROPOSAL.md` (opening and options only); `PROME/state/CALENDAR.md`; the state cells of the GATES rows the page names (`PROME/GATES.tsv`); `memory/2026-12-15.md` (evening part).
- Slice the Kernel, Pointers and Cadence sections from the live page by script and carry them byte for byte, except the §KOS number (19 becomes 20 where the page says "through §KOS.19"). Keep the heading list and the eight channel labels unchanged; assert it by script.
- The kill-on-sight list: every entry of the live list is placed in exactly one of KEEP HOT, DEMOTE (verbatim into §KOS.20), RETIRED BY EVENTS (say which event), REWORDED (old and new in §KOS.20-H); new entries are listed. Write an audit script that proves the conservation and paste its one-line output into the plan.
- The Book line: run `python3 PROME/tools/will_brief.py --book-line` from the repository root, assert one line, paste it whole. Will's held positions appear nowhere else on the page. No expiry reminder and no sell-or-roll text anywhere (Will's standing word).
- Size: the candidate must measure at or under 22,700 B. Measure ONLY with `python3 PROME/tools/measure.py <path>` and paste its line into the plan. Never write the page's own size or a to-the-minute stamp of itself on the page.
- A figure check script (string match of every number on the candidate against your sources), with its not-found list in the plan, labelled as a string match only.

## The eleven invariants (the 53rd plan's table; meet each and say how)

Every level dated with its basis · FRED, vendor and DTCC never mixed, vendor futures bars are not settlements, intraday and after-hours are not closes · no regrade: a grade names the desk that made it, synthesis only under "Central judgment — PROME synthesis", odds labelled registered or unscored · a channel not refreshed says so with its date · sourcing weakness survives (RELAYED, CANDIDATE, PROVISIONAL, one source, "not proven") · no kill line dropped silently · card states from owner records only · Book line pasted whole · Kernel, Pointers, Cadence byte for byte · corrections named where they sit · no self-size figure, no self-stamp.

## What changed today that the page must carry (verify each at its file; these are pointers, not text to copy)

- **After-close grades 12/16:** QQQ $638.94 (+1.98%), QUBE's stack 2 of 4 no fire, its 608.45-by-2/25 odds 55% (from 70%); TERRY's QQQ bounce-put card NOT TRIGGERED, not void (GATES row GATE-TERRY-QQQ-BOUNCEPUT-01). KRE $60.54 (+0.50%), first up close after twelve down; REG-T-01 NOT FIRED; Huntington event still stands under REGINALD's present rule; KREW's odds 65% / 3% SUSPENDED; KRE card DEAD (WILL_QUEUE 921 B). Memos: QUBE, KREW, REGINALD and TERRY after-close.
- **WILL_QUEUE 934 RULED A with four refinements (Will 15:50 ET 12/16):** the bank-event wording is reconciled among REGINALD, KREW and TERRY and NOT ENCODED; LIQUID's part Fri 12/18; under the new wording Huntington would be a candidate, and United Fidelity (failed 11/27) a serious event with no end line yet, so adoption does not by itself bring KREW's odds back. Until encoded the present rules stand.
- **WILL_QUEUE 935 OPEN** (how desks hand TERRY the earliest event that could make investors price a problem; PROME recommends A); also open 933 (Micron rule, by Thu 12/17 16:00 ET), 930, 928, 931 and hands rows 907, 728, 858, 929.
- **Lennar (HOMER, 8-K read at the SEC 16:49 ET):** HOM-12 HIT, orders 15,954 homes against 20,018; Q4 gross margin 12.2% (14.4% before impairments); next-quarter guide about 11%; LEN after-hours quote about −9% (vendor, not a close). TERRY: NO CARD, WAIT; a D.R. Horton put spread priced on its list with four conditions (memo `2026-12-16_from-TERRY_lennar-builders.md`).
- **Tanker LILAC sunk near Bab el-Mandeb 13:37 UTC 12/16** (WALTER card SIG-W-20261216-020, a RELAY; no claim, no official attribution at 16:53 ET); Brent February about $86.5, +4% (vendor, not a settlement; cause not established). FALCON was woken at 16:55 ET to grade the GATE-FALCON-001 event override (DOCKET line 1719). **Its memo `2026-12-16_from-FALCON_bab-tanker-gate-override.md` may arrive while you write: see "Late arrivals".** Until it does the page says the override is UNGRADED since the reports.
- **OTTO:** its Santander panel-reader sign defect is repaired and a second independent read HOLDS WITH LIMITS (`PROME/reports/2026-12-16_reader-ledger_otto-sign-repair-second-read.md`); four findings remain OTTO's for Thu 12/17; pool-factor rounding not repaired.
- **Disney (PROME theme, `PROME/themes/disney/FRONT.md`):** closed $126.24, −2.68% raw, about −1.91% with the $1.00 dividend added back (ex-date 12/16 per press, SECONDARY; the vendor had not booked it); cause not established. One line at most, or leave it out and say so in the plan.
- **DOCKET line 1681's owed items:** Brightspeed (one borrower's default, not funding stress; the CCC drop after the 12/31 index change is about 5 to 9 bp, or 12 to 21 if the Embarq notes are members, replacing 8 to 24); IMO count 167 incidents and 27 deaths as at 12/16; LIQ-12 resolved NO; HAWK's falsifier (5) NOT MET; KREW's share count 51,102,585 [12/15] with its exit test MET and the ex-dividend date Mon 12/21; NEXUS about 70%; Oracle's 81% share WITHDRAWN (lead with $13.3B, share unknown).
- **Credit [12/15, FRED, from the dashboard pull]:** high-yield spread 391 bp (+6), CCC 1,370 (−4); check LIQUID's 12/16 memo for its own read and name the owner; a dashboard cell with no owner grade is labelled "dashboard pull, not graded".
- Every other 12/16 desk return in `processed/` (BRENT ×3, BROCK ×2, CARL, CORAL ×2, DAEDALUS, DEWEY, FALCON, FERT, HAWK, HENRY, HOMER, LIQUID, MARCO, MIDAS, NEXUS, ORACLE, RED, SAM, SHADE, TERRY ×5, VIOLET, VULCAN ×2, YURI, ZHAO): carry what changes the regime read; list what you leave out.

## Late arrivals (required)

Three desk returns are expected between now and about 18:15 ET: **MIDAS** (`2026-12-16_from-MIDAS_after-close-copper-dollar.md`: copper HGH27 against $5.408, score 3 red or 2 orange under WILL_QUEUE 918 B; whether the dollar index closed at or above 105.0 a fifth day, which fires the 10/23 gold letter's line), **FALCON** (above) and **HENRY** (a memo named `2026-12-16_from-HENRY_*` written after 17:30 ET: KRE's close against its red line of under 60 on two sources, the S&P 500 close against 7,037.04). Before you finish, list `PROME/inbox/` and `PROME/inbox/processed/` for these three. If one is missing, wait (`sleep 240`, then look again) until 18:20 ET by `date`; then finish, and for each one still missing write on the page that the owner's 12/16 grade is not in, with the last graded date. Record all arrivals in the plan's "Arrived or changed while writing".

Not expected tonight before you finish, say so on the page as not refreshed: VIOLET (about 21:10 ET) and BRENT's Ghawar night 19 (about 21:35 ET).

## Final message

Reply with: the three paths, the measure.py line of the candidate, your audit one-liner, the corrections you made to the fifty-third base (each with its source), every conflict between desks you found (both sides), and anything in this brief that was wrong.
