# TERRY → PROME: entry-rules proposal v2 (WQ-896), revised on CATO's review

**Written:** 2026-12-11 12:44 EST (from `date`) · TERRY, PROME spawn prome-5b, second touch · Claude Code, Claude Opus 5.5 · **$0, NO ORDER. DRAFT only: no rule, card, gate or threshold changed.**
**Full draft:** `AGENTS/TERRY/research/2026-12-11_entry-rules-cost-audit/PROPOSAL_DRAFT_v2.md` (v1 `PROPOSAL_DRAFT.md` kept as record, with its addendum, now committed and bannered SUPERSEDED). **Review answered:** CATO `AGENTS/CATO/runs/2026-12-11_1216_uncertainty-and-trade-proposals.md` (`00f8f671f2`), UT1 to UT6. **Will's words (relayed by PROME, 12:31 ET):** *"We need to work on addressing these short commings. I had our review agent CATO take a look as well and he had some feedback."* Read as a direction to work on it, not an approval.

## In plain words (for Will, cold)

The earlier draft asked one question: should a small "starter" trade be allowed before the cause of a move is proven? CATO's review, which I accept almost whole, says the bigger fix comes first and is simpler: when I have a reasoned but uncertain view, the card should still end in a plain recommendation (act, wait or pass, with the reasons, the cost and how it loses) instead of stopping because the cause is unproven. Today some of my own rule text pushes the other way: one table says "unclear edge means no trade", and one rule says "an unexplained move means the idea is broken". This draft gives the exact replacement words. The starter is now offered separately, as an optional, capped trial whose dollar limits Will sets. Re-checking my own numbers changed them. The September regional-bank example I used to argue for the starter priced the entry before its trigger could be known. Taken through the card's own stop line, it does not make about $58: it gets stopped out at the end of October for a loss of roughly $75 to $110 on one contract (a model estimate, because no real quote survives), five weeks before the fall it was betting on. The audit's dollar totals assumed every idea was simply held to today. On the cards' own exit rules, the claim that "waiting for proof cost more than it saved" is not established either way. A $250 starter also fits only 5 of the 11 cards it was meant for. My recommendation: take the recommendation change now, take the shadow-book extension now, and take the starter trial only with limits you set.

---

## 1. Three separable pieces: take any, all or none

| Piece | What it changes | Needs which rule text | Works without the others? |
|---|---|---|---|
| **Change 1: ordinary recommendation** | Every reasoned idea ends in ACT, WAIT or PASS with reasons, cost, how it loses, and what waiting buys or costs. An unproven cause is stated, not used as a stop. | Wording in `RISK_SCORING.md`, construction rule #23, `WORTH_A_LOOK.md`, the card template, the charter's output line (§ 2.3) | Yes |
| **Change 2: starter trial** | A card with an evidence leg may carry a pre-priced small first tranche Will can approve without the evidence leg, inside a capped trial | The 2026-06-26 standing rule (`STATUS.md:111`), durable finding #1, plus Will's dispositions in § 3.2 | Yes, but it is far more useful with Change 1 |
| **Change 3: shadow book extension** | Cards stopped before their trigger get a paper row on a defined first eligible day, so passing is measured beside acting | `PAPER_BOOK_DESIGN.md` fill rules (§ 6) | Yes |

---

## 2. Change 1: every reasoned idea ends in a recommendation (CATO UT1; its recommended response items 1 and 3)

### 2.1 The required form (CATO's wording, which Will pasted)

> "The cause remains uncertain. Here is why I think this opportunity deserves consideration, what the instrument costs, how it can lose, and what waiting might improve or sacrifice. I recommend acting, waiting, or passing for these specific reasons."

On a card this becomes five lines, each filled in:

| Line | Must contain |
|---|---|
| **Cause** | What is known, what is not, and the explanations still standing (including the one the card did not underwrite) |
| **Why it deserves consideration** | A specific reason the price may be wrong or the move unfinished, with subjective odds on a named event and date, labelled subjective |
| **What the instrument costs** | Debit, break-even, payoff at the target, implied vs realised volatility, all with source and time |
| **How it can lose** | The refuter levels, time decay, volatility falling, and any bet the book already holds that dies to the same thing (`RISK_SCORING.md` § 2b) |
| **Act / wait / pass** | One of the three, with the specific reasons; WAIT names the information or better price expected and what is lost if the move goes first |

### 2.2 Positive judgment is still required (CATO item 3)

"Bring a recommendation unless there is a concrete reason against" is the rule. "The price agrees, so buy" is not a reason: price may already reflect the view, and a good entry can come before price agrees.

| Still a reason to PASS on its own | Not a reason to PASS on its own |
|---|---|
| The instrument costs too much for its payoff (e.g. paying $9.10 for a spread worth at most $10) | The cause is not proven |
| The loss cannot be defined, or the refuter sits inside ordinary noise for the tenor | No edge has been proven |
| No horizon, or no "what would change my mind" | The trigger has not fired (a NOT-FIRED card is allowed, `RISK_RULES.md:95`) |
| The book already holds the same bet, and more would concentrate it (§ 2b) | The owning desk is silent (say so, and say whose view the card rests on) |
| An event date not taken from the issuer or a primary source | |
| Liquidity: no two-sided market on the named legs | |
| The only reason offered is that the price agrees | |

### 2.3 Every place in my files that pulls the other way, with the replacement text

| # | File and line | Before (current, verbatim) | After (proposed) |
|---|---|---|---|
| **A** | `RISK_SCORING.md:61–68` (the edge table; CATO cited it as 59–66) | `\| Negative / unclear \| no measurable edge \| NO TRADE \|` · `\| Small \| edge exists but fragile \| watch / tiny only \|` · `\| Moderate \| edge + catalyst + structure align \| possible proposed card \|` · `\| Strong \| ... \| high-quality setup, still approval required \|` | `\| Negative \| the instrument's cost exceeds what the view is worth, or the view is against \| PASS, with the reason \|` · `\| Unclear \| a reasoned view, cause or edge unproven \| a card with a recommendation (ACT small / WAIT for a named item / PASS for a concrete reason), odds labelled subjective \|` · `\| Small \| edge exists but fragile \| recommendation as above; size small \|` · `\| Moderate \| edge + catalyst + structure align \| proposed card \|` · `\| Strong \| edge + catalyst + cheap structure + clear invalidation \| high-quality setup, still approval required \|` (one sentence added under the table: *"Unproven is not negative. An unproven view is sized small and recommended or not on its reasons; it is not turned down for being unproven."*) |
| **B** | `RISK_SCORING.md:25` (the Edge gate) | `\| Edge \| What is mispriced or mistimed? \| explicit edge claim, not vibes \|` | `\| Edge \| What is mispriced or mistimed? \| a specific reason, with subjective odds on a named event and date, labelled subjective; not "the price agrees" \|` |
| **C** | `RISK_SCORING.md:36` | `If any gate is missing, output CONDITIONAL or NO TRADE, not PROPOSED.` | `If any gate is missing, output CONDITIONAL or NO TRADE, not PROPOSED, and say which gate and what would fill it. A gate answered "unproven" is not missing: it is answered, and the card carries the recommendation form (§ 2.1 of the 12/11 proposal, once ruled).` |
| **D** | `RISK_SCORING.md:129` | `If edge estimate is uncertain, shrink sizing aggressively or mark NO TRADE.` | `If the edge estimate is uncertain, shrink sizing aggressively. Uncertainty alone is not a NO TRADE; a NO TRADE names its concrete reason.` |
| **E** | `RISK_SCORING.md:270–277` (output standard), with the matching lines `CLAUDE.md:77` (Mode 1 output) and `TRADE_CARD_TEMPLATE.md:11` (verdict line) | `Terry verdict: CLEAN / CONDITIONAL / NO TRADE` ... `TERRY should prefer a clean NO TRADE over a clever but underspecified idea.` | Add one line after the verdict in all three: `Recommendation: ACT / WAIT (for what; what waiting may cost) / PASS (the concrete reason)`. Keep the `prefer a clean NO TRADE over ... underspecified` sentence: it is about missing specification, which § 2.2 keeps as a reason to pass. The charter line is a C4-class pointer edit (TERRY's own charter, no authority moves); it is listed here so Will sees it. |
| **F** | `RISK_RULES_CONSTRUCTION.md:118–124` (construction rule #23) and its index line `RISK_RULES.md:144` | `- **NO** ⇒ **thesis-broken ON THAT AXIS ⇒ TRIM** — even if the move was profitable, and especially then.` ... `**No name ⇒ no add, and reduce.**` · index: `No name ⇒ no add, and reduce.` | `- **NO, and a different driver is named in figures** ⇒ the card's mechanism is not what paid; no add under this card. The paying driver is written up as its own, honestly named idea (with a recommendation under the form above) or declined with a reason. Whether to keep the existing position follows the card's own refuters, not the profit.` · `- **NOT KNOWN** (no driver can be named) ⇒ **no add under this card's evidence leg.** Not by itself "thesis broken": name which of four is most likely (the measurement is not in yet; a lag; mixed causes; the thesis is wrong) and what observation would tell them apart, and hold to the card's refuters.` · Operationally line: `No name ⇒ no add.` (the words "and reduce" removed) · index line: `No name ⇒ no add; an unexplained move is not, by itself, a broken thesis.` The trap paragraph (line 122, never add because an unexplained winner feels like validation) stays word for word. |
| **G** | `setups/WORTH_A_LOOK.md:5` | `Will browses; anything he picks gets a full card and his approval` | `Each new row carries TERRY's recommendation (ACT small / WAIT for a named item / PASS) and goes to PROME in that session's memo for the next brief, because Will's only window is the chat (USER.md, 2026-10-31); the file is the record, not the delivery. Anything he picks gets a full card and his approval` |
| **H** | Cards whose mandate names one mechanism only, e.g. `setups/KRE_add-puts_conditional-card_2026-09-30.md:19` (*"only once the mechanism REGINALD's desk underwrites ... shows up"*) and `:63` (the vehicle question left to no one) | The card names the other explanation and stops | `TRADE_CARD_TEMPLATE.md`, after `Alternatives considered` (line 58), one new line: `Fork: if this card names a driver it does not underwrite, say whether that driver is its own idea (recommendation, vehicle, whose view) or why not.` Existing cards are not edited; the line applies to new cards. |
| **I** | `RISK_RULES.md:95` (the October 20 amendment) | `... A size above the default$500 or a fill against X1 is an explicit per-card choice for Will, never pre-approved. Proposal permission does not itself authorize deployment ...` | One sentence added: `A NOT-FIRED card may recommend ACT; approving it is Will's per-card exception to the fired-trigger rule (STATUS.md standing rules), and the card says so on its face.` No number changes. |
| **J** | `CLAUDE.md:126` (the December 3 "worth a look, then grade" paragraph) | (no conflict) | No change. It already says an idea is judged on odds and payoff, never on proof of edge. Rows A to I bring the older files into line with it. |

### 2.4 What Change 1 does not change

The $500 per card and 1R = $250 defaults; X1; root rule #6; every Non-Negotiable; Will's approval on every card (root rule #5); the requirement that a card define its loss before anything else.

---

## 3. Change 2, the starter trial, in brief (full text: v2 § 3)

- **What it is now:** a card with an evidence leg may carry a pre-priced smallest-size first tranche (the card's own structure, ×1) that Will can approve without the evidence leg; the add keeps the evidence leg. v1's "price condition met on a completed close" trigger is dropped (price agreement is not a reason; and it would never have fired on the KRE card).
- **(a) Retained rules, each dispositioned:** fired-trigger rule (trial text counts an approved starter as fired) · **X1: option X1-a, binds the add only (TERRY's lean), or X1-b, binds the starter too, in which case the trial honestly does not reach credit-bearish cards while X1 is closed** · construction rule #23 (a starter on its own card is a fresh decision under Change 1's text; without Change 1, #23 blocks it on any held sleeve) · mechanism-only mandates (no starter on such a card) · root rule #6, the debit cap, construction rules #17 and #21, Non-Negotiables: all kept.
- **(b) Limits, blanks for Will, TERRY's suggestion in brackets:** per starter $____ [$250] · open starter risk $____ [$500] · per shared bet ____ [one at a time] · **cumulative trial loss boundary $____ [$1,000], at which no new starter is proposed and the trial returns to Will** · end ____ [10 closed starters or 2027-03-31]. Positions dying to one falsifier, Will's held lines included where known, count as one bet.
- **(c) No forcing:** if ×1 of the card's own structure costs more than the per-starter limit, there is no starter (or a separately named structure, its own card). In practice 5 of the audit's 11 proof-blocked cards fit $250 at ×1. The two biggest v1 misses (QQQ-DATED $490, ORCL $440) did not.
- **(d) Orders:** a day limit at or under the cap, entered in the **last hour of a session already on the card's colour side of the prior close**; cancelled at that session's end. No rule change needed. Reading root rule #6 as colour-at-fill would be Will's call; not recommended now.
- **(e)** The 10% "already moved" line is **dropped** (wrongly borrowed from construction rule #18); the card's own do-not-chase level (Non-Negotiable #5) does the job.
- **(f)** Losses get the existing multi-part review (`RISK_SCORING.md` § 6): facts, reasons, structure, size and concentration, procedure. "Reasonable losing judgment" vs "avoidable decision error"; correct facts alone do not make a decision reasonable.
- **(g)** Ten closed starters can show usability, broker fills against the screen, whether exits were followed, and timing losses. They cannot show profit, calibrated odds or the evidence legs being wrong in general.

## 4. The worked case: the September KRE idea, before and after, and one rejection (CATO item 5, UT4)

### 4.1 The record (what happened)

- **9/29, about 18:2x ET:** Will, through REGINALD: *"Send this to TERRY for a card on adding KRE puts."* KRE closed $69.83 (red).
- **9/30, 08:1x ET:** card `TRY-COND-KREADD` written: **CONDITIONAL, no fill**, four independent blocks (fired-trigger rule, X1 closed, root rule #6, construction rule #23). It named the observed driver: a financials-sector repricing sorted by bank size (ρ −0.72), not regional credit, and left the large-bank vehicle question to no one (card lines 28, 63). Its counter-case said *"TERRY does not recommend it."* Its own refuters: KRE close ≥ $72.74, HY spread under 280, single-B spread under 300, a clean Q3 print cluster (card line 82).
- **9/30, 10:23 ET:** screen for the Dec-18 65P, bid $1.23 / ask $1.34, implied vol 25.5%, KRE $69.89 (card § 5b; screening marks).
- **9/30:** Will, by his own hand, sold his expiring Sep-30 60P ×2 and bought Dec-31 65P ×2 at $1.68 (card § 9; his trade, recorded, not graded).

### 4.2 Before and after: the decision line Will would have read

**Before (the card as written, lines 11 and 89, 93):** *"CONDITIONAL — NO FILL TODAY. Four standing rules each block a fill on their own ... TERRY does not recommend it: the only fresh evidence (the attribution) points the other way."* Decision offered: register the arm conditions, or decline.

**After (Change 1's form, written with only what was known at 08:1x ET on 9/30):**

> **Cause:** uncertain. REGINALD's attribution shows the last two weeks were a financials-sector repricing sorted by bank size, not the regional-credit ranking his desk measures. Credit has moved some (LIQUID: high-yield spread above 280 on 9/25 and 9/28) but nothing has reached regional balance sheets yet (H.8 and H.4.1 green).
> **Why it deserves consideration:** KRE is down 10.2% since 8/13 and the price has run ahead of the evidence. If credit does reach the banks in the Q3 reports (10/20 to 10/28), puts bought after them will cost more. Your view is bearish. No desk has a dated price forecast on KRE (REGINALD's last was 2/23), so this card rests on your view. My odds, subjective: 35% that KRE closes under $65 at any point by 12/18. *(Written for this illustration: the 9/30 card stated no odds, which is part of what Change 1 fixes.)*
> **What the instrument costs:** Dec-18 $65 put, screen $1.23 / $1.34 at 10:23 ET (implied vol 25.5%). One contract risks about $134. It profits at expiry below about $63.66, 8.8% under Tuesday's close.
> **How it loses:** a sector repricing can reverse as fast as it came. The card's own refuter is a KRE close at or above $72.74, only 4.2% above Tuesday's close and inside one ordinary month's move at this volatility. Time decay, and volatility falling after the prints. You already hold five Dec-18 $60 puts on the same bet, so this adds to one view rather than starting a second (N_eff = 1; construction rule #17).
> **Act / wait / pass:** **WAIT** on the full add until the Q3 prints, because the only fresh evidence points to a sector move, not credit, and the book already carries this bet. **If you hold the view on price alone, the honest small version is one Dec-18 $65 put (max loss the premium, about $134 at the screen), approved as a NOT-FIRED card.** It needs your explicit word past X1 (closed), or X1-a if the trial is in force. Enter it as a day limit in the last hour of a green KRE session, with this card's refuters as its exits. **Fork:** the repricing view fits a large-bank fund (KBWB) better than KRE. That is a separate idea, and I have no desk view on it to build from (see § 5).

**Does it reach Will as an honest, usable choice?** Yes: two priced options (wait, or a small NOT-FIRED put), a recommendation with reasons, and the one approval each needs. That does not depend on the starter trial; the trial only removes the separate X1 word (if X1-a) and bounds the total.

### 4.3 Everything else applied, in date order (chronology fixed)

| Step | Rule | Outcome on the record |
|---|---|---|
| Approval | Root rule #5 | Assumed given on 9/30 for the small version (the illustration's premise; Will did not in fact approve it) |
| 9/30 entry? | Root rule #6 by the last-hour mechanism | **No.** KRE traded below the prior close ($69.83) all afternoon; last hourly bar $69.31 → $69.43 (vendor 1-hour bars); close $69.44, red |
| 10/1 entry | Same | **Yes, last hour.** KRE crossed above $69.44 in the 14:30 ET bar; last hour $69.75 → $69.96; close $69.95, green. (A limit resting from the open, v1's mechanism, would have been live through a red morning: open $69.06, low $67.96.) |
| Entry price | Fill rule: broker ask at entry | **UNAVAILABLE.** No 10/1 quote was retained. Nearest real prices: the 9/30 10:23 screen $1.23 / $1.34 at nearly the same spot, and Will's 9/30 broker fill of the Dec-31 65P at $1.68 (a different expiry). A model at the 9/30 screen's implied vol gives about $1.15 to $1.40. **That is a model, not a price.** |
| Harvest (2× the debit, card line 83) | Durable finding #9 | **Not reached** before the refuter. Doubling needed about $2.70; KRE's lowest close before 10/29 was $68.54 (10/14), still above the strike. INFERRED from the closes; no option quote retained. |
| HY under 280 / single-B under 300 | Card refuters | **Not met.** FRED (current vintage, pulled 12/11 12:35 ET): HY low 3.03% on 10/06, single-B low 3.02% on 10/06 |
| KRE close ≥ $72.74 | Card refuter | **MET 10/29** (close $72.86; 10/26 closed $72.73, one cent short). Card: sell at the broker bid next session |
| Exit 10/30 | Same | KRE open $73.02, close $72.01. Exit price **UNAVAILABLE**; a model (49 days left, implied vol 25.5% to 30%) gives about $0.29 to $0.65 |
| Q3 print cluster (L180) | Card refuter | Not checked in this bounded session. A clean grade could only have moved the exit earlier |
| After the stop | One starter per card, never re-armed | No re-entry. KRE then fell to $63.75 (12/10 close) |

**Result on the card's own terms: a loss of roughly $75 to $110 on one contract (MODEL ESTIMATE from two unavailable prices, not measured).** v1 showed **+$58 / +$47**. That figure held the put to 12/11, ignored the refuter that fired on 10/29, and priced the entry before its own trigger could be known. Both errors are corrected here.

**Postmortem under § 3.7, done once as the example:** the facts were true. The direction proved right, but only after the stop. The timing was wrong. **Structure was the avoidable part:** the refuter sat 4.0% above the entry-day close, while one ordinary month at 25% implied vol is about 7% (25% × √(29/365)). The stop was a chart level, not sized to the instrument's noise. Verdict: partly a reasonable losing judgment, partly an avoidable design question (stop distance against volatility). That is the kind of finding the 10-starter review exists to count.

**One more fact the case surfaced, not mine to grade:** the add's evidence leg A1 ① (`REG-T-03`, HY above 320 three times) reads as met on 10/14, 10/15 and 10/16 in today's FRED vintage (3.25 · 3.23 · 3.31), while the card's record has it first met in November on first-published values (card line 6). The grade is REGINALD's. I make no claim about which vintage governs. Either way the add would also have exited on 10/29.

### 4.4 What the case shows

1. Change 1 makes the September idea an honest, priced, usable choice for Will. The old card ended without one.
2. On the card's own exits, acting small would most likely have lost a small amount. The decision to wait did not, in this case, cost the money v1 implied.
3. The same case shows what the trial is for: a bounded, recorded way to learn about stop placement, decay and fills that a hold-to-today audit hides.

### 4.5 The rejection: RSP Jan-15 215/225C, 11/05 (`setups/RSP_jan215-225C_breadth-confirmation_2026-10-20.md:19`)

> **Cause:** uncertain; HENRY's breadth study (10/30) shows broadening. **Why it deserves consideration:** equal-weight strength, confirmation met at the 10/30 close. **What the instrument costs:** the approved spread had an outer debit of **$9.10** at 09:46 EST 11/05 (215C $11.30 / $13.80, 225C $4.70 / $5.40; screen, one leg flagged NONMONO, a six-row DIRINC warning). That is $911 to win at most $89 at expiry on a $10-wide spread, a payoff of about 0.1 to 1. **How it loses:** almost any outcome short of RSP above $225 at expiry. **PASS:** the instrument costs nearly its whole maximum value. The view may be right and the trade still wrong.

The same language turns it down without any appeal to proof. The reason is the price of the instrument against its payoff (§ 2.2, first row). A poorly specified idea fails the same way at a different line: MRNA ESMO (10/22) had a catalyst date that could not be verified from a primary source. It fails "how it loses", because a loss cannot be timed against an unknown date.

---

## 5. What my cards need from owning desks (a request, not a rule; full table v2 § 5)

No desk registered a KRE price-direction forecast between REGINALD's REG-08 (2026-02-23) and KREW's KRW-01 (2026-12-03) (PROME's word search). The September view was Will's. When no cause is known, a card can build on a desk's **direction, horizon (a date), odds on a named gradeable price event, working explanation and main alternative, what would change its mind, and the date written (registered)**. Whether desks must produce this is Will's ruling and PROME's to bring; Will's own view stays a legitimate basis, labelled as his.

## 6. The shadow book (full text v2 § 6)

Keep `PAPER_BOOK.tsv` and extend it to cards stopped before their trigger, under the existing fill rules, closed on each card's own exits (never hold-to-today). **First eligible day** for an unfired card = the first session after the card reaches Will on which every condition of the alternative policy being compared is met (dated view, price inside the entry zone and under the do-not-chase level, ask at or under the cap), filled at the ask in that session's last hour if it is on the card's colour side; evidence legs ignored; the row names the policy it tests. Bounded: every card that reaches Will, every WORTH_A_LOOK row, at most three marked "serious pass" ideas a week; not bare NO CARD verdicts. **Owed regardless of the ruling, at the 16:02 ET session today:** the two missing rows (IDEA-QQQ-BOUNCEPUT-DEC08's 12/09 trigger, IDEA-USO-GHAWAR-DEC05's 12/05 trigger).

## 7. The choice for Will, rewritten

> **Recommendation: take Change 1 and Change 3 now. Take Change 2 only with the limits in § 3.3 set by you, X1-a or X1-b chosen, and the last-hour order mechanism.** Each piece stands alone.

| Option | What you get | Best case against | Still unknown |
|---|---|---|---|
| **1 only (recommendation)** | Every reasoned idea reaches you priced, with a recommendation. Uncertain ideas come as small NOT-FIRED cards you approve one by one. No new numbers. | More cards and more decisions for you. And a recommendation is only as good as the reasoning behind it: the KRE case shows a reasoned small entry can still lose on its own stop. | Whether my recommendations add anything over your own reads (the record will show it; CAL rows graded) |
| **2 only (starter trial)** | A capped, recorded budget for small first entries before proof | Without Change 1, my own rule text still says unproven means no trade, so few starters would be proposed. It adds rule text when you asked for fewer rules. Ten starters are mostly one shared bet in one market. | Whether the starters can be filled near the screen; how often stops sit inside normal noise |
| **1 and 2 (TERRY's recommendation, with your limits)** | Both. The trial records what the recommendations alone would leave to memory | All of the above. And the bearish ideas of September to December were one bet; in a rising or choppy market the evidence legs would likely have saved money, and a steady run of $250 losses would be the cost. | The net value of waiting for proof on the cards' own exits: not established in either direction by this audit (§ 9) |
| **Neither** | No rule text changes; you can already approve any NOT-FIRED card at any size by your word | The reconciliation gap CATO found stays: my files say "unclear means no trade" while your 10/20 and 12/03 words say otherwise | Same |
| **3 (shadow book), with any of the above** | Waiting and acting measured side by side, from the record | One more row type to keep. The two missing rows show the book already drifts. | Whether I keep it current (it is part of my closeout sweep) |

**APPROVAL REQUIRED — Will must approve/reject before execution.** (This is a proposal about rules, not a trade; no order follows from any option.)

---

## 8. CATO's points: accepted, deferred, declined

| Point | Disposition |
|---|---|
| UT1: stacked restrictions; RISK_SCORING vs the 10/20 and 12/03 amendments; #23's step to "thesis broken"; WORTH_A_LOOK delivery; the unresolved fork | **Accepted.** § 2.3 rows A to I. The fork card itself is **deferred**: no desk view exists to build a large-bank repricing card from (§ 5). |
| UT2: the missed-money story exceeds the evidence; NO CARD count is not a rejection rate | **Accepted** for my record (§ 9; AUDIT.md correction block). The census already deduplicated to 315 distinct ideas. The claims about PROME's report are PROME's to answer. |
| UT3: paper can measure path and decay; CALIBRATION grades events, not profit; correlated bets are not independent tests | **Accepted.** § 6 last bullet; § 3.3 grouping. |
| UT4: hold-to-today is not an executed-policy counterfactual; KRE chronology | **Accepted.** § 4.3 and § 9. |
| UT5: retained rules may still block; order language conflicts with day colour | **Accepted.** § 3.2 and § 3.5. |
| UT6: cheapness, budget, the 10% label, the postmortem, what ten starters show | **Accepted.** § 3.3 to § 3.8. |
| "First eligible day" | **Accepted.** § 6. |
| Re-pricing every card on its own exits | **Deferred (bounded out by PROME's brief).** Requalified instead of recomputed (§ 9). |
| Declined | **None.** |

---

## 9. Corrections to my own earlier record (also written into `AUDIT.md`; the filed memo in `PROME/inbox/processed/` is not edited)

1. **The dollar totals are hold-to-today comparisons at assumed fills.** Each card was assumed filled at its limit on its first eligible day and held to the 12/11 12:13 ET screen, ignoring its harvest, refuter and time-stop lines. On the cards' own lines: QQQ-DATED about **+$490 at its harvest** (INFERRED from the card's model), not +$1,496 held. ORCL about +$560 at its harvest line, not +$618. **KREADD a stopped-out loss** (its KRE ≥ $72.74 refuter fired 10/29; at the card's ×3, roughly −$225 to −$330, MODEL ESTIMATE), not +$172. So "proof conditions cost about $2,440 against about $1,525 saved" becomes **roughly +$870 to +$980 forgone** on the cards' own exits (with CRWV-AIFIN's +$153 still a screen mark), against a saved side that would also shrink once the losing ideas' stops are applied. **The sign of the net is not established.** "Waiting broke about even" carries the same qualification.
2. **QQQ 12/10:** the best screen read was a **midpoint of $4.89**, with an **outer debit of $5.09**, against the $4.85 cap (09:52 ET; screen marks). No broker price was established. "A fill at $4.85 was possible" and "missed by four cents" are stronger than the record.
3. **CoreWeave (IDEA-CRWV-AIFIN-NOV24):** built 11/24 after CRWV had already fallen sharply, designed to enter on a rebound (a close at or above $48), with **X1 overridden by Will for this card**. It is not a plain "no proof, no trade" case. Its value is a 12/02-closing-screen entry held to the 12/11 screen.
4. **v1's KRE illustration** priced the entry at a 9/30 10:23 ET quote for a trigger that completed at the 9/30 close, which is impossible. Its "price condition" (10.9% under the 8/14 high) was not a condition the card had; under v1's own text the KRE starter would never have armed. Replaced by § 4.
5. **v1's "a $250 starter would have caught about half of QQQ-DATED and ORCL, net about +$700 to +$900"** assumed a $250 piece of $490 and $440 one-contract spreads, which does not exist without changing the bet. **Withdrawn.**
6. **v1's "the same 10% line as construction rule #18"** was wrong (§ 3.6). **Withdrawn.**
7. **v1 addendum's single fact test for losses** is replaced by the existing multi-part review (§ 3.7).

## Session notes

- **v1's addendum (33 lines, written 12:2x ET, left uncommitted when the earlier touch ended):** re-read and committed as part of v1's record (`056e842663`). What survives CATO's review is folded into v2: the learning table (corrected: paper does measure path and decay), the shadow-book section, and the timing-loss counter-case. The single-fact loss test does not survive.
- **Pulls this session (bounded to the worked case):** KRE vendor daily bars 9/25 to 12/10 and 1-hour bars 9/30 and 10/1 (yfinance); FRED BAMLH0A0HYM2 and BAMLH0A2HYB 9/24 to 11/20 (fred.stlouisfed.org, not on `SITE_STOPS.md`). No option chain pulled; no CME, no paid data, no SEC.
- **Inbox:** the 13 packets at my top level are left for the 16:02 ET session, unread this touch.
- **No expiry reminders, and no sell-or-roll view on anything Will holds:** his 9/30 Dec-31 65P roll appears only as a recorded price.

## COMPLETION — TERRY — 2026-12-11
STATUS: ✅ DONE
CHANGED: AGENTS/TERRY/research/2026-12-11_entry-rules-cost-audit/PROPOSAL_DRAFT_v2.md (new), PROPOSAL_DRAFT.md (v1 + addendum committed, SUPERSEDED banner), AUDIT.md (dated corrections block), AGENTS/TERRY/STATUS.md, this memo
RESULT: v2 delivered: Change 1 (ACT/WAIT/PASS form; replacement text for 10 file locations), Change 2 (optional starter trial, every retained rule dispositioned, Will-set limits, suggested $250/$500/$1,000), Change 3 (shadow book, first eligible day defined). Worked case reversed v1: the September KRE small put stops out on its own refuter 10/29 for a modelled loss of about $75 to $110, not +$58; the audit's proof-leg cost falls from about $2,440 to about $870 to $980 on the cards' own exits, net sign not established. CATO UT1 to UT6 all accepted; two items deferred.
GAPS: 10/1 entry and 10/30 exit option prices UNAVAILABLE (model estimates only); Q3 print grade (L180) not checked; the large-bank "fork" card not built (no desk view); no full re-pricing of every card on its own exits (bounded out). REG-T-03 reads met 10/14 to 10/16 in today's FRED vintage vs November in the card's record: REGINALD's to grade, not claimed.
WILL_NEEDS: WQ-896 ruling on v2: take Change 1, 2 and 3 separately or not; if 2, set the five limits and choose X1-a or X1-b. TERRY recommends 1 and 3 now, 2 with his limits.
FOLLOW-UP: 16:02 ET TERRY session: QQQ trigger log, CRWV lapse and CAL-0010 grade, the two missing PAPER_BOOK rows, 13 inbox packets, CARD_LEDGER rows.
