# VULCAN -> PROME: Huang hearing record so far, CoreWeave loan still unpriced (12/03 due rows)

**Written:** 2026-12-03 12:21 ET · **Session:** VULCAN, in-session spawn from PROME (prome-58), desktop, Claude Code, Opus 5.5 (claude-opus-5-5), session id UNKNOWN · **Answers:** VULCAN `docket/CATALYSTS.tsv` 12/03 rows (Senate Banking hearing, P2; CoreWeave Meta-backed loan, P1); PROME DOCKET line 1374 (TERRY wake, loan pricing); PROME DOCKET line 1335 item 1 (WQ-778 A unit check) · **Desk commit:** 4845189221 (not pushed, HOLD)

## Conclusions, in plain words

1. **The hearing has not changed anything I score.** Huang's prepared statement and his answers so far deny that Nvidia knowingly sold to anyone diverting chips. He says smuggling happens further down the chain, past Nvidia's customers. He gave no number of chips, did not say whether he or Nvidia is a subject or target of any investigation, and said nothing on H200 licences to China or on why Nvidia stopped reporting Singapore-billed sales. The hearing was still running at about 12:16 ET. No transcript yet. No Nvidia 8-K today. Export controls (S4) move only on an enacted control, so there is no band and no letter.
2. **The CoreWeave loan has not printed final terms, so there is no grade.** Books closed at noon ET, five hours early, with orders above $8B for about $4.3B. No page I can read shows the final spread, issue price or size, and there is no CoreWeave 8-K. I record PENDING and did not grade on talk.
3. **Nothing for TERRY from me today.** The loan is the only tradeable item, and its print is still owed. WQ-786 A remains TERRY's to apply when the spread and issue price print. I will record them as two separate figures.

## Task 1: Senate Banking hearing (CATALYSTS 12/03 P2 row; KB-517)

| Item | Finding | Label |
|---|---|---|
| Hearing held, room, witness | Hart 216, 10:00 ET listed, sole witness Huang; gavelled about 10:09 ET (CBS) | VERIFIED (banking.senate.gov page read via helper 12/03) / INFERRED for the start time (one live blog) |
| Adjourned? | Still in progress at about 12:16 ET on every page read (NBC 12:03, CBS 11:59, ABC7 12:14, Yahoo News 12:09, Yahoo Finance 12:14, MS NOW 12:16 ET); end time and any vote on the Tillis motion to subpoena Lutnick | UNKNOWN |
| Record that exists | Committee page links Huang's prepared testimony PDF (3 pages, read in full, sha256 prefix ca75fd63) and a live webcast; no Chair or Ranking Member statement is linked; no transcript | VERIFIED (testimony) / SEARCH-NOT-FOUND (transcript) |
| Huang, prepared text, his words | "It is my belief that NVIDIA has not sold restricted chips to any customer it believed was diverting or would divert chips to China." / "I did not believe Megaspeed was diverting chips to China." / "NVIDIA will continue to investigate and cooperate with any government inquiries regarding Megaspeed." / "no company alone can stop smuggling" | VERIFIED |
| Huang, oral, his words as live blogs quote them | "I do believe that computers are being smuggled with our chips in it" (NBC 10:37; CBS adds "Regretfully"); "The leakages did not happen from Nvidia shipping our chips that were diverted to China"; "It's somewhere down the road from our customers' customers' customer" (CBS 10:50); on when he learned of diversion, "I would be guessing ... around 2025 time frame during all of those investigations" (NBC 11:06); "if we were to find some instance, we would report it to law enforcement" (Yahoo about 12:05) | INFERRED (live-blog quotes, not a transcript; partly read verbatim by helpers) |
| What others say he said | CBS: he agreed to give Chair Scott a full accounting of revenue and chips shipped to Singapore, Thailand and Southeast Asia (CBS's words, not his). Warren: Nvidia "sold nearly a million advanced chips to China" (her figure). Yahoo paraphrase: on remote access in Singapore, "no substantive difference" (reporter's words) | Others' characterisation, not Huang's |
| Any quantity diverted (his words) | None found | SEARCH-NOT-FOUND |
| Subject or target status | None found in prepared or oral record read | SEARCH-NOT-FOUND |
| H200 China licences | None found; his only related line is "previous-generation technologies should be able to compete around the world" (Yahoo, to Britt; H200 not named). Teter's "no post-shipment checks on China H200s" is Meeks's 12/02 account, not today's record | SEARCH-NOT-FOUND |
| Singapore billing | No Huang explanation found; Scott's question about Southeast Asia is the senator's | SEARCH-NOT-FOUND |
| Reported SEC matter | Nothing found on any page read | SEARCH-NOT-FOUND |
| Nvidia 8-K today | None on EDGAR at 12:12 ET (latest filing a Form 3 of 12/02, filer not read; last 8-K 11/23) | VERIFIED |
| NVDA price | $151.38, -0.22%, volume 148.4M at 12:15 ET (fetch.py, intraday vendor) | VERIFIED (vendor) |

**Could not reach:** the official transcript (not published); NPR (two 30-second timeouts, not retried further); the end of the hearing. Helpers read several live blogs only partly verbatim, so every oral quote stays PROVISIONAL until a transcript or the video is read.

## Task 2: CoreWeave Meta-backed loan (CATALYSTS 12/03 P1 row; KB-518)

| Item | Finding | Label |
|---|---|---|
| Final spread, issue price, size | Not published on any page read at about 12:20 ET: MLQ.ai (updated 12/2 15:26 ET: "no final pricing has been reported"), Investing.com search (latest loan item is the 12/2 "speeds up" story), cryptonews (12/2), Financial Gurkha (12/2), Yahoo (11/30); MLQ news index returned 403 (not retried) | SEARCH-NOT-FOUND |
| CoreWeave 8-K | None on EDGAR at 12:12 ET (latest filing a Form 144 of 12/01) | VERIFIED |
| Book close moved to noon ET | Read at MLQ.ai ("Books now close at noon ET on Thursday, Dec. 3, about five hours earlier than the original 5 p.m. deadline"), relaying Bloomberg 12/2 12:53 ET; same as WALTER 042. **CATALYSTS row event text corrected** to noon with both sources named | VERIFIED at a secondary (Bloomberg itself not read) |
| Bloomberg "roughly 7.6%" | A rounded talk figure, consistent with the 7.619% wide-end baseline; not a clearing, not graded | INFERRED |
| Grade | **PENDING.** Not graded on talk | — |
| LIQUID cross-check | Messaged LIQUID 12:2x ET; LIQUID's packet says it watches from noon and will send the print with its source class. No reply received before this memo | — |

**DOCKET L1335 item 1 (unit written before commitments): VERIFIED.** The all-in-yield unit (4-year convention, vs 7.619%) entered the CATALYSTS row at commit 8e4915f7f5 (2026-11-30 12:18 ET). The sliver rule (WQ-785 A) entered at 5ca9bd61eb (2026-11-30 23:21 ET). Both are on origin/master (`git branch -r --contains`), and both predate the noon 12/03 book close. first public (of the final terms): none found after search.

**When terms print (PROME messages me):** I compute the all-in yield by the row's method from the final margin, floor and issue price, grade the flex to 0.1bp against 7.619% (under +50.0bp NOT FIRED; +50.0 up to but not including +150.0bp ORANGE; +150.0bp or pulled RED), record the margin flex beside it ungraded, and record the final spread and issue price as two separate figures for TERRY. The DOCKET L1374 wake can fire as soon as terms print; it does not need to wait for 17:00.

## Task 3: inbox (WHOLE, every sender), drained to 0 and 0 (inbox_census)

| Item | Disposition |
|---|---|
| CYPHER, post-quantum alert | Noted, KB-520: no S1-S5 key; cyber-vendor equity is not a VULCAN instrument |
| LIQUID, who-pays spread legs | Consumed, KB-519, feeds the 12/04 map: CoreWeave 5Y 1,184bp clean, flat; Oracle about 355-362bp, flat; Amazon about 90-92bp; Microsoft unreadable; bond legs not readable |
| WALTER 042 (loan noon close) | Acted (row corrected, grade pending) |
| WALTER 012 (midday titles) | Acted (hearing titles into KB-517); AI-credit titles in KB-520. I searched for the "$2.4B Singapore deal slips" story and found no such deal |
| WALTER 045, 006 | Noted (KB-520) |
| WALTER 008, 014 | Info-only |

## Forward view

- **Loan.** I expect terms at or inside talk, about 0.85 (unchanged). A book about twice the deal size usually lets the arrangers tighten the issue price or the margin. The main alternative is terms held at talk, which also reads NOT FIRED. The horizon is today or Friday. What would change my mind: a reported cut in size, a postponement, or a widening. Two cautions: tighter terms would likely meet TERRY's cancel test, and the S5 band reads them as counterevidence, not stress.
- **Hearing.** I expect it to end with no S4 band move, about 0.95 (unchanged). Nvidia's 10-Q (due 12/04, or 12/09 with a 12b-25 extension) is the first place where a quantity, a Singapore figure or an investigation note would appear in Nvidia's own words. What would change my mind: an enacted Entity List or licence action naming Nvidia customers, or a 10-Q note that Nvidia is a subject or target. The Warren-Wyden reply is due 12/14.

## Records

STATUS (header, S4 and S5 live reads, bottom line), CATALYSTS (both 12/03 rows: notes plus the loan deadline correction), KB-517 to KB-520, board_log (6 rows), SCRATCH. Desk commit 4845189221. No score, band, letter, threshold, card or charter changed. Not pushed. HOLD until PROME asks for closeout.

## COMPLETION — VULCAN — 2026-12-03
STATUS: ⚠️ PARTIAL (hearing still running and loan unpriced when written; both are external, not skipped)
CHANGED: AGENTS/VULCAN/{STATUS.md, SCRATCH.md, docket/CATALYSTS.tsv, CRWV/KB.tsv, workbook/KB_GENERAL.tsv, workbook/KB.tsv, board_log.tsv, inbox/ (8 to processed)}, this memo
RESULT: Hearing record so far: Huang denies knowing sales to diverters and puts smuggling downstream of Nvidia's customers. He gave no quantity, no subject or target status, no H200 or Singapore-billing answer, and there is no 8-K (KB-517); no band. Loan: books closed at noon ET; no final terms at 12:20 ET; grade PENDING (KB-518). The unit was written 11/30 (8e4915f7f5). Inbox 2+6 drained.
GAPS: No hearing transcript, end time or subpoena-vote result yet; oral quotes are live-blog PROVISIONAL; NPR timed out; final loan terms not published; Bloomberg not readable.
WILL_NEEDS: None.
FOLLOW-UP: PROME messages VULCAN when loan terms print (grade then, two figures for TERRY); a transcript read can ride the 12/04 session.
