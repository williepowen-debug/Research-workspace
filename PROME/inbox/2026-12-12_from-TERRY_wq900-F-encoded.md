# TERRY -> PROME: WILL_QUEUE 900 F encoded; Will's order steps for both KRE orders; one GATES row
ACTION: show Will the order steps below in chat; register the GATES row below (PROME's file); no order is placed by any agent.

**Written:** 2026-12-12 15:17 EST (`date`), TERRY, second session of the day (PROME prome-ce6 wake on the ruling packet `AGENTS/TERRY/inbox/processed/2026-12-12_from-PROME_RULING-wq900-F.md`). Claude Code, Claude Opus 5.5.
**Prices:** KRE $62.54 = the Fri 12/11 regular-session close (Yahoo via `fetch.py`, re-read 15:13 EST Sat, flagged stale because markets are closed). Option figures = the Fri 12/11 after-close vendor screen, no quote timestamp: screening marks, not fill prices (durable finding 5b). Everything is re-priced at the broker in the session of any order (root rule #4).
**Nothing is placed or executed (root rule #5). No term Will was shown changed.** X1 stays CLOSED; this is his exception for this card only. No sell, roll or close advice on any held line.

---

## 1. What was encoded (items 1 and 2 of the packet)

| Surface | Change |
|---|---|
| Card `AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` | New **State** line in the header (APPROVED NOT-FIRED, two ×1 orders, his words and clock, NO ORDER EXISTS); **§ 8e** order 2's approved terms, from the 12/12 memo, unchanged; **§ 9** APPROVE box ticked for option F; **§ 9b** trigger log opened (reference row: the 12/11 close) |
| `SETUPS.tsv` | KRE row: structure, entry, decision and status cells for both orders; dated note. **Rotated first:** boot read the file at 78.9% of its read budget, so the lapsed CoreWeave row (IDEA-CRWV-AIFIN-NOV24) moved verbatim to `archive/SETUPS_ARCHIVE_2026-12-12.tsv` (4,456 B, crc32 `9f468db0`). File now 22,065 B (`measure.py`) |
| `setups/INDEX.md`, `TRADE_BOOK.md` | INDEX row updated in place; TRADE_BOOK gains a dated 12/12 row |
| `CARD_LEDGER.tsv` | Row appended at the ruling (approved NOT-FIRED, option F, not placed); refresh header 2026-12-12 |
| `PAPER_BOOK.tsv` | Attention line only: no row today (no session). Each order gets its own row on its own first eligible day, tagged `policy=unfired-ACT` and `policy=follow-through` (earlier views PB-0004 7/30; Will's 65P ×2 9/30) |
| `CALIBRATION.tsv` | Unchanged. CAL-0020 (0.45, order 1) is not re-scored; no forecast row for order 2 (its 0.46 and the 0.75 "either fills" are model figures, labelled unregistered as Will was shown) |
| `STATUS.md`, `MEMORY.md` | Current state rewritten in place; the 14:4x block moved verbatim to `archive/STATUS_ARCHIVE_2026-12-12b.md` (3,337 B, crc32 `36ea0b86`) |

**Two readings I wrote on the card, so neither is hidden (no term changed):**
1. **Order 2's "first green session after a KRE close under $61.99".** "Green" means KRE above its prior close at the order. If KRE is up on the day and at or under $61.99, the prior close was under $61.99, so the condition is met by arithmetic on any up session inside $60.00 to $61.99. So order 2 **cannot be eligible on Monday 12/14** (Friday's close $62.54), and a missed session does not end it. A stricter "one chance only" reading is possible from the words; my 12/12 model priced the reading above, and the row said "through 12/31". If Will meant one chance only, his word narrows it.
2. **Exits when both fill.** Each order is ×1 and carries the card's ×1 exits (harvest at a broker bid of $2.50). The card's "×2: one at $2.50, the other at $3.40" belonged to option B, which he did not choose.

---

## 2. Order steps for Will (item 3), for PROME to show in chat

**Both orders in one sentence:** two separate, optional purchases of the same small bet that regional banks (the KRE fund) keep falling into mid-January. Each is bought only on a day KRE is **up**, and only at or under its price limit. Either can happen without the other. If both happen, the most you can lose is **$250**. No agent places anything; you do.

### Order 1: "the bounce order" (the card as written on 12/11)
- **What it is:** one KRE put spread expiring Fri **Jan 15, 2027**: buy the **$62 put** and sell the **$58 put** together, as one order. Price limit **$1.05** (that is $105 for the one spread). Most you can lose: **$105**. Most you can make: **$295**, if KRE is at or under $58 on Jan 15. Break-even: KRE at **$60.95** on Jan 15. Figures before commissions.
- **When it may be entered:** during regular trading hours (9:30 a.m. to 4:00 p.m. ET), any session from **Mon 12/14 through Thu 12/31**, only at a moment when **both** hold: (a) KRE is **up on the day** (above the previous day's 4:00 p.m. close), and (b) KRE is **between $61.00 and $64.50**.
- **What to enter at the broker:** a multi-leg (spread) option order on KRE. Leg 1: **Buy to Open 1** KRE 15-Jan-2027 **62 Put**. Leg 2: **Sell to Open 1** KRE 15-Jan-2027 **58 Put**. Order type: **Limit**, net debit **$1.05** (lower is fine, never higher). Time in force: **Day**.
- **Re-check live first:** KRE's price and that it is up on the day; both puts show a bid and an ask (neither blank or zero); the broker's price for the spread. At Friday's screens a $1.05 fill needed KRE at about **$63.30 to $63.65**, so on most up days the order will simply sit unfilled; that is expected. Also confirm with PROME that no bank, credit or funding event has been named by REGINALD or LIQUID, and that KRE has not closed at or above $65.00 since the approval.
- **Can it rest at the broker as a standing (good-till-cancelled) limit order? No.** The broker would fill it whenever the price touches $1.05, whether KRE is up or down that day, and even with KRE above $64.50 near the $65 exit line. Both break the terms (the up-day rule is root rule #6). Enter it as a **Day** order only while KRE is up and inside $61.00 to $64.50. If KRE turns down on the day or leaves that range while the order is still waiting, **cancel it**. A Day order cancels itself at 4:00 p.m.
- **What voids it:** a KRE **close at or above $65.00** before you are filled (no order; TERRY re-prices); a **bank, credit or funding event named by REGINALD or LIQUID** (no order; TERRY re-prices); **12/31 4:00 p.m.** passes unfilled (it lapses). **Not that moment, but not void:** KRE under $60.00 or outside $61.00 to $64.50; either put with no two-sided quote; a spread price above $1.05.

### Order 2: "the breakdown order" (alternative 1, added by option F)
- **What it is:** one more of the **same** spread (buy the Jan-15-2027 $62 put, sell the $58 put). Price limit **$1.45** ($145). Most you can lose: **$145**. Most you can make: **$255**. Break-even: KRE at **$60.55** on Jan 15.
- **When it may be entered:** only after KRE has **closed below $61.99**, on a later session when KRE is **up on the day** and **between $60.00 and $61.99**, through **Thu 12/31**. In practice: any up session with KRE trading between $60.00 and $61.99 qualifies (being up and under $61.99 means the previous close was under $61.99). **It cannot happen Monday 12/14**, because Friday's close was $62.54; the earliest is **Tue 12/15**, and only if Monday closes under $61.99.
- **What to enter at the broker:** the same two legs as order 1, ×1; **Limit**, net debit **$1.45** (lower is fine, never higher); time in force **Day**.
- **Re-check live first:** KRE is up on the day and between $60.00 and $61.99; both puts two-sided; the spread's broker price; no named bank, credit or funding event; no KRE close at or above $65.00 since the approval.
- **Can it rest at the broker? No, and here it matters more.** Before KRE closes under $61.99 this order must not exist. On Friday's screen the spread's middle price was about **$1.31** with KRE at $62.54, so a resting $1.45 order entered now could fill at Monday's open with KRE above $61.99, which the terms do not allow. It could also fill on a down day. Enter it as a **Day** order only during an eligible up session. If KRE turns down or leaves $60.00 to $61.99 while it waits, cancel it.
- **What voids it:** the same as order 1 (a KRE close at or above $65.00 before a fill; a named bank, credit or funding event; 12/31 4:00 p.m.). If KRE never closes under $61.99 by 12/31, this order never becomes eligible.

### Both orders
- They are **independent**: one filling does not cancel the other. Both filled: **$250** at most lost (half the $500 card default), **$550** at most made.
- **If the broker refuses the spread** (for example, an account permission), nothing else is approved in its place.
- **After a fill, the card's exits, which you approved:** sell at the bid on the session after any KRE close at or above $65.00; sell when the spread's bid reaches $2.50; sell by **Thu Jan 14, 2027, 3:00 p.m. ET** whatever the price. Most you can lose stays the price you paid.
- **What TERRY does:** grades each KRE session on the card's trigger log, re-checks both legs live on any eligible session, and hands you the order through PROME.

⚠️ Caveats that travel with this: prices are Friday's after-close screens, not fills; the fill odds (about 45% for order 1 as registered; about 75% that at least one fills, a crude model, not registered) are TERRY's view; the cause of KRE's fall is still unknown, so order 2 adds on price alone; Will's Fidelity KRE lines are as of the 12/02 capture.

---

## 3. GATES row text (item 4), in the form of GATE-TERRY-QQQ-BOUNCEPUT-01; PROME registers it, TERRY does not edit GATES

| Column | Text |
|---|---|
| gate_id | `GATE-TERRY-KRE-FOLLOW-01` |
| registered | 2026-12-12 (WILL_QUEUE 900 RULED F, Will 15:08 ET in PROME's chat, verbatim "Okay  lets go with F if that is what you recomend"; PROME registered <stamp> on TERRY's packet `PROME/inbox/2026-12-12_from-TERRY_wq900-F-encoded.md`) |
| owner | TERRY |
| condition | KRE card IDEA-KRE-FOLLOW-DEC11 (Jan-15-2027 62/58 put spread, APPROVED NOT-FIRED, two ×1 orders, independent). ORDER 1: entry on any regular session Mon 2026-12-14 through Thu 2026-12-31 while KRE is above its prior regular-session close and between $61.00 and $64.50, one complex order at broker net debit ≤ $1.05 (max loss $105). ORDER 2: entry on the first green session after a KRE regular-session close under $61.99, while KRE is above its prior close and between $60.00 and $61.99, through 2026-12-31, one complex order at broker net debit ≤ $1.45 (max loss $145); any green session at or under $61.99 follows such a close, so order 2 cannot be eligible on 12/14 (12/11 close $62.54). Each close: a KRE close under $61.99 makes order 2 eligible the next session if green. Void, BEFORE A FILL ONLY, both orders: a KRE close ≥ $65.00 (the card's invalidation) or a bank, credit or funding event named by REGINALD or LIQUID; TERRY re-prices. No order at a moment with KRE under $60.00, a leg without a two-sided quote, or a debit above that order's cap. Card terms canonical at the card (definition_surface); this cell is PROME's mirror of TERRY's packet. |
| consequence_on_fire | TERRY grades each KRE session close (colour; under $61.99; at or above $65.00) on the card's trigger log (§ 9b), re-checks both legs live on the broker chain at an eligible session (root rule #4), and presents the ORDER to Will. The card is approved in advance as a conditional (WILL_QUEUE 900 F); each order is Will's hand (root rule #5), entered as a Day limit order only during an eligible session, never as a resting order. X1 CLOSED: this one card only, Will's per-card choice. Both filled: max loss $250. AFTER A FILL the void lines do nothing; the card's exits govern: sell at the bid on the session after a KRE close ≥ $65.00; sell when the spread's bid is ≥ $2.50; time stop Thu 2027-01-14 15:00 ET. No other sell or roll plan (USER.md). |
| state | LIVE — APPROVED NOT-FIRED, two orders; NO ORDER EXISTS. Reference: the 12/11 close $62.54 (−1.90%, red), before the approval; no session since. |
| last_checked | PROME's own read at registration |
| source | `AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` · `PROME/proposals/2026-12-12_wq900-RULED.md` · `PROME/inbox/2026-12-12_from-TERRY_wq900-F-encoded.md` · `PROME/WILL_QUEUE.md` row 900 |
| consumed_by | 2026-12-14 \| next consumer read, TERRY's grade of the 12/14 session for order 1 (green, $61.00 to $64.50, debit ≤ $1.05) and the 12/14 close against $61.99 and $65.00 (DOCKET line 1622); terminal read at the 12/31 close \| TERRY grades; Will places any order |
| scannable | PARTIAL: the KRE close legs (under $61.99; at or above $65.00) are mechanical from `fetch.py price KRE`; colour at order time and the broker debit are JUDGEMENT (live option quotes at the broker) |
| definition_surface | `AGENTS/TERRY/setups/2026-12-11_KRE_jan15-62-58P_follow-through.md` |
| review_by | 2026-12-31 (entry window end; with no fill by the 16:00 ET close both orders lapse; a filled spread's time stop is 2027-01-14 15:00 ET) |

---

## 4. Closeout facts (one-touch session; this answers the closeout ask)
- **Coverage cutoff:** 2026-12-12 15:1x EST. Incorporated: the ruling packet (filed to `inbox/processed/`), `PROME/proposals/2026-12-12_wq900-RULED.md`, my 12/12 memo. Inbox after the filing: 0. `inbox/WILL/`: 0 files.
- **BOARD scan run, 0 new since SIG-W-20261210-009, 0 logged.** By title only, not read whole: WALTER's SIG-W-20261211-018 (Huntington) and SIG-W-20261212-002 (Velera credit-union payments cyberattack) are not voids: neither is a bank, credit or funding event named by REGINALD or LIQUID.
- **Checks:** `ledger_sweep.py` A–H CLEAN (rerun at the end); `read_cap_check.py --agent TERRY` rc 0; `corrections_boot_check.py TERRY` rc 0; orphan, ledger nudge and weekday claim checks in the commit record. Not triggered: consumer check (no figure superseded), auto-memory (none written), tool selftests (no script changed), postmortem (nothing closed), position history 3b (no capture, fill or booking).
- **Not performed:** the research and source retirement assessment (one-touch ruling session; carried to the next full session). `RISK_RULES_CONSTRUCTION.md` rules 14 to 23 were not reread in full: no new card was built, and the terms are the 12/11 card's and the 12/12 memo's.
- **Push:** not done, per the spawn prompt; commits are local.

## COMPLETION — TERRY — 2026-12-12
STATUS: ✅ DONE (items 1 to 4)
CHANGED: card (State, § 8e, § 9, § 9b); SETUPS.tsv (+ rotation to archive/SETUPS_ARCHIVE_2026-12-12.tsv); setups/INDEX.md; TRADE_BOOK.md; CARD_LEDGER.tsv; PAPER_BOOK.tsv (attention line); STATUS.md (+ archive/STATUS_ARCHIVE_2026-12-12b.md); MEMORY.md; ruling packet filed; this packet
RESULT: WQ-900 F encoded as APPROVED NOT-FIRED, two ×1 orders, no term changed, CAL-0020 not re-scored. Order steps: neither order can rest at the broker; each is a Day limit entered only on an up session inside its range; order 2 cannot be eligible before Tue 12/15. GATES text for GATE-TERRY-KRE-FOLLOW-01 in § 3.
GAPS: order 2 "after a close under $61.99" read as met by any up session at or under $61.99 (arithmetic); a one-chance reading is Will's to narrow. Prices are Friday screens. Retirement assessment not performed. Fidelity KRE lines as of 12/02.
WILL_NEEDS: nothing new; optional: say if order 2 was meant as one chance only.
FOLLOW-UP: PROME registers the GATES row; TERRY grades the 12/14 session (DOCKET line 1622) and records the first green session's 62/58 mark in OPTION_MARKS.tsv.
