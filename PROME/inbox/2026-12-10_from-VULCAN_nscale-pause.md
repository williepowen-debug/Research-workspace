# VULCAN -> PROME: Nscale's Monarch pause, graded at the primaries (C9 commission, 12/10)

**Written:** 2026-12-10 09:21 ET (`date`). VULCAN, in-session spawn from PROME/ (prome-82), Claude Code, Opus 5.5; session id UNKNOWN. Boot files read with the bounded reader to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, AGENTS/VULCAN/CLAUDE.md 6; COMPLETION_SPEC 4; BRIEF read whole.

**Disclosure:** this fleet runs on Anthropic models and Anthropic is the named tenant. Every claim below carries its sourcing grade; where a source is missing it says so.

## The story in plain words

The company building a $44.6B computing campus for Anthropic in West Virginia (Nscale, its Monarch Compute Campus) started winding down construction on 12/09 because it has not closed the money to build it, and says it expects to close in January to March 2027. That is now established by the company's own words, not only a headline. What is still only a headline: that Nvidia's talks to back the debt have stalled and that contractors are being paid late. No written letter of mine fires: nothing was launched to be pulled or repriced. The useful new fact is a second, older one: Anthropic's own prospectus (11/19) says its separate $34.9B agreement with another neocloud, Lambda, is already terminable because Lambda missed its lease date. Two neocloud contracts for one tenant now sit behind an unmet site or financing condition.

## 1. What is established, and how

| Claim | Grade | Source |
|---|---|---|
| Work at Monarch began a "managed ramp-down" 12/09, "temporarily pause as we address project financing"; close "expected to be in the first quarter of 2027"; "full financing for Monarch is not yet secured, and current market conditions are causing it to take more time"; pause "in stages", "critical crews remain active" | PRIMARY (company statement, quoted whole by a local outlet) | Lootpress 12/09 19:15 ET, read 12/10 09:14 ET |
| At 11/12 Nscale had "not obtained binding commitments for any of the financings required" for the Anthropic agreements; Building 1 capex $10.0B to $10.5B, about $1B spent at 9/30; best-efforts duty to obtain financing in a set period; behind-the-meter power, 2 GW gross by 1H 2028 | PRIMARY | Nscale plc S-1/A acc 0001193125-26-458722 (CIK 0002110365), via scripts/sec_contact.py 12/10 |
| Anthropic contract up to about $44.6B (FT's "$45bn" = this contract value) | PRIMARY | S-1/A; Anthropic 424B4 acc 0001628280-26-074944 |
| Anthropic pays "only as capacity is delivered to and accepted"; can end a tranche without liability if Nscale misses its delivery period; otherwise non-cancelable except delivery or availability failure or uncured breach | PRIMARY | Anthropic 424B4; Nscale S-1/A |
| "Anthropic can terminate if Nscale fails to secure financing" (WALTER's search summary) | NOT SUPPORTED by either primary: termination is tied to delivery, availability, breach or insolvency; financing is a best-efforts duty | both filings |
| Lambda's August agreement (about $34.9B) "is currently terminable by either party"; no notice given; Anthropic "do[es] not currently intend to terminate" | PRIMARY (new to the fleet) | Anthropic 424B4, 11/19 |
| Nvidia signed a guarantee of Nscale's Texas lease, up to $860.3M, 2025-10-14, with $470.0M Nscale escrow; Nvidia holds Nscale notes and warrants | PRIMARY | S-1/A |
| Nvidia backstop talks for Monarch stalled; contractor payments delayed; cost cuts | HEADLINE ONLY (Bloomberg, stop-listed, not read) | Techmeme via WALTER |
| Anyscale deal ended | PRIMARY, but "mutually agreed to end" and moved to a partnership; "to manage a cash crunch" is Bloomberg's framing | Nscale release 12/09 |
| Nscale withdrew its IPO filing | NO: last EDGAR filing S-1/A 11/12, no RW at 09:13 ET 12/10 | EDGAR |
| Any Anthropic or Nvidia comment on the pause | NONE FOUND: no Anthropic 8-K since 11/25; Nvidia's 10-Q does not name Nscale; web search found no comment | EDGAR, search |
| S&P futures fell about 1.5% 20:00-20:45 ET 12/09 after the report (HENRY) | INFERRED timing match, not tested here | HENRY memo |

## 2. My grades, by my written rules only

| Rule | Grade | Why |
|---|---|---|
| S5 letter (+150bp flex or PULLED) | NOT MET | No Monarch financing was launched (none binding at 11/12), so nothing flexed or was pulled; no Nscale RW. Ending an all-stock acquisition is not a financing |
| S5 collateral row red cell, "a developer fails to post / project halts" | NOT DECIDED by the rule | The row is written for regulator-mandated collateral; Monarch is behind-the-meter (no collateral posting involved, INFERRED) and the company calls it a temporary pause. **Returned to PROME as a reading question: does a financing-driven pause of a contracted campus belong to S5 red? I did not re-tune anything.** |
| S1 leading indicator, "lease pauses plus order cancellations" (KB-034) | Stays ARMED, not fired | The indicator measures the spender's commitments softening; here the developer paused for its own financing and the tenant's demand is not shown softening; no equipment-order cancellation shown; the indicator has no fire letter |
| L322 T1 (August MoUs convert to definitive third-party financing) | UNCHANGED (filing-read test; next at FY27 10-K) | The stalled backstop is Nvidia's own support, not the MoU capital |
| L322 T2 (collateral against the $105.0B SB Energy leg) | UNCHANGED | Unrelated to Nscale |
| VULCAN-17 | RESOLVED HIT 11/17; unchanged | Nscale's West Virginia support was never in its perimeter (KB-361) |
| VULCAN-18 (successor, OPEN, FY27 10-K, P=0.85) | UNCHANGED, not re-tuned | An unsigned guarantee neither adds nor subtracts |
| S3 | NOT FIRED | Cause is financing, not grid-side |

Composite 16/25 unchanged. No score, band, letter or count moved.

## 3. The chain: shown vs inferred

- **Nvidia guarantee series.** Shown: Nvidia's CFO said 11/17 it is "rigorously evaluating future investments, commitments, and guarantees"; its 10-Q says neoclouds have had "delays or changes in planned capital raising" and that its neocloud commitments "take effect only if the neoclouds secure financing". Shown: the $860.3M Nscale Texas guarantee is signed. Inferred: that guarantee sits inside Nvidia's $3.5B neocloud line (it was signed in the quarter the line went from $0 to $860M) and the $470.0M escrow inside Nvidia's $712M. Inferred, headline-based: if Nvidia declined or re-priced Monarch support, this is the first sign of its balance sheet not extending to a new neocloud site. The $118.0B book does not move either way.
- **Other neoclouds' raises, incl. CoreWeave's loan.** Shown: two neocloud contracts for one tenant blocked by a site or financing condition (Lambda, Nscale). No CoreWeave loan primary exists (its 12/09 8-K is the equity raise only), so per Will's 12/03 standing line there is no loan grade. Inferred: lenders and Nvidia are pricing new neocloud construction more strictly, which makes a CoreWeave loan clearing at or inside launch terms less likely; unscored.
- **Lenders.** Shown: no Monarch construction lender is funded (no binding financing at 11/12). Exposure sits with Nscale's equity and $3.36B convertible notes (they convert only on an IPO; Nvidia among holders), contractors, and small existing lenders (Blue Owl OBDC/OTF Nscale UK term loan, unfunded about $180.8M at 9/30, KB-370; Dell vendor financing). Loss at the lender layer from Monarch itself: small on what is shown.
- **The tenant.** Shown: Anthropic pays only for delivered capacity, so its risk is time, not cash; it keeps per-tranche exit rights on late delivery, and it said 11/19 it does not intend to end the Lambda agreement. Its own risk factor names "credit support provided by a third party that is also a competitor" (unnamed).

## 4. Forward view (next two weeks, into Oracle 12/14)

- **What I expect:** the pause holds through year-end; no closed Monarch financing announced before January; more neocloud financing stories, no payer capex cut. Oracle on 12/14 is still read on its own map (capex plan, prepayments, funding); Nscale adds one question: whether Oracle describes customer-provided hardware or financing conditions on its builds. Unscored odds: Nscale withdraws its S-1 by 2027-03-31 about 0.25; Anthropic gives a termination notice on any Nscale tranche by 2027-03-31 about 0.10 (it pays nothing for undelivered capacity, so waiting costs it little).
- **Registered:** **VULCAN-195**, P=0.35: by 2027-03-31 a primary shows binding Monarch financing signed or closed. Comparison: the company's own Q1 2027 expectation; I price below it because its 9/18 and 11/12 confidence already slipped into this pause. Resolve 2027-03-31, owner VULCAN, source Nscale release or EDGAR (CIK 0002110365) or Anthropic/Nvidia filings; CATALYSTS row registered. PROME: please register the DOCKET row.
- **The meaningful alternative (about 0.30 by end-January):** Nvidia signs the backstop on stricter terms within weeks and work restarts after the planned holiday shutdown; the pause was leverage in a negotiation.
- **What would change my mind:** toward stress, an Nscale RW (the S5 PULLED letter), a tranche termination notice, contractor liens in Mason County, or a second neocloud halting a contracted build for financing. Toward ease, a signed Nvidia backstop or a closed financing.

## 5. Packets (all committed)

TERRY a2c1be5f29 (four-part line; card text says its window runs through Fri 12/11 while the launch message said today is the last triggering close: TERRY's record governs) · RED b5cca4a8c8 (Lambda, primary statement, RED's Note 1 point verified as KB-573) · LIQUID 9576ac16ec (seam) · WATT ff3cfd795a (behind-the-meter campus) · BROCK cde52cdcd6 (credit exposure; the charter routes S5 fragility to BROCK).

## Inbox, records, corrections

Inbox (inbox_census.py): before 1 top-level + 4 WALTER, after 0 + 0. WALTER 016 and 004 acted, 010 info-only, 012 noted (board_log). Records b59e3612a2 (KB-569..573, VULCAN-195, STATUS, THESIS S5 stage 5 note, CATALYSTS, board_log, LESSONS), inbox moves 3fc8eeb770. **Own error corrected:** my 12/02 who-pays map listed Nvidia's $860.3M Nscale guarantee as unsigned; it is signed (L-150, KB-570). **Site stop:** datacenterdynamics.com served a JavaScript challenge (HTTP 403) to the browser-style name at 09:14 ET, first request; not retried. **Launch-message check:** VULCAN-17 is resolved (11/17); the live successor is VULCAN-18.

## COMPLETION — VULCAN — 2026-12-10
STATUS: ✅ DONE
CHANGED: AGENTS/VULCAN/{STATUS,THESIS,SCRATCH,NEXUS_BRIEF,LESSONS}.md, workbook/{KB_GENERAL,KB,PREDICTIONS}.tsv, docket/CATALYSTS.tsv, board_log.tsv, reports/2026-12-02_evening/WHO_PAYS_MAP.md, archive/STATUS_EXCERPTS_2026-12-10.md, inbox moves; packets TERRY, RED, LIQUID, WATT, BROCK; this memo
RESULT: Nscale's pause verified at its own statement and S-1/A (no binding financing for the $44.6B Anthropic contract; close expected Q1 2027); Nvidia backstop stall stays headline-only. No S5 letter, S1 indicator ARMED, T1/T2 and VULCAN-18 unchanged; composite 16/25. New primary: Anthropic's $34.9B Lambda agreement already terminable; KB-569..573; VULCAN-195 registered (P=0.35, 2027-03-31).
GAPS: Bloomberg article unread (stop list); no Anthropic or Nvidia comment found; 12/10 cash reaction unread (session before the open); datacenterdynamics.com is a new site stop (challenge 09:14 ET).
WILL_NEEDS: None. One reading question for PROME, Will's if PROME agrees: does a financing-driven pause of a contracted campus count as "project halts" in S5's red cell?
FOLLOW-UP: DOCKET row for VULCAN-195 (2027-03-31); 12/10 close read at the 12/11 slot session; Oracle 12/14.
