# HEARTBEAT fifty-sixth re-base: plan and record

**Written:** 2026-12-26 10:20 ET (`date`) by the PROME staff writer hb56-writer (session prome-8f7, context 8f71c8b1, laptop). **Brief:** `PROME/plans/2026-12-26_heartbeat-56th-WRITER_BRIEF.md`. **State:** IMPLEMENTED as a candidate and checked by the writer's own scripts. NOT installed, NOT independently read.

**Files:** `PROME/plans/2026-12-26_heartbeat-56th-rebase-CANDIDATE.md` (full replacement text of `HEARTBEAT.md`) · `PROME/plans/2026-12-26_heartbeat-56th-KOS22-DEMOTED.md` (cold §KOS.22 and §KOS.22-H) · this record. Nothing else in the repository was written. No web request, no message to a desk, no git write.

**Why a base and not an eighth amendment:** the live page is over its rotation line, and its Kill-on-sight paragraph has not been edited since amendment 2 (DOCKET line 1760). Every channel paragraph is rewritten to its present state; what no longer changes the regime read is out and listed below.

**To install (PROME):** copy the live page to `PROME/archive/HEARTBEAT_PREREBASE_SNAPSHOT_2026-12-26.md` (the base line cites it; it does not exist yet), append the DEMOTED file to `PROME/HEARTBEAT_COLD.md` (the page cites §KOS.22 and §KOS.22-H), replace `HEARTBEAT.md`. The Book line carries a day count ("24d since receipt") and is right only if installed on 12/26: rerun `--book-line` if later.

## Invariants (eleven)

| # | Invariant | How met |
|---|---|---|
| 1 | Every level dated with its basis | `[date]` plus a basis word or the owner |
| 2 | FRED, vendor and DTCC not mixed; vendor futures are not settlements; intraday is not a close | The base line states the three kinds. BRENT's 90.6488 is marked not a settlement; the vendor $90.80 is marked vendor last, roll suspected; 12/24 is labelled a half day |
| 3 | No regrade; synthesis only under Central judgment; odds labelled | Grades name the desk; HENRY's missing 12/24 grade is said three times; odds are marked registered or unscored |
| 4 | A channel not refreshed says so with its date | LIQUID, SAM, CYPHER, GIBBS (12/22), MARCO, BROCK's gauge (12/21), ORACLE (12/19) in their channels and in Skip |
| 5 | Sourcing weakness survives | "one vendor", PROVISIONAL, "relayed", "one Reuters report", "secondary source", "a model"; listed in Skip |
| 6 | No kill line dropped silently | Script audit below, to the clause |
| 7 | Card states from owner records; no expiry or sell-or-roll text | TERRY's 12/25 memos and STATUS. Will's held positions appear nowhere but the Book line |
| 8 | Book line pasted whole by the assembler | The script runs the tool from the repo root, asserts one line, inserts it |
| 9 | Kernel, Pointers, Cadence byte for byte except the §KOS number; headings unchanged | Sliced and compared by script: headings and the eight channel labels equal the live page; Kernel and Cadence equal; Pointers equal after the one number change |
| 10 | Corrections named where they sit | Channel 7 (Arena Cove; AEOLUS's call), channel 5 (QUB-06); the rest in the next section |
| 11 | No self-size figure, no self-stamp | None; the base line gives a date only |

## Sources and read depth

| Source | Depth |
|---|---|
| The brief; live `HEARTBEAT.md`; the 55th plan; the 55th DEMOTED file; amendment 7's record; the dashboard pull; DOCKET line 1760 | Whole |
| Desk memos of 12/24 to 12/26 in `PROME/inbox/processed/` | Whole; the DAEDALUS and WALTER system memos, opening lines |
| `memory/2026-12-24.md`, `memory/2026-12-25.md`; `PROME/state/CALENDAR.md` | Whole (12/25 apart from a small overlap) |
| `PROME/WILL_QUEUE.md` | § OPEN; the opening of the recent § RECENTLY DONE rows |
| GATES | State cells of the named rows |
| Desk STATUS files (about 25) | The top and the lines cited; not whole |
| Cold §KOS.21-A2; amendment 7's read ledger | Whole |
| WALTER cards SIG-W-20261226-001 and -004 (body); FALCON's 12/26 memo | Whole |
| `PROME/registry/SITE_STOPS.md` | Rows naming 12/23 to 12/26, opening text |
| Theme folders | NOT opened: no channel needed a date from them |

**The four KRE odds, read at the desks' files 12/26:**

| Desk | Figure | Event | Last marked | File and line |
|---|---|---|---|---|
| REGINALD | about 22% (was 40%), unscored; same bars give 19% to 27% | a close under $60 | 12/24 after the close | `AGENTS/REGINALD/STATUS.md:23` |
| KREW | 25% (was 40%), the scoring mark of KRW-02 | a close at or under $60.00 | 12/24 after the close | `AGENTS/KREW/STATUS.md:3`, also `:90` |
| HENRY | about 40% (was 54%), unscored, from $61.01 | a close under $60 | 12/23 evening | `AGENTS/HENRY/STATUS.md:37` |
| NEXUS | "about 55% each [12/21, 12/22]" for the other three; no odds of its own in the row | mixed, says so | 12/22 | `AGENTS/NEXUS/STATUS.md:69` (T-37) |

**Candidate causes of the December bank-share fall. None is established:**

| Candidate | Desk | Tested? |
|---|---|---|
| Higher-for-longer rates cutting lenders' 2027 earnings, about 40% | REGINALD (`STATUS.md:15`) | Partly: day-sorting only, timing coincides, mechanism not shown; five later sessions did not separate it from the next row |
| A cyber or encryption scare, about 30% | REGINALD, same row | As above; statements by others are not evidence (REGINALD 12/21) |
| Something else, about 30% | REGINALD, same row | Not applicable |
| Bank traits (scores, curve, uninsured deposits, property loans, deposit mix, securities, consumer, Southeast) | REGINALD (`ROADMAP.md:31`) | Tested: nothing sorts after KRE beta |
| A lead at Cullen/Frost's index change; one at SouthState | REGINALD | Tested: did not hold |
| Loans to non-bank lenders | GIBBS (`STATUS.md:15`, `:71`) | Tested: rho +0.19, p 0.34, n 26; no filing names a loss |
| A name-specific cause at M&T, Regions, Valley or Truist | GIBBS | Looked for, none found |
| Brightspeed's bankruptcy (for the 12/15 fall in managers and lending funds, not banks as such) | LIQUID 12/15 | Compared, not tested; about 10% |
| Short sellers | REGINALD, KREW 12/24 | Not a cause claim: short interest rose at 13 of 14 banks to 12/15; positioning, KREW weight 0 |
| Weak credit (Baa spreads) as a warning that banks fall further | KREW (`STATUS.md:32`) | Tested: NO EDGE; it is about what follows a fall, not its cause |
| Oil through yields | NEXUS (`STATUS.md:98`) | Tested on yields, not on banks: visible, not proven; NEXUS row T-40 says cause UNKNOWN |

## Corrections to the fifty-fifth base and its amendments

| # | Where | The page said | Now | Source |
|---|---|---|---|---|
| 1 | Channel 7 | (not on the page; DOCKET row 1788 carries it) Arena Cove's standing high 9.216 ft | 9.029 ft, verified by NOAA | `2026-12-26_from-AEOLUS_due-row-12-26.md` § 2 |
| 2 | Channel 2, kill list | January hike: Kalshi 79, Polymarket 77.5 [12/16] | Polymarket 82.5, Kalshi 82 [12/19 15:19Z]; stale on the page for a week | `AGENTS/ORACLE/STATUS.md:37-38`; `AGENTS/HENRY/STATUS.md:7` |
| 3 | Channel 4 | USD/JPY 161.496 [12/17], the thirteenth close above 160 | 161.693 [12/21], the fifteenth | `AGENTS/SAM/STATUS.md` header, 12/22 |
| 4 | Channel 6 | RED: last read 12/21 | 12/25 | `2026-12-25_from-RED_S87-checkpoint-vx017-instrument-named.md` |
| 5 | Thresholds (Cards) | FXI put, newly listed idea, WAIT | PASS since 12/24 | TERRY's memos of 12/24 and 12/25 |
| 6 | Channel 5 | QUB-06 at 45%, stale and left | 5% | `2026-12-24_from-QUBE_after-close.md` § 2 |
| 7 | Channel 7 | Yahoo dropped its 12/22 bars; REG-39's 12/28 window may be uncountable | Bars restored; countable | `AGENTS/REGINALD/STATUS.md:11` |
| 8 | Thresholds | Gold's next test reads 12/24 | Read, NOT MET; next uses 12/31 closes, read 1/04 | `2026-12-24_from-MIDAS_due-row-12-24.md` |
| 9 | Channel 1 | No authority names an attacker | Qatar and the UAE name Iran for the Al Shamal hit; ship confirmed as UKMTO 265 | `2026-12-24_from-FALCON_sohar-card-12-24.md` |
| 10 | Channel 8 | Copper red, score 3; metals 13/20 | Score 2; 12/20 | MIDAS 12/24 § 3 |
| 11 | Central | "the fall is distance and time" (could be read as KRE's fall) | "it is the ODDS that fell" | amendment 7, C4 |

**Owners' corrections to their own figures, not on the page as such:** VULCAN: the bill's ten days end 1/01, not 1/02 (the page already had 1/01). BRENT: dropped its "no reduction" assumption for Iraq (page: UNKNOWN). FALCON: "only a force majeure can still break FAL-08" and "trackers conflict on Saudi Arabia" superseded by its own addendum (the page uses the addendum). CORAL: homes at Bruce flood from 16 to 17 ft, not 20; "statewide" withdrawn (left out). FALCON: its 12/25 Basra figures (20%, 6%) missed a report already public, replaced 12/26 (channel 1). BROCK: its note that BRK-04 had its own measure was wrong (left out). HAWK: its "no measured loss" wording (left out). OSPREY: OSP-14 70% to 15%, it had mixed compilers (left out). MARCO: domestic migration +63,565 (left out).

### Amendment 7's fourteen weak findings

| Id | Disposition |
|---|---|
| C4 | FIXED: central says the odds fell |
| B4 | FIXED: "not Florida firming, not an all-clear" |
| K2 | FIXED: UNINFORMATIVE once any one bank is guarded against |
| R1 | FIXED: BEA's own rounding "was not read" |
| R5 | FIXED: "first print that does not show who saved". The ISHM half is off the page |
| J1 | FIXED: "Vector 4" named |
| V1 | FIXED: the dangling "also" is gone |
| V2b | FIXED: "a judgment rule, not calibrated" |
| M2 | FIXED: no input cited; per tonne; secondary; offers and not awards |
| T4 | FIXED: G5 dated to its last read, 12/16, and FIRED 11/25 |
| T7 | FIXED: REGINALD's inference, unconfirmed, at both places the date appears |
| E5 | GONE: the "Energy line below" pointer is off the page |
| X7 | FIXED: "not late in law until", in channel 3 and the kill list |
| Rotated items with no pointer | The Basra ship-to-ship transfers are back in channel 1. Row 957 A, VULCAN-195, Governor Cook and NEXUS's oil check stay in cold §55.A7: none changes the regime read |

## Items replaced without a correction label (overtaken, or superseded by the owner)

- HY 358 [12/22]: 355 [12/23]. S&P 7,378.44 [12/23]: joined by 7,430.93 [12/24]. VIX 15.68: 12/23 is now on FRED; 14.82 [12/24, vendor].
- 10-year 5.03 [12/23]: 5.04 [12/24]. SOFR99−IORB +9 [12/18]: +12 [12/23]. MOVE 86.89: 82.73.
- KRE $61.01: $61.54. KRE odds: table above. Share count 65.45M: 60.20M. REG-39 window 8: window 9.
- QUBE 19% and 80%: 16% and 85%. CREED [12/21]: [12/23].
- Vanke's vote result, the 12/23 cells and the ceasefire window, pending on the live page: all in.
- Calendar items of 12/24 and 12/25: spent.

## Residue carried from the fifty-fifth plan

| Item | State now |
|---|---|
| Channel paragraphs over the ≤600 B target | STILL OPEN: 1 Energy 1504 B · 2 Rates / funding / labor 898 B · 3 Credit 846 B · 4 Japan / China / carry 799 B · 5 Equity-vol 817 B · 6 AI capex 801 B · 7 Banks / Florida / war / cyber 1047 B · 8 Metals / housing / food 679 B. Over about 900 B: **1 Energy** (four separate live matters: Saudi loadings, the possible Basra stall, FALCON's lines, Baghdad; each carries a caveat that could change a decision) and **7 Banks / Florida / war / cyber** (KREW's required cautions, two flood readings on Will's priority geography, two AEOLUS corrections) |
| No blind read | STILL OPEN for this cut |
| Snapshot and §KOS.22 cited before they exist | Open until PROME installs |
| Figure check matches strings only | STILL OPEN |
| Cadence's "Plan/read record above" points at nothing on the page; the Kernel pointer names a resolved DOCKET line 247 | STILL OPEN; carried byte for byte by rule |
| Desk-ledger ids unexplained | REDUCED: REG-39 has a gloss; HAW-, BND-, QUB- ids do not |
| "SOFR99−IORB" undefined beside "SOFR−IORB" | STILL OPEN: SOFR99 is the 99th percentile, the dashboard's is the median rate |
| Demoted entries in §KOS.21-A2 that events have moved past (the ceasefire entry; copper's red; the CoreWeave level) | STILL BINDING as written; not re-cut here because the brief covers the live paragraph only |

## Kill-on-sight changes

Script audit (`build.py`): `old 13 = keep 0 + demote 4 + retired whole 0 + reworded 9; clauses inside the reworded: 27, of which retired 4; new hot 17 (keep 0 + reworded 9 + new 8); fails 0 []`

- **KEEP HOT word for word (0).** Every entry that stayed needed at least a date or figure.
- **DEMOTE (4), verbatim into §KOS.22:** [0] Ghawar; [6] the LILAC and GATE-FALCON-001; [11] United Fidelity; [12] the Houthis' 12/18 claims. All still bind.
- **RETIRED BY EVENTS:** no whole entry; four clauses inside reworded entries, each with its event in §KOS.22-H.
- **REWORDED (9):** [1], [2], [3], [4], [5], [7], [8], [9], [10]; old text, new text and reason in §KOS.22-H.

**Entries that now ban LESS than before:**

| Entry | What may now be said | Owner evidence |
|---|---|---|
| [5] KREW's odds as live | KREW's current odds (25%) may be cited as live, with its cautions. 45% and 56% stay barred | KREW: "Odds stay ON", `AGENTS/KREW/STATUS.md:3` [12/24]; ON since the 12/21 close, `AGENTS/KREW/THESIS.md:57` |
| [7] Iraqi loading | That the Oil Ministry denied a stoppage on record, and that one hedged report says loading may have stalled. "Confirmed normal" and "halted" stay barred | BRENT, `AGENTS/BRENT/STATUS.md:10` (Shafaq page read, 12/23); FALCON's 12/26 memo § 1 |
| [9] KREW's odds before the 12/21 close | Nothing more than [5]: the waiting clause is spent | Same KREW lines |
| [10] QUBE's repair test | That the test is COMPLETE (357 bp for 12/21, under its 365 line). Its use as a tested predictor is now barred | QUBE, `PROME/inbox/processed/2026-12-22_from-QUBE_after-close.md` § 1; restated 12/24 § 2 |

[2], [3] and [8] ban more; [1] and [4] ban the same with new figures.

- **NEW (8):** listed with sources in §KOS.22-H.

## Conflicts (both sides named; none picked silently)

| Between | What each says | On the page |
|---|---|---|
| KRE under $60 by 12/31 | REGINALD about 22% and KREW 25% [12/24]; HENRY about 40% [12/23]; NEXUS still reports about 55% [12/22]. KREW counts exactly $60.00, the others do not | All four, dated |
| Credit's recovery | LIQUID: healed with stocks. HENRY: normal for such days, not separate evidence. QUBE: a weak repair lean | All three |
| Saudi December loadings | Kpler's own page 5.18 against 6.36; Vortexa by relay 5.64, down 0.79; a relay of Kpler 6.52, up 0.60 | Kpler's own; the relay barred in the kill list |
| Iraq in December | Vortexa by relay 2.69, down 1.1; Kpler by relay 3.78, up 0.35 | UNKNOWN |
| A Basra stop of a day or more by 12/29 | BRENT about 7% [12/24]; FALCON 10% [12/26, was 6%] after the Energy Intelligence report, which BRENT's 12/24 figure does not show it had seen | FALCON's only, the later |
| Is Basra loading? | Iraq's Oil Ministry denied a stoppage 12/23; Energy Intelligence 12/24: loading "appear[s] to have stalled", over 20 ships idle; BRENT 12/24 and 12/25: exports officially running, no stated stop, barrels unmeasured; FALCON 12/26: not graded, odds raised | Both sides, unresolved |
| January hike | HENRY 0.75; venues 82.5 and 82 | Both |
| SOFR99−IORB | REGINALD +12 [12/23]; LIQUID, the owner, last +9 [12/21] | REGINALD's, named |
| Pinetta's crest | AEOLUS about 70% that it reaches 83 ft; CORAL, who owns the call, 60%, set on a lower forecast | The forecast only |
| Whether the truce covers export controls | China's Commerce Ministry confirms the truce to 2027-07-10 and names no instrument; one unnamed US official says it does not cover them (Reuters). ZHAO cut its own figure for the rare earth pause from about 92% to about 86% on this | The 86% only, with the 1/10 date |
| The chip bill's status | Trump: he will sign "as it gets sent to me"; the official record: presented 12/21 | The record |
| Whether the 1/10 rare earth date still stands | WALTER's card 002 called it off; ZHAO keeps it until the notices are out | ZHAO's |
| EIA's website | Refused HAWK about 11:2x ET 12/24; answered BRENT's one try that afternoon | Both, in Skip |
| Brent February 12/24 | Vendor $90.80 last; 90.18 at 13:00 ET (BRENT, context only) | $90.80 on the dashboard, marked |

## NOT ESTABLISHED

- The cause of December's fall in bank shares, of the stock rally, of the rise in yields, of Ras Tanura's lower loadings.
- Who hit the tanker off Jubail, its name and cargo; whether Basra is loading, and whether its ship-to-ship transfers restarted; any export volume after the 12/22 attacks.
- Whether ICE caps a defaulted bond's spread, which sets the size of the index exit.
- The date of the next H.8 and H.4.1.
- Whether the tool makers' hit from the chip bill is material; which instruments China's truce notices will cover.
- The cause of PJM's key refusal.

## Lines left out (size, or no change to the regime read)

The other ship hits of 12/24 and 12/25 (Sohar, Shinas, Khasab, Ras Isa, GOLDEN EAGLE) and most of FALCON's lines (Fujairah 15%, Yanbu 5%, FAL-08, a deadly clash 33%); Kataib Hezbollah's claim on a US base in Kuwait (unconfirmed). OPEC spare capacity. OSPREY's OSP-14 and its two wording questions. The TIPS, 20-year and buyback grades; mortgage rates and BND-37's distance; custody. LABOR's Kill B dates; Florida unemployment; ISHM. BB, single-B and IG spreads; BND-35's current view. Tricolor's sale; Cliffwater's fills and BROCK's wording question; Starwood by name. SAM's 160 to 163 range; Vanke's three-way odds and vote counts. SKEW's detail; VIOLET's three retests. Micron; Oracle's loan; PJM's auction; S&P's Nvidia cut. WAL and OZK prices; United Fidelity (kill list, cold); CYPHER's Forte, eDOC, Erie and Voya items. Bruce, Concord and Marianna crests; condo supply; Santa Rosa and the storm-bill ranking. Gold fund tonnage; KB Home. TERRY's named WAIT ideas, its paper book and locked forecasts. Rulings of 12/22 to 12/25 (the live list is the queue). HAWK's strike-by-1/7 line. DAEDALUS's provisional scorecard.

## Declared residue

- **Figure check is a string match only** (`figs.py`, figures of three or more digits, outside the Book line): `93 memo, card and pull files, 203 ledger, STATUS and 12/20 to 12/23 files; 118 figures of three or more digits; not found anywhere []; only on the live page ['30.4']; only in ledgers, STATUS files or earlier memos ['0.353', '069', '079', '1018', '12.5', '12.7', '15.99', '16.99', '160.5', '161.693', '1701', '1745', '1749', '1840', '1842', '1845', '1884', '1889', '19.2', '247', '29.8', '32,550', '32.1', '4.85', '5.00', '548', '554', '562,000', '600', '7,037.04', '7,378.44', '7,430.93', '728', '82.5', '90.6488', '950', '966', '988', '989', '993']`. A match does not prove the sentence or the source beside it.
- **The S&P's 7,430.93** is WALTER's vendor read (`AGENTS/WALTER/research/2026-12-25_evening-boot/prices.txt`); no market desk has graded it.
- **"Stocks and junk credit have taken back much of the December fall"** is PROME synthesis from the levels beside it.
- **"One price history, not four votes"** is PROME's extension of NEXUS's and KREW's "one price history".
- **"copper's step out of red as a demand recovery"** is the writer's caution; MIDAS says only how thin the margin is.
- **The calendar line** comes from DOCKET lines and the memos, not from primaries.
- **The Book paragraph** under the generated line is carried unchanged and was not re-verified.
- **MIDAS's gold fund is not named** on the page or in quotes from its memo; "its fund leg" stands in.
- **No blind read** has been run on these three files.

## Arrived or changed while writing

| File | Arrived | Effect |
|---|---|---|
| PROME's correction to the brief: WILL_QUEUE 994 RULED A | 10:07 ET; checked at `PROME/WILL_QUEUE.md` § OPEN (four hands rows, no decision) and § RECENTLY DONE, row 994 | Thresholds: Open decisions; HAWK's Cuba line gains condition (e), in force from 12/26, not met, row stays YELLOW, NOT yet encoded by HAWK (due at its 12/31 session) |
| `2026-12-26_from-WALTER_wq994-ruled-A.md` | Seen 10:07 ET | The ruling's source; no further change |
| `2026-12-26_from-FALCON_baghdad-warning-and-jubail-check.md` | Written 10:19 ET; found 10:19 ET, folded in; the 11:30 ET wait was not needed | Central; channel 1; Missing links; kill entry [7] and the Baghdad entry; Skip; conflicts. Its look at Baghdad ends 17 minutes after the stated hour |
| WALTER card SIG-W-20261226-004 | 10:13 ET | Read; no change: FALCON's look (15:17Z) is later than its 15:12Z |

## Anything in the brief that was wrong

- **NEXUS row T-37** is not NEXUS's own 55%: it reports REGINALD, KREW and HENRY "about 55% each" as of 12/21 and 12/22.
- **KREW's event** is a close at or under $60.00, not under $60.
- **"Amended seven times"** understates it: the page also took in-place edits on 12/24 and 12/25 (channels 4 and 6, open decisions).
- **"Its Kill-on-sight paragraph … carries clauses the page's own Skip paragraph names as stale":** right, but Skip names four; the re-cut found three more spent or stale (the January-hike figures, the 365 print, the $61.19 close).
- **WILL_QUEUE 994 was not open when the page was finished:** the brief lists it as an open decision; Will ruled it A at 10:02 ET 12/26 in WALTER's window (PROME's correction to the brief, 10:07 ET; checked at `PROME/WILL_QUEUE.md` § RECENTLY DONE). No decision is open; four hands rows remain.
- **FALCON's memo came earlier than the brief expected,** and its main news was Basra, not Baghdad.
- **The 54-file count** was right. Nothing else found wrong.

## Measured size

- Candidate: `PROME/plans/2026-12-26_heartbeat-56th-rebase-CANDIDATE.md  22242 B (wc -c)  70 lines (wc -l)  crc32 991230232  crc32-no-final-nl 1974706188`
- DEMOTED file: `PROME/plans/2026-12-26_heartbeat-56th-KOS22-DEMOTED.md  11004 B (wc -c)  39 lines (wc -l)  crc32 706034628  crc32-no-final-nl 1970938071`
- Live page: `HEARTBEAT.md  25221 B (wc -c)  66 lines (wc -l)  crc32 3116342650  crc32-no-final-nl 3592618842`
- Ceiling from the brief: 22,700 B.
- Channel paragraphs (bytes, by `build.py`): 1 Energy 1504 B · 2 Rates / funding / labor 898 B · 3 Credit 846 B · 4 Japan / China / carry 799 B · 5 Equity-vol 817 B · 6 AI capex 801 B · 7 Banks / Florida / war / cyber 1047 B · 8 Metals / housing / food 679 B.

## Plan read (blind; read 1 of this episode)

Written by PROME (session prome-8f7) at 2026-12-26 10:31 ET (`date`). Reader: a cold reader on Sonnet, label hb56-planread-8f7, given the candidate, the demotion file and this plan as committed at `e04df1198d`, and the owners' memos and ledgers. Its ledger, unedited: `PROME/plans/2026-12-26_heartbeat-56th-PLAN-READ-LEDGER.md`. Its count: 231 claim groups checked, 202 right, 24 weak, 5 wrong. Kill-on-sight: no bar gone (4 moved word for word, 9 reworded), the four looser entries each have their dated owner evidence, the four retired clauses each rest on a dated event. Structure: 9 of 9. It did not check: the web, cold §KOS.21 and §KOS.21-A2, channel byte sizes, every calendar row field by field.

**Wrong, all five checked by PROME at the owner's file before any edit, all five fixed on the candidate (one edit each):**

| # | The candidate said | The source says (checked at) | Now reads |
|---|---|---|---|
| X1 | "no lost barrel is measured" (channel 1) | HAWK withdrew "no measured loss" (12/26 memo, line 63); FALCON superseded "not lost barrels": "whether they are lost or only delayed is not known" (12/25 addendum, line 38) | "whether any barrels are lost, or only delayed, is not known" |
| X2 | the index-exit figures with no caveat (channel 3) | LIQUID: "call it an illustrative range, not bounds; ICE's treatment is unknown" (12/22 memo, line 5) | the figures, then "(an illustrative range, not bounds; ICE's treatment is unknown)" |
| X3 | QUBE's exit "two high-yield cells at 365 or more" (channel 5) | "two high-yield cells in a row at 365 bp or higher … From the 1/04 cell, LIQUID's 8 to 19 bp index-exit effect is added back first" (QUBE 12/22 memo, line 18; STATUS line 15) | "in a row", and the add-back from the 1/04 cell |
| X4 | "LIQUID reads credit as healed with stocks [12/22]" | the statement is its 12/18 memo's; the 12/22 memo does not say it | "[12/18]" |
| X5 | "a KRE close under $60 (HENRY, REGINALD)" as what would change the read | HENRY: "KRE under 60 with the S&P down and yields flat" (STATUS line 41); REGINALD's list (STATUS line 23) has no KRE close; under $60 is its trigger REG-T-01 | HENRY's condition as HENRY wrote it; the close under $60 as REG-T-01's trigger |

PROME's replacement for X1 uses FALCON's words, not the reader's suggested sentence. For X4 PROME kept the date only (the reader's "on the 12/17 cell" was not checked).

**Three weak points fixed as well, and why each is not left as residue:**

- W8, a wrong date: "casualty indicator RED [12/25]". FALCON's 12/25 memo does not restate it; FALCON's STATUS dates the change 12/22. Now "unchanged [12/25], casualty indicator RED [12/22]".
- W5, the owner's own caveat on the direction of its grade: FALCON wrote of its Basra line "A broader reader would say it is already met. I rule on it at the 12/29 grade" (12/26 memo, line 25). The candidate carried only "not graded as met". Added in FALCON's words. Not added: that the article's body was closed to FALCON.
- W1, one word: Vanke's grace period "PASSED" (ZHAO's word for the holders' vote) reads as expired. Now "APPROVED".

**Declared residue, the other 21 weak points, NOT fixed (numbers are the ledger's):**

- W1, the rest: the page does not say Vanke's second note falls due Mon 12/28 (ZHAO: not paying is covered by the grace period; DOCKET line 1703).
- W2: "HENRY's 10-year red; QUB-03 … all resolve 12/31" reads as if the red line resolves; it is a standing line.
- W3: HENRY's "normal for such up days" was a judgment on the 12/17 move only.
- W4: the KRE block says four desks; three have odds of their own and NEXUS reports the others, which the block says in its own words.
- W6: the Jubail 7% has no owner, date or "unscored" beside it (FALCON 12/25, unscored); the 3% by Monday's open is not on the page.
- W7: "neither confirmed nor refuted since" has no as-of time; FALCON's last look was 15:17Z 12/26, which the same paragraph states.
- W9: the page does not say what Kataib Hezbollah's stated hour was for.
- W10: Brent $90.80 is one of two vendor values for 12/24 (BRENT read 90.18 at 13:00 ET).
- W11: "BOND 19/35, FLAT": the score rose from 18; FLAT is BOND's own position word.
- W12: "MIDAS 12/20" and "CRUISE 8/20" are scores that look like dates.
- W13: condition (e) on Cuba is paraphrased; the binding words are in `AGENTS/HAWK/inbox/2026-12-26_from-PROME_RULING-wq994-fifth-orange-trigger.md` and queue row 994.
- W14: HAWK's "straight to a strike" warning and its odds were written before condition (e) existed.
- W15: "a Kyiv power plant was hit" is WALTER's title; its body says Russia says it hit one.
- W16: the H.8 figures are one week's change.
- W17: "the first to cover 12/10 to 12/15" is true of the H.8; the reader finds the H.4.1 of 12/17 already ran to 12/16 (carried from the fifty-fifth base; not checked by PROME).
- W18: REG-39's window is countable again "if the bars stay" (REGINALD).
- W19: the gasoline print is cited to DOCKET line 1018; the fuel-score row is line 1899.
- W20: the FOMC minutes of Wed 12/30 are not on the near-term calendar.
- W21: "none is open with Will" is true of the queue; OSPREY's gate wording (before 1/18) and FALCON's are HELD for one batch on DOCKET line 1863 and have no queue row yet.
- W22: BRENT's 60% is for Gulf CRUDE exports on a source BRENT accepts.
- W23: the demotion file's reason for entry [3] says the grace period "passed"; same ambiguity; that file is unchanged since the read.
- W24: the Pinetta crest forecast has no issue time (AEOLUS read it 12/26; it moved 83.6 to 84.3 ft in a day).

The reader's two counterexamples (a line likely stale by Monday: the undated "since" and the Pinetta forecast; a line likely misread: Vanke's "PASSED" and the two scores that look like dates) are W7, W24, W1 and W12 above.

## Result read (blind; read 2 of this episode) and completion note

Written by PROME (session prome-8f7) at 2026-12-26 10:36 ET (`date`). Reader: a second cold reader on Sonnet, label hb56-resultread-8f7, given the installed page before commit. Its ledger, unedited: `PROME/plans/2026-12-26_heartbeat-56th-RESULT-READ-LEDGER.md`.

**Install integrity, 8 of 8 right:** the snapshot is the replaced page byte for byte; the candidate is byte-identical to the page; the cold file is its committed bytes, one blank line and the demotion file, nothing else; the page is under the rotation stop; the Book line equals the tool's output; file pointers and every named cold section exist (headings checked, not contents). No statement of the page's own size or time; no expiry reminder; no sell or roll prompt.

**The eight changes made after the plan read:** seven right at their sources. **One wrong, in PROME's own rewrite (R1):** "(HENRY 12/23)" stood behind two conditions, and the S&P close under 7,037.04 is HENRY's of 12/18 (`PROME/inbox/processed/2026-12-18_from-HENRY_close-kre-spx.md` line 54), not of 12/23 (`…2026-12-23_from-HENRY_after-close.md` line 35). PROME read both lines and applied the reader's words: "an S&P close under 7,037.04 (HENRY 12/18), or KRE under $60 with the S&P down and yields flat (HENRY 12/23)". This is the one edit a result read may force. It changes no rule's meaning, so no further read is owed; it is UNREVIEWED.

**Five Kill-on-sight entries of the reader's choice** (January venues and HENRY's 0.75; Vanke's grace dates; KRE not under $60; Baghdad; the Carvana trusts): right at the owners' files. None of the eight changes asserts anything that paragraph bars.

**Declared residue from this read, six weak points, NOT fixed:**

- RW1, the one that matters most on Monday: the two KRE-under-$60 conditions in "What would change the read" carry no dividend add-back. HENRY's 12/18 wording was "KRE's close plus dividend under 60". The bar itself IS on the page, in Kill-on-sight (a close under $60 from 12/21 is not fresh bank stress before the dividend is added back). The reader also names a possible second ex-dividend date on 12/31; PROME has not checked that.
- RW2: "all three reviewed 12/29" means due for review on 12/29.
- RW3: "a fourth close over 5.0" is the fourth in a row, not the fourth ever.
- RW4: "losses (7)" in channel 1 means ships.
- RW5: "Plan/read record above" in the Cadence section points at this file by the Base paragraph's path, not at anything above it.
- RW6: "(now 1.26)" for VIX3M/VIX has no date (QUBE's STATUS, the 12/24 close).

**The "Measured size" section above was the writer's, before the reads.** The page and the candidate have changed nine times since (eight after the plan read, one after this read). Take sizes from `python3 PROME/tools/measure.py HEARTBEAT.md`, never from that section.

**Reads on this episode: 2 of 3** (the plan read and the result read; both independent; no third is owed).

**Completion note, four states:**

- IMPLEMENTED: the fifty-sixth base is installed; the fifty-fifth is preserved verbatim; four Kill-on-sight entries are in cold §KOS.22 and the changes are listed in cold §KOS.22-H.
- TESTED: the writer's own scripts (Kill-on-sight conservation: 13 old entries all accounted for, 0 fails); PROME's install script (refuses on any byte mismatch); `scripts/read_cap_check.py --agent PROME`.
- INDEPENDENTLY VERIFIED: the draft by the plan read (231 claim groups); the install, the eight changes and five Kill-on-sight entries by the result read. NOT independently verified: edit R1 above; the contents of the older cold sections; most Kill-on-sight parentheses beyond the nine or so the two readers and PROME opened; most figures in channels 4, 6 and 8 at the second read; anything on the web.
- STILL UNRESOLVED: the 21 and 6 declared weak points above; the writer's own declared residue and NOT ESTABLISHED list; the two channel paragraphs over their size target (1 Energy, 7 Banks). The amendments row (DOCKET, successor of line 1760) carries the cheap owner checks.
