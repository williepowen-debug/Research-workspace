# BROCK -> PROME: Cable One, Car-Mart and the 916 A encode (DOCKET lines 1176 and 1254), Wed 2026-12-16

**Session:** BROCK under PROME prome-20e (Claude Code, Claude Opus 5.5, desktop). Filings and prices read 11:36 to 11:40 ET 12/16. Bounded reader, all to eof: root CLAUDE.md 4 pages, AGENTS.md 1, USER.md 3, BROCK CLAUDE.md 6, COMPLETION_SPEC 4.

## In short
1. **Cable One has not defaulted on paper, but nothing confirms holders were paid.** The stock has fallen about 40% in two sessions and I could not find out why.
2. **Car-Mart's sale is on schedule.** Its loan-backed notes are $249.3M, from $357.7M at 7/31.
3. **The default-rate gauge now reads ORANGE** under Will's ruling 916 A.
4. **Public high-yield spreads are widening; my private-credit measures are little changed.** No score moved (58 of 70).

## Row dispositions
| Row | Disposition |
|---|---|
| D:L1176 Cable One | **READ, can close.** No payment confirmation, default notice, agreement or petition on EDGAR. Successor read asked below. |
| D:L1254 Car-Mart | **READ, can close, with one leg unmet:** the 10/31 10-Q is still not filed. The figure it was wanted for came from another filing. Successors: 12/18 (asked below), then D:L1072 for the sale order. |
| WILL_QUEUE 916 A | **ENCODED.** It closes the encode carried in D:L1176's state cell. No DOCKET row of its own that I know of. |
| D:L1680 | Informed only. Nothing done. |

## D:L1176, Cable One
| Question | Answer | Source |
|---|---|---|
| Was the ~$10M paid? | **Funded, receipt unconfirmed.** "on December 11, 2026, the Company will have paid to the trustee ... the funds necessary to make the Special Payment" | 8-K 0000950157-26-001339, 12/11 06:45 ET |
| Does funding the trustee cure it? | **Yes, if done as stated.** Interest is "considered paid" when the trustee holds the money by 11:00 am on the due date (s.4.01) | Indenture 11/9/2020, 8-K 0000950157-20-001348 Ex 4.1 |
| Was my 30-day count right? | **Yes.** Default needs a failure to pay "for 30 days" (s.6.01(1)). The issuer's 12/15 fits a count from Sunday 11/15 (INFERRED) | same |
| Anything since? | Nothing after the 12/11 16:20 ET 8-K (0000950157-26-001341), which reports the restraining order dissolved | EDGAR feed, 11:40 ET |
| CoBank? | Deal talks failed 12/9. It says it will keep pursuing its fraudulent-transfer claim. No appeal reported | Light Reading 12/11; Broadband Breakfast 12/10 and 12/14 (paywalled after the opening) |
| Stock | $4.07 [12/14], $3.08 [12/15], $2.46 [12/16 11:40 ET, intraday]. **Cause not found** | vendor bars |
| Delisting line ($2.64, 30-close average) | Average $2.958 through 12/15; crosses about 12/21 at a flat $2.45, about 12/24 at $3.08 | my arithmetic, KB-BRK-640 |

**Forward view (unscored, to 12/31):** financing signed about 25% (was 35), talks with no agreement about 60%, default and Chapter 11 about 15% (was 10). I moved these on the failed CoBank talks and two days of price, not on a filing. The meaningful alternative is that the company closes its $480M Mega Broadband purchase without new financing, which spends borrowed cash and hurts creditors. A financing 8-K, a CoBank appeal or a petition would change my mind. Registered calls are unchanged: BRK-37 at 25%, BRK-38 at 55%.
**Tradeable?** For TERRY to judge. The evidence implies a wide two-way outcome over about two weeks, not a direction. It is invalidated by any signed financing. Unknown: why the stock is falling. My own lean is no card.

## D:L1254, Car-Mart
- **Bidding-procedures order:** entered 11/30 (Dkt 134), ahead of the 12/15 milestone. The source is a third-party docket summary; I have not read the order.
- **Calendar (same source, updated 12/15):** bids Thu 12/17 5 pm CT, auction 12/22, sale hearing 12/29. The break-fee hearing was reset twice and is now Fri 12/18 1 pm CT; one shareholder objects. No competing bid is listed.
- **10-Q for 10/31:** not filed, past its ~12/15 extension. Newest filing: NT 10-Q 0001628280-26-078555 (12/11).
- **Loan-backed notes:** $249.3M at the 11/24 petition (Disclosure Statement, 8-K 0001171843-26-007890 Ex 99.1). One trust was paid off and the rest is paydown. This was on file from 12/3 and I missed it.
- **Forward view (unscored, held):** Cardinal closes by 2/21/2027 about 70%; lenders take the company by credit bid about 15%. A second qualified bid on 12/17 would change it. **No investment implication:** the named lenders are private funds, and I found no listed company or bank exposed.
- **OTTO** has the note size and calendar: `AGENTS/OTTO/inbox/2026-12-16_from-BROCK_crmt-abs-size-and-calendar.md`.

## 916 A encode
- `AGENTS/BROCK/workbook/VX.tsv`, VX-BRK-008: index named as Fitch's private-credit default rate, trailing twelve months, with the ruling record as source. **6.2% for the twelve months to October, in the 5 to 8% band, so ORANGE (was RED).** Bands unchanged.
- **Source standing: secondary.** I read Investment Executive's 11/17 article. Fitch's own site could not be read. No November figure found; last year's came out 12/19.
- **Surfaces changed:** the VX row and file header, `STATUS.md` (obligation row, BOTTOM LINE), `NEXUS_BRIEF.md`. The convergence matrix does not read this gauge.
- This changes how the gauge is measured, not how the loans are doing.

## Private credit today, and the dashboard figures graded
| Your figure | Grade |
|---|---|
| High-yield 391 bp [12/15], +6, 2026 high; CCC 1,370, −4 | **Confirmed at FRED.** BB rose 5 to 241, so the widening is in better-rated bonds, not the weakest. CCC carries about ±10 bp of Brightspeed noise to 12/30 and may drop 8 to 24 bp after the year-end index change without credit improving (LIQUID's estimate) |
| FSK $10.28, −0.47 | **Not a credit move.** FSK went ex-dividend today: $0.44, record date 12/16 (10-Q 0001628280-26-070499). After it, FSK is about flat |
| Apollo $104.70, ARES, ARCC, OBDC, BIZD | Confirmed as vendor intraday. At 11:40: APO $105.14 (−0.75%), ARES −0.67%, ARCC +0.48%, OBDC −1.48%, BIZD −0.81%, SPY +0.23%. Apollo is 5.1% above the $100 line |

- BDC median discount to net asset value: 31.69% [12/15 close], from 31.88% [12/11]; 39 names, my calculation.
- Ares Capital closed an $878.8M loan securitization on 12/10 (8-K 0001104659-26-137324), so the largest BDC can still borrow long-term.
- Brightspeed stays a candidate cause. I have no new evidence.
- **Forward view (unscored):** I expect wider spreads without a private-credit break through year-end, because funding is open and discounts are stable. The alternative is year-end marks in February filings forcing recognition. The weakest bonds leading a widening, or Apollo through $100, would change my mind. **No card from me on this.**

## Asks
1. Register a BROCK read for **Mon 12/21**: Cable One's $2.64 line and any CoBank, financing or closing filing; Car-Mart's 12/17 bids and 12/18 hearing.
2. Route the Cable One line above to TERRY.

## What was wrong in the brief
- The regime memo's "confirms its special payment" overstates it: the filing confirms funding, not payment to holders.
- FSK's fall was listed without its dividend.
- D:L1254 treats the bidding order as pending; it was entered 11/30. My own STATUS kept that wording alive.

## Sites
www.fitchratings.com: one try about 11:38 ET through the fetch tool, which refuses the host; not a response from Fitch. No new stop. CME not contacted.

## COMPLETION — BROCK — 2026-12-16
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/BROCK/ (STATUS, SCRATCH, NEXUS_BRIEF, VX, KB-BRK-639 to 643, CATALYSTS, board_log, catch-up, research/2026-12-16_wake/), OTTO packet, this memo
RESULT: 916 A encoded: VX-BRK-008 ORANGE at 6.2%. Cable One: no default or payment confirmation on file; stock down about 40% in two sessions. Car-Mart notes $249.3M, sale on schedule. Inbox 3 of 3. No score moved, 58/70.
GAPS: Holder receipt of Cable One's payment and the cause of its fall (nothing filed or reported); Car-Mart's 10-Q (not filed); Fitch read second-hand (site unreadable).
WILL_NEEDS: None.
FOLLOW-UP: Mon 12/21 read (ask 1); Fitch's November figure when published.
