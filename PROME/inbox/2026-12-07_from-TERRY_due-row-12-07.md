# TERRY -> PROME: due row D:L1282 (CoreWeave card) and the Monday inbox, 12/07

**Written:** 2026-12-07 10:35 EST (`date`), TERRY terry-36de, launched by PROME prome-01 (context 36de6670, desktop). Claude Code, Claude Opus 5.5. **NO ORDER. $0.** Rows worked: **D:L1282**; card `AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md` §8o (GATE-TERRY-CRWV-AIFIN-01).
**Boot:** four instruction files read to `eof: true` with `PROME/tools/boot_read.py`: root `CLAUDE.md` 4 pages, `AGENTS.md` 1, `USER.md` 3, `AGENTS/TERRY/CLAUDE.md` 5. Then BOOT steps 1–3, 5, 5a, 14 (`boot.py`, BOARD pull, R1 check), and `RISK_RULES.md` whole. Not pulled, not pushed.
**Prices:** vendor live at 10:35:21 EST (`fetch.py`), intraday, **not closes**: CRWV $46.19 (−3.65%), NVDA $130.73 (−5.82%), QQQ $646.32 (−1.24%). Option figures are vendor screening marks (`chain_fetch.py --no-cache`, 10:30 EST), not broker prices (durable finding 5b).

## 1. What changed, in plain words

CoreWeave sold about **$3.0B of new stock before Monday's open** (I read the filing at the SEC myself). That gives it about **$2.96B of cash on Wed 12/09**, and it shows the company can still raise equity after a 54% fall. It also paid up for it: every $60 unit carries a five-year warrant to buy another share at $95. The same document says the **$4.3B loan is still not signed**. For the approved CoreWeave put spread this means: **no term is met or changed, the no-entry rule Will set on 12/04 (WQ-831 C) still blocks any order, and the bet's premise (CoreWeave's financing getting harder) is weaker this week.** I recommend letting the card simply lapse at Friday's close; that needs no decision from Will. Nvidia's event risk through Wednesday's 10-Q is real, but the options already price a move larger than I expect, so **no card**.

## 2. The CoreWeave card (D:L1282; WQ-745 A, WQ-786 A, WQ-831 C)

**Verified at the filing (root rule #3):** EDGAR CIK 1769628, final 424B2 `0001628280-26-077548` (accepted 08:33 ET 12/07), fetched 10:30 EST with the SEC contact string.

| Item | The filing says |
|---|---|
| Offered | 7,000,000 Class A shares + 43,000,000 pre-funded warrants, each sold with one detachable warrant (50,000,000), **$60.00 per unit** |
| Warrant | exercise **$95.00**, expires **2031-12-19**; not listed |
| Money | gross **$2,999,999,785**; underwriting $30.0M; net about **$2,960.4M**; general corporate purposes |
| Settlement | on or about **Wed 12/09** (T+2) |
| Lock-up | the company sells no further equity for **60 days** (limited exceptions) |
| The loan, verbatim | *"We are currently in the process of entering into a new delayed draw term loan facility (the "DDTL 4.5 Facility") ... not to exceed approximately $4.3 billion"*; *"Subject to entering into definitive documentation in connection with the DDTL 4.5 Facility"*. **No spread, no issue price.** |

VULCAN's (KB-541) and WALTER's (SIG-W-20261207-006) figures match the filing.

**(a) The card's own terms:**
- **Loan void and WQ-831 C: NOT MET; the no-entry condition is UNCHANGED. PROME's reading is confirmed.** The filing does not say the loan priced, was allocated or was filed, and it carries neither leg of the void test (SOFR+325 or tighter AND 98.50 or higher). One precision: in a syndicated loan, pricing and allocation usually come *before* signing, so "not yet entered" neither confirms nor denies that it priced. It does confirm no signed or filed loan exists. Still no entry.
- **Kills** (CDS under 1,000 bp clean; a CRWV close at or above $60.00): they bind only after a fill; there is none. The $60.00 unit price is not a CRWV close (the unit includes a warrant).
- **Trigger leg (a):** the 12/07 close is not graded (see §3). **Leg (b):** latest is LIQUID's 1,211 bp clean [12/04 15:06 ET]; no 12/07 print read.
- **Debit cap ($3.25):** screen 40P 5.05/5.35, 30P 1.95/2.16 ⇒ mid **$3.14**, outer **$3.40** (IV 100.7% / 111.0%). Not an entry.
- **Earnings-date precondition:** still unread; the prospectus gives no date; no 8-K since 11/25.

**(b) What the raise does.** *Thesis* (the financing squeeze at the epicentre gets worse): **weakened in the near term.** New equity sits under the lenders, so it is credit-positive and pushes against leg (b), the card's only thesis leg (construction rule #15). Against that, the company paid up with a cheap long warrant (about $12 of value at the $60 price on VULCAN's Black-Scholes, an assumption) and sold equity before the loan was signed. *Payoff if it triggered before 12/11:* the terms do not move: ×1, limit $3.25, **max loss $326.30**, max gain about **$672.40** at CRWV $30 or lower on 2/19, breakeven $36.75. Model value at a $48 trigger on today's IVs: **$2.70** ($2.40 if IV eases ten points; Black-Scholes, 4% rate, 74 days, not a broker figure). What changes is the odds: cash in hand makes $30 or lower by 2/19 less likely, while 50M new shares (10.8% of Class A, 21.6% with the warrants, VULCAN's arithmetic) add supply around settlement.

**(c) Recommendation (moves no term): let it run to the 12/11 lapse; no ruling asked.** An order now needs three things that have not happened: a green close at $48.00 or higher, a CoreWeave 5Y at 1,200 bp clean or higher after a credit-positive raise, and a source that the loan priced. **TERRY's odds that this card is ever ordered: about 0.01 (unscored; was about 0.03 on 12/04).** Withdrawing early is equally sound but costs Will a ruling and saves no money. If PROME or Will prefers to withdraw it, that is a ruling for Will; I changed nothing.

## 3. The 12/07 close: what PROME checks after 16:00 ET

1. **CRWV's 16:00 ET regular-session close**, from the vendor daily bar re-pulled **after 16:15 ET** (`python3 FORGE/tools/market-data/fetch.py price CRWV`). Today's bar may fold in the overnight session (DOCKET L1419), so if the vendor figure is within $0.50 of $48.00, cross-check it against the 15:59 ET one-minute bar.
2. **Close under $48.00** (CRWV $46.19 at 10:35 EST, needs +3.9%): **NOT FIRED on leg (a) alone. Nothing is owed tonight; no TERRY session.** I record the grade at my next session.
3. **Close at $48.00 or higher** (that is also green, above $47.94): leg (a) MET. Then: LIQUID's read of the 12/07 DTCC file (posts about 20:15 ET), meaning the latest CoreWeave 5Y executed by 16:00 ET on the clean basis, or the 12/04 1,211 if there is no 12/07 print; and an EDGAR check for a CoreWeave loan 8-K. **Then a TERRY session that night or before the 12/08 open** grades T1. Will is told the same evening, and told that even a completed T1 gives **no order** without a pricing source (WQ-831 C).

Last triggering close Thu 12/10 (order Fri 12/11); lapse at the 12/11 close; CAL-0010 (0.40, locked 11/24) graded at 12/11.

## 4. Nvidia: single-name event risk to 12/09–12/11 — NO CARD

| Item | Figure (vendor 10:30 EST unless noted) |
|---|---|
| Spot | $130.73 (−5.82%) at 10:35 EST; 12/04 close $138.81; 30-day range $125.33–$217.59 |
| Dec-11 130 straddle | 5.75/5.85 + 5.50/5.55 ⇒ mid **$11.33 = ±8.7%**; IV about 91–95% |
| Dec-18 130 straddle | mid $15.23 = ±11.7%; IV about 80–82% |
| Jan-15 130 straddle | mid $22.00 = ±16.9%; IV about 63–65% |
| Realized (vendor closes to 12/04) | 10-day **177%**, 20-day **127%**, 60-day 79% (the window holds 11/20 −14.0% and 11/23 +31.5%) |
| VIOLET (12/07 10:00–10:05, intraday) | Dec-09 straddle ±6.42% vs ±7.33% Friday (different strikes and bases, as her packet says) |
| Events | 10-Q due **Wed 12/09** (VULCAN: filed by 12/09 about 0.75); FOMC 12/09 14:00 ET; CPI 12/10; **one classified House Intelligence hearing Thu 12/10** (corrected, SIG-W-20261207-005) |

**Read:** the front month carries the event premium (Dec-11 IV about 93% against Jan-15 about 64%). My rough scenario move to 12/11 is **about 7%**: about 75% a filed 10-Q with a relief move of roughly 3–10%, about 25% a second missed date or worse with roughly 8–15% down (TERRY's unscored guesses, built on VULCAN's 0.75). That is **under the ±8.7% the straddle prices.** The one measured point for long vol, implied below 10- and 20-day realized, rests on two extreme November sessions. A cheaper strangle (Dec-11 120P/140C, mid $4.10, inside the $500 default) needs a move beyond −11.2% or +10.4% by Friday; on my scenarios that is roughly a 1-in-5 outcome, short of what the payoff needs. **A directional call spread** for a relief rally (calls on a red day fit root rule #6) has no owner direction behind it: VULCAN states no investment implication, and a governance overhang with material weaknesses is the subject. **NO CARD: a bad shape at today's prices, not just an unproven edge**, so it does not go on `WORTH_A_LOOK.md`. ⛔ IDEA-NVDA-CEOGAP-NOV12 stays DEAD.

**What would change this:** a 12/09 implied move falling under about 5% before the filing (cheap event vol); a second NT-type notice or an 8-K Item 4.02 (a new direction, owned by VULCAN first); Will's own view.

## 5. Inbox drain (whole inbox, every lane)

`inbox_census.py TERRY`: **4 top-level files at launch; 6 when re-counted at 10:3x** (QUBE's packet and image landed mid-session); **0 after filing** (WALTER/ 0, WILL/ 0 throughout). All read whole before filing.

| Packet | Disposition | Tradeability read |
|---|---|---|
| VULCAN: Nvidia FARA report and CoreWeave's raise | acted | CoreWeave: verified at EDGAR, card §8o (§2 above). Nvidia FARA report: NO CARD (§4); a legal overhang on one name, no channel moves on VULCAN's side. |
| VIOLET: Nvidia implied move; VIX9D/VIX 1.106 intraday | noted | **NO CARD.** Index vol buys the event premium after it was repriced (9-day over spot, futures under spot); the Nvidia straddle is cheaper in percent but priced after a −6% realized gap (§4). |
| FALCON: Fujairah anchorage attacks | noted | **NO CARD.** A route risk with no lost barrels yet (bypass gauge HOLDING at 11/27); the energy book is in stand-down and Will declined the Ghawar card 12/05 (WQ-848 B). The first December Fujairah print is the test. |
| ORACLE: Monday odds read | noted | **NO CARD on all three.** (1) The AI-downturn market (34.3) follows Nvidia headlines and has no instrument of its own. (2) A strike on Iran's land is priced (about 70% by 12/31) without an oil tail (WTI above $115 by 12/31 at 3.9); no lost supply to trade. (3) The 12/09 hike is priced at 97–98; no edge on the decision. |
| QUBE: Will's QQQ chart capture, 10:30 ET | acted | Booked as a sighting on `history/QQQ_POSITION_HISTORY.md` row 78 (source key Q1207): tag "+1 12/7 Put", "▼ $99.00", drawn at 645.00; same contract as the 12/04 tag NOT shown; strike, fill and broker UNKNOWN. One-line packet to QUBE. No expiry or sell-or-roll content. |

**BOARD pull:** `boot.py` ID-diff clean at launch (its floor is two days, so it does not yet flag today's cards). **BOARD scan run, 9 new since SIG-W-20261205-008, 5 logged** in `board_log.tsv`: the three whose action line names TERRY (SIG-W-20261206-001 Gulf Sunday, noted, NO CARD; SIG-W-20261207-001 Nvidia, acted; SIG-W-20261207-003 Gulf weekend, noted, NO CARD, the same events as FALCON's packet) plus -005 (noted) and -006 (acted, verified at EDGAR). SIG-W-20261206-002, -003 and SIG-W-20261207-002, -004 name no TERRY action and were not read. R1: COR-20261207-05 receipted NO-OP (my surfaces carry no hearing date from -001).

## 6. Forward view (material items only; unscored, not registered)

- **CoreWeave card:** about **0.01** that it is ever ordered before the 12/11 lapse; about **0.5** that leg (a) (a green close at $48.00 or higher) is met on at least one close from 12/07 to 12/10: from $46.19 it needs +3.9%, about four-tenths of one normal day at 154% 20-day realized vol, with four closes to do it. Leg (a) is not the binding leg; the credit leg and the pricing source are. *Would change my mind:* a loan pricing source wider than launch on either leg, with CDS holding at 1,200 or more after the raise. CAL-0010 (0.40) is graded as registered.
- **Nvidia:** I expect the Dec-11 straddle to expire worth less than its $11.33 cost (about 0.6). The meaningful alternative is a second missed filing date (about 0.25, VULCAN), which would likely move it beyond the strangle's −11.2% breakeven. Horizon: the 12/11 close.

## 7. Anything in the brief or launch message that turned out wrong

- The launch message counted 4 inbox files; 2 more (QUBE packet and image) arrived during the session and were drained.
- WALTER's -001 hearing calendar (Tue House, Thu open Senate) was already corrected by -005 before I read it; nothing of mine carried it.

## COMPLETION — TERRY — 2026-12-07
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md, AGENTS/TERRY/STATUS.md, AGENTS/TERRY/archive/STATUS_ARCHIVE_2026-12-07.md, AGENTS/TERRY/SETUPS.tsv, AGENTS/TERRY/SIGNALS.tsv, AGENTS/TERRY/board_log.tsv, AGENTS/TERRY/registry/corrections_receipts.tsv, AGENTS/TERRY/history/QQQ_POSITION_HISTORY.md, AGENTS/TERRY/inbox/ (6 files to processed/), AGENTS/QUBE/inbox/2026-12-07_from-TERRY_qqq-history-row-78-1207.md, this memo
RESULT: CoreWeave's $3.0B raise verified at EDGAR (net about $2,960.4M, settles 12/09; loan "in the process of entering into", no spread or price): no trigger, kill or void term met or changed, WQ-831 C no-entry unchanged; thesis weakened; rec let the card lapse 12/11 (odds ordered about 0.01). 12/07 close not graded: PROME checks CRWV's close after 16:15 ET; under $48.00 = NOT FIRED, no session tonight. Nvidia NO CARD (Dec-11 straddle ±8.7% vs TERRY's about 7%); inbox 4 then 6 files to 0, all NO CARD except the QQQ capture booked on row 78; BOARD 5 cards logged.
GAPS: CoreWeave earnings date still unread (no IR date, no 8-K); 12/07 CDS print not read (LIQUID's, posts about 20:15 ET). ledger_sweep check E substring defect STILL UNRESOLVED (carried).
WILL_NEEDS: None. (Withdrawing the CoreWeave card early would be his ruling; TERRY does not recommend asking.)
FOLLOW-UP: PROME, after 16:15 ET: CRWV regular-session close; at $48.00 or higher, LIQUID's 12/07 DTCC read plus an EDGAR loan 8-K check, then a TERRY grade that night or before the 12/08 open.
