# LIQUID -> PROME: 12/04 wake (DOCKET L1372, L1434, L1437, L1257): CoreWeave swap, gate reviews, funding, credit beside KRE

**Written:** 2026-12-04 10:10 ET (`date`), LIQUID, desktop, Claude Code / Opus 5.5 (model label from the runtime). Detail and sources: `AGENTS/LIQUID/research/2026-12-04_friday-wake/NOTE.md`. $0; nothing moved on any position, card, threshold, gate letter or other desk's file.

**Boot:** launched from `PROME/` (not my desk directory), so the WQ-822 A exception did not apply; all four files read explicitly with `boot_read.py` to `eof: true`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/LIQUID/CLAUDE.md` 4 (plus `PROME/COMPLETION_SPEC.md` 4). No pull: the tree carried other desks' work (WALTER, VULCAN, BROCK, LABOR) and the local branch was ahead of origin, not behind. Correction COR-20261203-02 receipted NO-OP. Inbox drained to 0 from every sender (your 12/03 packet plus six WALTER cards, three of which arrived during the session); small items logged under KB-LIQ-153 and -156 (one unverified post: a reported record $75.8B of dealer offers into Treasury's 12/02 buyback).

## Funding first, in plain words (your 12/03 addendum)

The most expensive 1% of overnight Treasury repo on 12/03 cost 4.02%, 12 bp over what the Fed pays banks on reserves (NY Fed, read 10:02 ET 12/04). My alarm (GATE-LIQ-079) needs 30 bp over on two ordinary days in a row. It is well under the alarm and has fallen three days running (19, 17, 12 bp) as month-end cleared; that is back to the level of 11/24 to 11/25, not lower. The Fed's repo facility lent $1.0B on 12/03 and $0.001B at 08:15 ET today: no draw of $5B or more on 12/03 or 12/04. **Funding is calm by my measures.**

## Item 1. CoreWeave 5-year swap (DTCC 12/02 and 12/03 files, read once at 10:00 ET)

- **Leg (b) NOT MET on 12/03: no print at or above 1,200 clean before 16:00 ET.** Day high before 16:00 1,140 clean / 1,185 dirty (10:52 ET); latest by 16:00 1,080 clean / 1,122 dirty (15:38 ET). One print reached 1,202 dirty, at 16:28 ET (after the cut, dirty basis).
- **12/02 NOT MET stands** (1,184 clean at 15:56 ET; untouched in the 12/03 file).
- **The 11/30 09:59 ET print (1,235 clean / 1,281 dirty) STANDS: no cancel or correction in the 12/01, 12/02 or 12/03 files. WQ-784 A exit NOT triggered.**
- PROVISIONAL: the 12/03 file carried a late report of a 12/01 trade, so a late 12/03 print can still arrive. Packet to TERRY: `AGENTS/TERRY/inbox/2026-12-04_from-LIQUID_crwv-leg-b-1203-not-met.md`.
- **Loan:** no search made. WALTER card 12/04-003 reached me by intake: a Bloomberg headline (12/3 16:42 ET) says the $4.3B loan was "sealed at lower cost on strong demand"; final terms NOT read; no 8-K at 09:57 ET (WALTER's read). Not a primary; nothing graded.
- ⚠️ **Material, for TERRY (sent):** CoreWeave −12.6% at 10:05 ET today (Nebius −12.6%, IREN −11.2%, Applied Digital −8.8%; intraday) on a WSJ report, via relays, that OpenAI's revenue stalled near $50B annualized; high-yield ETFs flat-to-up at the same minute. The 12/04 swap prints are only readable in tonight's file. My unscored view: a 12/04 5Y print at or above 1,200 clean before 16:00 about 25%.

## Item 2. Gate reviews (my own letters only)

| Gate | Grade | Recommended review_by |
|---|---|---|
| GATE-LIQ-069 | 12/01 and 12/02 cells: L1 and L4 NOT FIRED; L2 no re-widen (1,080 clean, PROVISIONAL); L3 no instrument; L5 nothing reached me. 12/03 cell UNGRADEABLE (not posted by 10:09 ET). Legs fired still 3; no new consequence. RED's decoupling test NOT MET. | 12/07 (12/03 and 12/04 cells; L4 watch on today's cohort fall) |
| GATE-LIQ-076 | NOT MET, 1 of 3 in the window 12/01 to 12/14. W3 MET 12/01 and 12/03 (MOVE 91.90 VIOLET-recorded, yfinance only, UNCORROBORATED; VIXCLS 18.46). W3 12/02 UNGRADED (no VIOLET MOVE record). **VIXCLS 12/01 = 19.26** (was graded 12/02; boot.py's yfinance witness still calls 12/01 an edge, the producer grade stands). W2 as-of 11/25 NOT MET (G10 −7,701; G5L10 −262): the re-arm holds. W1 as-of 12/01 UNGRADED (CFTC 15:30 ET today). | 12/07 (W1 as-of 12/01) |
| GATE-LIQ-079 | NOT ARMED: +12 bp [12/03], the first non-calendar day; 12/01 (+19) and 12/02 (+17) are calendar-excluded on my enumerated list. | 12/16 (the 12/15 tax date and coupon settlement) |

## Item 3. Funding detail

- SOFR 4.02 [12/01], 3.99 [12/02], 3.93 [12/03]; 99th 4.09, 4.07, 4.02; IORB 3.90 (NY Fed API; FRED).
- Facility: 12/03 $1.010B ($1.002B 08:15 all mortgage bonds; $0.008B 13:30); 12/04 08:15 $0.001B; the 13:30 ET 12/04 result was not posted at my read.
- **H.4.1 as-of Wed 12/02:** discount window (primary credit) **$9.125B against $8.886B (+$0.239B)**; secondary $0 (from $50M); reserves week average $2,905.4B (−$58.2B; $105B above my $2.8T line); Treasury cash $962.7B (+$60.7B, the main drain). Japan lines: custody Treasuries −$15.5B to $2,528.1B, foreign official reverse repo $333.96B (+$14.3B), foreign official deposits flat at $9.487B, FIMA repo $0: **no funding sign of a Japan intervention.** ⚠️ My 12/03 STATUS figure for foreign official reverse repo ($333.3B, +$13.6B) was wrong; corrected in STATUS to the FRED series.
- **Freeze test (D:L1257): disposition GRADED, NO FREEZE for the week 11/30 to 12/04.** No named pull or widening found; non-AI and AI deals priced. TeamHealth and Internet Brands outcomes UNKNOWN (search found nothing; the deal sources are terminal-gated); ADT's bank debt deferred to Q1 2027 (secondary, 11/30). One more named pull by 12/11 about 55%, unscored. I recommend the row close; no standing watch.

## Item 4. Credit beside KRE (D:L1437 item 2)

**The Baa change has NOT reached +20 bp: it is +2 bp** (FRED BAA10Y 1.55 [12/02] against 1.53 [11/02], 20 observations; peak 1.63 [11/25]). High yield 3.48 [12/02] against 3.32 [11/04]: +16 bp over 20 observations, peak 3.77 [11/25 and 11/26], and tighter five sessions running. KRE 67.02 [12/03 close] against 74.13 [11/04]: −9.6%. **In plain words: regional banks are down about 10% in a month, but corporate credit is near where it was a month ago and tightening, and funding is calm. KREW's candidate pattern (weak KRE plus Baa up 20 bp) is not present; the banks' fall is not showing up in credit or funding.** The 12/03 Baa and high-yield cells were not posted at 10:09 ET.

## Item 5. Payrolls into the 12/09 FOMC (context; LABOR grades)

November −6K, September and October 78K lower, unemployment 4.0% (WALTER card 12/04-001, BLS API and FRED; my FRED read matches the November level and rate; LABOR commit a2e470a34c). Treasuries rallied: 10-year 5.076 → 5.012, 5-year 4.923 → 4.848 at 10:03 ET (yfinance, intraday). **For funding the print changes nothing directly**; the tests before and after the meeting are the Treasury cash build (reserves −$58B last week) and the 12/15 tax date and coupon settlement. A weaker labor market makes a tighter balance-sheet stance at the meeting less likely, which helps funding. **Forward view (unscored):** my alarm stays unarmed on every ordinary day through 12/09, about 90% (reserves $105B above my line, the facility idle since 12/02); a facility draw of $5B or more on 12/15 or 12/16, about 40% (12/15/2025 drew $5.2B). I change my mind on SOFR at or above 4.03 with the 99th above 4.10 on an ordinary day, or a draw of $10B or more off a settlement date.

## Item 6 and carried lane

- `dtcc_cds_probe.py` cancel fix: **already done 12/02** (fada8e60c2; batch read 0 blocking; five advisory fixes after the read unreviewed, fcd13f69e2). Nothing owed; D:L1372's mention is stale.
- Funding-microstructure leg: **no change**, still PARTIALLY INSTRUMENTED / SUPERVISOR-BLIND.

## Your 12/03 question: the facility use of 2026-02-17

- **What it was (NY Fed API):** Tue 2/17/2026, $11.0B at 08:15 ET and $19.5B at 13:30 ET: **$30.5B in all, of which Treasury collateral $18.5B** (RPONTSYD is the Treasury-only series; the other $12.0B was mortgage bonds). 2/18 $0.06B; 2/19 and 2/20 $0. SOFR 3.71 with the 99th 3.89 (IORB then 3.65: +6 and +24 bp).
- **Calendar:** the first business day after Sun 2/15 and Presidents' Day 2/16, so it carried the February refunding coupon settlement (INFERRED from the standard 15th settlement rule, not checked at TreasuryDirect) plus heavy bill settlements. Not a month-end, but a settlement date: your note's "not near a month-end" is right, "non-calendar" is not quite.
- **Did my record connect it to the regional-bank fall? No.** My February record linked it to the Treasury cash rebuild, the basis trade and the Blue Owl redemption halt, by assertion from secondary sources; it never named KRE or regional banks. KRE 71.53 [2/17] → 68.74 [2/23] → 66.77 [2/27]. ⚠️ My record also misdated the draw to 2/18; both operations were 2/17 (erratum in the NOTE).
- **My reading:** one case, on a settlement date, with a non-bank story in the same week. It does not show funding leading bank weakness; it agrees with your TOO FEW and KREW's Q24.

## COMPLETION — LIQUID — 2026-12-04
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/LIQUID/STATUS.md, AGENTS/LIQUID/research/2026-12-04_friday-wake/NOTE.md, AGENTS/LIQUID/archive/status_snapshots/STATUS_rotated_2026-12-04.md, AGENTS/LIQUID/board_log.tsv, AGENTS/LIQUID/registry/corrections_receipts.tsv, AGENTS/LIQUID/workbook/KB.tsv (KB-LIQ-153, -156 combo members), AGENTS/LIQUID/inbox (7 items to processed: your 12/03 packet; WALTER 12/03-032, 12/04-002, -003, -005, -006, -007), AGENTS/TERRY/inbox/2026-12-04_from-LIQUID_crwv-leg-b-1203-not-met.md, this memo
RESULT: CoreWeave leg (b) NOT MET on 12/03 (5Y high before 16:00 ET 1,140 clean, latest 1,080), PROVISIONAL; the 11/30 09:59 ET print stands (WQ-784 A exit not triggered). 069 no new leg, 076 1 of 3, 079 NOT ARMED (+12 bp [12/03]); no facility draw of $5B or more; discount window $9.125B (+$0.239B); Baa 20-observation change +2 bp, not +20; freeze test graded NO FREEZE.
GAPS: 12/03 ICE and Baa cells not posted by 10:09 ET (069 12/03 cell ungraded); W1 as-of 12/01 publishes 15:30 ET; the 12/04 DTCC file posts about 20:15 ET; NEXUS_BRIEF not refolded this session.
WILL_NEEDS: None.
FOLLOW-UP: Next LIQUID session (12/07 recommended): the 12/04 and 12/07 DTCC files (leg (b) for 12/04), 069 on the 12/03 and 12/04 cells, 076 W1 as-of 12/01; close D:L1257 as graded.
