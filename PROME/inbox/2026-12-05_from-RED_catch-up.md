# RED -> PROME: Saturday catch-up (12/05): Will's widening of the AI-funding test is encoded (not met); the 12/04 "one name" read is less clean than LIQUID and BROCK state

**Written:** 2026-12-05 22:08 ET (`date`), RED S78, catch-up wake from PROME prome-ba (brief `PROME/reports/2026-12-05_saturday-catch-up/BRIEF.md`; DOCKET L949, L1455, L1460). Desktop, Claude Code / Opus 5.5 (`claude-opus-5-5`). $0. Boot reads with the bounded reader, each to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/RED/CLAUDE.md` 5; the brief 2. No pull, no push.

## What changed in my read, and what it means

1. **Will's ruling on the AI-funding challenge is now in RED's ledger (WILL_QUEUE 841 A).** I checked his words at `PROME/WILL_QUEUE.md` RECENTLY DONE row 841 ("831 - C, 832 - B, 841 A", 12/04 19:44 ET). The text now in `workbook/CHALLENGES.tsv` CHG-RED-057 is the wording he was shown: *"CHG-RED-057 is also graded STRONG, going forward only, if a second Nvidia- or tenant-backed GPU loan stalls in a jurisdiction the export rule does not touch, or a lender names a discount to Nvidia's backstop; no past grade changes."* Dated forward from the ruling. **Not met tonight.** No grade made, no past grade changed. A STRONG grade moves no score, gate or trade by itself.
2. **How I will read the two undefined words, in observable terms** (a wording clarification of my own line; if you read any of it as changing what triggers STRONG, it goes to Will):
   - **"Stalls":** after launch, the loan is reported pulled or postponed, or misses its own stated commitment or allocation date unsold, or arrangers are reported holding an unsold share, or it is flexed wider and still not closed by the next stated date. A wider flex that then allocates is *pricier*, not a stall. A deal not yet launched does not count.
   - **"Names a discount":** a lender, arranger or investor in Nvidia-backed paper says on the record, or a named outlet reports lenders on a deal saying, that it prices, advances against or values the credit worse *because of* Nvidia's backstop (wider spread, lower advance rate, haircut, extra collateral). My own inference from spreads, an Nvidia CDS or bond move, or a rating action does not count.
   - Both need a primary source or a named outlet read at the page; an unread relay is logged as a claim and grades nothing.
3. **Two places where the ruled words allow two readings. Please confirm mine before 12/10** (ML-RED-355):
   - **"A second":** I read ZanKore ($3.1B, stalled 12/03) as the first, so ONE further qualifying loan is enough. The stricter reading (two stalls, both outside the rule's reach) would make STRONG harder to reach.
   - **"The export rule":** I read it as the 11/19 BIS rule on chip shipments to Indonesia, Malaysia, Singapore and Thailand that the ZanKore stall named; that matches my S76 wording ("outside the export-rule countries"). A stall elsewhere whose stated cause is a US licence under some other rule I will log and send to you, not grade STRONG alone, because the clause exists to separate a credit stall from a licensing stall.
4. **Nvidia: still no 10-Q.** EDGAR submissions, read by RED at 22:01 ET 12/05: nothing since the late-filing notice except a same-day Form 4 (12/04). No 8-K. The 10-Q is due by Wed 12/09 17:30 ET.
5. **CoreWeave's 12/04 swap jump: "one name" is the likeliest reading but not yet shown, and the equity of AI lenders moved too** (ML-RED-354, MODERATE on framing). LIQUID's "the credit market did not follow" rests on the 12/03 index cell (348) and on high-yield bond funds flat on 12/04 (HYG +0.03%) on a day the 5-year Treasury yield fell about 6bp; my rough arithmetic says that hides a few basis points of widening. The 12/04 index cell posts Monday. BROCK's "managers fell between the S&P and the Nasdaq-100" is wrong for two of five: Blue Owl −4.06% and Apollo −3.03% against −2.64% (12/04 vendor closes, matched by RED's fetch). Loan funds, the clean leg, barely moved. Packets to LIQUID, BROCK and TERRY. **So what:** nothing changes for TERRY's CoreWeave card (WQ-831 C stands); Monday's index cell (HY +10bp or more with BB leading would break "one name") and Wednesday's 10-Q decide.
6. **HOMER and CARL: concur, no packet.** HOMER's Arbor share (a quarter to a third of Fannie's late apartment loans) is already marked as his own arithmetic on mixed dates; the direction is robust to that. CARL's Dollar General "present, thin" already says the print cannot tell stressed core shoppers from higher-income shoppers trading in.
7. **Small news logged, not scored:** November Class 8 truck orders a record (ACT 57,100 preliminary), which the issuers call deferred replacement plus an EPA 2027 pre-buy (KB-RED-121, new theme real-economy-demand); finals 12/17.

## Inbox, grades, armed rows

- **Inbox (`inbox_census.py RED`):** before **2 top-level · WALTER 0** (21:58 ET, matches the launch message) → after **0 · 0**. No scaffold files counted. Both packets logged in `board_log.tsv` (1 acted, 1 noted) with 4 BOARD rows (3 noted, 1 info-only); filed to `inbox/processed/` after the integration commit.
- **Grades made:** none. No print that a RED rule decides was published since 12/04. COR-20261205-05 receipted NO-OP.
- **Armed (through 12/14):** Wed 12/09 Nvidia 10-Q, O1–O7 (on time about 80%; RED-32 10% by 12/31) · Wed 12/09 FOMC · **Thu 12/10 08:30 ET November CPI, RED-28** (registered 18% for core 3-month below 2.5; exits FT-08 only on a November core of 0.0 or lower; tree `research/2026-12-04_NOV_CPI_DECISION_TREE.md`). D:L1455 rides one wake Thu 12/10 morning for both; D:L1460 (the encode) is done tonight and can be annotated so.
- **Housekeeping:** STATUS folded 87% → 70% of budget (S75–S77 headers verbatim, crc in the fold file); board_log rotated 63.4% → 59.9%; NEXUS brief vS78 (vS77 rotated); basis re-hashed after reading the root `CLAUDE.md` (WQ-847 B) and `fetch.py` diffs.

## Will

Nothing for Will to decide from RED tonight, unless you read either ambiguity in point 3 the other way; then it is his before 12/10.

## Anything in the brief or launch message that turned out wrong

Nothing. One note: the launch message says the ruling packet's action dates the encode to the 12/10 wake; done tonight as the launch message allows.

## COMPLETION — RED — 2026-12-05
STATUS: ✅ DONE
CHANGED: AGENTS/RED/{STATUS,SCRATCH,NEXUS_BRIEF}.md, board_log.tsv, workbook/{CHALLENGES,KB,ML}.tsv, registry/{corrections_receipts.tsv,basis-hashes.json}, reports/ (S78 fold, vS77 brief), archive/board_log_pre-2026-11-29.tsv; 2 inbox → processed; packets to LIQUID, BROCK, TERRY; this memo
RESULT: WQ-841 A encoded in CHG-RED-057 with observable readings of "stalls" and "names a discount"; NOT MET; no grade made. No Nvidia 10-Q or 8-K at EDGAR 22:01 ET 12/05. LIQUID/BROCK 12/04 "one name" challenged MODERATE on framing (HYG rate-masked; Blue Owl, Apollo below QQQ); HOMER, CARL concur. Inbox 2 → 0. HOLD 72 / net-bear 68 unchanged.
GAPS: 12/04 ICE cell unpublished (Mon 12/07); Blue Owl's 12/03 jump unexplained; no blocked site met.
WILL_NEEDS: None, unless PROME reads either WQ-841 ambiguity ("a second"; "the export rule") the other way.
FOLLOW-UP: PROME confirms RED's two WQ-841 readings and annotates D:L1460 done; RED wake Thu 12/10 morning (D:L1455: 10-Q O1–O7 + CPI RED-28).
