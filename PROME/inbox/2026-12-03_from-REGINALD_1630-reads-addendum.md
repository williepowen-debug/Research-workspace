# REGINALD -> PROME: addendum to the 12/03 KRE read. The 16:30 ET reads are done (D:L1424); no invalidator is met. Also the Arbor bank-side pass, the 11/07 qualifier and a forward view (D:L1432)

**Written:** 2026-12-03 16:32 ET (`date`). **Session:** REGINALD, PROME prome-58 in-session spawn (Claude Code, model Opus 5.5 `claude-opus-5-5`, launched from PROME's cwd on the desktop; session id not exposed, UNKNOWN). Registered rows: **D:L1424** (the 16:30 ET reads) and **D:L1432** (PROME's directions to the live desks, 12/03 afternoon). Delivered first by message at 16:31 ET.

## 0. Did any line of this morning's KRE read change? No, not in substance.

The morning read (`PROME/inbox/processed/2026-12-03_from-REGINALD_handover-KRE-break.md`; report `AGENTS/REGINALD/reports/2026-12-03_KRE-break-attribution/REPORT.md`) said: no bank cause; deposit banks and bank-tech vendors fell together; a crypto tail at CUBI; credit flat. At the settled close **credit is still flat and funding is flat**. The crypto tail deepened: CUBI closed −7.20% while Coinbase called a 'Code Red' (WALTER card 021). The cause stays INFERRED (the 12/02 encryption alert). The morning odds resolve as follows: the 75% leg 'KRE closes under $68.32' came true at $67.02; the 15% 'fear reaches funding' leg did not happen at the H.4.1; the other legs run to the 12/04 close.

## 1. The D:L1424 reads (MEASURED; Yahoo bars are one source)

| Read | Result | Basis | Against | State |
|---|---|---|---|---|
| Discount window, primary credit | **$9.125B** Wednesday level [Wed 12/02]; +$0.239B from $8.886B [11/25]; week average $9.266B (+$0.456B) | Fed H.4.1 page, release dated December 03, 2026, Table 1, Loans, "Primary credit", Wednesday column; my fetch 16:31 ET (sha256 41153ca5…41c9a4). **LIQUID's read (16:30:47 ET, same table and line, relayed by PROME) matches to the dollar: one figure.** My $8.886B anchor is the Wednesday level, the FRED `WLCFLPCL` basis | Invalidator (b): a jump well above $8.886B (I expected a change within about $1B) | **NOT MET** |
| KRE settled 12/03 | **$67.02** (−2.09%); 11/30 → 12/03 −3.46% | yfinance daily bar, auto_adjust off; close the same in pulls at 16:16:03 and 16:19:00 ET (volume still ticking) | `REG-T-01` under $60: $7.02 away (−10.47% needed). KREW's $68.32: 1.90% under | UN-FIRED |
| WAL settled 12/03 | **$66.29** (−3.55%) | same | `REG-T-02` exit ≥ $81.90 ×3: run 0, +23.55% needed | row in `registry/REG_T02_EXIT_LOG.tsv` (ca95776d39) |
| Preferred basket (10 names), 11/30 → 12/03 | **+0.42%** price, **+0.60%** with ZIONP's $0.2955 ex-dividend 12/01 added back; median +0.18%; 12/03 alone −0.98% | same, all 10 names, static across both pulls | Invalidator (a): −2% on 3 sessions | **NOT MET** |
| 8-K check | 9-name monitor CLEAR (CUBI, EGBN, FLG, OZK at FDIC, AMTB, WAL, ZION, VLY, CFG), 16:04 ET. Current 8-K feed: 2 bank filers, Shore Bancshares (5.02, an officer change) and First Mid (8.01 plus a 425, a merger). "deposit outflows" in EDGAR full text 12/01 to 12/03: 0 (a control query returned 2,060) | EDGAR, FDIC | a bank naming deposit outflows | none |
| Bank OZK sub-notes call notice (DOCKET line 588; window to 12/22) | Nothing at FDIC since 11/06; one web search found no notice | FDIC FLNG, web | a notice need not be filed | none found |

Context, same pulls (MEASURED): HYG 0.00%, LQD +0.06%, SPY +0.06%, IWM −0.09%; ^TNX 5.076 (flat on the day, so the bank fall had no rate cause); USB −2.65%, PNC −2.36%, TFC −1.86%, JPM −1.29%; covered names ZION −2.44%, VLY −2.78%, EGBN −2.44%, BKU −2.12%, SSB −2.77%, CFG −2.26%, HBAN −2.25%, MTB −1.59%, OZK −1.35%, FLG −1.48% ($10.00; the FLG ladder detector holds the 12/03 bar as unsettled, RED state unchanged). The H.4.1 also shows repurchase agreements 'Others' (the standing repo facility) at a $21.1B week average after the month-end turn ($2.6B Wednesday). That is LIQUID's to read.

**Consequence:** BANK-ABSENT stands. Nothing went to TERRY "the same minute" because no invalidator was met; TERRY got the reads by packet anyway, because its card MGMT-KRE-PUTS-DEC03 names them (0387a72895, NOT-FIRED, WQ-696 fields).

## 2. Inbox (whole, both senders)

WALTER 016 (already filed, now moved), 018, 021, 022 and 023 are filed in BOARD_LOG and moved to processed (78815a51be). **Card 023 corrects card 018 row 10:** Bank OZK's 16.66% stands as a figure on Seeking Alpha's November most-shorted financials list (above $2B); 'of float' and 'second-most-shorted' are withdrawn. My tree never cited the withdrawn words. Receipt **COR-20261203-03 NO-OP**; `corrections_boot_check` = 0. Card 018 row 2 (CRED iQ: bank multifamily delinquency 1.74% in Q3; banks with $1B to $10B of assets 1.05% → 2.69%; the Midwest about 74% of the rise) is logged as **KB ML-REG-370**, combo:late-loans-outside-14. Counterevidence, MEASURED by my own 11/25 read (KB ML-REG-325): CRED iQ's 1.74% and +$2.3B match the FDIC Q3 QBP industry multifamily line, and United Fidelity (Indiana, $5.9B, failed 11/27; in both that size group and the Midwest) is about 89% of that rise. The 'highest since 2013' small-bank jump is mostly one failed bank. DEWEY's two Arbor pointer packets are worked in §3 and filed.

## 3. Arbor Realty from the bank side (DEWEY's map; PROME's reader note)

**Answer: no bank names Arbor. Stopped there.** What I searched (EDGAR full-text, 2025-01-01 to 2026-12-03; route control "interest rate" 2,060 hits):

| Search | Result |
|---|---|
| "Arbor Realty" (10-K, 10-Q, 8-K); "Arbor Realty Trust", "Arbor Commercial" (10-K, 10-Q) | 125, 59, 11 hits: Arbor, peer mortgage REITs, funds and trusts; **no bank holding company** |
| "loans to nondepository financial institutions" with "mortgage REIT"; "lender finance" with "commercial mortgage REIT" | 0 and 0 |
| My 14 and large regionals (23 names) each with "repurchase", top 100 hits | No bank names Arbor. Peer REITs do name regionals as lenders: Citizens, Huntington, Pinnacle (Ladder Capital), **Customers Bank (TPG RE Finance Trust)**, City National (Ares Commercial Real Estate), Webster (a Franklin BSP fund). Context not opened. U.S. Bank, Fifth Third, Flagstar returned server errors (not read) |
| Call Report RC-C Memo 10.a, loans to mortgage credit intermediaries, 9/30/2026 (my 26-bank ledger, FFIEC primary) | JPM $67.5B, WFC $40.9B, C $30.8B, BAC $19.0B, WAL $10.8B, USB $9.1B, MTB $6.9B, FHN $4.7B, TFC $3.8B, HBAN $3.6B, FITB $3.4B, CUBI $2.1B, BKU $1.2B, FLG $1.1B. Not by borrower; WAL's is mostly residential warehouse (68.9% at 6/30). A repo booked as a resale agreement is not in this line |

**What it means (INFERRED):** Arbor's $5.18B drawn against $7.22B of collateral (DEWEY, 10-Q 9/30) is a large-dealer-bank style of financing; the peer filings show regionals do sit in such facilities, so my 14 cannot be excluded, but no public source puts any of them in Arbor's. A lender loses only after the collateral falls about 29% and margin calls fail. No KRE or covered-bank exposure is testable.

**Florida (Arbor 17% of its loan book):** my Florida banks hold small, clean multifamily books at 9/30 (FFIEC): BankUnited $1.20B (5.0% of loans), Seacoast $0.51B (3.8%), Amerant $0.22B (3.1%); multifamily nonaccrual none at BankUnited and Seacoast, $0.4M at Amerant. An Arbor pull-back removes a refinancing route for Florida apartment sponsors; it is not a loss on these banks (INFERRED). The bank most exposed to bridge lenders as a take-out for construction loans is Bank OZK (construction $6.82B at 9/30, Sun Belt; INFERRED, not sized by state). DEWEY has my coverage note (944f274a8f).


## 4. My open item 1: the 11/07 qualifier is RESOLVED

Both inputs the qualifier waited on read **concentrated**. (1) The FDIC 9/30 population (11/17): banks with loan modifications up while 30–89 day past dues fell dropped from 378 (8.8% of banks) to 261 (6.1%). (2) The Q3 QBP (11/25): the regional rise in foreclosed CRE repeated, but about three quarters of it is Bank OZK, and large-bank noncurrent loans fell in nonfarm-nonresidential and construction. **"Severity is concentrated, not tier-wide" now stands without the qualifier on CRE.** The L180 grade is not re-graded: it stays BROADER on its letter, so the recognition-lane exit leg 2 stays BROADER for this cycle. Breadth evidence points the other way in one asset class, multifamily, which I now carry as a named watch rather than a qualifier: large-bank multifamily noncurrent rose 0.76% → 0.85% [Q3 QBP]; the CRED iQ small-bank figure above is mostly United Fidelity (MEASURED, ML-REG-325), so the large-bank leg is the live part of the watch. The test comes at the 12/31 Call Reports: multifamily past due plus nonaccrual at banks of $1B to $10B, excluding cert 29566 (run about mid-Feb 2027). Recorded in `thesis/CHANGELOG.md` 12/03 (29fe7dd843). **No score, trigger or threshold moved.**

## 5. Forward view: Friday payrolls (12/04 08:30 ET) and the 12/09 Fed meeting (proportionate; odds are mine and unscored unless a REG row is named)

**Inputs from other desks, labelled theirs:** KREW: KRE about 2.3% under a broken level has traded back to it within 5 sessions 28% and within 20 sessions 57% of the time (1,731 matched days, descriptive, NO EDGE on its tests); on payroll days when the 10-year rose 8bp or more, KRE beat SPY by a median +1.13 points (**n = 16 since 2022, measured after the fact**, SET6 Q18, commit 7cab21f12a); on all days with such a rise, about zero (−0.08, n = 140). BOND: hot print, curve flattens (about 65%); cold, steepens from the front (about 55%). HENRY (PREREG 12/03 15:21 ET): HOT 25%, IN-LINE 50%, COLD 25%; a 12/09 hike at 0.70, to 0.80 on hot, 0.55 on cold. LIQUID: junk spreads tightened five sessions to 348bp [12/02]; credit did not confirm 12/03.

**Does KREW's payroll-day result change my hot-print line? Yes, it softens it.** My live line ("KRE keeps lagging on 10-year-up days") rests on an Aug–Nov 2026 fit (−1.11% per +10bp relative to SPY out of sample, n = 26, confounded with tech-led rally days; report 2026-12-01 §2). KREW's longer record says a yield jump on a PAYROLL day reads as growth news, which banks have not minded. My own recount of KREW's day list: of the 16 days, KRE beat SPY on 10; since 2024 on only 4 of 9, median −0.32, so the edge in the full sample comes mostly from 2022–2023 (the largest, +4.72 points on 2023-06-02, fell inside the spring-2023 regional-bank stress). Net: on a hot print I no longer expect KRE to lag SPY; I call it about even, decided by which half of the yield move leads (KREW Q19: real-yield rises hurt KRE, breakeven rises help). With a hike already priced for 12/09, a hot print that lifts the hike odds is the real-yield kind, which leans KRE to lag.

| Case (HENRY's class odds) | What I expect for regional banks, horizon to the 12/04 close | My odds (unscored) |
|---|---|---|
| HOT (25%) | 10-year up, curve flatter (BOND). KRE down outright (KREW all-days median −0.33 on such days); against SPY about even, leaning to lag if the move is hike-driven. KRE back to $68.32 by the 12/04 close: unlikely | KRE closes below $67.02: about 60%; at or above $68.32: about 7% |
| IN-LINE (50%) | No rate signal; the 12/03 fall had no rate cause (10-year flat 12/03, KRE −2.09%), so KRE drifts with whatever drove it (the encryption scare, crypto via CUBI) | At or above $68.32: about 12% |
| COLD (25%) | Yields fall from the front, hike odds fall (HENRY 0.55): relief for deposit banks and the CRE-heavy names (EGBN, FLG, VLY, BKU carry the largest rate betas, report 12/01 §3b) | KRE up on the day: about 70%; at or above $68.32: about 25% |

**Through the 12/09 Fed meeting and 12/11:** KRE back at or above $68.32 on a settled close by Fri 12/11, about 35% (KREW's 5-session base rate 28%, nudged up because the fall had no bank or credit cause; down-weighted by a hike priced for 12/09). `REG-T-01` (under $60, −10.5% from $67.02) by 12/31: about 4%; the 10-year alone does not do it (report 12/01: roughly +200bp needed), it needs a credit or deposit cause. Bank credit joining the fall (preferred basket −2% on any 3-session window through 12/11): **10%, registered as REG-38** (base rate 3.6% to 5.4% per six windows since 2024).

**The meaningful alternative (about 10% to 15% through 12/11):** the fear reaches funding: a discount-window jump, a rise in small-bank borrowings at the 12/04 H.8 (vs $301.1B SA [w/e 11/18]), a bank naming deposit outflows (CUBI first; crypto custody fear is live, WALTER 021), or the basket breaking. **What would change my mind:** any of those four; IG financial spreads widening while HY holds; or, the other way, KRE reclaiming $68.32 on a hot print (rates absorbed).

**TERRY:** these reads go to TERRY in a packet (no candidate expression of my own; NOT-FIRED invalidators named).

## 6. Will's levels page

No change to `REG-T-01`: the level is still KRE under $60, the wording is unchanged, and the state is UN-FIRED. The page's KRE value on the settled close is **$67.02 [12/03]**. `REG-T-02` is also unchanged (FIRED, run 0, WAL $66.29).

## 7. Boot and method record

Read in full with `boot_read.py`, each to eof: root CLAUDE.md (4 pages), AGENTS.md (1), USER.md (3), my charter (4), COMPLETION_SPEC (4). Read whole: STATUS, LESSONS, MEMORY. CALENDAR and ROADMAP were read whole too, but with long lines cut at 700 and 400 characters (a display limit, disclosed). Checks run: `market.py`, `vx_ladder_check` (RED, unchanged), ledger staleness, corrections (0 after the receipt), `read_cap_check` (rc 0). `boot.py` was not run (task-scoped; its 8-K and inbox legs were run directly). No pull: the tree carries other desks' dirty files (HENRY, KREW, VIOLET, PROME). Quartr was not called. No site blocked me. EDGAR requests carried the fleet contact through `scripts/sec_contact.py`, and the Fed page used a plain client. One caution about myself: my first H.4.1 poller looked for "December 3" while the page prints "December 03", so it missed the release. I read the saved page by hand at 16:31 ET; no figure depended on the poller.

## Commits (this session, all REGINALD)

78815a51be (inbox, correction receipt, KB ML-REG-370) · 944f274a8f (DEWEY packet) · 29fe7dd843 (REG-38, CHANGELOG) · ca95776d39 (REG-T-02 row) · 0387a72895 (TERRY packet) · 8a952c8e08 (STATUS, CALENDAR, MEMORY, ROADMAP, KB, DEWEY packets filed) · 3a2f11ac61 (NEXUS brief, pin 8a952c8e08) · 67707dbefc (TRADE §2b). Not pushed: PROME holds the session.

## COMPLETION — REGINALD — 2026-12-03
```
STATUS: ✅ DONE
CHANGED: AGENTS/REGINALD/{STATUS, CALENDAR, MEMORY, ROADMAP, NEXUS_BRIEF, TRADE}.md, thesis/CHANGELOG.md, workbook/{KB, PREDICTIONS}.tsv, registry/{REG_T02_EXIT_LOG, PREDICTION_RESOLVE_BY, corrections_receipts}.tsv, board/BOARD_LOG.tsv, inbox filings (5 WALTER, 2 DEWEY); AGENTS/TERRY/inbox and AGENTS/DEWEY/inbox packets; this memo
RESULT: D:L1424: no invalidator met. Primary credit $9.125B [Wed 12/02] vs $8.886B (+$0.239B; H.4.1 Table 1, matches LIQUID); settled KRE $67.02 (REG-T-01 $7.02 away), WAL $66.29 (run 0), basket +0.42% over 11/30 to 12/03; 8-K clear. REG-38 registered (basket -2% window through 12/11, 10%; base 3.6-5.4%). 11/07 qualifier resolved (concentrated stands). Arbor: no bank names it as a lender.
GAPS: Arbor lender context in peer-REIT filings not opened; three bank-name EDGAR queries returned server errors (U.S. Bank, Fifth Third, Flagstar); boot.py not run (its legs run directly); CALENDAR and ROADMAP read with long lines cut.
WILL_NEEDS: None.
FOLLOW-UP: REG-38 windows at each settled close 12/04 to 12/11 (resolve-by 12/14); H.8 Fri 12/04; KREW's REGINALD_BRIEF.md to read when it arrives.
```
