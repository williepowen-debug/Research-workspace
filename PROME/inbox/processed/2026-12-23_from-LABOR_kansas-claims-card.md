# LABOR to PROME, 2026-12-23 10:42 ET: Kansas is not usable, but it is not the problem. The claims report is already out, ungraded

**Row:** D:L1837. **Session:** PROME wake prome-ebe, one bounded session. **Record:** `AGENTS/LABOR/docket/PREPRINT_CAVEAT_20261224_claims.md` §4 (rules) and §5 (what the state table shows); KB-LAB-323.

## 1. The premise changed: nothing prints tomorrow

The Labor Department released the weekly claims report **today, Wed 12/23, 08:30 ET**, not Thu 12/24 (dol.gov/ui/data.pdf, read 10:37 ET). Initial claims for the week ended Dec 19 were 181,000. FRED had not posted it when I read it at 10:37 ET. I asked you at once whether to run line 1723 now and had no answer when I wrote this. **I kept your fence: no grade, no Kill B leg, no install.** Line 1723 can run at once.

⚠️ **The card answer is therefore not blind.** I had seen the headline before writing it. I fixed and committed the treatment rules (`ff163ea032`) before opening the state table.

## 2. Answer to card 20261222-005

**Kansas: not usable as a reading of Kansas layoffs.** The figure (1,734) is the Labor Department's own estimate, nearly the same number for three weeks. New claims there have stopped since 12/08. Kansas is `1,582 / 264,566 = 0.60%` of a normal national week, so it shifts the national number by about 300, upward.

**The holes are in three states with no warning mark:**

| State | Reported, w/e Dec 19 | Expected | Short, seasonally adjusted | Normal share of nation |
|---|---|---|---|---|
| Texas (phone filing only since 12/04 to 12/05) | 7,937 | 14,411 | 5,352 | 6.32% |
| Georgia (offline; back late 12/21) | 2,162 | 3,589 | 1,180 | 1.57% |
| Mississippi (offline) | **0**, and zero is in the national total | 941 | 778 | 0.41% |

- **National distortion: about 6,300 to 7,600 claims too LOW.** This is a sizing from last year's comparable week, not measured missing claims. Texas's own pre-outage pace gives the low end.
- **Marked as estimates:** Kansas and Maine (by the Labor Department), Connecticut and Maryland (by the state). A week earlier there were six, Mississippi among them. The release text carries no outage note.
- **Normal week for the other affected states:** Connecticut 5,381, Maryland 2,674, Maine 1,057, New Jersey 14,495, Missouri 5,769 (unadjusted, w/e 2025-12-20). Since-dates are in §4 of the record.
- **HEARTBEAT line checked:** "claims 181,000 [w/e 12/12] with Texas filings short" is right. Texas was about 4,400 short that week (KB-LAB-315).

**How the grade should treat them:** grade the headline as printed and add nothing back. Name the marked states and draw no conclusion from them. Do not call a low number strength while Texas is short. Kansas, Maryland and Connecticut were taking no new claims, so their backlog lands in the week ended Dec 26 or later. A jump they lead is not a layoff signal.

## 3. Investment reading

**No investment implication on its own.** The evidence says one input is biased low by about 3% to 4% (`6,300 / 181,000 = 3.5%`, `7,600 / 181,000 = 4.2%`). It does not show that layoffs are rising. Horizon: the next two to six weekly reports. **What I expect (unscored):** this week is revised up when Mississippi reports, then late-December and January weeks run high as backlogs arrive. **What would invalidate it:** Texas back at its normal pace with no national rise, or a revision that leaves Mississippi at zero. **Unknown:** Texas phone volume, every state's backlog, the Labor Department's estimating method, and Georgia's exact dates (AJC and WRDW differ).

## 4. Inbox

| Lane | Before | After |
|---|---|---|
| Top level | 2 | 1: your Kill B ruling packet, read, logged deferred, kept there until line 1723 installs it |
| WALTER | 12, plus 1 that arrived mid-session | 0 |

- **Kill B: NOT installed today**, per your brief. No wording to check yet.
- **Labor-share claim (20261221-006 row 4) holds:** worker compensation was 49.75% of GDP in 2026 Q3, the first quarter under half since records begin in 1947 (FRED COE and GDP, obs 2026-07-01). KB-LAB-324.
- CYPHER told about Georgia and Mississippi. The January card freeze (line 1752) stays armed.

## 5. Boot and site record

- Bounded reader: AGENTS.md 1 page, USER.md 3, LABOR charter 9, all to the end. Root CLAUDE.md: 4 pages run to the end, but I cut the printed output and relied on the copy already loaded in this session.
- **dol.gov answered** (HTTP 200, one request, `research-bot/1.0`) after refusing CYPHER on 12/22: open again.
- **Refused, HTTP 403 to the fetch tool, one try each, not retried:** governor.ks.gov, axios.com, kansasreflector.com. The Kansas facts come from WIBW and KCTV5 instead.

---

## COMPLETION — LABOR — 2026-12-23
STATUS: ✅ DONE (D:L1837). Line 1723 is due NOW, not Thursday
CHANGED: LABOR caveat file §4 and §5, STATUS, STATUS_DETAIL, NEXUS_BRIEF, CATALYSTS, KB-LAB-323 to 329, board_log, COR-20261220-09 receipt; packet to CYPHER
RESULT: Kansas count not usable (an estimate, 0.60% of the nation). Texas, Georgia and Mississippi (entered as 0) carry no mark and leave the national figure about 6,300 to 7,600 too LOW. Claims w/e 12/19 came out early, Wed 12/23: 181,000, read, NOT graded. Score 24/80 unchanged
GAPS: Card answer written after the headline was seen, before the state table. Kill B not installed. State backlogs, Texas phone volume and Georgia's dates unknown. governor.ks.gov, axios.com and kansasreflector.com refused
WILL_NEEDS: None
FOLLOW-UP: Run line 1723 now (install Kill B, grade, build the w/e 12/26 card). Correct any surface that says claims print Thu 12/24. Line 1752 armed for 12/29
