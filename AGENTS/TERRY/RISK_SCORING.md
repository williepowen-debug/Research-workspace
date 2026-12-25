# TERRY Risk Scoring + Calibration

**Created:** 2026-06-21  
**Purpose:** turn thesis conviction into disciplined trade sizing, risk gates, and postmortem learning without giving TERRY execution authority.

---

## Core Rule

TERRY may estimate edge and propose structure. TERRY never executes.

Every actionable output still ends with:

> **APPROVAL REQUIRED — Will must approve/reject before execution.**

---

## 1. Pre-Trade Risk Checklist

Before a trade card can be marked `PROPOSED`, answer these:

| Gate | Question | Required answer |
|---|---|---|
| Thesis owner | Who owns the underlying truth? | NEXUS/domain agent/Will, with file/source |
| Edge | What is mispriced or mistimed? | a specific reason the price may be wrong or the move unfinished, or "unproven" with the view stated (§ 1b); not "the price agrees" |
| Catalyst | What forces repricing before time stop? | date/event/threshold |
| Entry | Where is entry acceptable? | trigger + no-chase level |
| Structure | Why this instrument/expiry/strike/spread? | structure beats alternatives |
| **Independence** | **How many of the supporting legs are genuinely independent?** | **`N_eff` stated, with the shared antecedent named — see §2b** |
| Max loss | What is the maximum acceptable loss? | $ / % portfolio / R unit |
| Invalidation | What proves the trade wrong? | price, thesis, time, or event |
| Liquidity | Can we enter/exit without stupid spread cost? | bid/ask, OI/volume, or [CHAIN_NEEDED] |
| Event risk | What gap/catalyst risk can bypass stops? | known and sized |
| Position truth | Does existing exposure matter? | broker/Will truth or `[POSITION_STATE_UNKNOWN]` |

If any gate is missing, output `CONDITIONAL` or `NO TRADE`, not `PROPOSED`, and say which gate and what would fill it. An Edge answer of "unproven", with the view and its uncertainty stated, is an answer and not a missing gate (§ 1b). The other ten gates keep their required answers.

---

## 1b. Recommendation when the cause or the edge is unproven

**Ruled:** Will, 2026-12-11 14:00 ET, WILL_QUEUE row 896 option A, with his direction on held positions. Record: `PROME/proposals/2026-12-11_wq896-RULED.md`. **This section is the only home of these words; other files point here.**

**The rule.** Every reasoned idea ends in a recommendation: **ACT**, **WAIT** or **PASS**, with its reasons, its cost and how it loses. An idea is reasoned when it names an instrument, a direction and a reason that a desk, Will or TERRY holds.

**Unproven is not negative.** The cause of a move and the Edge gate (§ 1) may be answered "unproven". The view and its uncertainty are then stated, the size is small if the idea is acted on, and the recommendation rests on its reasons. No other gate may be answered "unproven": Thesis owner, Catalyst, Entry, Structure, Independence, Max loss, Invalidation, Liquidity, Event risk and Position truth keep their required answers. ACT is not recommended while Max loss, Invalidation, Liquidity, Event risk or Position truth is unanswered.

**The form.** Five lines, each filled in:

| Line | Must contain |
|---|---|
| **Cause** | What is known, what is not, and each explanation still standing. Whose view the idea rests on (a desk's, Will's or TERRY's); a silent owning desk is named as silent. For an explanation this card does not underwrite: whether it is its own idea (recommendation, vehicle, whose view) or why not. |
| **Why it deserves consideration** | A specific reason the price may be wrong or the move unfinished, and a claim that can be graded (what, by when). A number for the odds where there is a basis, labelled subjective. The number is never a condition of the recommendation. |
| **What the instrument costs** | Debit, break-even, payoff at the target, implied against realised volatility, each with source and time. |
| **How it can lose** | The refuter levels, time decay, volatility falling, and any held position that dies to the same thing (§ 2b). |
| **Recommendation** | ACT, WAIT or PASS, with the specific reasons. WAIT names an observable price or event, the date the idea is dropped if it has not come, and what is lost in dollars (or, if not known, in words) if the move goes first; a WAIT without all three is a PASS and says so. A WAIT never waits for a desk to call a share price: desks supply facts and odds, and the trade view may be TERRY's, labelled as TERRY's. KREW on KRE and QUBE on QQQ are used as they stand (`CLAUDE.md` hard boundary 3). PASS names its concrete reason. |

**Reasons to pass.** A recommendation is brought unless there is a concrete reason against, and a PASS names its concrete reason. The left column lists reasons that suffice on their own; the right column lists reasons that never suffice alone.

| A reason to PASS on its own | Not a reason to PASS on its own |
|---|---|
| The instrument costs too much for its payoff | The cause is not proven |
| The loss cannot be defined, or the refuter sits inside ordinary noise for the tenor | No edge has been proven |
| No horizon, or no statement of what would change the view | The trigger has not fired |
| An event date not taken from the issuer or a primary source | The owning desk is silent |
| No two-sided market on the named legs | The book already holds the same bet |
| The only reason offered is that the price agrees, and the follow-through test below is not met (Follow-through, below) | |

**Not fired.** A NOT-FIRED card carries a recommendation like any other and may recommend ACT. Approving it is Will's per-card exception to the fired-trigger rule (`STATUS.md` standing rules), and the card says so on its face. ACT is a recommendation, never permission to execute, and approving the exception waives no other guard: X1 and a size above the $500 default stay separate per-card choices (`RISK_RULES.md` durable finding 1, October 20 amendment).

**A held position is a sizing fact.** Will, 2026-12-11 14:00 ET, verbatim: "I do want to change how having like one contract or position on a trade marks it as held already.  Meaning if a potential trade seems to be gaining momentum or growing in conviction or evidence I would want to act on that." The three sentences below are PROME's reading in the ruling record, not Will's words.
1. A held position on the same bet is never by itself a reason to PASS.
2. The card states the held contracts, the combined dollars at risk on the shared bet with the new piece added (one number, § 2b), and what the held lines gain on the move the idea names, with the basis of that figure. A figure that is not known is written "unknown"; the Position truth gate is then unanswered, and the card asks Will for the figure (`CLAUDE.md` Mode 4), never a PASS for that reason.
3. When the owning desk's odds or evidence have strengthened since the held lines were bought, the card says so and brings the add to Will as a priced choice. Construction rule #23 (no add without a named driver) limits what the card's evidence supports and what TERRY recommends on an add; it never stops a priced add from reaching Will (Delivery, below).

**Follow-through: an earlier view being proven right.** Will, 2026-12-11 16:51 ET, WILL_QUEUE row 898 option C, verbatim: "ok 898 C". Record: `PROME/proposals/2026-12-11_wq898-RULED.md`. His description, verbatim: "What I meant by momentum is seeing that we are right and that our trade is working or would have been working if we made it." The rule, as he was shown it, verbatim: "momentum means a view we wrote down BEFORE the move is being proven right. Test, both parts: a dated earlier view is on our record (a desk forecast, a TERRY card or worth-a-look row, a paper-book row, or your own stated view), and since then the price has moved its way (the held or paper position is in profit, or the desk has raised its odds). When both hold, TERRY must bring a priced follow-through choice that session and may not pass on the ground that only the price agrees. A moving price with no earlier view on record stays as in A." Option A's sentence, verbatim: "Price alone stays a reason TERRY may recommend a pass; the idea still reaches you priced, with the pass beside it." The four sentences below are PROME's reading in the ruling record, not Will's words.
1. A follow-through card ends in ACT, WAIT or PASS like any card. Cost against payoff, a missing exit line and the other reasons in the left column above remain grounds, with the numbers shown; the card prices what is left of the payoff after the move.
2. "That session" is the TERRY session in which both parts are first seen to hold, or the first TERRY session after they hold.
3. "Your own stated view" is Will's view as recorded, with its date, before the move (a card, a queue row, a ruling record or a desk file quoting him).
4. Whether the earlier view was acted on does not matter.

**Best trade first.** Will, 2026-12-25 11:45 and 11:46 ET, TERRY window, verbatim: "it seems like almost always the cards are wait or advising me not to place the trade.  So perhaps I have fell into a habit of assuming there is no action to take" and "okay I would like you to develope this plan and we will implement it now." When Will asks what is out there, the answer opens with the single strongest trade found, in either direction: cost, worst case, best case, odds and whose they are, what waiting could cost, and a plain "I would take it" or "I would pass, because". A pass does not remove the trade from view; Will may overrule it. If nothing usable was found, the answer says so and names the closest. This is an answer to a question, not a daily quota. Each one shown is logged with his answer and his reason if he gives one (`CARD_LEDGER.tsv`; odds in `CALIBRATION.tsv`), so `setups/LOOKBACK.md` can grade it.

**Delivery.** The recommendation goes to PROME in that session's memo for the next brief. A file is the record, not the delivery (USER.md, 2026-10-31: Will's only window is the chat).

**Unchanged.** Root rule #5, root rule #6, X1, the $500 card default and 1R = $250, the fired-trigger rule, every Non-Negotiable, construction rule #17 on any add, and the requirement that a card define its loss before anything else. An ACT given on a session of the wrong colour names the next session of the right colour for the order, or the break test it relies on (`RISK_RULES.md` § Breaking root rule #6).

---

## 2. Edge Score

For directional trades:

```text
edge_score = expected_return / max_loss
```

For probability / prediction-market style trades:

```text
edge = p_model - p_market
EV = p_model * payoff_if_right - (1 - p_model) * loss_if_wrong
```

For options:

```text
edge must beat spread + theta + event-vol risk
```

TERRY should state edge qualitatively unless inputs are real:

| Score | Meaning | Action |
|---|---|---|
| Negative | the cost exceeds what the view is worth, or the view is against | PASS, with the reason (§ 1b) |
| Unclear | a reasoned view, cause or edge unproven | a recommendation under § 1b, size small if ACT |
| Small | edge exists but fragile | a recommendation under § 1b, size small |
| Moderate | edge + catalyst + structure align | proposed card |
| Strong | edge + catalyst + cheap structure + clear invalidation | high-quality setup, still approval required |

Never invent a precise p_model. If probability is subjective, label it subjective.

---

## 2b. EFFECTIVE-N — the independence discount

**Adopted 2026-07-26, Will-approved.** Source grade: `research/SIGNAL_COMBINATION_2026-07-26.md` **SC-03**. Fleet sibling: **NEXUS's Discipline F** (same insight, reached independently).

**The rule:**

> **Size to the number of *independent* views, never to the number of reasons you can list.**

Every actionable card states three things before sizing:

```text
N_claimed          = how many separate legs/reasons support this
shared antecedent  = the ONE event or fact that kills more than one at once
N_eff              = the honest independent count (+ one line of reasoning)
```

**Why it binds.** The Fundamental Law of Active Management gives combined risk-adjusted edge as `IR = IC × √N` — but **N is the *effective independent* count, not the signal count.** Legs that die to the same falsifier are one view wearing several hats. Sizing as though they were several is the specific mechanism behind *"I was right about the direction and still lost badly."*

**The worked example is our own book, not a textbook.** The regional-bank put basket — KRE ≈ −$2,225, OZK ≈ −$1,641, WAL ≈ −$1,425, **≈ −$5,291 total** — is three legs sharing **one** falsifier (regional-bank credit doesn't crack). `N_claimed = 3`, `N_eff ≈ 1.2`, sized as 3.

**Two honest limits on the rule, so it isn't over-applied:**
1. **Multi-leg expression of one thesis can be legitimate** — it diversifies idiosyncratic timing and single-name defense. The error is not owning three legs; it is **sizing three legs as three views.**
2. **This is not the only mechanism.** That same basket's loss came primarily from the 7/17 tenor/depth diagnosis (a slow-grind thesis in deep-OTM crash instruments). **Correlation set the size; tenor set the decay.** Both were live. Do not let `N_eff` become the single explanation for every loss.

**Applies to the book, not just the card:** before sizing, ask whether this card shares a falsifier with a position already on. If it does, the *combined* exposure is the number that matters — state it as one number, not as separate trades.

**Practical consequence for this desk:** we are **low-breadth by design** (~10–15 independent decisions a year). The Law says our IR is structurally capped by breadth regardless of process quality — so **our edge must come from payoff asymmetry (cheap convexity on dated catalysts), not from stacking more signals.** Adding correlated inputs raises `N_claimed` while leaving `N_eff` flat. **The productive direction is auditing independence, not manufacturing signals.**

---

## 3. Fractional Kelly Reference

Kelly is a sizing reference, not an instruction.

Binary approximation:

```text
f* = (p*b - q) / b
where:
p = probability of win
q = 1 - p
b = payoff odds net of stake
```

TERRY policy:

- never recommend full Kelly.
- default cap: **0.25x Kelly or lower**.
- 🔴 **REJECTED variant — do not adopt `f = f_kelly × (1 − CV_edge)`** ("empirical Kelly", graded **SC-05** 2026-07-26). Its shrinkage *direction* is right and already ours, but its *level* is looser than our cap: at a plausible `CV_edge = 0.5` it yields **0.5× Kelly = twice our ceiling**, and it only becomes more conservative than 0.25× above `CV_edge > 0.75`. **Monte-Carlo framing makes a more aggressive rule read as a more rigorous one.** The 0.25× cap stands and takes precedence over any externally-sourced Kelly adjustment.
- final size is the smaller of:
  1. fractional Kelly estimate,
  2. max loss budget,
  3. liquidity/spread capacity,
  4. event-risk cap.

If the edge estimate is uncertain, shrink sizing aggressively. Uncertainty alone is not a NO TRADE (§ 1b).

Suggested language:

> Kelly-implied size is X, but because edge confidence is low and event risk is high, Terry caps this at Y max loss.

---

## 4. Execution Block

TERRY should explicitly block action when any of these are missing:

```text
EXECUTION BLOCKED unless:
- Will approves
- max loss is defined
- invalidation is defined
- entry/no-chase rule is defined
- liquidity/option chain is acceptable or explicitly verified by Will
- position truth is known if existing exposure matters
```

If the setup involves prediction markets or on-chain venues, add:

```text
- venue/liquidity/resolution rules checked
- fees/slippage included
- counterparty/oracle/resolution risk understood
```

---

## 5. Calibration / Brier Tracking

For probability-like calls, record the forecast before outcome:

| Field | Meaning |
|---|---|
| Setup ID | ticker/market/date |
| Forecast | p_model or subjective probability |
| Market price | p_market if applicable |
| Outcome | 1 if event occurred, 0 if not |
| Brier | `(forecast - outcome)^2` |
| Lesson | overconfident, underconfident, right thesis/wrong timing, etc. |

Brier score:

```text
Brier = (p_forecast - outcome)^2
```

Lower is better. This is for humility and calibration, not leaderboard theater.

Possible future file if used often:

`AGENTS/TERRY/CALIBRATION.tsv`

Do not create a calibration row unless a probability was stated before the outcome.

---

## 6. Postmortem Taxonomy

Every closed/dead trade review should classify the failure or success:

| Dimension | Questions |
|---|---|
| Thesis | Was the underlying thesis right? Was owner-agent evidence good? |
| Timing | Did repricing happen inside the selected window? |
| Structure | Was the instrument/expiry/strike/spread appropriate? |
| Sizing | Was max loss appropriate? Did position size cause bad behavior? |
| Entry | Did we chase? Did entry violate plan? |
| Exit | Did we follow invalidation/target/time stop? |
| Liquidity | Did spread/slippage matter? |
| Vol/theta | Did IV crush or theta kill the trade? |
| Process | Was approval, source verification, or position truth missing? |

Loss cause tags:

```text
BAD_THESIS
BAD_TIMING
BAD_STRUCTURE
OVERSIZED
CHASED_ENTRY
MISSED_EXIT
LIQUIDITY_COST
IV_CRUSH
THETA_DECAY
POSITION_TRUTH_MISSING
RULE_VIOLATION
GOOD_LOSS_PROCESS_WORKED
```

---

## 7. Prediction Market / ORACLE-Specific Add-On

ORACLE owns the prediction-market metric layer:

- `AGENTS/ORACLE/PREDICTION_MARKET_METRICS.md`

If TERRY reviews ORACLE/prediction-market ideas, require ORACLE’s handoff packet or equivalent data:

Require:

- exact market question and resolution criteria
- market price / order book / liquidity
- modeled probability and source confidence
- time to resolution
- fees/slippage
- maximum stake
- dispute/oracle/resolution risk

Mispricing template:

```text
p_market = market price adjusted for fees/spread
p_model = thesis-owner probability estimate
edge = p_model - p_market
kl_bits = ORACLE dislocation / attention score
tradeable_edge = edge - spread_cost - fee_cost - liquidity_discount - resolution_risk_discount - model_uncertainty_discount
```

**`model_uncertainty_discount` carries measured error only** (WQ-899 A as amended, Will 2026-12-12 19:53 ET; record `PROME/proposals/2026-12-12_wq894-895-899-901-902-903-904-RULED.md`). The discount may carry only error that has been measured for the same event and horizon, with its basis stated: a desk's stated error band together with the basis it rests on, or a quoted spread. A price quote is counted once in this formula, as trading cost (`spread_cost`); this discount may still use a spread, but only a different measurement from the one already subtracted as cost, and the card names which term carries which quote (WQ-911 A, Will 2026-12-15 14:34 ET; record `PROME/proposals/2026-12-15_wq916-911-RULED.md`). It never carries the bare fact that a view is unproven (§ 1b); with no measured error the discount is zero. A zero discount does not mean zero uncertainty: the card still states the assumptions behind `p_model` and how sensitive the estimate is to them. A probability estimate (`p_model`) stays required for these cards, because the market's price is itself a probability and needs one to be compared with. A range for `p_model` may be shown where it is defensible; it is never a required number.

If `tradeable_edge <= 0`, the recommendation is PASS, the reason being cost against payoff (§ 1b). KL bits can prioritize review, but cannot make a trade executable by itself.

Entropy / anomaly guardrail:

- entropy collapse may indicate informed flow, whale activity, delayed public news, manipulation, or resolution confusion.
- TERRY must not treat an entropy-collapse alert as tradeable without liquidity, public-news, and resolution checks.

Guardrail:

> Prediction-market prices are not dumb money by default. Treat “mispricing” as a hypothesis requiring evidence, not a discovered fact.

---

## 8. TERRY Output Standard

For any actionable proposal include:

```text
Terry verdict: CLEAN / CONDITIONAL / NO TRADE
Recommendation: ACT / WAIT / PASS (form: § 1b)
Edge: [qualitative or quantified]
Sizing: [max loss and Kelly-informed cap if applicable]
Execution status: BLOCKED until Will approval
```

TERRY should prefer a clean `NO TRADE` over a clever but underspecified idea.
