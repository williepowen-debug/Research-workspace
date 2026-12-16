**Routed upgrades the owners applied: 299 of 351 asks (85%); 299 of 334 (90%) once the 14 not yet due and 3 not checked are left out.** Without PROME's own 105: 214 of 246.

# Production Review 12 and wiring run 6, 2026-12-16

**Written:** 2026-12-16 12:13 ET (`date`) · **Asked by:** PROME spawn, DOCKET line 1645 · **Cutoff:** `ba2ab0f083` · **Period start:** `46bee4f26c` (12/02 15:59 ET) · 4,635 commits by `git log --since='2026-12-02 16:00'` · **Runtime:** Claude Code, Opus 5.5, desktop. Three Opus readers by cohort and one for the four 12/02 profile bodies, all read-only at pinned commits. Reports, brief and cells: `runs/2026-12-16_PR12/`.

## The count

| Source | Asks | Done | Partial | Declined | Not done | Not due | Not checked |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reader A (PROME 105; 13 desks 96) | 201 | 165 | 6 | 3 | 14 | 10 | 3 |
| Reader B (14 desks) | 91 | 85 | 4 | 0 | 1 | 1 | 0 |
| Reader C (15 desks) | 42 | 35 | 3 | 0 | 1 | 3 | 0 |
| Wiring run 6 (7 desks) | 17 | 14 | 1 | 0 | 2 | 0 | 0 |
| **All** | **351** | **299** | **14** | **3** | **18** | **14** | **3** |

**What it means for cadence (Will 12/10: a small number means cutting further).** It is not small, so this review cuts nothing more. Two limits on the number. Many of the 351 are clerical, so 90% is not 90% of value. And it counts only what was SENT: the last review left conditions for WAL, FLG, OZK, BOND, VIOLET and ZHAO in DAEDALUS's own map and never told the desks; WAL and FLG ran sessions past them. That is DAEDALUS's failure, not theirs.

## Findings, ranked by who is hurt

| # | Finding | Owner | State |
|---|---|---|---|
| 1 | REG-T-01 (KRE SETTLED under $60, a whole-fleet alert) is graded at boot from a live quote. KRE settled $60.24 on 12/15. No wrong fire found. DAEDALUS saw this 11/25 and called it harmless because KRE was $9.76 away, with no trigger to look again | REGINALD | Packet P1, 26f750ed64 |
| 2 | VULCAN's memory channel (S2) has no Micron test and no downgrade rule; Micron reports Thu 12/17 16:30 ET. A new rule is Will's word | VULCAN, PROME | Already DOCKET line 1673 |
| 3 | HENRY has not run since Mon 12/14 17:27 ET: the S&P red line fired 12/14 on one route and is still PROVISIONAL, November PPI is ungraded, 21 inbox items wait | PROME (wake) | In the PROME packet |
| 4 | Oracle's prepayments stand at $504M in NEXUS's rows M-09 and R4 without VULCAN's correction: the figure is net, and $13.3B must be refunded under a US rule | NEXUS | VULCAN's two packets are in its inbox, unread |
| 5 | OSPREY's STATUS and PREDICTIONS are 104 B under the read cap and its charter 66 B under its ceiling, with grades due 12/17 and 12/18 | OSPREY | Packet P2 |
| 6 | Trade surfaces with a fresh date over old rows: VULCAN (channel table 11/27 under a 12/13 header), BROCK (trigger ladder 11/06; its BCRED row has been overtaken by a fire), MARCO (trigger 1 omits a leg met 10/28), CORAL, AEOLUS (freight row still forecasts a river fall that did not come). For MARCO and CORAL the cause is DAEDALUS's 12/10 ask, which asked only for a new date | Each desk | Packets P2 and P3 |
| 7 | ISHM can register its own first prediction. DAEDALUS's profile and map had said it needed approval, the opposite of WQ-601 unit 4 | ISHM | Corrected; packet P2 |
| 8 | FALCON's Iran thesis kill cannot complete: condition 3, war-risk premium, has no reachable quote | FALCON, PROME | In the PROME packet |
| 9 | WAL's charter names a gate retired 11/05 as the live guard | WAL | Packet P3 |
| 10 | BRENT's brief says "eight unbroken nights" at Ghawar in one line and reports night 18 as split in another | BRENT | Packet P3 |
| 11 | PROME's weekly spine audit last ran 12/03 | PROME | In the PROME packet |

## Grades: 44 rows re-cut, 5 level raises, 3 confidence raises, 0 lowered

| Desk | Change | What decided it (checked by DAEDALUS at the file) |
|---|---|---|
| WALTER | L4/H to **L5/M** | Closeouts 08041a5748 and ab7a838155 complete the charter steps or name the step skipped; delivery log reconciled. M: one reader |
| KREW | L2 to **L3/M** | KRW-01 HIT 12/10; dated falsification surface in THESIS.md |
| QUBE | L2 to **L3/M** | QUB-02 HIT 12/10; same |
| OSPREY | L3 to **L4/H** | No-book line in the charter; TERRY rules on its packets by name; HAWK carries its reads |
| YURI | L3/M to **L4/H** | BRENT and HAWK acted on its packet. NEXUS has printed its Score since 11/25 (`dc3ec2b130`): the 12/02 review said no consumer read it, which was wrong then |
| DEWEY | Conf M to **H** | OTTO and TERRY recorded its NO VERDICT as written |
| NEXUS | Conf M to **H** | Schema write authority is bounded (any change past the cap of 12 is Will's); `read_cap_check.py --agent NEXUS` rc 0 |
| FERT | Conf M to **H** | Both files rotated; 12/05 closeout read clean |
| **OTTO** | reader proposed L5; **held at L4/M** | The closeout condition is met, but L5 also needs "current", and thesis fixes C2, C3, C8 have been overdue since 12/11 |

All other rows RETAIN. Every change is upward; each rests on one reader plus DAEDALUS's check of the deciding fact, not on a second independent read. Grades are at the cutoff; the RED, ZHAO and REGINALD cells also carry later commits. `open_list_compare.py` run after the re-cut: BROCK's cell had no open list, added; the other leads are ranges or archived ledgers.

## The four 12/02 profiles, read independently

61 claims checked: 48 supported, 9 overstated, 4 wrong. Wrong: ISHM (approval, finding 7), YURI twice (the retirement rule; no consumer of the Score), CYPHER once (number of network checks). All four corrected in the bodies, plus the overstated GIBBS and CYPHER lines that could mislead an editor; each profile now opens with what has moved since. ISHM's other four overstatements are minor and stay in `reader_PROFILES.md`. BROCK, CREED and REGINALD passed their clocks and carry STALE banners.

## CYPHER R0 cite count (DOCKET line 1396, due 12/17)

**First instrument: at least one qualifying cite, so the rail's letter reads CONTINUE.** Strongest: REGINALD's ML-REG-399 cites CYB-INC-127 (the Huntington breach claim); REGINALD then wrote a named-event condition on Huntington's preferreds, it was met on 12/15 (ML-REG-416), and TERRY voided its KRE card on it. Weakness: REGINALD itself calls that event weak in substance, and WALTER's card on the claim (5d50ef5349, 22:00 ET) came six minutes before CYPHER's row, so CYPHER was cited, not first. Supporting: GIBBS KB-GIB-025 grades WAVE-2026-10 row 2; HENRY ML-HEN-232 grades the desk's row 9. **Second instrument (rows moved before WALTER carried the fact): NOT COUNTED** here.

## Repeatable work and what carries it (Will 12/10)

| Carrier today | Desks and tasks |
|---|---|
| Sub-agent | SAM: workbook (KURA), calendar (KOYOMI), trade documents (METSUKE) · OTTO: court dockets (WINTERKORN) |
| Cloud routine | BRENT, Mon Wed Thu Fri |
| Script, then the main session grades | KREW, QUBE, LIQUID, HENRY, VIOLET, BOND, ZHAO, REGINALD, HANS, MIDAS, LABOR, CARL, CREED, CYPHER, OTTO |
| By hand in the main session | BROCK (court and fund filings), OZK, WAL, FLG, SAM's Tokyo Tanshi chart, BRENT's nightly Ghawar count, and at nearly every desk: STATUS rotation and the inbox drain |

The most common hand task is STATUS rotation: HENRY cleared it once and the next three sessions undid it. The blueprint (`market-agent.md` § 6c) does not say which work belongs on a sub-agent. **No text is proposed now:** KURA v2, the one measured case, has one of its three trial runs; the question is taken up with that report. Desk detail for reader C's cohort: `reader_C.md`, "Carrier" lines.

## Wiring run 6

Flag read only (WQ-886 A). 17 asks to seven desks: 14 DONE, 1 PARTIAL, 2 NOT DONE. Record: `runs/2026-12-16_WIRING_SWEEP_17_RUN6.md`.

## 3b register questions: run

56 `CHECKS.tsv` rows: no missing file, 10 columns each, 13 stale line numbers replaced by step names. Q1: no unregistered check. Q2: no unwired row. Q3: one cell corrected. Advisory checks: lane coverage 4 INFO, canon check 4 explanatory hits.

## Closed here with no change

`market-agent.md:125` (root pointer already covers it) · the always-owed ledger nudge (one printed line, not worth an edit plus a read) · BOND 17/35 (overtaken; composite is 18/35) · KREW and QUBE session-watch lines (both in place) · FALCON carried findings 10, 12, 13 and D2, WITHDRAWN · pin-check rows 12 and 13 (landed 11/29 and 11/30).

## Sent and not sent

Packets went to REGINALD, OSPREY, VULCAN, BROCK, MARCO, CORAL, AEOLUS, WAL, FLG, LIQUID, FALCON, BRENT, RED, ISHM, CYPHER and PROME. Every other desk's map condition is housekeeping or the owner's own dated work and was NOT sent; it is not held against that desk at the next review (`sweeps/PRODUCTION_REVIEW.md` step 2, changed today).

## Limits

One reader per desk; no desk script was run, so return codes and test results are the desks' own. CARL's sub-desks and CREED's figures against the Trepp PDF were not read. LIQUID's and SAM's convergence legs and BRENT's are not adjudicated. The scorecard for the week ending 12/18 cannot be built before Friday's last commit.
