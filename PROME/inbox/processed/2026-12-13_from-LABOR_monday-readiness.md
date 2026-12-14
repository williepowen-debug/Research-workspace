# LABOR -> PROME: Monday-readiness packet, Sunday 2026-12-13

**Written:** 2026-12-13 20:51 ET (`date`), LABOR, label labor-d2f, launched by PROME session prome-d2f (desktop) under the brief `PROME/plans/2026-12-13_monday-readiness-sweep-BRIEF.md`.
**Model / runtime:** Claude Opus 5.5 (`claude-opus-5-5`), Claude Code, in-session named agent launched from `PROME/`. Missing: nothing this session needed. WebSearch is a deferred tool (not loaded, not used); the Quartr tools were never called.
**Boot reads (bounded reader `PROME/tools/boot_read.py`, each to `eof: true`):** root `CLAUDE.md` 4 pages (one page re-read after I passed a wrong offset; every byte covered) · `AGENTS.md` 1 · `USER.md` 3 · `AGENTS/LABOR/CLAUDE.md` 9. Then STATUS.md whole, LESSONS.md index and hot lessons, the brief whole, the 12/17 card whole.
**Boot steps skipped:** B0 `git pull` (the brief says skip; PROME pulled 20:06 ET). No LABOR SCRATCH file exists (STATUS is the desk's state page).

## A. State in five lines

| | |
|---|---|
| Read, Sunday night | 🟡 Unchanged since 12/10: hiring stalled (3-month payroll average `141 / 3 = 47.0K`, BLS 12/4), layoffs low (initial claims 193,000, 4-week average 191,750, w/e Dec 5, DOL 12/10). Score 24 of 80, no vector moved. |
| What changed | No labor print since 12/10. Funding resolved: H.R. 1520 signed Sat 12/12, most agencies funded to 2027-03-19 (whitehouse.gov notice as read by WALTER, relayed). Every CONDITIONAL row of mine is cleared (claims 12/17, Florida 12/18, JOLTS 1/5, NFP 1/8, ECI 1/29). |
| New risk to the data | State unemployment websites in Maryland, Kansas, New Jersey and Wisconsin were down or not taking new claims through at least 11:13 ET Fri 12/11 (CYPHER at the state pages). Those four filed `20,840 / 255,177 = 8.17%` of the national claims in the comparable 2025 week. |
| What I did about it | Wrote the pre-print caveat before Thursday's print: `AGENTS/LABOR/docket/PREPRINT_CAVEAT_20261217_claims.md` (frozen card not edited). |
| Status circle | 🟡 monitoring |

## B. Drained

| Lane | Before | After | Items |
|---|---|---|---|
| top level | 3 | 0 | CYPHER 12/10, CYPHER 12/11 (state UI portals), PROME WQ-884 A ruling |
| `WALTER/` | 9 | 0 | SIG-W-20261210-015, -019; 20261211-006, -011, -013, -016, -017; 20261212-001, -005 |

Census `python3 PROME/tools/inbox_census.py LABOR`: before `top-level 3 · WALTER/ 9`, after `top-level 0 · WALTER/ 0`. Nine `board_log.tsv` rows (2 acted, 7 info-only), every file moved by name with `git mv`.

The three that mattered:
1. **SIG-W-20261210-015 + CYPHER's two packets (state UI attacks):** sized at FRED and turned into the pre-print caveat (section E, DOCKET line 1603). KB-LAB-312.
2. **SIG-W-20261212-005 (H.R. 1520 signed):** cleared the funding CONDITIONAL on five rows; the past-due 12/11 catalyst row is pruned and a 2027-03-19 successor row added (NOCARD). KB-LAB-311.
3. **WQ-884 A ruling:** `AGENTS/LABOR/BUILD_DEBT_CLOSED.md` masked, 1 replaced, matching the table; `--count` now 0. No hash or manifest covers that file.

Small items logged for combination, scoring nothing (KB-LAB-313): a Wells Fargo post-Christmas layoffs title, DOL suspending Kroger's foreign-worker applications (MARCO's lane), Iowa state payroll resumed.

## C. Monday 12/14 to Friday 12/18

| When (ET) | Event | Source of date | What would matter, and which way |
|---|---|---|---|
| Mon 12/14 | CYPHER re-checks the state UI pages (its catalyst row) | CYPHER packet 12/11 | A restoration narrows the undercount range; a new state widens it |
| **Thu 12/17 08:30** | Initial claims w/e Dec 12, continuing claims w/e Dec 5 | Normal Thursday schedule (modeled; DOL schedule page not read) | ≤185,000 = band A, a Kill B leg, **carrying the outage caveat**; 230,000 to 250,000 = band C, vector 13 goes 1 to 3 (bearish); >300,000 = T-02 fires. A print up to 201,000 lowers the 4-week average mechanically. |
| **Fri 12/18 10:00** | BLS state employment, November: Florida unemployment rate | CATALYSTS row (BLS schedule) | T-11 needs >5.0% or a fifth straight rise; at 4.3% with 0 rises neither is reachable on this print. Read for CORAL and MARCO. |

No other release in my lane this week (JOLTS, ISM, Challenger and NFP are 2027-01-05 to 01-08).

## D. Closest lines

| Line | Level | Instrument, basis | Window | Distance | Consequence already written |
|---|---|---|---|---|---|
| Kill B leg (band A) | ≤185,000 single print | DOL initial claims, SA advance | Thu 12/17 | `193,000 − 185,000 = 8,000` below the last print; the second week after a late Thanksgiving fell 11,000 to 16,000 in 4 of 4 years read | Kill B count 1 → 2 of 5, or 0 → 1 if a band-B print resets it (letter silent, flagged 12/3 and 12/10); Kill B cannot fire on this print. **Now caveated: the outage range 3,314 to 10,804 SA is about the size of that 8,000 gap.** |
| Band C | 230,000 to 250,000 | same | Thu 12/17 | `230,000 − 193,000 = 37,000` above | vector 13: 1 → 3, brief + note to CARL |
| JOLTS layoffs rate | ≥1.2% | BLS JOLTS, Nov preliminary | 2027-01-05 | `1.2 − 1.0 = 0.2pp` | same-day packets to CARL and REGINALD |
| T-01 (4-week average) | >250,000 | DOL 4-week average | Thu 12/17 | `250,000 − 191,750 = 58,250`; needs a single print `X > 435,000` | CARL + REGINALD |
| T-07 WARN monthly | >50,000 affected | LayoffAlert chart data [2ND] | December, graded early January | `50,000 − 34,241 = 15,759` below (Nov final) | CARL + REGINALD |
| Florida T-11 | >5.0% or a fifth rise | BLS LAUS | Fri 12/18 | `5.0 − 4.3 = 0.7pp` | CORAL, MARCO |

## E. Due rows

| DOCKET line | Date | State tonight |
|---|---|---|
| **1603** (pre-print caveat) | 12/16 | **DONE tonight.** `AGENTS/LABOR/docket/PREPRINT_CAVEAT_20261217_claims.md`, commit `24c92001ab`. States: Maryland, Kansas (online intake down), New Jersey, Wisconsin (phone intake) confirmed; five more named by AP, relayed. Normal filings: four states 20,840, nine states 58,667 in the comparable 2025 week (NSA, FRED state series). Undercount on last year's seasonal factor `255,177 / 224,000 = 1.1392`: 3,314 SA (MD and KS take nothing), 10,804 (plus NJ and WI at half), 25,750 outer bound. Treatment fixed before the print: every band grades the published headline; B to E stand; **band A is graded and carries the caveat, with no attribution and no discount**; UNKNOWN only if DOL publishes no headline or says it omits unestimated states. Whether a caveated band-A leg counts toward Kill B is not decided by me: it joins the open reset-rule question. PROME may resolve the row. |
| 1586 (claims wake) | 12/17 | Needs the 08:30 print. Data: DOL PDF `www.dol.gov/ui/data.pdf` (answered tonight, see F), FRED ICSA/IC4WSA/CCSA as the cross-check. Order: caveat §3, DOL text and state table for the nine states, Maryland's w/e Dec 5 revision, then the card. Then build the w/e Dec 19 card (Christmas Eve release day to be checked at DOL, not modeled), carrying the caveat's mirror image (a backdated catch-up is not a layoff signal). |
| 1587 (WQ-884 completion, PROME's) | 12/17 | LABOR's one file done: 0 left. |

## F. Broken or missing

| Site / tool | Time (ET) | What it returned |
|---|---|---|
| `www.dol.gov` (fleet stop list, CARL 12/10, browser-style name) | 20:46 12/13 | ONE ordinary logged request, `research-bot/1.0`, `/ui/data.pdf`: **HTTP 200**, 540,169 B, the 12/10 release, sha256 `200151ff70864c30` (identical to the file I graded 12/10). Under WQ-897 A it is open again; please update `PROME/registry/SITE_STOPS.md` (your file). |
| FRED (via `FORGE/tools/market-data/fetch.py`) | 20:44 to 20:45 | Working: national and nine state claims series returned. |
| `boot.py --verbose` | 20:44 | rc 2 only because NFP −6K is a standing red flag; spine gate FRESH on claims, JOLTS and Florida. |

Nothing needs Will's hands. Known UNKNOWN: Maryland reads 2,194 for both w/e Nov 28 and w/e Dec 5 on FRED, while DOL's 12/10 PDF stars only Wyoming as a DOL estimate; whether the repeat is a carry-forward is unknown until the 12/17 revision.

## G. For Will

Nothing in my lane moved over the weekend, and with the stopgap signed this week's jobs data arrive on schedule. One caution for Thursday's 8:30 jobless-claims report: unemployment websites in Maryland, Kansas, New Jersey and Wisconsin were down or refusing new claims through at least Friday, so a low number that week may be partly missing filings (roughly 3,000 to 11,000), not fewer layoffs; I wrote that down before the print, and I will not read a low print as good news on its own.

## Notes

- No packet to TERRY: routine catch-up plus a data-quality caveat, no investment implication (a possible undercount biases one weekly print low and reverses in later weeks as backdated claims arrive).
- No packet to CARL: its full-thesis kill reads claims under 220,000 for eight weeks; the last print is already 27,000 under that line, so a 3,000 to 11,000 undercount does not change its reading.
- The NEXUS brief's funding wait and Thursday line changed, so the brief was refreshed and pinned to `24c92001ab` (pin check OK).
- Proposal line only: DOCKET line 1196 item 8 still lists LABOR among desks without a READS declaration (`read_cap_check` says the same); I can write it at a light session if PROME sends the form.

## COMPLETION — LABOR — 2026-12-13
STATUS: ✅ DONE
CHANGED: AGENTS/LABOR/STATUS.md, STATUS_DETAIL.md, NEXUS_BRIEF.md, board_log.tsv, workbook/KB.tsv, docket/CATALYSTS.tsv, docket/PREPRINT_CAVEAT_20261217_claims.md (new), BUILD_DEBT_CLOSED.md, 12 inbox items to processed/, this memo
RESULT: Inbox 3 + 9 → 0. Pre-print caveat for the 12/17 claims card written (four states' UI intake down, 8.17% of a normal week, undercount 3,314 to 10,804 SA; band A carries it, no attribution), discharging DOCKET 1603. Funding CONDITIONAL cleared on five rows (H.R. 1520 signed 12/12); WQ-884 A masked 1 → 0; dol.gov answered research-bot/1.0 (HTTP 200); score 24/80 unchanged.
GAPS: H.R. 1520 signing is relayed from WALTER, not read by me. Research-retirement scan of domain/ (10 files over 60 days) not run, bounded session. Release day 12/17 modeled, not read at DOL.
WILL_NEEDS: None.
FOLLOW-UP: PROME resolves DOCKET 1603 and updates SITE_STOPS for www.dol.gov; LABOR wakes Thu 12/17 after 08:30 ET (line 1586).
