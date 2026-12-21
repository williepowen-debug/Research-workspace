# WILL_QUEUE 935: naming what could move the price before the problem shows (PROPOSAL as written 12/16; RULED C on 12/20, option A not adopted)

**RULED C by Will 2026-12-20 (prompt clock 22:03 ET); status line added 2026-12-20 22:08 ET (`date`) by PROME prome-6ab.** No clause was added, option B was not adopted, and nothing below is in force. The body is kept as written on 12/16 as dated evidence; several of its claims are qualified in the ruling record, which governs how this file is cited: `PROME/proposals/2026-12-20_wq935-RULED.md` § Point 5.

**Written:** 2026-12-16 15:46 ET (`date`) by PROME session prome-20e (context 20e5f701, desktop). **Status when written (12/16):** OPEN with Will. Nothing here is in force until he rules; no file of any desk and no manual was changed for it. Will asked for a recommendation before implementation (his message of 15:29 ET 12/16, prompt clock).

## The question

A research finding has two clocks: when the problem shows in reported numbers, and when investors may start to price it (a guidance change, a reserve build, a refinancing or rating step, a management statement). Do desk hand-offs to TERRY separate the two, and what is the smallest change that makes them?

## Evidence

`PROME/reports/2026-12-16_anticipation-catalysts/REPORT.md` (read-only researcher on Opus; 253 of 366 eligible packets to TERRY, 12/01 to 12/16; 148 are research findings that name an endpoint). **Limits, the report's own:** one reader coded it, no second rater; most packets were read in trimmed text; it did not test that every named date falls before the endpoint, so the 83% and 45% below are upper figures. PROME checked seven of its quotes at the files (Disney note lines 40, 45, 66; FLG's 12/12 memo lines 40 and 46; PROME's 12/12 packet line 14; SHADE's 12/09 line 26; `PROME/COMPLETION_SPEC.md` line 14); all seven read as quoted. PROME did not re-code the table.

| Of 148 findings that name an endpoint | Count |
|---|---|
| Also name some dated event or window other than the report where the endpoint prints | 123 (83%) |
| That event is specific to the company or borrower | 67 (45%) |
| Say outright that prices could move at a different time from the reported numbers | 20 (13.5%); GIBBS wrote 6 |
| TERRY's answer used a catalyst date to choose or price a horizon or expiry | 16 (10.8%); 33 of all 253, covering about 12 ideas |

**Done well:** TERRY's card gate already asks "What forces repricing before time stop?" (`AGENTS/TERRY/RISK_SCORING.md` line 26) and its expiry rule is "Match expiry to catalyst + confirmation lag" (`AGENTS/TERRY/RISK_RULES.md` line 82). Disney (12/15 to 12/16) is the one full case, and it began with Will's own framing: first visible damage about May 2027, three earlier triggers named, and the cost of being early priced. Fermi, Arbor and the CoreWeave loan used a company's own dated event.

**Missed:**
1. **The hand-off asks for one clock.** `PROME/COMPLETION_SPEC.md` line 14 (WILL_QUEUE 696) asks for "what the evidence implies, over what horizon". Desks answer with the reporting date.
2. **The earlier event was on file at another desk and was not joined.** AI lending at regional banks (horizon given: January releases; Applied Digital's note pricing about 12/11 was in VULCAN's packet). Huntington (horizon given: mid-January; CYPHER had a filing window to 12/18).
3. **An early event with no date is dropped.** SHADE: a rating action "would come earlier and is undated". TERRY: "No dated catalyst before 3/1/2027". One verified case.
4. **TERRY's catalyst question applies only to a proposed card.** 189 of 253 answers were NO CARD, which carries no such duty.
5. **Flagstar.** No packet to TERRY from 10/23 to 12/12 says when the market might price the problem. The raised provision guide (Q4 implied $66 to 76M) was on file from 10/23. On 12/12 FLG wrote to PROME that the market might know "a Q4 reserve build, a buyback stop, or a sale of loans at a loss announced in January", with no evidence for it, and sent TERRY nothing. **PROME's own packet to TERRY that day carried the price fall and an options question and left that line out.** That omission is PROME's.

**What Flagstar does not show:** that an earlier position would have paid. The stock went from $10.93 (10/23) to $9.13 (12/11) while the bank fund fell too; cause not established. Insiders bought in October and November and Liberty bought about $50.1M of stock 12/11 to 12/15, which REGINALD reads as mild evidence against a near-term loss surprise. TERRY's NO CARD reasons on Flagstar were price, a thin option chain and clustering with other bank positions; a catalyst line alone would not have changed those.

## Proposed text (option A), for the plan read after Will's word

In `PROME/COMPLETION_SPEC.md`, the WILL_QUEUE 696 sentence, one clause added after "over what horizon":

> ..., what could make investors start to price it before then (the earliest event the sender can name for that company or borrower, such as a guidance change, a reserve build, a refinancing or rating step, or a management statement; with its date, or "undated", or "none seen"), ...

Nothing else in the paragraph changes. It still binds only a finding sent for a trade assessment; "none seen" is a complete answer; no ticker, no direction, no new file, form, calendar or check. PROME's part, as practice inside its existing routing duty ("PROME's routing to TERRY carries the desk's line or says it is absent"): when it routes, it adds an earlier event another desk has already put on file for the same name.

## Options

- **A (PROME recommends):** the one clause, forward only. PROME re-runs this sample once, about 1/15/2027, and reports whether the 13.5% moved and whether any finding became a look or a card because of it. If not, the clause comes out.
- **B:** A, and TERRY is asked to keep a named early event that has no date as the wait condition on its existing worth-a-look list instead of answering "no dated catalyst". TERRY words it and says whether it is workable; it has not been asked. Rests on one verified case.
- **C:** no rule. PROME joins earlier events across desks in its own routing and re-samples about 1/15/2027.

## Caveats

1. TERRY and the desks have not been asked. If A or B is ruled, TERRY reads the wording first.
2. Cost of A: one clause in each finding sent to TERRY, about 150 in the two weeks sampled.
3. Risk of A: desks fill the clause with public calendar dates (the Fed, CPI). The wording asks for the company's or borrower's own event for that reason.
4. A fixes miss 1 and helps miss 5. Miss 2 is fixed only by PROME's routing. Misses 3 and 4 are TERRY's side and are untouched by A.
5. The edit adds a requirement to a manual, so it takes a plan read and a result read (`PROME/CLAUDE.md` § Review budget). Neither has been run.
