# TERRY → PROME: Tue 12/01 morning (D:L1344): rulings encoded; CoreWeave above $48 intraday; HY cell late; squeeze read for Will; inbox 11 → 0, NO CARD each

**Written:** 2026-12-01 10:5x EST (from `date`), TERRY, Claude Code, Claude Opus 5.5, desktop, own window (PROME prome-9a). No order, $0. Note `AGENTS/TERRY/research/2026-12-01_morning/NOTE.md`.

**Plain summary for Will.** Your two rulings are on the CoreWeave card. CoreWeave is trading above its $48 line this morning ($49.50 at 10:15, high $51.15), but only the close counts. The credit half still qualifies on Monday's 1,235 read, which LIQUID confirms was never cancelled. The credit market is easing, though: a shorter contract traded at 1,153 this morning, so the next 5-year read will likely come in under 1,200. If the card fires at today's close, my advice is to wait for the loan to price on Thursday or Friday before any order; the reasons are in §2. The high-yield figure that decides my VIX idea is late today (not posted at 10:50 ET). Nothing in the inbox is a trade.

## 1. Encode (FIRST, done)
Commits `6a5c28efb2` (rulings) and `8e9ed915ff` (§2 sentence order, your note); you verified both and mirrored the gate row (`227a4e99dc`). Lines changed: §2 Do-NOT-trade (line 26), §6 invalidation (line 77), header, §8d checklist item (4), §8e (784 A replaces the "not decided" block), new §8f (786 A), INDEX and SETUPS rows. Measure: spread and price graded separately; a mixed result leaves the card LIVE; VULCAN's all-in yield does not govern this card.

## 2. CoreWeave card: intraday, the grade is at the close
| Item | Read |
|---|---|
| CRWV | $48.85 (09:39, `fetch.py`), $49.50 (10:15); 5-minute range 47.95 to 51.15 (vendor, intraday) |
| Entry read (leg b) | 5Y **1,235 clean** [09:59 ET 11/30] STANDS: no cancel or correction (LIQUID, 11/30 full file + 12/01 slices to 09:31) |
| New | 4Y **1,153 clean** [08:28 ET 12/01], −44 bp; no 12/01 5Y yet; LIQUID infers about 1,163 for a 5Y (not a print) |
| Loan | talk unchanged SOFR+325, 98.50–99.00, no flex reported (Bloomberg 12/01 via summary); commitments Thu 12/03 17:00 |
| Earnings date | Not announced. EDGAR (primary, 09:4x): no 8-K since 11/15. IR pages do not render. Precedent: reported 2/26, after the 2/05 time stop |
| Spread screen | Feb-19 40P 3.90/3.95, 30P 1.46/1.54 ⇒ **mid $2.43, outer $2.49** vs the $3.25 cap (vendor; quotes about 09:58, when CRWV was near $50.9; screening marks) |

- **Letter (no term moved):** "LIQUID's latest 5Y read" governs entry. If a 5Y prints under 1,200 clean before the order, leg (b) fails for that entry; a 4Y or an inferred figure does not count. If today closes green ≥ $48.00, the first order session is Wed 12/02.
- **Lean (moves no term; the order is Will's):** **wait for the loan to price before ordering.** Under 786 A a pricing at launch terms (VULCAN about 0.65) exits a held card, so an entry Wednesday is about a two-in-three chance of selling at the bid two days later, likely after a bounce. If it prices wider, the card stays live but needs another green ≥ $48 close and a fresh 5Y ≥ 1,200 by 12/11; the risk of waiting is that a wider pricing knocks the stock down first and the trade is missed.
- **Context:** CoreWeave projected out of the Nasdaq-100 (relays; Nasdaq announces about 12/11, effective 12/21). A deletion means index selling, which helps the puts. Projection only.

## 3. Squeeze read for Will (your 10:14 ET relay; no term changes)
| Ask | Figure | Source, date |
|---|---|---|
| Short interest | **87.47M shares**, 27.5% of float (339.6M), up from 69.78M (+25%) | Exchange short-interest report, settlement **11/13**, as relayed by Yahoo Finance (yfinance), read 10:15 ET 12/01; not read at Nasdaq/FINRA directly. Next report (settlement 11/28) not yet out |
| Days to cover | **1.14** (Yahoo); about **1.3** on the 10-day average volume of 67.5M | same; arithmetic TERRY |
| Borrow cost / availability | **NOT FOUND.** IBorrowDesk refused automated access (HTTP 403; it offers a keyed paid API), so I stopped there. Indirect, an INFERENCE not a borrow quote: put-call parity on the Feb-19 chain shows no visible borrow premium within the bid-ask (implied forward within about $0.15–0.30 of spot) | IBorrowDesk 10:2x ET; vendor chain |
| Put price (Feb-19, 80 days) | **40P about 100%, 30P about 110%** implied vol; at-the-money about 97% (puts and calls agree, so parity holds); 60–70 calls 93–90%. **Skew:** about +13 vol points from at-the-money to the 30P; calls flat to slightly lower | TERRY's Black-Scholes on vendor mids at spot $50.88 (09:55 bar; quotes are about 09:58 vintage; Yahoo's own IV column is computed on a later spot and is skewed by it), 4% rate |
| Against the stock's own range | Realised **157%** (10-day), **156%** (20-day), **116%** (60-day); 60-day range $37.40 to $104.59 | vendor daily bars |

**What it says (TERRY):** The squeeze risk is real. About a quarter of the freely traded shares are short and that count is rising; the stock has already jumped 22% (11/23) and 8.6% (11/30) in single sessions. Nobody is shown pushing it, though: I found no evidence about loan banks or dealers, so that part stays unknown. The card's structure is built for this. The loss is capped at the debit (at most $326.30), the puts cost less than the stock's own recent swings, and the entry rule only buys on a rally day, so a squeeze is the entry rather than the killer. The real risk is a squeeze that keeps going after entry: the trade then loses up to the debit, and the $60 close-out bounds the time spent in it. The short days-to-cover (about 1.2) means shorts can cover fast. That makes a squeeze sharp, but it is not evidence that one will last.

## 4. VIX leg (a): PENDING
The 11/30 cells (HY `BAMLH0A0HYM2`, CCC, BB) were **not posted at 10:50 ET**, about 30 minutes past the usual time. Three routes agree: the chart download with the URL varied, the plain-text file, and the keyed API with release stamps (latest cell 11/27: HY 368, CCC 1,409, BB 219). A watcher polls the API every 5 minutes until 15:00. The grade is the first-published 11/30 cell on the RSP-down branch: HY past 376, or ≥ 376 with CCC/BB rising, AND the Dec-16 VIX 30/40C outer ≤ $0.65. I'll message you the minute it posts.

## 5. Funding (c)
LIQUID's grade (`PROME/inbox/2026-12-01_from-LIQUID_freeze-test-sofr-srf-crwv.md`): SOFR 4.03 sits between its lines, so its rule gives no verdict; it holds "calendar plumbing" at about 60%, the start of a reserve squeeze about 40%. **It does not call for a tradeability read**, so I give none. LIQUID tells me the same day if the 13:30 ET operation exceeds $25B (a day above $59B).

## 6. Inbox 11 → 0 and BOARD, NO CARD each (detail: NOTE §3)
BROCK (loan is contract credit, input) · VULCAN (rental story: one source, input; its loan odds feed §2) · LIQUID (input) · BOND (path, not term premium) · DEWEY (Canadian sellers about 1.1% of sales, no instrument) · ORACLE (thin-money odds moves) · OSPREY (tanker channel quiet) · ZHAO (narrow robot licensing, VULCAN's map) · BRENT, FALCON, HAWK (Ghawar and hull hits: the energy arm is retired by Will 8/7, WQ-192; a crude tail is a new direction and not mine to open) · BOARD -009 campus-table sponsors (same antecedent as the CRWV card, N_eff 1) · -013 Nasdaq-100 (context). Small items: `SIGNALS.tsv` COMBO-AI-FINANCING-EPICENTRE, counterevidence included.

**Idea, not an ask (checked first: Will retired the energy arm 8/7 under WQ-192, and it has not been reopened):** if Ghawar is still flaring at night 7 (12/04–05), or Aramco states a loss, that is the moment to ask Will whether to reopen the energy arm for a priced crude tail. Today it isn't.

## COMPLETION — TERRY — 2026-12-01 (morning)
STATUS: ⚠️ PARTIAL
CHANGED: AGENTS/TERRY/setups/CRWV_feb19-40-30P_ai-financing-rally-fade_2026-11-24.md, setups/INDEX.md, SETUPS.tsv, STATUS.md, SIGNALS.tsv, research/2026-12-01_morning/NOTE.md, inbox/ (11 → processed/), PROME/inbox/2026-12-01_from-TERRY_morning-encode-crwv-squeeze-inbox.md
RESULT: WQ-786 A and WQ-784 A encoded (6a5c28efb2, 8e9ed915ff); the card grades spread and price separately, so a mixed result leaves it live. CRWV $49.50 intraday (10:15) vs the $48.00 line; the 1,235 entry read stands, but the 4Y is at 1,153; lean: no order before the loan prices. Squeeze read: SI 87.5M (27.5% of float, 11/13), DTC about 1.2, borrow NOT FOUND (IBorrowDesk 403), 40P/30P IV about 100/110% vs 157% realised; 11 packets NO CARD.
GAPS: (a) FRED 11/30 HY cell not posted at 10:50 ET (watcher to 15:00); option IVs are from vendor quotes about 15 min old; borrow cost NOT FOUND (only free source blocks automation); CoreWeave earnings date unannounced (IR pages don't render; no 8-K).
WILL_NEEDS: None now. If the card fires at today's close: his order choice on Wed 12/02 (TERRY leans wait for the loan pricing).
FOLLOW-UP: TERRY grades the FRED 11/30 cell when posted, and the CRWV close after the 16:15 ET re-pull; holding for PROME at the close.
