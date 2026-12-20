# TRADE CARD TEMPLATE

Copy this into `setups/YYYY-MM-DD_<ticker>_<structure>.md` for every actionable setup.

**Base rate and the owning desk's line (WQ-904 A as amended, Will 2026-12-12 19:53 ET; record `PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md`).** On each new card TERRY runs the shared base-rate script for the card's ticker and asks the desk that owns the instrument for one line: its evidence leans above those odds, below them, or not at all; why; and what would change that. "No lean" is a complete answer and never a veto. No desk is required to give a probability, and the card does not wait for the line: a desk that has not answered is named as silent (`RISK_SCORING.md` § 1b). The script's output is labelled as what it measures: a level reached at a DAILY CLOSE at some point inside a historical window. That is not finishing beyond the level on a named date, not an intraday touch and not the option making money; "insufficient history" is an allowed output; a test on one stock shows the script runs, not that its odds are accurate across stocks and funds. **The script:** `python3 FORGE/tools/market-data/base_rate.py <TICKER> --below|--above <LEVEL> --date <a trading day>` from the repository root (`--sessions <N>` in place of `--date`; `--since` only when the owning desk names a sample start); built by DAEDALUS, committed by PROME (88fd8aefd3), independently read 12/12 (PROME's reader ledgers of that date). **Copy rules:** copy the `Window:` line with every figure line, never a figure line alone; "Reached" and "Finished" are separate figures, never blended; check the printed session count and that the latest-close date is the last session; a `STALE FEED` run goes on no card; rc 1 can be a crash on a zero-session date, not only INSUFFICIENT HISTORY. Since 2026-12-16 (commit d6032cb2d3): copy any `REFUSED`, `CLOSED-DAY BARS dropped`, `MISSING SESSIONS`, `Excluded:` or `CALENDAR LIMIT` line onto the card with the figure; if the volatility-matched figure reads WITHHELD, the card says WITHHELD, never an earlier run's figure.

## Bank-event clause (WQ-934 A, Will 2026-12-16; amended by WQ-943 A, Will 2026-12-20)

*Records: `PROME/proposals/2026-12-16_wq934-bank-event-RULED.md` and `PROME/proposals/2026-12-20_wq943-RULED.md`. Encoded 2026-12-20 by TERRY (terry-943-6ab) from its agreed text of 12/16 and 12/18, changed only where WQ-943 points 2 and 3 change it. This section is the one home of what a bank event, credible emerging trouble, or a LIQUID funding call or funding review does to an unfilled order on a card. The definitions are not copied here: what REGINALD names (serious, other, candidate, bank-wide, credible emerging trouble) and how each ends are in `AGENTS/REGINALD/registry/BANK_EVENTS.md`; LIQUID's funding call, funding review and their clearing lines ("funding call cleared", "funding review cleared") are in `AGENTS/LIQUID/CLAUDE.md` § FUNDING CALL AND FUNDING REVIEW. Changing anything below is a change of rule and goes to Will.*

**Which cards carry it.** A card carries this clause when its instrument, or the stock or fund under its options, is (1) KRE, or another fund made up mainly of US bank stocks, or (2) the stock of one bank or bank holding company. Every such card written or approved from 2026-12-20 carries it and says so in its § 2. No other card carries it, by implication or by analogy: a card on a broad market fund, a broad financials fund such as XLF, a credit fund or anything else does not. If a market-wide funding call should void or hold an order on such a card, that condition is written into that card's own terms, explicitly, when the card is written or revised, and Will approves it with the card; it points to LIQUID's section for what a call is and restates no level. Conditions Will has already approved on any card stay exactly as approved. The clause covers unfilled orders only; what a filled position does on a bank event is a separate line on each card.

**Void.** Before a fill, the order is void when, after the card is approved, REGINALD names a serious event at any bank of any size or calls trouble bank-wide, or LIQUID makes a funding call. A void order does not come back by itself: a new one needs a fresh price and Will's approval, even after KREW's ordinary odds resume. A card written while an event, a funding call or a funding review is open names it and says why it is still offered.

**Caution.** An "other" event REGINALD names goes to Will as a caution beside the card the same session, whether it is at one bank or the same trouble at two or more banks. It voids nothing and holds nothing; the same lesser trouble at several banks is not bank-wide by itself. If REGINALD later calls the trouble bank-wide, or names a serious event, the void line applies. A new fire on one of LIQUID's credit lines is also a caution only. A candidate changes nothing on the card; any caution KREW shows beside its own odds is KREW's.

**Temporary review.** When REGINALD calls credible emerging trouble or LIQUID calls a funding review, the order is on hold: no new order is placed. TERRY reviews it the same session with REGINALD's or LIQUID's facts and tells Will that session what is known, what is not, and TERRY's recommendation. The order **stands** when whichever desk started the hold has ended it (REGINALD withdraws the call, says the trouble is contained, or names it as an "other" event; LIQUID writes "funding review cleared") and TERRY has re-checked the card's price terms. The order is **void** when the void line above is met or the card's entry window ends. If neither has happened by the next session, TERRY says so to Will and he decides. A hold starts only this way, never because a lesser incident is shared by several banks.

**Cards on one bank's own stock.** Any event REGINALD names at that bank, serious or other, voids the order.

**Will's broker, and silence.** A hold or a void on our records cancels nothing at Will's broker; only Will can. If an order could be working there, he is told at once. Silence never puts an order back: a hold ends only by the dated lines named above, and a desk that has written nothing has cleared nothing.

```markdown
# TRADE CARD — [Ticker / Instrument] — [Direction / Structure]
**Date:** YYYY-MM-DD
**Setup ID:** TRY-XXX
**Thesis owner:** [NEXUS / domain agent / Will]
**Thesis reference:** [file/path + date, or Will prompt]
**Terry verdict:** [CLEAN / CONDITIONAL / BAD STRUCTURE / NO TRADE]
**Recommendation (RISK_SCORING.md § 1b):** [ACT / WAIT / PASS + reasons]
- Cause:
- Why it deserves consideration + gradeable claim:
- Cost:
- How it can lose:
- Held on the same bet: [contracts; combined dollars at risk with this piece; gain of held lines on the named move; or "unknown"]
**Confidence in trade structure:** High/Medium/Low
**Data freshness:** [prices as-of; option chain as-of; broker position truth as-of]

## 0. Missing inputs / hard caveats
- [ ] Live price checked
- [ ] Option chain checked OR marked conditional
- [ ] Existing position truth checked OR `[POSITION_STATE_UNKNOWN]`
- [ ] Catalyst dates checked
- [ ] Thesis owner current enough

## 0b. Construction habits (Will 2026-11-26 21:32 ET, "yes send TERRY the four habits with those adjustments"; practice, not a rule; PROME packet `inbox/processed/2026-11-26_from-PROME_will-word-four-construction-habits.md`)
- [ ] **Checkable entry conditions only.** Every entry condition can be verified by a desk from a source it can reach. If Will adds one at approval that cannot be checked, tell him then, in the window where he adds it.
- [ ] **Window reaches the time stop.** The entry window runs to the card's own time stop; the card says the approval stays open that long. Live price check at entry unchanged (root rule #4).
- [ ] **Cap from a priced chain.** The cost cap is set from a priced option chain (a screen, re-checked at order time). A cap set below the quote on purpose is allowed; the card says it is deliberate.
- [ ] **Flag a tight exit, do not widen it.** If an exit sits inside one day's normal move of the last print, say so on the card with the distance in figures and let Will choose. Not writing the card that day is an acceptable answer.

## 1. One-line setup
[What this trade is trying to express, in trader language.]

## 2. Preconditions
- **Thesis precondition:** [what must be true]
- **Tape precondition:** [price/level/trend/vol/liquidity requirement]
- **Catalyst precondition:** [event/date/confirmation requirement]
- **Do NOT trade if:** [conditions that block]
- **Bank-event clause:** [KRE or bank card: "carries the bank-event clause (TRADE_CARD_TEMPLATE.md § Bank-event clause)", naming any event, funding call or funding review open at writing and why the card is still offered. Any other card: "none", or its own funding-call condition written out for Will's approval]

## 3. Chart / tape read
| Item | Read |
|---|---|
| Current price | [value + as-of] |
| Trend | [up/down/range; daily/weekly] |
| Key support | [levels] |
| Key resistance | [levels] |
| Relative strength | [vs SPY/KRE/HYG/etc.] |
| Vol / gap risk | [VIX/IV/event gaps] |
| Liquidity | [volume / bid-ask / option OI if known] |

## 4. Entry
- **Trigger:** [price/close/level/event]
- **Preferred entry zone:** [range]
- **Do not chase:** [level/condition]
- **If missed:** [wait/reprice/no trade]

## 5. Structure
- **Instrument:** [stock/ETF/options/spread]
- **Expiry / tenor:** [date/window]
- **Strike / spread:** [if options]
- **Alternatives considered:** [shares vs options vs spreads]
- **Why this expression:** [risk/reward/timing/liquidity]

## 6. Risk / scoring

### 6a. EFFECTIVE-N — independence audit (MANDATORY; complete before sizing)
> *Size to what is genuinely independent, not to how many reasons you can list. Adopted 2026-07-26 (Will-approved) — see `research/SIGNAL_COMBINATION_2026-07-26.md` SC-03.*

| Field | Entry |
|---|---|
| **Claimed corroborating legs (N_claimed)** | [how many separate reasons/positions support this] |
| **Shared antecedent(s)** | [the ONE event/fact that would kill more than one leg at once — name it, or write "none found"] |
| **EFFECTIVE N (N_eff)** | [the honest independent count + one line of reasoning] |
| **Sizing reference** | **size to N_eff, never to N_claimed** |

- If **N_eff = 1**, say so plainly and size as a single view — however many legs are listed.
- If `N_claimed > N_eff` and the sizing does not reflect the gap, **that is the finding** — flag it before Will sees the card.
- Applies to *book* independence too: does this card share a falsifier with a position already on?

- **Risk unit / max loss budget:** [$ / % / R]
- **Edge estimate:** [qualitative or quantified; if probability-style, p_model vs p_market]
- **Base rate + owning desk's line (WQ-904 A, note above):** [shared-script output with its `Window:` line, labelled as a daily-close-within-a-window rate; the desk's one line: above / below / no lean, why, what would change it; or "silent"]
- **Kelly reference:** [if applicable; **0.25× cap or lower, never full Kelly** — and never the `f×(1−CV)` variant, which is looser (SC-05, REJECTED)]
- **Sizing proposal:** [contracts/shares/notional; conditional if portfolio unknown] — **must be consistent with N_eff above**
- **Invalidation:** [price / thesis / time]
- **Stop / hedge / exit rule:** [mechanical rule]
- **Gap/event risk:** [known failure mode]
- **Liquidity / spread check:** [acceptable / conditional / blocks trade]
- **Execution block:** [what must be true before Will could act]

## 7. Target / management
- **Target 1:** [level / % / event]
- **Target 2:** [optional]
- **Partial exits:** [rule]
- **Roll rule:** [only if pre-defined]
- **Time stop:** [date / catalyst miss]
- **Review cadence:** [daily/weekly/event-driven]

## 8. Why not / counter-trade
[Best reason this is bad timing or bad structure. Include the PASS reason (RISK_SCORING.md § 1b) if cost, liquidity, timing or invalidation is insufficient.]

## 8b. Trigger forecast — REQUIRED for future cards with a dated falsifier (WQ-493 A)
Write all four fields BEFORE the outcome:
- **Trigger event:** [one clearly defined event, in one sentence. It carries every "Do NOT trade if" line of §2, or names the line it omits. CAL-0019, 2026-12-10: written without the card's odds line, it graded 1 on price while the card was void on that line.]
- **Deadline:** [the falsifier date, including time/timezone when relevant]
- **Resolution basis:** [the observation that decides the event and the exact source/locator]
- **Probability:** [one number from 0 to 1 that the trigger fires before the deadline; label a subjective estimate "subjective"; name the model for a model-derived estimate]

At card write, add one `CALIBRATION.tsv` row: event in `claim`, deadline in
`resolver_date`, probability in `p_forecast`, resolution basis and estimate type/model
in `source`. Leave outcome and Brier unresolved; grade at the deadline using
`RISK_SCORING.md` § 5, Brier = (p_forecast − outcome)^2.

Limits: this measures TRIGGER forecasting, not trade-profit probability. It grants
no new sizing authority: the $500/card and X1 defaults and root rule #5 remain.
No retrospective probabilities on cards written before the October 24 ruling;
the October 22 QQQ, USO and OKTA cards are not back-filled. No new backtesting
requirement. If no dated falsifier exists, state that; any voluntary probability
call still follows `RISK_SCORING.md` § 5.

## 9. Decision
- [ ] APPROVE
- [ ] REJECT
- [ ] REWORK with changes: [what]

**APPROVAL REQUIRED — Will must approve/reject before execution. Terry never executes.**
```
