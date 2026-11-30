# Addendum to the 11/29 pre-open report: CATO RC29-1 carried; DOCKET L799 GENIUS read

**Written:** 2026-11-29 22:44 ET (`date`) · **Launch:** PROME prome-54 cross-session ask 22:38 ET, Will's word 22:37 ET (brief `PROME/reports/2026-11-29_sunday-night-drain/BRIEF.md`) · **Changes no level, operator, instrument or consequence.**

## A. CATO RC29-1: two weak-bank populations, kept separate

CATO (`AGENTS/CATO/runs/2026-11-24_2244_recent-commit-accuracy.md` § November 29) found that DEWEY's pool report merges two deep-tail groups when it says every member except United Fidelity is small. At 9/30/2026, excluding United Fidelity:

| Group | Banks | Assets | Source |
|---|---|---|---|
| Below adequately capitalized | 4 | $208.861M combined | CATO recompute of DEWEY's saved FDIC payloads |
| Texas-ratio form (noncurrent loans + ORE > tier 1 + allowance) | 4 | $46.724B combined, incl. MidFirst Bank (cert 4063, OK) $43.833B and Newtek Bank N.A. (cert 18734, FL) $2.819B | same; assets re-read by me at the FDIC API 11/29 22:42 ET, match |

**My own read of the guaranteed share (FDIC API, REPDTE 20260930, $ thousands, read 22:42 ET).** The Call Report reports past-due and nonaccrual loans that carry a U.S. government guarantee in two nested cells (FDIC fields `P9GTY`/`P9GTYPAR` and `NAGTY`/`NAGTYPAR`; titles "90+ days P/D - GTY" and "- PART GTY"). Summing them exceeds MidFirst's total noncurrent, so they nest; I subtract only the **smaller** cell of each pair, the conservative choice. Which cell is the guaranteed portion is not settled by the FDIC titles: UNVERIFIED field semantics, conclusion robust to either reading.

| Bank | Noncurrent + ORE | Tier 1 + allowance | Texas form as filed | Guaranteed (smaller cells) | Noncurrent + ORE ex guaranteed | Ex-guarantee ratio |
|---|---|---|---|---|---|---|
| MidFirst | 6,108,944 | 4,146,996 | 147% (member) | 5,073,869 (83% of noncurrent) | 1,035,075 | **25%** |
| Newtek | 284,595 | 271,355 | 105% (member) | 199,804 (71% of noncurrent) | 84,791 | **31%** |

So the two large Texas-form members are guaranteed-loan artifacts (MidFirst: FHA/VA repurchases, which DEWEY labelled INFERRED; Newtek: SBA lending, INFERRED from the business line), not losses the bank bears. This measures the share CATO called unmeasured; it does not prove either bank is healthy, and membership never proved distress.

**Did anything I wrote tonight lean on the wrong sentence?**

| My statement (11/29 night) | Leans on DEWEY's merged sentence? | Action |
|---|---|---|
| Containment paragraph (report §2, PROME memo, card 008) | **No.** It rests on DEWEY's shape test (legs 3, 2, C: ventures 257% of capital, next 38%) and the failure-cause record; the margin screen supports it | none |
| Monday leg 8 letter (report §4, T1–T4) and TERRY packet | **No.** No pool figure in it; TERRY's "no second bank of the shape" is the shape test | none |
| Failures forecast (report §3): "four tiny banks below adequately capitalized at 9/30 ($209M combined)" | No: names the below-adequately group, which CATO confirms | none |
| Leg D H2 row (report §3): the tail is "all under $1B except United Fidelity" and verdict "the tail growth is real but tiny banks" | **Yes, partly.** The figures quote the below-adequately group, correctly; the verdict cell summarises the whole deep tail as tiny, which is false for the Texas form | corrected in place, marked, pointing here |

No figure, threshold, prediction or score of mine moves: the corrected cell's direction (tail growth confined, not broad) holds, and with guarantees excluded the Texas-form group adds no large bank. No TERRY packet: this supports no investment implication (the two large members fall out of the form ex-guarantee, MidFirst has no listed security; Newtek's parent NewtekOne is listed, but nothing here points to a loss).

## B. DOCKET L799: GENIUS Act, Fed comment period

| Item | Finding | Source, read 11/29 22:42 to 22:43 ET |
|---|---|---|
| Comment close | **Mon 11/30/2026, confirmed** for both Fed proposals: FR 2026-19860 "Implementing the Federal Reserve Board's Responsibilities Under the GENIUS Act" (Docket R-1899) and FR 2026-19899 (state member bank subsidiary applications), both published 9/29 | Federal Register API |
| Extension or final rule | NOT FOUND: no Fed final rule in the Federal Register listing; no extension in the Fed press feed's 20 newest items (newest 11/25) | Federal Register API; federalreserve.gov press_all.xml |
| Proposal text (affiliate presumption) | NOT RE-READ: the Federal Register full-text endpoint answered "High endpoint volume; temporarily deactivated"; not retried. DEWEY's 10/22 primary read stands: the Fed proposal retains the presumption (91 FR 61580, 61591) | DEWEY `output/2026-10-22_genius-act-stablecoin-rewards-deposit-flight.md` rows 1o, 16 |
| Row's question "does the Fed adopt or drop it" | **Not answerable at comment close.** It is answered by a Fed final rule, date unknown. Stays PENDING | — |
| Interim check, deposit mix at Q3 Call Reports (row asked ~10/30; overdue, done tonight) | 18 of DEWEY's 22 Table-3 banks matched by charter (COLB, PNFP name-ambiguous, FNB unmatched, WTFC multi-charter: excluded). Noninterest-bearing domestic deposits $224.9B [6/30] -> $224.7B [9/30] (-0.07%) while deposits rose +0.96%; share 24.31% -> 24.06% (-0.25 pt). Only WAL moved more than 1 point: 33.8% -> 31.3% (-2.5 pt, cause not read; WAL desk's). All 202–204 banks of $8B or more: 19.03% -> 18.65% | FDIC API DEP, DEPNIDOM; evidence `genius_nib_fdic_20260630_20260930.json` |

**Read:** no deposit-mix shift at the named banks in Q3 beyond the usual drift, and nothing could yet be attributed to stablecoins: the issuer yield ban takes effect 2027-01-18. Logging, no gate.

## C. Late packets (filed 2026-11-30 00:13 ET, after the 22:47 closeout)

**RED (ML-RED-342, 22:57 ET): which leg carries "contained".** Accepted. DEWEY's shape test was built from United Fidelity's own signature, so its "no second bank at 9/30" result was close to certain by construction; it answers "is there another United Fidelity", not "is this failure contained". When I say "contained" to Will, the failure-cause record (seven long-flagged failures, five on unrelated causes) and the tape letter (report §4, T1–T4, graded at the Mon 11/30 close) carry it; the shape test is supporting context. Nothing moves: no figure, threshold, prediction or projection changes, and the overturn list in report §2 stands as written. No contrary observation from RED.

**CORAL (ML-CORAL-214, 22:5x ET): DR-4957-FL declared 11/26.** Severe storms and flooding, incident from 11/16: public assistance (category B) in Brevard, Broward, Flagler, Indian River, Orange, Putnam, Seminole, Volusia; household aid in Brevard and Broward only. My Seacoast (SBCF) declaration check (CALENDAR, Q4 row) was already MET on DR-4956 (11/24), which names Martin, Palm Beach and St. Lucie; DR-4957 names none of those three and adds no Seacoast county not already declared (Brevard and Indian River are on DR-4956). Live Seacoast checks unchanged: a storm provision named at the Q4 release, 12/31 past dues. Avidia's association-loan item is CORAL's own D:L1244 row, not a REGINALD row. Logged KB ML-REG-349 (combo:fl-flood-banks).
