# MANAGEMENT CARD — KRE held puts (Fidelity Dec-18 60P ×5, Dec-31 65P ×2; Robinhood Jan-15-2027 25P ×1) — harvest, give-back and hold-for-more rules

**Date:** 2026-12-03 (written 11:3x EST, from `date`; session terry-2e, Will's own TERRY window)
**Setup ID:** MGMT-KRE-PUTS-DEC03
**Asked by:** Will, in this window, 2026-12-03 11:34 ET, verbatim *"yes go"*, answering TERRY's offer to write "a short card per line: what would make you take some or all of it, what would make you hold for more, and the give-back line". This card exists on his ask; it is not an expiry reminder or a sell push (USER.md), and it lifts that rule for these lines only as far as his ask reaches.
**Thesis owner:** none on the lines (all Will's own trades, no entry card; history `history/KRE_POSITION_HISTORY.md` K7c, K7d, K8, K13). Bank-credit read: REGINALD (information only, WQ-702 A). KRE direction: KREW (instrument desk, boundary 3).
**Terry verdict:** CONDITIONAL — HOLD-WITH-RULES or HARVEST, Will's choice per line (recommendation in §9). `[POSITION_STATE_INCOMPLETE]`: lines and quantities are the 12/02 intraday mirror (`FORGE/STATUS.md` lines 59–61, 97); nothing from 12/03 broker truth.
**Confidence in structure:** Medium (vendor marks only; the 65P quote did not refresh between 11:05 and 11:35 EST).
**Data freshness:** KRE $66.77 (`chain_fetch.py` spot, 11:35 EST); option marks vendor screen 11:35 EST (SCREENING marks, durable finding 5b: the broker's bid is the price you sell at).

## 0. Hard caveats
- [x] Live price checked (11:35 EST, intraday, not a close).
- [x] Option chain checked: vendor screen only. Dec-18 60P 0.26 / 0.32 (IV 42.7%, OI 30,931, last trade 11:12); Dec-31 65P 1.39 / 1.76 (IV 34.4%, OI 4,007, last trade 11:05; **quote unchanged since 11:05 while KRE moved, so it may be stale**).
- [ ] Existing position truth: NOT checked today → `[POSITION_STATE_INCOMPLETE]`. Will to confirm the lines, or post a broker screen.
- [x] Catalyst dates: H.4.1 (Fed weekly balance sheet, discount-window line) tonight about 16:30 ET; payrolls Fri 12/04; H.8 bank deposits Fri 12/04; FOMC 12/09 (KREW's date).
- [x] Thesis owners current: REGINALD packet 391abb1b4f (10:43 ET today); KREW view unchanged pending its close grade.
- **Entry fields are UNRECOVERABLE (construction rule #20):** preconditions, entry and structure rationale for these lines were never written and are not reconstructed here. This card is management-only.

## 0b. Construction habits
- Checkable conditions only: every rule below reads off a KRE close (any quote screen), Will's own broker bid, or a REGINALD packet. ✅
- Flag a tight exit: see §7. The KRE $68.32 line is $1.55 (2.3%) above 11:35 spot: about 3 average days (KRE's average daily change $0.52, largest $1.82, 20 sessions to 12/02, `snapshot.py`), so one large day can reach it. The 65P $1.00 bid line is $0.39 under the current vendor bid. Both are deliberate: they protect today's gain, and a fade is the likely path.

## 1. One-line setup
Today's gain on Will's KRE puts came from a fear sell-off (the 12/02 post-quantum encryption alert) with **no bank-credit content**; the card decides how much of that gain to keep if the fear fades, and when to hold for more if it turns into a real bank or funding story.

## 2. What paid today, named in figures (construction rule #23)
- **Driver:** a sector-wide equity sell-off. REGINALD (10:43 ET): deposit-and-lending banks −3.4 to −3.7%, preferred basket −0.34% on the day, HYG −0.03%, HY 348 bp [12/02], SOFR−IORB +9 [12/02], no bank 8-K, no regulator action; cause INFERRED as the 12/02 encryption alert (CYPHER: nothing deployed in banking shown broken).
- **What the puts were bought for:** regional-bank credit stress (history file, REGINALD's thesis line). **Today's driver is not that.** Rule #23's test (*did the position move for the reason the card underwrote?*) answers NO. On that axis the rule says reduce, not add, *even when profitable*. This card applies it as a lean, not a command: the lines are Will's.
- **How much of the value is fear premium (model, Black-Scholes, no drift, r 4%; arithmetic, not a forecast):**

| Line | Vendor mid 11:35 | Model at today's implied | Model at KRE's realized vol (19%) | Share that is fear premium |
|---|---|---|---|---|
| Dec-18 60P | 0.29 | 0.30 (IV 43%) | **0.00** | about all of it |
| Dec-31 65P | 1.57 | 1.64 (IV 34%) | **0.66** | about 60% |

## 3. Tape read
| Item | Read |
|---|---|
| Price | KRE $66.77 −2.47% (11:35 EST, intraday); prior close $68.45 (12/02); day low $66.01 (09:45 ET, WALTER one-minute bars) |
| 30-session | −7.82%; range 66.75–74.13; at the range low; −4.49% vs SPY (`snapshot.py`, 30 bars each) |
| Vol | Realized 17.3% (10 sessions) / 18.6% (21) / 17.5% (63) to 12/02 (KREW). Near-money implied 34–43% now |
| Breadth | 166 of 166 KRE holdings down at 09:42 ET (KREW); fund about 0.4 pt under its holdings |
| Liquidity | 60P OI 30,931, spread about 21% of mid; 65P OI 4,007, spread about 23% of mid |

## 4. Scenarios (model values per contract; not a forecast)
| Path | Dec-18 60P | Dec-31 65P | Lines' value (5 + 2 + 25P nil) |
|---|---|---|---|
| Now (vendor bid) | 0.26 | 1.39 | about $408 at the bids |
| Fear fades: KRE $68.32 in 2 sessions, IV 28% | 0.01 | 0.70 | about $145 |
| Full fade: KRE $68.45 in 5 sessions, IV 25% | 0.00 | 0.45 | about $90 |
| Flat 5 sessions, IV 30% | 0.02 | 1.22 | about $255 |
| Fear spreads: KRE $63 in 3 sessions, IV 42% | 0.72 | 3.81 | about $1,120 |
| REG-T-01 hit: KRE $60 in 5 sessions, IV 50% | 1.95 | 6.12 | about $2,200 |

**Forward odds on file (all unscored, each owner's own):** REGINALD: about 75% KRE closes under $68.32 today; about 15% the fear reaches funding (H.4.1 or H.8 jump, or a deposit disclosure) by Fri; about 10% a reversal above $68.32 by the 12/04 close. CYPHER: the scare fades over days to two weeks. KRE under $65 at 12/31: about 32% at realized vol, about 38% at 30% (TERRY's arithmetic, no drift).

## 5. Structure
No new structure. Only sells to close, or holding. No roll is proposed (a roll needs its own card and Will's approval; construction rule #21). Adding is ruled out by construction rule #23 (the driver is not the underwritten one).

## 6. Risk
### 6a. EFFECTIVE-N
| Field | Entry |
|---|---|
| N_claimed | 3 lines |
| Shared antecedent | KRE's price and the market's fear premium on it |
| N_eff | **1** (three expiries of one bet) |
| Sizing reference | one view |

- **Forward max loss = the remaining value, about $408 at the 11:35 vendor bids** (construction rule #20 (d)). The $1,781.69 paid (history §2, DERIVED) is sunk and is not forward risk; the lines are still about $1,370 under it at these bids.
- **Book overlap:** the HYG Jan-15 76P ×2 shares the credit-stress axis; it has not moved today (HYG −0.03%). WAL 65P ×4 (if still held) shares the regional-bank axis.
- **Execution block:** Will's broker bid at the time he acts; Fidelity is two lots on the Dec-18 60P (×2 cash, ×3 "M", FORGE C-2 UNVERIFIED type). Fees not modelled (a few dollars).

## 7. The rules, per line (any order is Will's hand, root rule #5)
**Dec-31 65P ×2 (the line with real sensitivity)**
- **Give-back (sell both):** Will's broker bid at or under **$1.00**, OR a KRE close at or above **$68.32** (REGINALD's reversal line and KREW's support), whichever comes first. ⚠️ Tight by design: the $1.00 bid is $0.39 under the 11:35 vendor bid (about +$1.05 in KRE at delta −0.37, or implied vol settling back toward 30% with KRE flat); one large KRE day reaches $68.32.
- **Partial harvest:** broker bid at or above **$3.00** → sell 1 of 2 (about KRE $63.5 at today's implied).
- **Hold for more (suspends the give-back for that session, and TERRY re-reads the same day):** REGINALD flips BANK-ABSENT. His invalidators: tonight's H.4.1 discount-window figure jumping from $8.886B [11/25]; the preferred basket −2% or more over 3 sessions; a bank naming deposit outflows; investment-grade financials spreads widening.

**Dec-18 60P ×5 (almost all fear premium, 15 days to expiry)**
- **Give-back (sell all):** broker bid at or under **$0.15**, OR a KRE close at or above **$68.32**.
- **Harvest:** broker bid at or above **$0.70** (about KRE $63 at today's implied) → sell all five.
- **Hold for more:** the same REGINALD trigger as above.

**Robinhood Jan-15-2027 25P ×1:** no rule. About nil value, needs KRE −62%; selling costs about what it fetches. Left as the lottery ticket it was bought as (Will 6/26: "lottery, leave it").

- **Review cadence:** each KRE close until 12/18; same-day on any REGINALD or KREW packet. No expiry reminders (USER.md): these rules end when the line ends.

## 8. Why not / counter-case
- **Against harvesting now:** if the fear reaches funding (REGINALD's 15% branch), these lines could be worth $1,100–2,200 (§4), and selling today caps that. The 65P is the one line that would pay on the credit axis the puts were bought for.
- **Against holding:** in REGINALD's 85% of paths with no funding content (about 75% KRE stays under $68.32 today without credit content, about 10% it reverses), the fear premium is likely to bleed: flat KRE with implied at 30% puts the Dec-18 60P at about $0.02 and the 65P at about $1.22 in five sessions; a fade takes them to about $0.00 and $0.45–0.70 (§4). The market is pricing KRE moves at about twice what KRE has actually been doing.
- **Vendor quotes may be stale or optimistic** (finding 5b); the 65P quote did not refresh for 30 minutes. Act on the broker's screen only.

## 8b. Trigger forecast
No dated falsifier: management card, no entry trigger. REGINALD's odds above are his, unscored, cited not adopted. No `CALIBRATION.tsv` row.

## 9. Decision (Will's, per line)
- **TERRY's recommendation:** **sell the Dec-18 60P ×5 today** (about $130–145 at the 11:35 vendor bid to mid, before fees: its value is almost all fear premium and the line is not the credit bet), and **hold the Dec-31 65P ×2 under the §7 rules** (keeps the one line that pays on the credit axis, with a give-back that locks in most of today's gain if the fear fades). Root rule #6 for closing: selling puts on a red day sells them when they are richest; no break involved.
- Alternatives: (B) hold both under the §7 rules; (C) sell both today (about $408 at the vendor bids); (D) no rules, as before.
- [ ] APPROVE (name A/B/C/D, or per line)
- [ ] REJECT
- [ ] REWORK with changes:

**APPROVAL REQUIRED — Will must approve/reject before execution.**

## 10. Addendum 2026-12-03 12:0x EST (WALTER SIG-W-20261203-014; no rule changed)
Eight large tech firms (Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle) backed the 12/2 US post-quantum guidance on 12/2; Cloudflare moved its full post-quantum deadline from 2029 to 2027 (blog 12/3); its CEO says the firm was "briefed on something… a big deal" (his own post). No bank-specific fact. **What it changes:** the fear behind today's KRE move is wider than one government alert, so the fast-fade paths in §4 are less certain than they were at 11:35. **What it does not change:** REGINALD's read (no credit or funding content) and the rules in §7. The give-back lines fire only if KRE actually rebounds or the bids actually fall, and the hold-for-more trigger is still a bank or funding fact, not more cyber news. Recommendation unchanged.

## 11. Addendum 2026-12-03 12:5x EST (KREW packet b45aa01f76, history to 12/02, Yahoo; every graded test NO EDGE, the figures are descriptive; no rule changed)
- **The $68.32 give-back (CORRECTED 13:1x EST by KREW's packet of 13:17, Q15; the 12:5x figures of 58% / 82% applied to breaks a median 0.84% under the line and are withdrawn):** at today's 2.3% distance and KRE's 18.6% volatility, the line was reached within **5 sessions about 28%** of the time and within **20 sessions about 57%** (1,731 matched days). Q15 also found a broken low is reclaimed no more often than any level the same distance away (NO EDGE): $68.32 behaves like ordinary volatility, not support. ⇒ Holding the 65P ×2 under §7 ends in the price give-back within a week only about a quarter of the time; the bid give-back ($1.00) can still fire first if implied volatility settles with KRE flat.
- **The fear premium usually bleeds:** after a −2% day in a calm regime, next-21 realized volatility had a median of 21.3 (quartiles 17.6–27.6) and exceeded 34 in 4 of 44 cases (9%), one of them March 2023. Today's implied is 34–43%. Supports selling the Dec-18 60P ×5.
- **The tail:** a further 10% fall (to about $60.1) within 63 sessions after a deep break: 41% (18 of 44) vs 32% on all days (NO EDGE). 63 sessions is longer than either put has left (about 11 and 19 sessions).
- **What it does to the recommendation (as corrected 13:1x EST):** A stands. With the corrected 28% / 57%, a quick forced give-back on the 65P is less likely than the 12:5x figures said, so C is no longer as close as written at 12:5x; it remains the simpler choice if Will does not want to watch closes. The 60P ×5 sale is unaffected (it rests on the fear premium, not on the line).

## 12. Addendum 2026-12-03 16:2x EST (TERRY, PROME wake prome-58; close facts only, no rule changed, no recommendation pushed)
- **KRE 12/03 close: $67.02, −2.09%** (vendor daily bar, `fetch.py` and yfinance agree, pulled 16:17 EST; WALTER's 16:10 ET pull read $66.99, −2.13%, so the bar was still settling; re-pull before any grade). Day range $66.01–$67.09. That is under KREW's $68.32, above HENRY's $65 and REGINALD's $60.
- **§7 rules against the close:** the $68.32 price give-back is NOT met (close $1.30 under it). The $3.00 and $0.70 harvests are NOT met. Dec-31 65P vendor quote at 16:17 EST is **1.24 / 1.48** (OI 4,007, last trade 15:56), above the $1.00 bid give-back. Dec-18 60P vendor quote at 16:17 EST is **0.08 / 0.26**, a spread of 106% of mid after the close, flagged NONMONO. That bid is below the $0.15 give-back line, but a post-close vendor quote this wide is not a bid anyone can act on (durable finding 5b). Only Will's broker bid in a live session decides that line.
- **Payroll-day inputs on banks, each the desk's own (Fri 12/04 08:30 ET):** KREW SET 6 (7cab21f12a): on payroll days when the 10-year jumped, KRE beat SPY, median +1.13 points, 16 days since 2022. REGINALD's recount of the same list: 10 of 16, but only 4 of the 9 days since 2024, median −0.32. ⇒ TERRY reads no reliable sign for KRE on a hot, rates-up print. The recent part of the sample went the other way more often than not, so the card's paths in §4 are not shifted for payrolls. HENRY's pre-print cells (PREREG 15:21 ET) put a HOT print at 25%.
- **Still to come tonight:** REGINALD's H.4.1 discount-window read (the hold-for-more trigger, from $8.886B [11/25]) and KREW's settled-close packet. TERRY re-reads the card the same evening if either changes a fact here.

## 13. Addendum 2026-12-03 16:3x EST (KREW view-change packet 47c7b3de16, 16:33 ET; REGINALD 16:31 ET; ORACLE 16:25 ET; facts only, no rule changed, recommendation A unchanged)
- **KREW's view CHANGED (instrument desk, boundary 3):** the support zone ($68.32–68.54) TESTED-BROKE on the settled close of $67.02. KREW names the cause a fear shock, not rates, and still claims no directional edge beyond the base rate. Its unscored odds at some close by 12/31: **under $65 about 50% (was 30%)**, under $60 about 8% (was 5%), under $62.62 about 22%, **back at or above $68.32 about 60%**. Within 5 sessions $68.32 is reached about 35%, within 20 about 63% (§11 had 28% / 57% at 2.3% distance; now 1.94%). KREW's invalidators: a close above $68.54 within 5 sessions; KRE up on yield-up days more than once; a bank-specific event.
- **REGINALD: no invalidator met, so the §7 hold-for-more trigger is OFF.** Discount-window primary credit **$9.125B [Wed 12/02]**, up $0.239B from $8.886B [11/25] (H.4.1 12/03, Table 1; matches LIQUID). That data ends the day before the 12/03 fall. The preferred basket is +0.42% over 11/30→12/03 (−0.98% on 12/03 alone). No bank 8-K names deposit outflows. REGINALD's own odds: KRE at or above $68.32 by 12/11 about 35%. A hot print is about even for KRE vs SPY; on a cold print KRE is up on the day about 70%. Its next tests: H.8 small-bank borrowings 12/04, and REG-38 (basket −2% on any window by 12/11, 10%).
- **ORACLE (venues, ESTIMATE, thin rungs):** payroll markets lean hotter than HENRY's frame, HOT about 40–44% vs his 25%, COLD about 18–20% vs 25%.
- **What the facts do to the lines, in figures:**
  - Both of the card's price outcomes became more likely at once, which is what higher volatility does. The give-back price line ($68.32) is now about 35% within a week (was 28%).
  - KREW's 50% for a close under $65 by 12/31 is a TOUCH figure. It is roughly consistent with §4's terminal 32–38% for the Dec-31 65P finishing in the money, and moves that line's case for holding modestly up.
  - For the Dec-18 60P, under $60 by 12/31 is about 8% on KREW's figures and about 4% on REGINALD's (its own unscored odds), and less by 12/18. A random walk at KRE's 18% realized volatility gives about 3% for under $60 and about 54% for under $65 by 12/31 (PROME relay of REGINALD's arithmetic). Nothing in tonight's reads changes the fear-premium reasoning in §2 and §11.
  - Nothing fired: no harvest, no give-back, no hold-for-more.
