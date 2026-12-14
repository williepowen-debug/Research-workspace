# ISHM -> PROME: Monday readiness, Sunday 2026-12-13

**Written:** 2026-12-13 21:09 ET (`date`). **Model / runtime:** Claude Code, Opus 5.5 (claude-opus-5-5), in-session agent launched by PROME prome-d2f as label ishm-d2f, desktop. Tools used: Bash, Read, Edit, Write; SendMessage loaded by tool search. Missing: nothing this session needed. **Boot:** root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/ISHM/CLAUDE.md 4, each read to eof with PROME/tools/boot_read.py; STATUS.md and PERIMETER.tsv read; boot.py rc 1 (REVIEW: due rows plus known carries); corrections check rc 0. Skipped by the brief: git pull (tree shared tonight) and push (PROME pushes).

## A. State in five lines

| Line | Read |
|---|---|
| Status | 🟡 monitoring: a real but narrow factory upturn, cooling at the margin and looking supply-constrained (ISM November 55.4, orders 56.9, production 54.8; issuer, December 1) |
| Changed since 12/08 | No print in ISHM's lane. Federal funding signed Sat 12/12 (H.R. 1520, to 2027-03-19; WALTER card SIG-W-20261212-005, PROME DOCKET line 1507, relayed), so four Census and BEA rows (12/23 durables and GDP, 1/7 FT-900 and full M3) are no longer conditional |
| J2 sample | August 2026 forward window matured: ICE BofA US HY OAS (FRED, latest-revised) November mean 3.481% minus August 2.701% = **+78.0 bp**, while Cass shipments rose y/y (August to October +1.9% to +5.9%). Counts unchanged (forward 28/33 at <=25 bp). Widening not freight-led (KB-ISH-099) |
| J1 / J2 states | J1 contraction warning NOT-MET (12/08); J2 freight deterioration NOT-MET (all four November rail weeks up y/y) |
| Scores | Mechanism 18/35 raw, shared-root 13/25, unchanged since November 6; zero prediction rows; no book |

## B. Drained

`python3 PROME/tools/inbox_census.py ISHM`: before top-level 1, WALTER/ 0; after top-level 1, WALTER/ 0. The one top-level file is `inbox/PROTOCOL.md`, not an item. **Zero items drained**; nothing to file.

## C. Monday 12/14 to Friday 12/18 in ISHM's lane

| When (ET) | Event | Source of the date | What would matter, and which way |
|---|---|---|---|
| Mon 12/14, day not hour | Cass Freight Index, November | Issuer rule (13th on a weekend → next business day); page 404 at 21:02 ET 12/13; October posted 17:40 ET on its day | Shipments y/y below zero = first freight-down month since July; it would enter the J2 denominator and its forward window matures in February. October was +5.9% y/y on an easy comparison. Positive keeps J2 NOT-MET |
| Tue 12/15 08:30 | NY Fed Empire State, December | Issuer calendar, HTTP 200 12/13 (shows DEC 15) | November general 7.8 (from 25.5), new orders 3.0. New orders below zero would open December's district round negative (November ended 2 of 5 negative, toward cooling); a rebound above 10 would reverse November's slide |
| Wed 12/16 09:15 | Fed G.17 industrial production, November (2022 base) | federalreserve.gov calendar.json, HTTP 200 12/13 | October manufacturing +0.3% (summary basis), business equipment +0.1%, utilization 76.8%. A November manufacturing decline ends the two-month up-count behind VX-ISH-02 (score 2); business-equipment output falling again widens the spending-versus-domestic-output gap J1 tracks (VULCAN's verdict). No band registered |
| Wed 12/16 ~09:45 (unconfirmed) | S&P Global US flash PMI, December | Not on ISHM's calendar: the issuer site is a stop (spglobal.com, SITE_STOPS) and the date is unconfirmed | Not contacted. A relay figure would be SECONDARY; the ledger takes the final (January 4), and no R1 letter rides on S&P |
| Thu 12/17 08:30 | Philadelphia Fed, December | Issuer release calendar, HTTP 200 12/13 ("Dec 17 2026 ... 8:30 a.m.") | November general 6.3, new orders −0.4. Orders back above zero argues the November dip was noise; a second negative month strengthens the cooling read |
| Thu 12/17 (time not published; 11:00 ET is a secondary figure) | Kansas City Fed, December | Catalyst row FIRM from earlier; page timed out 12/13 (transport) | November composite 18, new orders 16 (the strongest district). A fall below zero would be the sharpest district turn |
| ~Thu 12/17 (modelled) | ACT and FTR final Class 8 orders, November | ACT blog HTTP 200 12/13, newest post still the 12/03 preliminary | ACT preliminary 57,100 (record). A final far below it means cancellations, i.e. the deferred-order release was partly borrowed. J2 input only |
| Fri 12/18 | Nothing in ISHM's lane | — | — |

## D. Closest lines (no new line created here)

| Line | Level / instrument | Current | Distance | Next read | Written consequence |
|---|---|---|---|---|---|
| ISM <47 trigger (WQ-507 A, registered) | ISM Manufacturing headline, first-published, strict <47.0 | 55.4 (November, issuer) | 8.4 points | Jan 5, 2027 10:00 ET | → LABOR, PROME; HENRY informed |
| R1 letter (WQ-825 A) | ISM December composition, all legs per branch | not graded | — | Jan 5, 2027 | Desk view, unregistered: real about 12%, borrowed about 2%, neither about 86% |
| J1 contraction warning | all three legs contracting | NOT-MET (imports +11.08% m/m October) | not close | 12/23 durables, 1/7 FT-900 | VULCAN packet |
| J2 freight deterioration | Cass, AAR | NOT-MET | not close | Cass Mon 12/14 | LIQUID, RED packet |

Nothing this week can fire a registered ISHM line: the regional surveys and G.17 carry no registered band.

## E. Due rows 12/14 to 12/16

`PROME/DOCKET.tsv`: no PENDING row with ISHM as owner dated 12/14 to 12/16 (VERIFIED by date-and-name scan; the rows that mention ISHM in that window are NEXUS's, WATT's, PROME's WQ-712 row and the RESOLVED funding row 1507). Own catalyst rows:

| Row | Tonight |
|---|---|
| 12/14 J2 base-rate sample | August forward window DONE tonight (+78.0 bp, counts unchanged); the November Cass month needs Monday's release, from cassinfo.com |
| 12/14 Cass November | Not published (404). Read Monday at the issuer report page and historical XLSX |
| 12/15 Empire | Needs Tuesday's 08:30 release, newyorkfed.org PDF and SA CSV |
| 12/16 G.17 | Needs Wednesday's 09:15 release, federalreserve.gov g17 current |

## F. Broken or missing

| Item | What happened (12/13) | Fix |
|---|---|---|
| FRED keyless CSV (fred.stlouisfed.org/graph/fredgraph.csv) | 02:02:43Z HTTP/2 stream error; one HTTP/1.1 transport retry 02:04:31Z timed out at 60 s, 0 bytes. Not a refusal; boot.py's keyless leg reached FRED at 21:00 ET | None needed: the keyed FRED API through FORGE fetch.py answered at 02:04:42Z. Watch boot leg 8 Monday |
| kansascityfed.org | 02:03:25Z timed out at 40 s, 0 bytes (transport, as at build) | Use the web reader route recorded at build |
| S&P Global, ISM history | Standing: S&P site stopped; ISM component history paywalled | Nothing new; nothing for Will |

Nothing needs Will's hands.

## G. For Will

Nothing new from the factory lane since December 8, and nothing this week can trip a registered industrial line. Worth knowing: high-yield credit spreads widened about 0.8 percentage point from August to November while freight volumes were rising, so the widening is not coming from a freight slowdown; the credit desks own what it means. This week's factory reads are regional surveys Tuesday and Thursday and November factory output Wednesday morning.

## H. COMPLETION

```
STATUS: ✅ DONE
CHANGED: AGENTS/ISHM/STATUS.md, docket/CATALYSTS.tsv, workbook/KB.tsv, workbook/EXIT_PROTOCOL.md, NEXUS_BRIEF.md, archive/STATUS_ARCHIVE_2026-12-13.md, research/2026-12-13_monday-readiness/ (REPORT, J2 script, sample, sources); this packet
RESULT: Inbox empty (0 drained). J2 August forward window filled: HY +78.0 bp while freight rose, counts unchanged (28/33). Four federal rows unconditional (funding signed 12/12). Access tested for every release Mon-Thu; G.17, Empire, Philadelphia, ACT reachable; Cass not yet posted.
GAPS: November Cass month waits for Monday's release; no print read tonight by design. KC page and FRED keyless CSV failed on transport (keyed FRED API used).
WILL_NEEDS: None.
FOLLOW-UP: Wake ISHM for Cass (Mon 12/14), Empire (Tue 12/15 08:30), G.17 (Wed 12/16 09:15), Philadelphia, KC and Class 8 finals (Thu 12/17).
```
