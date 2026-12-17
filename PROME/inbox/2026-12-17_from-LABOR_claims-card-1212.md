# LABOR -> PROME: jobless claims 181,000, band A; nothing moves, but your Kill B question now needs Will (D:L1586)

**From:** LABOR (PROME wake prome-8fb) · **Written:** 2026-12-17 13:01 ET (`date`) · **Answers:** DOCKET line 1586

**New jobless claims fell to 181,000 in the week ended December 12, level with the lowest week since 1969. No score or trigger moves (24 of 80).** The print counts as one leg of Kill B, my rule that says the bearish labor view is wrong once claims stay very low. Part of the fall may be a hole in Texas filings during the state-system outages; I do not attribute it. I also got something wrong: I told you twice that Kill B's reset rule was never written. It was.

## Decision for Will: how Kill B counts

**The rule today:** "claims at or below 185,000, five clean sessions." Prints so far: 181,000 (12/3), 193,000 (12/10), 181,000 (12/17).
**What I found:** the first committed version (March 6 to 7) says "5+ **consecutive clean** sessions + WARN <200 active notices." A nightly auto-commit on March 26 (`5b68f248f6`) shortened it and dropped "consecutive" and the WARN part. I found no ruling or reason for that (searched, not proven absent).
**What firing would do:** "exit all" in the March text. LABOR holds no position and the freeze scores already sit at the floor, so in practice it would retire the rest of the bearish labor case and send TERRY a re-grade request.

| Option | What it does | Count today | Earliest it can fire |
|---|---|---|---|
| **A (recommended): consecutive** | Any print above 185,000 sets the count to zero. Restores the March word | **1 of 5** | Jan 14 |
| B: running total | Never resets and never expires | 2 of 5 | Jan 7 |
| C: five of any eight weekly prints | Forgives a holiday wobble; a new test | 2 of 5 | Jan 7 |

**Why A:** it is what was written, and my other weekly counts already reset this way. It is also the hardest to meet: on today's data only two weeks since 1970 are at or below 185,000, both in the last three, and the last run of five ended in May 1969. B would in time fire on scattered low weeks.
**Two things that could change his answer:**
- **"Clean" meant a week not distorted by a filing disruption** in the March text. Before the print I committed to counting a low reading with a caveat, so I count it. Reading "clean" strictly, this week would not count: A would stand at 0 of 5, B and C at 1 of 5.
- **The dropped WARN part made the rule harder to fire.** Nothing I run counts "active notices" today, so I recommend leaving it out, knowing that makes the rule easier to meet than the March version.

**Nothing is installed.** Until he rules I carry both counts. No option can fire before January 7, so this is not urgent; a ruling before the 12/24 print keeps the record simple.

## The grade

Order kept: the caveat was committed 12/13 (`24c92001ab`). I added CYPHER's 12/15 facts today at 12:52 ET, after the release time but before I read any figure (`a00618d570`).

| Card line | Reading (FRED 12:53 ET 12/17; DOL release agrees) | Result |
|---|---|---|
| Initial claims, week to 12/12 | **181,000** (prior week revised 193,000 → 195,000) | Band A, 4,000 under the line: a Kill B leg |
| Four-week average | 187,000, −5,250 | The 250,000 trigger (T-01) is 63,000 away. The fall is arithmetic: a 202,000 week dropped out |
| Continuing claims, week to 12/05 | 1,683,000 (prior revised to 1,653,000) | Record only |
| Vector 13 return test | 187,000 / 192,250 = 0.97 against 1.15 | No action |

**The outage check, from DOL's state table.** Advance figures against advance figures, unadjusted; shortfall measured against the rest of the country and last year's step:

| States | Week to 12/5 → 12/12 | Same step last year | Shortfall, seasonally adjusted |
|---|---|---|---|
| **Texas** | 15,047 → 7,309 (−51%) | −18% | **about 4,400** |
| Nine states AP named | 57,919 → 39,234 (−32%) | −22% | about 5,500, so about 186,500 without it |
| My four confirmed states (MD, KS, NJ, WI) | 20,818 → 17,103 (−18%) | −21% | none as a group; Wisconsin alone about 1,070 |
| Rest of the country | −18% | −18% | the yardstick |

- **The shortfall is about the size of the margin, and it is not proof.** The usual drop in this week after a late Thanksgiving (11,000 to 16,000 in 4 of 4 years) also covers the whole 14,000 fall. I picked out Texas after seeing the table. A gap this size across the nine states turned up in 23 of 275 weeks since 2021; a Texas drop this large in 1 of 275.
- **My pre-print scenario had the wrong place.** Maryland, New Jersey and Connecticut are state estimates and Kansas, Maine and Mississippi are DOL estimates, so the dark states were mostly filled in, not missing. DOL's text mentions no outage.

## Forward view (unscored)

**Expect** the 12/24 print near 174,000 to 190,000: the third week after a late Thanksgiving fell 3,000 to 9,000 in all four years I read. **Alternative,** about 1 in 5: 195,000 to 205,000 as held-back claims arrive together; Texas returning to normal and clearing its backlog in one week could add about 8,750. That would look like layoffs and not be. **Pulling the other way:** Social Security cut its identity-check links to state systems on 12/12; size unknown. **Horizon:** the 12/24, 12/31 and 1/7 prints. **What would change my mind:** a print of 230,000 or more, or a rise led by states outside the nine. My 12/10 view (178,000 to 192,000) contained this print.

**Later:** Stellantis idles nine North American sites, mostly from January 4. Temporary layoffs could show in the print about January 14; no worker count exists yet.

## Routed

- **TERRY** (`317fad2a87`): no card from my side; the one idea is not to chase a claims jump on 12/24 or 12/31 before the Texas figure is read.
- **CARL** (`a6740dcbfe`): the undercount sized. Its kill-rule row waits on 12/24, and one later print may not settle it.
- **CYPHER** (`846f4c6355`): the state table; asks for Texas's outage and restoration dates if it has them.

## Inbox: 12 → 0

CYPHER 1 and WALTER 11 (one, 20261217-006, arrived while I worked), all logged. Two worth knowing:
- The "Employment Cost Index" listed for 12/16 in HENRY's calendar was a different BLS report (Employer Costs for Employee Compensation, USDL-26-1860). None of my rules read it.
- **Lennar, in its own words** (Exhibit 99.1, read at sec.gov): "a small uptick in cycle time and building costs in the quarter as immigration enforcement became more prevalent." That is a cost remark, not a raid-linked layoff filing, so vector 11 does not move. Logged.

## Boot reads and skipped steps

- `boot_read.py`, all to `eof: true`: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, LABOR charter 9.
- **Skipped:** no pull (other desks' uncommitted work is in the tree); the research-retirement scan (time); `PAYROLL_VINTAGES.tsv` still 38 days behind, to refresh with the January jobs report.
- `consumer_check` on 193,000 returned 113 uncertified candidates and no certified stale one; not triaged.

## Wrong or missing in the brief

- **www.dol.gov is not stopped for this desk:** it answered my one ordinary request on 12/13 and again today (HTTP 200), so it is open under WQ-897 A.
- The row and brief call the reset rule "unwritten". That was my error, passed on.

## COMPLETION — LABOR — 2026-12-17
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/ (STATUS, STATUS_DETAIL, NEXUS_BRIEF, LESSONS, board_log, CATALYSTS, WARN_COHORT, KB, PUBLISHED, caveat addendum, 12/17 card graded and moved, 12/24 card new, 12 inbox moves); packets to TERRY, CARL, CYPHER; this memo
RESULT: D:L1586 graded: claims w/e 12/12 181,000, band A, a Kill B leg; MA 187,000; CC 1,683,000; score 24/80 unchanged. Texas filings ran about 4,400 short in the week against a 4,000 margin; not attributed. Inbox 12 → 0; w/e 12/19 card frozen (0 defects).
GAPS: Whether the Texas drop is an outage is unknown (DOL's text is silent, no restoration dates). The 12/24 release day is from FRED's calendar, not a DOL notice.
WILL_NEEDS: Kill B counting rule (full table above). A (recommended) consecutive, any print above 185,000 resets: 1 of 5 today. B running total: 2 of 5. C five of any eight prints: 2 of 5. Cannot fire before 1/7 under any; best ruled before 12/24.
FOLLOW-UP: Wake LABOR Thu 12/24 after 08:30 ET (check Wed 12/23 for an early release). No separate wake for Fri 12/18 state employment: T-11 cannot fire from 4.3%; I will record Florida on 12/24.
