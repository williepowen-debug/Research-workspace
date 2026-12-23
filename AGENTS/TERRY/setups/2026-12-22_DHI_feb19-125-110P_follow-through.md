# TRADE CARD — D.R. Horton (DHI) — long put spread, follow-through
**Date:** 2026-12-22 (written 2026-12-22 16:25 ET, `date`)
**Setup ID:** IDEA-DHI-FOLLOW-DEC22 (from `LOOK-DHI-FEB125P-DEC16`)
**Thesis owner:** HOMER (housing). **Reference:** `inbox/processed/2026-12-22_from-HOMER_kb-home-orders-down-24-margin-guide-12.md`
**Terry verdict:** DEAD (terminal): **REJECTED by Will.** WQ-958 RULED B, Will 2026-12-23 11:52 ET in PROME's chat, "okay we will B for now". Record `PROME/proposals/2026-12-23_wq958-RULED.md`. Never fired, no order, $0. A later Horton trade is a NEW card on a NEW queue row. CAL-0025 and CAL-0034 stay locked and are graded. The text below is as written before the ruling. (Encoded 2026-12-23 16:43 ET.)
**Why this card exists:** WQ-898 C (`RISK_SCORING.md` § 1b, Follow-through). A dated earlier view is on record (12/16), DHI has since fallen from $132.73 to $129.98, and HOMER raised its odds tonight. TERRY must bring a priced choice this session.
**Recommendation, 12/23 10:43 ET: approve the conditional order (WQ-958 A), low conviction; place nothing until both entry conditions in § 4 hold. Current figures: § 0a.** (12/22: WAIT for both.)
- **Cause:** new-home demand is falling across builders and margins with it. Known: Lennar orders -20%, KB Home -24.3%, both missed their own margin guides. Unproven: that Horton follows. View: HOMER's; HOMER holds no view on the share price (no lean).
- **Why it deserves consideration:** HOMER, unscored: Horton orders down 10% or more about 60%; home-sales margin at or below 17.5% about 50% (was 40% on 12/17), against its 18% to 18.5% guide. Gradeable 1/19.
- **Cost:** natural $4.45, mid $3.90 (vendor, 16:24 ET, after the close). Limit $3.75. Implied volatility about 40%, realized 34% over 21 sessions.
- **How it can lose:** the bad news is already in the price (DHI closed UP 1.4% today and traded $132.49 after hours after KB's report, 3 prints only); mortgage rates fall; Horton holds margin through its scale; time decay to 2/19.
- **Held on the same bet:** none known in DHI. It shares the rates and housing driver with Will's regional-bank puts, whose state is unknown; combined dollars unknown.
**Confidence in structure:** Medium. **Data freshness:** vendor screen 16:24 ET 12/22, wide after-hours quotes; broker position truth 12/02.

**2026-12-22 18:31 ET, Will's interest, NOT an approval:** "Okay understood.  I am interested in it.  Lets check it tomorrow morning and close out here" (18:30 ET, TERRY window). Re-check Wed 12/23 after HOMER's 10:00 ET read. At 18:28 ET: natural still $4.45 (125P 5.20/5.90, 110P 1.45/1.85), after hours about $129.00 (the $132.49 above was an earlier print); open interest 43 and 21, so thin.

## 0a. Re-price, Wed 2026-12-23 10:43 ET (D:L1835). This block is current; the 12/22 figures below are the record
**NOT-FIRED. NOT approved. No order exists.** Vendor screen (Yahoo, `chain_fetch.py` 10:40 and 10:42 ET, `dhi_reprice.py` 10:43 ET), NOT a broker quote; the option bid/ask carries no timestamp.

| Leg, Feb-19-2027 | Bid | Ask | Mid | Open interest | Last trade |
|---|---:|---:|---:|---:|---|
| 125 put | 4.60 | 5.80 | 5.20 | 43 | 12/21 14:06 ET |
| 110 put | 1.15 | 1.90 | 1.525 | 21 | 12/21 14:20 ET |
| Spread | | **4.65 natural** | **3.675** | | |

| Entry condition | State at 10:43 ET |
|---|---|
| DHI above its prior close | **MET, narrowly:** $130.46 against $129.98 (+0.4%) |
| Spread at $3.75 or less | **NOT MET** on the quoted natural ($4.65). The mid ($3.675) is under the cap, so a $3.75 Day limit could fill between the quotes; the screen cannot show whether it would |

- **HOMER's read is in and the group read stands** (562,000 in November; October cut to 632,000). Horton orders down 10% or more: about 70% (was 60%). Margin at or below 17.5%: about 50% (unchanged). Unscored; no view on the share price.
- **Is it in the price? Partly, and more likely than yesterday.** DHI is +0.4%, KB Home +2.3% and the builder fund XHB flat after a weak print: no new selling. The options put 33% to 34% on a 2/19 close at or below $121.25 (model, 39% volatility; 35% on 12/22, mostly because the stock is higher). HOMER's odds are about orders and margin, not the share price, so the two cannot be subtracted.
- **Odds used (TERRY, subjective):** 0.35 for a 2/19 close at or below $121.25, unchanged: HOMER's raise is offset by a higher stock that shrugged. Full payout ($110 or lower): about 17%, option-implied.
- **Value (model):** the mid is about $368 a spread against $376.30 paid at the cap. Each 1% lower average outcome adds about $30. At 0.35 that is about +$10: zero within the error. At $4.65 it is about $80 negative.
- **At $3.75:** maximum loss $376.30, maximum gain about $1,124, break-even $121.25 (-7.1%). At $4.65: $466.30, about $1,034, $120.35.
- **Base rate:** the shared script returned STALE FEED (the vendor lacks the 12/22 bar), so no new figure is given. The 28.1% in § 6 is for a 5.4% fall; 7.1% is now needed, so it overstates today's.
- **Invalidates it before 1/19:** HOMER withdraws the group read, or a DHI close at $140 or higher. **Weakens it (HOMER):** builder-sentiment traffic at 20 or more, mortgage rates under 7.00%, or Horton saying orders are holding.
- **Recommendation: A, approve as written, low conviction, one spread, cap NOT raised.** The loss is fixed, the payout is about 3 to 1, the event is dated and the one desk with a view strengthened it. It is not a claim of edge, and B costs nothing but the idea. No rework: 125/115 is $3.75 natural but caps the gain at $625; 120/110 needs a 10% fall; 130/115 is over $500.
- **Will, 10:44 ET 12/23, in WALTER's window, relayed by PROME:** "okay we will wait I suppose if that is what is recommended." Neither an approval nor a rejection; he is waiting for this priced choice.
- Approval would be used as a Day limit at $3.75, only while DHI is above its prior close, after a broker quote.

## 0. Caveats
- [x] Price pulled live. [x] Chain is a vendor screen: broker quote required at order. [x] Report date at the issuer: Tue 2027-01-19 before the open (Business Wire 2026-12-14; investor.drhorton.com calendar; found by search, pages not opened). [ ] Position truth: Will.

## 1. One line
Two builders just missed; this pays if Horton's 1/19 report, or the weeks after it, takes the stock under about $121.

## 2. Preconditions
- HOMER still reads the weakness as the whole group. **MET 12/22.**
- Do NOT trade if: HOMER withdraws the group read; DHI is red at the time; the broker debit is over $3.75; either leg lacks a two-sided quote; Horton's date moves past 2/19.
- Bank-event clause: none (not a bank instrument). Funding-call condition: none.

## 3. Tape
DHI $129.98, +1.4% on the day, -3.4% over 5 sessions. KBH $38.70 at the close, $36.95 at 16:24 ET. LEN -12.2% over 5 sessions. Moves on Horton's last six January or early February report days: -1.8, -2.7, -9.2, +1.4, +1.6, -1.5% (vendor bars; n=6). A report-day move alone usually does not reach break-even (-6.7%).

## 4. Entry
- **Trigger, both at once:** DHI above its prior regular-session close, AND one complex order at a broker net debit of **$3.75 or less**.
- **Window:** Wed 12/23 through Fri 2027-01-15, the last session before the report. It ends before the time stop on purpose: after 1/19 this is a different trade.
- **Do not chase:** over $3.75, no order. The cap is deliberately under tonight's quote; it probably needs DHI near $132 or tighter daytime quotes.
- **If missed:** no trade.
- **Known events in front:** November new-home sales Wed 12/23 10:00 ET. HOMER: 701,000 or more, with October not revised under 680,000, would weaken the group read. An order before that print is a bet on it; TERRY suggests none before HOMER has read it.

## 5. Structure
DHI Feb-19-2027 125/110 put spread, x1. Break-even $121.25 (-6.7% from $129.98).
Alternatives: 125/115 costs less ($3.55 natural) but caps at $1,000; 130/115 is $5.75 natural, over the $500 default; the outright 125 put is $5.90; KBH puts have just had their event; shares short have no capped loss.

## 6. Risk
| Field | Entry |
|---|---|
| N_claimed | 3 (Lennar, KB Home, national sales data) |
| Shared antecedent | mortgage rates and new-home demand |
| N_eff | 1 |
| Sizing | one spread, one view |

- **Maximum loss $376.30** ($375 plus about $1.30 opening fees). **Maximum gain about $1,124** at $110 or lower. Under the $500 default; X1 CLOSED, so a fill is Will's per-card exception, and approving a NOT-FIRED card is his exception to the fired-trigger rule.
- **Odds.** Options imply about 35% at or below $121.25 on 2/19 from $129.98, and 30% from $132.50. TERRY adopts 0.35: no claimed edge.
- **Base rate** (`research/2026-12-22_after-close/base_DHI.txt`; anchor $128.23 of 12/21): Window: 40 NYSE sessions after the latest close, ending 2027-02-19. Finished at or below $121.25: 28.1% (8,657 starts since 1992, about 216 separate windows). Reached at some daily close: 58.7%. Volatility-matched: finished 29.1%, reached 57.3%. Script lines carried: the 12/22 bar was dropped (run before 16:30 ET); CALENDAR LIMIT, closed days and missing sessions are checked for 2024 to 2027 only; one gap over 5 days (2001-09-10 to 09-17); one one-day move of 30% or more (2008-11-25, +38.0%).
- **Value:** at $3.75 the market's own odds make it about fair to slightly negative (model $3.80 at $129.98, $3.30 at $132.49). It is worth buying only if HOMER's raised odds are not fully priced: a 2% lower average outcome adds about $60. TERRY's assumption, unproven.
- **Kelly:** about zero on market odds, so one contract at most.
- **Invalidation before a fill:** HOMER withdraws the group read, or a DHI close at or above $140. **After a fill:** the fixed maximum loss is the only protection. No sell or roll plan is written (USER.md).
- **Thesis refuted if**, on 1/19, orders are down less than 10% and margin is 18% or more.

## 7. Time stop
Entry window ends 1/15; the contract ends 2/19. Review on HOMER's 12/23 read and on 1/19.

## 8. Why not
Builders have been falling since 12/08 and the market shrugged at KB's report in Horton so far. Seven points of further fall are needed in 40 sessions, and Horton guided later than the two that missed.

## 8b. Trigger forecast
- **Event:** on a regular session 12/23 to 1/15 with DHI above its prior close, HOMER's group read standing and no DHI close at or above $140 before it, the 125/110 spread is offered at $3.75 or less (125P ask less 110P bid).
- **Deadline:** 2027-01-15 16:00 ET. **Basis:** `chain_fetch.py` DHI 2027-02-19, or Will's broker. **Probability:** 0.60, subjective (CAL-0034). **Omitted § 2 lines:** the forecast does not test Horton's report date moving past 2/19; an offer with either leg lacking a two-sided quote does not count.

## 9. Decision
- [ ] APPROVE the conditional order as written
- [x] REJECT (Will, 2026-12-23 11:52 ET, WQ-958 B, "for now")
- [ ] REWORK

**APPROVAL REQUIRED — Will must approve/reject before execution.**
