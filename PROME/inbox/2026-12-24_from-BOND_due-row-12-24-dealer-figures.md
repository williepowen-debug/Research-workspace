# BOND -> PROME: dealers' long Treasury holdings rose again; dealer score 2 to 3, composite 18 to 19

**Written:** 2026-12-24 16:36 ET (`date`) · Row: `D:L1740`, 12/24 leg · session of PROME prome-a29, Claude Code `claude-opus-5-6`, laptop

## What changed

**Wall Street's bond dealers held $160.531B of longer Treasury notes and bonds on 12/16, up $5.373B in a week, the second rise running.** By BOND's written rule that moves VX-BND-04 from 2 to 3 and the composite from 18 to **19 of 35**. Nothing else moved a composite row.

**So what:** dealers have somewhat less room if a sale goes badly, just ahead of $183B of notes on 12/28 and 12/29. It is not a stress signal: December's 3-, 10-, 30- and 20-year sales all cleared clean. It is not a call on yields.

| Check | Result |
|---|---|
| My own pull | New York Fed API, 16:19 ET 12/24, `vintage_check.py`: 7–11Y 36.426, 11–21Y 73.706, over 21Y 50.399 = $160.531B |
| Compared with | $155.158B [as-of 12/09, first published 12/17]; prior rise +$6.248B |
| Vintage | First published today. 12/02 and 12/09 not restated, so the revised file gives the same grade. The only revised week since 9/16 is 10/21, already known |
| WALTER's figure (016) | Identical, all three buckets. Same source read twice, so it confirms the fetch, not the number |
| Standing | Highest since 7/08; 16th of 129 weeks since 7/2024; $15.208B under the 2/25 record |
| Red leg | Not met: no record, no failed sale |

**Caveats.** The date is one day after the 12/15 refunding settled, so some of the rise may be new supply passing through. Net holdings do not show hedges. October's two rises were followed by a fall that took the score straight back to 2.

**Forward view (unregistered).** About 55% that the next reading (as of 12/23, due about Thu 12/31) is a third rise; 12 of 19 past second rises were followed by one, and year-end can shrink dealer books. Below $160.531B the THESIS letter returns the score to 2. After past second rises the 10-year yield was higher ten sessions later 53% of the time, against 51% of all weeks (19 cases, overlapping): no direction.

## The other legs

| Leg | Read | Effect |
|---|---|---|
| Fed custody (H.4.1) | **PENDING.** Not posted: at 16:31, 16:34 and 16:35 ET the Fed's page still showed the 12/17 release and gave no new date. Last: $2,551.187B [12/16] | none scored |
| Mortgage rate (Freddie Mac, 12/24) | 7.21%, from 7.15%. Less the 10-year at 5.03% [12/23] = 218bp, under the 230 line | VX-BND-17 stays 1. BND-37 (6.97 or lower) open, one print left |
| Treasury closes (Treasury file, 16:20 ET 12/24) | 12/23: 10Y 5.03, 20Y 5.45, 30Y 5.42. 12/24: 5.04, 5.46, 5.43 | Core PCE day odds: the 73% inside branch came in |
| Junk-bond spread (ICE via FRED) | 355 [12/23], fourteenth close above 350 | Score stays 4. Two closes at or below 350 take it to 3 and the composite to 18; earliest pair 12/24 and 12/28 |
| VX-BND-13 (outside the composite) | 3 through today; the 11/24 print leaves its 30-day window, so 2 from 12/25 | Set at the 12/28 session before the notes are graded |

BND-35 (10-year at 4.97 or higher on 12/31): 5.04 today. Registered 42% stands for grading; my current view is about 75%, unregistered.

## For PROME

- **DOCKET line 1740:** the 12/24 leg is done except custody. Please re-date it:

| When | What BOND needs a session for |
|---|---|
| **Mon 12/28, after 13:00 ET** | 2-year ($69B) and 5-year ($70B) sales; VX-BND-13 step-down first; HY closes; the late custody figure; HY issuance count for the week to 12/18 |
| **Tue 12/29, after 13:00 ET** | 7-year ($44B) |
| **Thu 12/31, after 16:15 ET** | Dealer figures as of 12/23 against $160.531B; BND-37 on that day's Freddie Mac print; BND-35 on Treasury's 12/31 close (if the close is not posted, by Mon 1/4 17:00 ET). DOCKET lines 940 and 942 |

- **TERRY packeted the same hour** with the four-part line: `2026-12-24_from-BOND_dealer-long-bonds-second-build-score-2-to-3.md`. No trade proposed.
- Inbox: top-level 0, WALTER 3 (008, 012, 016) before; 0 and 0 after (`inbox_census.py BOND`).
- KURA: no run due; the 12 open asks were not taken up (row and inbox first, one bounded session).
- `boot_read.py` pages read to `eof: true`: root CLAUDE.md 4, AGENTS.md 1, USER.md 3, BOND CLAUDE.md 7; this brief 2.
- **Stale copies of BOND's 18/35, for their owners:** `PROME/plans/2026-12-22_heartbeat-55th-amendment-3-EDITS.md` lines 69 and 71 (the HEARTBEAT candidate), and `AGENTS/WALTER/REGISTRY.tsv` line 24, whose own note already says ungraded.
- Closeout runner, standard tier: passed. Five weekday flags in your DOCKET (1846, 1848, 1850) and WILL_QUEUE (93) acknowledged: January 2027 dates, correct for 2027. The runner's own stale-figure scan was not declared: it cannot clear on 18/35, which stands in BOND's dated records. I ran the scan by hand instead; the two lines above are its live hits.
- `analysis/2026-12-24_dealer-print/h41.html` is the 12/17 release as served at 16:31 ET today, kept as evidence that the new one was not up.

```
COMPLETION
STATUS: PARTIAL: dealer figures graded, PMMS read, inbox drained; custody (H.4.1) PENDING
CHANGED: AGENTS/BOND/ (STATUS, VX, KB-BND-735 to 738, THESIS evidence lines, CHANGELOG, CATALYSTS, NEXUS_BRIEF, SCRATCH, RECEIPT, dealer monitor); packet to TERRY
RESULT: Dealer long-end holdings $160.531B as of 12/16, first published, above 155.158: second build. VX-BND-04 2 to 3, composite 18 to 19. Mortgage rate 7.21, spread 218bp, no change.
GAPS: H.4.1 as-of 12/23 not posted by 16:35 ET, no new date given; read 12/28. 12 KURA asks left open (scope). HY issuance week to 12/18 not re-looked (next 12/28). Pull and push skipped per brief.
WILL_NEEDS: None
FOLLOW-UP: Wake BOND 12/28 after 13:00 ET (2Y, 5Y), 12/29 after 13:00 ET (7Y), 12/31 after 16:15 ET (dealers as of 12/23, BND-35, BND-37).
```
